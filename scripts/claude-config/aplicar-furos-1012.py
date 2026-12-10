#!/usr/bin/env python3
"""Fecha os furos das travas achados em 10/12/2026. Guarda cópia `.antes-furos` de cada arquivo.

Uso: python3 scripts/claude-config/aplicar-furos-1012.py [casa] [projeto]
Sem argumentos aplica de verdade. Com pastas, aplica em cópias (teste).
"""
import re
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CASA = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home()
PROJETO = Path(sys.argv[2]) if len(sys.argv) > 2 else AQUI.parent.parent
GLOBAIS = CASA / '.claude' / 'hooks'
LOCAIS = PROJETO / '.claude' / 'hooks'

LER = "COMMAND=$(printf '%s' \"$INPUT\" | jq -r '.tool_input.command // empty' 2>/dev/null)\n"


def chamar(tipo):
    return (f"\n# 10/12/2026: lê o comando como o terminal leria (perigo.py)\n"
            f"printf '%s' \"$COMMAND\" | python3 \"$(dirname \"$0\")/perigo.py\" {tipo}\n"
            f"[[ $? -eq 2 ]] && exit 2\n")


def trocar(texto, velho, novo, onde):
    if texto.count(velho) != 1:
        raise SystemExit(f'PAREI sem mudar nada: em {onde} o trecho aparece {texto.count(velho)} vezes: {velho[:60]!r}')
    return texto.replace(velho, novo)


def cortar(texto, inicio, fim, novo, onde):
    """Troca tudo de `inicio` até antes de `fim`."""
    if texto.count(inicio) != 1 or texto.count(fim) != 1:
        raise SystemExit(f'PAREI sem mudar nada: marcas não encontradas em {onde}')
    return texto[:texto.index(inicio)] + novo + texto[texto.index(fim):]


def destructive(t, n):
    t = cortar(t, '# --- Check 1: rm -rf on dangerous paths ---', '# --- Check 4: chmod 777',
               chamar('apagar').lstrip('\n') + '\n', n)
    return t


def branch(t, n):
    inicio = '# Only check git push commands'
    if t.count(inicio) != 1:
        raise SystemExit(f'PAREI sem mudar nada: marca não encontrada em {n}')
    return t[:t.index(inicio)] + chamar('envio').lstrip('\n') + '\nexit 0\n'


def secret(t, n):
    t = cortar(t, '# --- Check 0: mostrar o arquivo', '# --- Check 1: git add of secret files ---',
               chamar('segredo').lstrip('\n') + '\n'
               "# o resto abaixo confere o comando sem o `-C pasta` do git\n"
               "COMMAND=$(printf '%s' \"$COMMAND\" | sed -E 's/git([[:space:]]+-C[[:space:]]+[^[:space:]]+)+/git/g')\n\n", n)
    t = cortar(t, '    # Direct .env file staging', '    # Credential/key files', '', n)
    return trocar(t, 'if [ -f ".env" ] ||', 'cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)" || exit 2\n'
                  '        if [ -f ".env" ] ||', n)


SEM_PASTA = "CMD=$(printf '%s' \"$CMD\" | sed -E 's/git([[:space:]]+-C[[:space:]]+[^[:space:]]+)+/git/g')\n"
VAZIO = '[ -z "$CMD" ] && exit 0\n'


def push(t, n):
    return trocar(t, VAZIO, VAZIO + SEM_PASTA, n)


def commit(t, n):
    t = trocar(t, VAZIO, VAZIO + SEM_PASTA, n)
    return trocar(t, 'STATE_FILE="node_modules/', 'cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)" || exit 0\n'
                  'STATE_FILE="node_modules/', n)


def banco(t, n):
    t = trocar(t, "'(tsx|ts-node|node)[[:space:]]+([^;&|]*[[:space:]/=\"])?scripts/'",
               "'(tsx|ts-node|node|bun|deno)[[:space:]]+([^;&|]*[[:space:]/=\"])?scripts/'", n)
    marca = '\n[ -z "$TOUCHES_DB" ] && exit 0\n'
    nova = ("printf '%s' \"$CMD\" | grep -qE 'cd[[:space:]]+[^;&|]*scripts(/[^;&|[:space:]]*)?[[:space:]]*(&&|;)"
            ".*(tsx|ts-node|node|bun|deno)[[:space:]]' && TOUCHES_DB=\"script rodado de dentro de scripts/\"\n")
    return trocar(t, marca, nova + marca, n)


MUDANCAS = [(GLOBAIS / 'destructive-guard.sh', destructive), (GLOBAIS / 'branch-guard.sh', branch),
            (GLOBAIS / 'secret-guard.sh', secret), (LOCAIS / 'push-guard.sh', push),
            (LOCAIS / 'commit-guard.sh', commit), (LOCAIS / 'db-guard.sh', banco)]


def main():
    if (GLOBAIS / 'perigo.py').exists():
        raise SystemExit('Já estava aplicado: nada a fazer.')
    # primeiro calcula tudo; só grava se nenhum trecho faltar
    novos = [(arq, fazer(arq.read_text(encoding='utf-8'), arq.name)) for arq, fazer in MUDANCAS]
    for arq, texto in novos:
        shutil.copy2(arq, arq.with_name(arq.name + '.antes-furos'))
        arq.write_text(texto, encoding='utf-8')
    shutil.copy(AQUI / 'perigo.py', GLOBAIS / 'perigo.py')
    destino = CASA / '.claude' / 'fiscal' / 'fiscal.py'
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(AQUI / 'fiscal.py', destino)
    print(f'Feito: {len(novos)} travas consertadas, perigo.py e fiscal novos instalados.')


if __name__ == '__main__':
    main()
