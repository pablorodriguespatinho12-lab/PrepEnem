#!/usr/bin/env python3
"""Mede os arquivos que instruem o assistente: tamanho, caminho citado que não existe e frase repetida.

Uso: python3 scripts/claude-config/medir-regras.py        (sai 1 se houver caminho quebrado)
"""
import glob
import os
import re
import sys
from collections import defaultdict

HOME = os.path.expanduser('~')
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROJ_MEM = f'{HOME}/.claude/projects/-home-pablo-prepenem-app/memory'

GRUPOS = {
    'projeto': ['CLAUDE.md', '.claude/agents/*.md', '.claude/skills/*/SKILL.md',
                'docs/nivel-acima/padrao-aprovado.md', 'docs/nivel-acima/regras-do-pablo.md'],
    'global': [f'{HOME}/.claude/CLAUDE.md', f'{HOME}/.claude/licoes.md', f'{HOME}/.claude/agents/*.md',
               f'{HOME}/.claude/skills/*/SKILL.md'],
    'memoria': [f'{PROJ_MEM}/*.md'],
}
CAMINHO = re.compile(r'`((?:~/|\.claude/|app/|components/|lib/|scripts/|docs/|data/|prisma/)[^`\s]*)`')

# linha que fala do que não existe de propósito; memória é diário e também fica de fora
HISTORIA = re.compile(r'(?i)não (há|existe|tem|crie)|sem (pasta|migra)|removid|apagad|existiam|foi tirad')


def arquivos(grupo):
    for padrao in GRUPOS[grupo]:
        p = padrao if padrao.startswith('/') else os.path.join(RAIZ, padrao)
        yield from sorted(glob.glob(p))


def existe(caminho, de):
    c = caminho.split(':')[0].rstrip('.,;)')
    if any(x in c for x in '<>*{}…$') or c.endswith('-N.py'):
        return True  # molde, não caminho
    if c.startswith('~/'):
        return os.path.exists(os.path.expanduser(c))
    return any(os.path.exists(os.path.join(base, c)) for base in (RAIZ, os.path.dirname(de)))


def main():
    quebrados, frases = [], defaultdict(set)
    for grupo in GRUPOS:
        lista = list(arquivos(grupo))
        total = sum(os.path.getsize(f) for f in lista)
        print(f'{grupo}: {len(lista)} arquivos, {total // 1000} KB')
        for f in lista:
            curto = f.replace(RAIZ + '/', '').replace(PROJ_MEM, 'memoria').replace(HOME, '~')
            for n, linha in enumerate(open(f, encoding='utf-8'), 1):
                if grupo != 'memoria' and not HISTORIA.search(linha):
                    quebrados += [f'{curto}:{n} {m}' for m in CAMINHO.findall(linha) if not existe(m, f)]
                for frase in re.split(r'(?<=[.!?;])\s+', linha):
                    chave = re.sub(r'\W+', ' ', frase).strip().lower()
                    if len(chave) > 60:
                        frases[chave].add(curto)
    repetidas = {k: v for k, v in frases.items() if len(v) > 1}
    print(f'\ncaminhos que não existem: {len(quebrados)}')
    print('\n'.join(quebrados))
    print(f'\nfrases iguais em 2+ arquivos: {len(repetidas)}')
    for k, v in sorted(repetidas.items(), key=lambda x: -len(x[1]))[:15]:
        print(f'- {k[:70]}... -> {", ".join(sorted(v))}')
    sys.exit(1 if quebrados else 0)


if __name__ == '__main__':
    main()
