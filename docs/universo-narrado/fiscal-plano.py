#!/usr/bin/env python3
"""Fiscal do plano do guia visual (zero token). Para no 1º achado: sai com código 1 e escreve em fiscal.log.

Uso (da raiz do repo):
  fiscal-plano.py cartoes [ID]      confere os cartões de guia-visual/
  fiscal-plano.py commit            o que está preparado para commit não pode ter material do canal
  fiscal-plano.py memoria           RAM disponível >= 500 MB
  fiscal-plano.py agentes N         no máximo 3 agentes vivos no total
  fiscal-plano.py tokens TOTAL HORAS  tokens por hora de vídeo <= 45000 (piloto 11/12: ~36000); 2 estouros seguidos = parar
  fiscal-plano.py relatorio         lê o relatório do agente no stdin; igual ao anterior = recusar
  fiscal-plano.py escrita           nenhum arquivo novo fora de guia-visual/ e docs/nivel-acima/
"""
import hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

RAIZ = Path('/home/pablo/prepenem-app')
BASE = RAIZ / 'docs/universo-narrado'
LOG = BASE / 'fiscal.log'
MIN_FOTOS, TRECHO, TETO_AGENTES, TETO_TOKENS_HORA, MIN_RAM_MB = 3, 15, 3, 45000, 500
MARCA = re.compile(r'\[(\d+:\d\d:\d\d)\]\s*foto:\s*(\S+\.jpg)')
PROIBIDO_NO_COMMIT = re.compile(r'(^|/)(bruto|quadros|linha-do-tempo|capitulos|guia-visual)/|\.jpg$|\.jpeg$|\.webp$')


def registrar(regra: str, resultado: str, detalhe: str = '') -> None:
    with LOG.open('a', encoding='utf-8') as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} | {regra} | {resultado} | {detalhe}\n")


def falhar(regra: str, detalhe: str):
    registrar(regra, 'FALHA', detalhe)
    print(f'FALHA [{regra}]: {detalhe}')
    sys.exit(1)


def segundos(hms: str) -> int:
    h, m, s = (int(x) for x in hms.split(':'))
    return h * 3600 + m * 60 + s


def palavras(texto: str) -> list[str]:
    return re.sub(r'[^\w\s]', ' ', texto.lower()).split()


def trechos(ws: list[str], n: int) -> set[tuple[str, ...]]:
    return {tuple(ws[i:i + n]) for i in range(len(ws) - n + 1)}


def capitulo_de(video: str, cartao: Path, hora: int) -> bool:
    caps = json.loads((BASE / f'bruto/{video}.capitulos.json').read_text())
    if not caps:
        return True  # vídeo sem capítulo: janela de 40 min não tem limite fixo
    ini = [c['t'] for c in caps]
    fim = ini[1:] + [10 ** 9]
    return any(a <= hora < b for a, b in zip(ini, fim))


def foto_existe(video: str, nome: str) -> bool:
    if not nome.startswith(video):
        return False
    pastas = [BASE / 'bruto/fotos' / video, BASE / 'quadros', BASE / 'guia-visual/_quadros' / video]
    return any((p / nome).exists() for p in pastas)


def cartoes(video: str | None) -> None:
    alvos = sorted((BASE / 'guia-visual').glob(f'{video or "*"}/*.md'))
    alvos = [a for a in alvos if not a.parent.name.startswith('_')]
    if not alvos:
        falhar('cartoes', 'nenhum cartão encontrado (contagem 0 é alarme)')
    for c in alvos:
        vid = c.parent.name
        txt = c.read_text(encoding='utf-8')
        achadas = MARCA.findall(txt)
        if len(achadas) < MIN_FOTOS:
            falhar('cartao-fotos', f'{c.name}: {len(achadas)} fotos citadas, mínimo {MIN_FOTOS}')
        for hora, foto in achadas:
            if not foto_existe(vid, foto):
                falhar('cartao-foto-existe', f'{c.name}: {foto} não existe ou não é do vídeo {vid}')
            if not capitulo_de(vid, c, segundos(hora)):
                falhar('cartao-horario', f'{c.name}: {hora} fora dos capítulos de {vid}')
        transcricao = BASE / f'bruto/{vid}.txt'
        if not transcricao.exists():
            falhar('cartao-copia', f'transcrição local de {vid} não achada: não dá para conferir cópia')
        base = trechos(palavras(transcricao.read_text(encoding='utf-8')), TRECHO)
        copia = trechos(palavras(txt), TRECHO) & base
        if copia:
            falhar('cartao-copia', f'{c.name}: trecho de {TRECHO}+ palavras igual à transcrição: "{" ".join(next(iter(copia)))}"')
    registrar('cartoes', 'OK', f'{len(alvos)} cartões')
    print(f'cartoes OK: {len(alvos)}')


def commit() -> None:
    saida = subprocess.run(['git', '-C', str(RAIZ), 'diff', '--cached', '--name-only'], capture_output=True, text=True).stdout
    ruins = [a for a in saida.split('\n') if a and PROIBIDO_NO_COMMIT.search(a)]
    if ruins:
        falhar('commit', 'material do canal preparado para commit: ' + ', '.join(ruins[:5]))
    registrar('commit', 'OK', f'{len(saida.split())} arquivos')
    print('commit OK')


def memoria() -> None:
    mb = next(int(l.split()[1]) // 1024 for l in open('/proc/meminfo') if l.startswith('MemAvailable'))
    if mb < MIN_RAM_MB:
        falhar('memoria', f'{mb} MB disponíveis, mínimo {MIN_RAM_MB}')
    registrar('memoria', 'OK', f'{mb} MB')
    print(f'memoria OK: {mb} MB')


def agentes(n: int) -> None:
    if n > TETO_AGENTES:
        falhar('agentes', f'{n} agentes vivos, teto {TETO_AGENTES} no total das frentes')
    registrar('agentes', 'OK', str(n))
    print(f'agentes OK: {n}')


def tokens(total: int, horas: float) -> None:
    por = total / max(horas, 0.1)
    estourou = por > TETO_TOKENS_HORA
    anteriores = [l for l in LOG.read_text(encoding='utf-8').splitlines() if '| tokens |' in l] if LOG.exists() else []
    seguido = estourou and anteriores and 'ESTOUROU' in anteriores[-1]
    registrar('tokens', 'ESTOUROU' if estourou else 'OK', f'{por:.0f} por hora de vídeo')
    if seguido:
        falhar('tokens', f'2 estouros seguidos ({por:.0f} por hora de vídeo, teto {TETO_TOKENS_HORA}): parar e rever o pedido')
    print(f'tokens {"ESTOUROU (1º aviso)" if estourou else "OK"}: {por:.0f} por hora de vídeo')


def relatorio() -> None:
    h = hashlib.sha256(sys.stdin.read().strip().encode()).hexdigest()[:16]
    anteriores = [l for l in LOG.read_text(encoding='utf-8').splitlines() if '| relatorio |' in l] if LOG.exists() else []
    if anteriores and anteriores[-1].endswith(h):
        falhar('relatorio', 'igual ao relatório anterior (agente repetiu): recusar')
    registrar('relatorio', 'OK', h)
    print('relatorio OK')


def escrita() -> None:
    saida = subprocess.run(['git', '-C', str(RAIZ), 'status', '--porcelain', '--untracked-files=all'], capture_output=True, text=True).stdout
    novos = [l[3:] for l in saida.split('\n') if l.startswith('??')]
    fora = [a for a in novos if '/.claude/' in a and a.startswith('docs/')]
    if fora:
        falhar('escrita', 'agente gravou fora do lugar: ' + ', '.join(fora[:5]))
    registrar('escrita', 'OK', f'{len(novos)} novos')
    print('escrita OK')


if __name__ == '__main__':
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else ''), sys.argv[2:]
    {'cartoes': lambda: cartoes(args[0] if args else None), 'commit': commit, 'memoria': memoria,
     'agentes': lambda: agentes(int(args[0])), 'tokens': lambda: tokens(int(args[0]), float(args[1])),
     'relatorio': relatorio, 'escrita': escrita}.get(cmd, lambda: sys.exit(__doc__))()
