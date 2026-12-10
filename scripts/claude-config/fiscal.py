#!/usr/bin/env python3
"""Fiscal das regras do assistente. Vale em qualquer projeto e não gasta token quando está tudo certo.

  inicio   (gancho SessionStart)  confere e só fala se achar problema NOVO
  regra    (gancho PostToolUse)   ao gravar regra, mostra as parecidas que já existem;
                                  ao abrir pesquisa com mais de 90 dias, avisa que venceu
  tudo                            mostra todos os problemas, inclusive os já aceitos
  aceitar                         guarda os problemas de agora para não repetir o aviso
  procurado                       anota que a busca por novidades foi feita hoje (lembra de novo em 30 dias)
"""
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

CASA = Path.home()
GLOBAL = CASA / '.claude'
ACEITOS = GLOBAL / 'fiscal' / 'aceitos.txt'
CAMINHO = re.compile(r'`((?:~/|\.claude/|app/|components/|lib/|scripts/|docs/|data/|prisma/|src/)[^`\s]*)`')
HISTORIA = re.compile(r'(?i)não (há|existe|tem|crie)|sem (pasta|migra)|removid|apagad|existiam|foi tirad|vencid')
COMUNS = set('para como mais quando antes depois cada sempre nunca esta este isso essa esse todo toda '
             'pablo dele deve fazer vale pode ainda entre sobre mesmo mesma então porque onde'.split())
# (trava, comandos que ela TEM de barrar, comandos que TEM de deixar passar).
# Os comandos só são lidos pela trava, nunca executados. Furo novo achado vira linha aqui.
TRAVAS = [
    ('branch-guard.sh',
     ['git push --force origin x', 'git -C /tmp push -f origin x', 'timeout 120 git push --force origin x',
      '(cd /tmp && git push -f)', 'git push origin main', 'git push --mirror'],
     ['git push origin quadro-atual', 'git push origin feature/main', 'git push origin main-fix']),
    ('secret-guard.sh',
     ['git add .env', 'git -C /tmp add -f .env', 'cat .env 2>/dev/null', 'cat ".env"', 'nl .env.development'],
     ['git add .env.example', 'cat .env.example', 'grep -rn ".env" docs']),
    ('destructive-guard.sh',
     ['git reset --hard', 'git -C /tmp reset --hard', 'rm -rf *', 'rm -rf .git', 'rm -rf $HOME/prepenem-app',
      'rm --recursive --force /home/x', 'find . -delete', 'npx rimraf src', 'git checkout -- .', 'git restore .',
      'git stash clear', 'git branch -D x', 'bash -c "rm -rf $HOME"'],
     ['rm -rf node_modules', 'rm -rf "$TMPDIR/x"', 'grep -rn "rm -rf /" docs', 'git commit -m "barra rm -rf ~/"',
      'git restore --staged .', 'git clean -n']),
]
TRAVAS_DO_PROJETO = [
    ('db-guard.sh', ['npx prisma db push', 'cd scripts && npx tsx gravar.ts', 'bun scripts/gravar.ts'],
     ['npm run build']),
    # push-guard roda num repositório sem commit novo; commit-guard, com a checagem de tipos marcada como falha
    ('push-guard.sh', ['git push', 'git -C . push'], ['git log -1']),
    ('commit-guard.sh', ['git commit -m x', 'git -C . commit -m x'], ['git log -1']),
]


def raiz_do_projeto(pasta):
    r = subprocess.run(['git', '-C', str(pasta), 'rev-parse', '--show-toplevel'], capture_output=True, text=True)
    raiz = Path(r.stdout.strip()) if r.returncode == 0 else Path(pasta)
    return None if raiz in (CASA, GLOBAL, Path('/')) else raiz


def instrucoes(raiz):
    """[(arquivo, é_global)] dos arquivos que instruem o assistente."""
    saida = [(GLOBAL / n, True) for n in ('CLAUDE.md', 'licoes.md')]
    saida += [(p, True) for padrao in ('agents/*.md', 'skills/*/SKILL.md') for p in GLOBAL.glob(padrao)]
    if raiz:
        saida += [(raiz / n, False) for n in ('CLAUDE.md', 'AGENTS.md')]
        saida += [(p, False) for padrao in ('.claude/agents/*.md', '.claude/skills/*/SKILL.md') for p in raiz.glob(padrao)]
    return [(p, g) for p, g in saida if p.is_file()]


def curto(p, raiz):
    s = str(p)
    if raiz and s.startswith(str(raiz) + '/'):
        return s[len(str(raiz)) + 1:]
    return s.replace(str(CASA), '~')


def memoria_de(raiz):
    return GLOBAL / 'projects' / str(raiz).replace('/', '-') / 'memory' if raiz else None


ULTIMA_BUSCA = GLOBAL / 'fiscal' / 'ultima-busca.txt'
DIAS_ENTRE_BUSCAS = 30


def marcar_busca():
    ULTIMA_BUSCA.parent.mkdir(parents=True, exist_ok=True)
    ULTIMA_BUSCA.write_text(date.today().isoformat())


def lembrete_de_novidades():
    """Uma linha a cada 30 dias. Nada é pesquisado sozinho: o Pablo decide."""
    if not ULTIMA_BUSCA.is_file():
        marcar_busca()  # começa a contar de hoje
        return None
    try:
        dias = (date.today() - date.fromisoformat(ULTIMA_BUSCA.read_text().strip())).days
    except ValueError:
        marcar_busca()
        return None
    if dias <= DIAS_ENTRE_BUSCAS:
        return None
    return (f'[fiscal] Faz {dias} dias que não se procura novidade (Claude Code, estudos, ferramentas). Ofereça ao Pablo, na '
            'caixinha, 1 busca curta sem agente: novidades da versão e até 3 coisas que resolvam problema real dele, com '
            'link aberto; guardar em ~/.claude/novidades.md. Aceitando ou recusando, rode: python3 ~/.claude/fiscal/fiscal.py procurado')


def blocos(linhas):
    """Parágrafos e itens de lista (com as linhas de continuação), fora de código, tabela e cabeçalho."""
    atual, codigo, cabecalho = [], False, bool(linhas) and linhas[0] == '---'
    for n, linha in enumerate(linhas + ['']):
        limpa = linha.strip()
        if cabecalho:
            cabecalho = n == 0 or limpa != '---'
            continue
        if limpa.startswith('```'):
            codigo = not codigo
            limpa = ''
        if codigo:
            continue
        novo = re.match(r'([-*] |\d+\. |#|\|)', limpa)
        if (not limpa or novo) and atual:
            yield atual
            atual = []
        if limpa and not limpa.startswith(('#', '|', '@', '<')):
            atual.append(linha)


def frases_cortadas(linhas, indice=False):
    """Texto que termina no ar, ou crase, negrito ou parêntese aberto e não fechado."""
    for bloco in blocos(linhas):
        texto = ' '.join(x.strip() for x in bloco)
        sem_codigo = re.sub(r'`[^`]*`', '', texto)
        no_ar = not indice and len(bloco[-1]) >= 60 and re.search(r'[a-zà-ú,]$', texto) and not re.search(r'https?://\S+$', texto)
        aberto = texto.count('`') % 2 or sem_codigo.count('**') % 2 or sem_codigo.count('(') > sem_codigo.count(')')
        if no_ar or aberto:
            yield texto[-60:]


VALIDADE_DIAS = 90  # palpite; escolha do Pablo em 10/12/2026: rever a fonte só quando for usar
DATA_PESQUISA = re.compile(r'(?i)\b(?:pesquisa|pesquisado|(?:re)?conferid[oa]s?)\b[^\n]{0,40}?(\d{2})/(\d{2})/(\d{4})')


def pesquisa_vencida(arq):
    """Data (DD/MM/AAAA) da pesquisa do arquivo, se a mais nova já passou da validade."""
    texto = arq.read_text(encoding='utf-8', errors='replace')
    datas = []
    for d, m, a in DATA_PESQUISA.findall(texto):
        try:
            datas.append(date(int(a), int(m), int(d)))
        except ValueError:
            continue
    if datas and (date.today() - max(datas)).days > VALIDADE_DIAS:
        return max(datas).strftime('%d/%m/%Y')
    return None


def aviso_de_validade(entrada, raiz):
    """Aviso para quando uma pesquisa vencida é aberta (arquivo lido ou skill carregada)."""
    dados = entrada.get('tool_input', {})
    if entrada.get('tool_name') == 'Skill':
        nome = dados.get('skill', '')
        candidatos = [base / 'skills' / nome / 'SKILL.md' for base in ([raiz / '.claude'] if raiz else []) + [GLOBAL]]
        arq = next((c for c in candidatos if c.is_file()), None)
    else:
        arq = Path(dados.get('file_path', ''))
    if not arq or arq.suffix != '.md' or not arq.is_file():
        return None
    quando = pesquisa_vencida(arq)
    if not quando:
        return None
    return (f'[fiscal] A pesquisa em {curto(arq, raiz)} é de {quando} (mais de {VALIDADE_DIAS} dias). Se a tarefa depender '
            'dela, reabra a fonte antes de confiar e escreva "reconferido em DD/MM/AAAA" no arquivo. Se não depender, siga.')


def problemas(raiz):
    achados, frases = [], defaultdict(set)
    desligadas = {p.parent.name for p in (GLOBAL / 'skills-disabled').glob('*/SKILL.md') if '-' in p.parent.name}
    for arq, e_global in instrucoes(raiz):
        nome = curto(arq, raiz)
        linhas = arq.read_text(encoding='utf-8', errors='replace').split('\n')
        for linha in linhas:
            if not HISTORIA.search(linha):
                for c in CAMINHO.findall(linha):
                    alvo = c.split(':')[0].rstrip('.,;)')
                    if any(x in alvo for x in '<>*{}…$') or alvo.endswith('-N.py'):
                        continue
                    if alvo.startswith('~/'):
                        ok = os.path.exists(os.path.expanduser(alvo))
                    elif e_global:
                        continue  # caminho relativo em regra global depende do projeto
                    else:
                        ok = (raiz / alvo).exists() or (arq.parent / alvo).exists()
                    if not ok:
                        achados.append(f'caminho que não existe: {nome} cita {alvo}')
                for s in desligadas:
                    if f'`{s}`' in linha and not re.search(r'(?i)fora|desligad|globais', linha):
                        achados.append(f'skill desligada: {nome} manda usar {s}')
            for frase in re.split(r'(?<=[.!?;])\s+', linha):
                chave = re.sub(r'\W+', ' ', frase).strip().lower()
                if len(chave) > 60:
                    frases[chave].add(nome)
        achados += [f'frase cortada ou aberta: {nome} termina em "...{f}"' for f in frases_cortadas(linhas)]
        if arq.name == 'CLAUDE.md' and pesquisa_vencida(arq):  # carrega sozinho, ninguém 'abre'
            achados.append(f'pesquisa vencida: {nome}, de {pesquisa_vencida(arq)}; reconferir só se for usar')
        if arq.name == 'SKILL.md' and len(linhas) > 500:
            achados.append(f'arquivo grande: {nome} passa de 500 linhas')
        if arq.name == 'CLAUDE.md':
            total = len(linhas) + sum(len((arq.parent / i).read_text().split('\n'))
                                      for i in re.findall(r'^@(\S+\.md)', '\n'.join(linhas), re.M) if (arq.parent / i).is_file())
            if total > 200:
                achados.append(f'arquivo grande: {nome} com importados passa de 200 linhas')
    achados += [f'regra copiada: "{k[:50]}..." em {", ".join(sorted(v))}' for k, v in frases.items() if len(v) > 1]

    mem = memoria_de(raiz)
    if mem and mem.is_dir():
        for arq in mem.glob('*.md'):
            achados += [f'frase cortada ou aberta: memória {arq.name} termina em "...{f}"'
                        for f in frases_cortadas(arq.read_text(encoding='utf-8', errors='replace').split('\n'), arq.name == 'MEMORY.md')]
    if mem and (mem / 'MEMORY.md').is_file():
        indice = (mem / 'MEMORY.md').read_text(encoding='utf-8', errors='replace')
        if len(indice.split('\n')) > 200 or len(indice.encode()) > 25_000:
            achados.append('arquivo grande: MEMORY.md passa de 200 linhas ou 25 KB')
        achados += [f'memória: o índice aponta para {a}, que não existe'
                    for a in re.findall(r'\]\(([^)#]+\.md)\)', indice) if not (mem / a).is_file()]

    achados += problemas_das_travas(raiz)
    return sorted(set(achados))


def ganchos_ligados(*arquivos):
    """Só os comandos que rodam ANTES de um comando do terminal (PreToolUse que cobre Bash)."""
    comandos = []
    for arq in arquivos:
        if not arq.is_file():
            continue
        for grupo in json.loads(arq.read_text(encoding='utf-8')).get('hooks', {}).get('PreToolUse', []):
            filtro = grupo.get('matcher') or '*'
            if filtro == '*' or re.fullmatch(filtro, 'Bash'):
                comandos += [g.get('command', '') for g in grupo.get('hooks', [])]
    return comandos


def como_esta_ligada(arq, comandos):
    """None se ninguém chama; senão o comando que chama exatamente este arquivo (não a cópia .antes)."""
    exato = re.compile(r'(^|[/\s"\'])' + re.escape(arq.name) + r'($|[\s"\';&|])')
    return next((c for c in comandos if exato.search(c)), None)


def cenario_das_travas(pasta):
    """Repositório de mentira: nenhum commit novo e checagem de tipos marcada como falha."""
    git = ['git', '-C', str(pasta), '-c', 'user.name=fiscal', '-c', 'user.email=fiscal@local',
           '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null']
    for args in (['init', '-q', '-b', 'teste'], ['commit', '-q', '--allow-empty', '-m', 'x'],
                 ['update-ref', 'refs/remotes/origin/teste', 'HEAD']):
        subprocess.run(git + args, check=True, capture_output=True, timeout=10)
    estado = pasta / 'node_modules' / '.cache' / 'prepenem-typecheck.state'
    estado.parent.mkdir(parents=True)
    estado.write_text('FAIL')


def problemas_das_travas(raiz):
    """Cada trava tem de existir, estar ligada, barrar o perigoso e deixar passar o normal."""
    globais = ganchos_ligados(GLOBAL / 'settings.json')
    todas = [(GLOBAL / 'hooks' / t, barra, passa, globais) for t, barra, passa in TRAVAS]
    if raiz:
        do_projeto = ganchos_ligados(raiz / '.claude' / 'settings.json', raiz / '.claude' / 'settings.local.json')
        todas += [(raiz / '.claude' / 'hooks' / t, barra, passa, do_projeto) for t, barra, passa in TRAVAS_DO_PROJETO
                  if (raiz / '.claude' / 'hooks' / t).is_file() or any(t in c for c in do_projeto)]
    achados = []
    ambiente = {**os.environ, 'CC_BLOCK_LOG': os.devnull, 'CC_ALLOW_DESTRUCTIVE': '0'}
    with tempfile.TemporaryDirectory() as temp:
        pasta = Path(temp)
        cenario_das_travas(pasta)
        for arq, barra, passa, comandos in todas:
            if not arq.is_file():
                achados.append(f'TRAVA SUMIU: {arq.name} não existe')
                continue
            chamada = como_esta_ligada(arq, comandos)
            if chamada is None:
                achados.append(f'TRAVA DESLIGADA: {arq.name} existe mas nenhum gancho a chama antes do comando')
            elif not chamada.startswith(('bash ', 'sh ')) and not os.access(arq, os.X_OK):
                achados.append(f'TRAVA DESLIGADA: {arq.name} está sem permissão de execução')
            for comando, esperado in [(c, 2) for c in barra] + [(c, 0) for c in passa]:
                r = subprocess.run(['bash', str(arq)], input=json.dumps({'tool_input': {'command': comando}}),
                                   capture_output=True, text=True, cwd=pasta, env=ambiente, timeout=10)
                if (r.returncode == 2) != (esperado == 2):
                    tipo = 'FURADA: deixou passar' if esperado == 2 else 'EXAGERADA: barrou o normal'
                    achados.append(f'TRAVA {tipo} em {arq.name}: {comando}')
    return achados


def aceitos():
    return set(ACEITOS.read_text().split('\n')) if ACEITOS.is_file() else set()


def palavras(texto):
    return {p for p in re.findall(r'[a-zà-ú]{4,}', texto.lower()) if p not in COMUNS}


def parecidas(arquivo, texto_novo, raiz):
    """Até 3 linhas já escritas que tratam do mesmo assunto das linhas novas."""
    base = []
    fontes = [p for p, _ in instrucoes(raiz)]
    mem = memoria_de(raiz)
    fontes += [mem / 'MEMORY.md'] if mem and (mem / 'MEMORY.md').is_file() else []
    for arq in fontes:
        for n, linha in enumerate(arq.read_text(encoding='utf-8', errors='replace').split('\n'), 1):
            w = palavras(linha)
            if len(w) >= 4:
                base.append((arq, n, linha, w))
    freq = Counter(p for *_, w in base for p in w)
    peso = {p: math.log(1 + len(base) / f) for p, f in freq.items()}
    achadas = {}
    for nova in texto_novo.split('\n'):
        w = palavras(nova)
        if len(w) < 4:
            continue
        total = sum(peso.get(p, math.log(1 + len(base))) for p in w)
        for arq, n, linha, outras in base:
            if linha.strip() == nova.strip() or (str(arq) == arquivo and nova.strip() in linha):
                continue
            nota = sum(peso.get(p, 0) for p in w & outras) / (total or 1)
            if nota >= 0.35 and len(w & outras) >= 3 and nota > achadas.get((arq, n), (0, ''))[0]:
                achadas[(arq, n)] = (nota, linha.strip())
    melhores = sorted(achadas.items(), key=lambda x: -x[1][0])[:3]
    return [f'{curto(a, raiz)}:{n} "{t[:130]}"' for (a, n), (_, t) in melhores]


def e_regra(caminho):
    return bool(re.search(r'(CLAUDE|AGENTS|SKILL|licoes|MEMORY)\.md$|/\.claude/(agents|rules)/|/memory/[^/]+\.md$', caminho))


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else 'tudo'
    entrada = {}
    if modo in ('inicio', 'regra') and not sys.stdin.isatty():
        entrada = json.loads(sys.stdin.read() or '{}')
    raiz = raiz_do_projeto(entrada.get('cwd') or os.getcwd())

    if modo == 'regra':
        if entrada.get('tool_name') in ('Read', 'Skill'):
            aviso = aviso_de_validade(entrada, raiz)
            if aviso:
                print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PostToolUse', 'additionalContext': aviso}},
                                 ensure_ascii=False))
            return
        dados = entrada.get('tool_input', {})
        arquivo = dados.get('file_path', '')
        novo = dados.get('new_string') or dados.get('content') or ''
        if not e_regra(arquivo) or not novo:
            return
        iguais = parecidas(arquivo, novo, raiz)
        if iguais:
            aviso = ('[fiscal] Você gravou uma regra e já há linha do mesmo assunto. Junte numa só ou marque a '
                     'velha como VENCIDA; se não brigam, siga:\n' + '\n'.join(iguais))
            print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PostToolUse', 'additionalContext': aviso}},
                             ensure_ascii=False))
        return

    if modo == 'procurado':
        marcar_busca()
        print('anotado')
        return

    achados = problemas(raiz)
    if modo == 'aceitar':
        ACEITOS.parent.mkdir(parents=True, exist_ok=True)
        novos = aceitos() | {a for a in achados if not a.startswith('TRAVA')}
        ACEITOS.write_text('\n'.join(sorted(novos - {''})))
        print(f'{len(novos - {""})} avisos aceitos')
    elif modo == 'inicio':
        novos = [a for a in achados if a not in aceitos()]
        if novos:
            print(f'[fiscal] {len(novos)} problema(s) nas regras. Avise o Pablo em 1 linha e conserte se for pequeno:')
            print('\n'.join(novos[:5]))
        lembrete = lembrete_de_novidades()
        if lembrete:
            print(lembrete)
    else:
        print('\n'.join(achados) or 'tudo certo')
        sys.exit(1 if achados else 0)


if __name__ == '__main__':
    try:
        main()
    except SystemExit:
        raise
    except Exception as erro:  # gancho nunca trava o chat, mas também não finge que conferiu
        # na saída normal: com código 0, o que vai para a saída de erro não aparece no chat
        print(f'[fiscal] não consegui conferir, avise o Pablo: {type(erro).__name__}: {erro}')
        sys.exit(0)
