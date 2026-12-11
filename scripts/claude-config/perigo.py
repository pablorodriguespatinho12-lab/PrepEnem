#!/usr/bin/env python3
"""Lê um comando (texto, nunca executado) como o terminal leria e diz se é perigoso.

Uso: perigo.py apagar|envio|segredo  (comando na entrada). Código 2 = barrar.
Criado em 10/12/2026, depois que as travas por busca de texto deixaram passar `rm -rf *` e `git -C pasta ...`.
"""
import os
import re
import shlex
import sys

CASA = os.path.expanduser('~')
SEGURAS = set(os.environ.get('CC_SAFE_DELETE_DIRS',
                             'node_modules:dist:build:.cache:__pycache__:coverage:.next:.nuxt:tmp').split(':'))
SEPARADOR = re.compile(r'^[();&|\n]+$')
PREFIXOS = {'sudo', 'env', 'nohup', 'time', 'command', 'then', 'do', 'else', 'npx', 'exec', '{', '!'}
LEITORES = {'cat', 'head', 'tail', 'less', 'more', 'sed', 'awk', 'grep', 'base64', 'xxd', 'strings', 'nl', 'cut',
            'diff', 'source', '.'}


def pedacos(comando):
    """Quebra em comandos simples, respeitando aspas."""
    lex = shlex.shlex(comando.replace('\\\n', ' '), posix=True, punctuation_chars='();&|\n')
    lex.whitespace = ' \t\r'
    lex.whitespace_split = True
    lex.commenters = ''
    try:
        fichas = list(lex)
    except ValueError:  # aspas abertas (texto de várias linhas): quebra pelo jeito simples
        fichas = re.sub(r'([;&|\n()])', r' \1 ', comando).split(' ')
    atual = []
    for ficha in fichas + [';']:
        if SEPARADOR.match(ficha):
            if atual:
                yield atual
            atual = []
        elif ficha:
            atual.append(ficha)


def limpar(palavras):
    """Tira variáveis, `timeout 60`, `sudo` e o `-C pasta` do git, que não mudam o que o comando faz."""
    p = list(palavras)
    while p:
        if re.match(r'^[A-Za-z_]\w*=', p[0]) or p[0] in PREFIXOS:
            p = p[1:]
        elif p[0] == 'timeout':
            p = p[1:]
            while p and (p[0].startswith('-') or re.match(r'^[\d.]+[smhd]?$', p[0])):
                p = p[1:]
        else:
            break
    if p and p[0] == 'git':
        resto = p[1:]
        while resto and (resto[0] in ('-C', '-c', '--no-pager') or resto[0].startswith('--git-dir')):
            resto = resto[2 if resto[0] in ('-C', '-c') else 1:]
        p = ['git'] + resto
    return p


def curtas(args):
    """Letras de todas as opções curtas: -rfv vira {'r','f','v'}."""
    return {c for a in args if re.match(r'^-[A-Za-z]+$', a) for c in a[1:]}


def alvo_perigoso(alvo, recursivo):
    caminho = re.sub(r'^(~(?=/|$)|\$HOME\b|\$\{HOME\})', CASA, alvo)
    if re.match(r'^\$\{?TMPDIR\b', caminho):
        return False
    partes = [x for x in caminho.split('/') if x not in ('', '.')]
    if '..' not in partes and SEGURAS & set(partes):
        return False
    if caminho.startswith('/') or caminho.startswith('../') or caminho == '..':
        return True
    if not recursivo:
        return False
    return caminho.startswith('$') or not partes or partes in (['*'], ['.*']) or '.git' in partes


def apagar(p):
    nome, args = os.path.basename(p[0]), p[1:]
    alvos = [a for a in args if not a.startswith('-') and not re.match(r'^\d?[<>]', a)]
    if nome == 'rm':
        recursivo = bool({'r', 'R'} & curtas(args)) or '--recursive' in args
        return any(alvo_perigoso(a, recursivo) for a in alvos)
    if nome == 'rimraf':
        return any(not SEGURAS & set(a.split('/')) for a in alvos)
    if nome == 'find' and ('-delete' in args or ('-exec' in args and 'rm' in args)):
        inicio = []
        for a in args:
            if a.startswith(('-', '!')):
                break
            inicio.append(a)
        return not inicio or any(not SEGURAS & set(a.split('/')) for a in inicio)
    if nome != 'git' or not args:
        return False
    sub, resto = args[0], args[1:]
    letras = curtas(resto)
    tudo = {'.', './', ':/', '*'} & set(resto)
    if sub == 'reset':
        return '--hard' in resto
    if sub == 'clean':
        return bool({'f', 'd'} & letras or '--force' in resto) and not ('n' in letras or '--dry-run' in resto)
    if sub in ('checkout', 'switch'):
        return bool(tudo or 'f' in letras or {'--force', '--discard-changes'} & set(resto))
    if sub == 'restore':
        so_preparados = ('--staged' in resto or 'S' in letras) and not ('--worktree' in resto or 'W' in letras)
        return bool(tudo) and not so_preparados
    if sub == 'stash':
        return resto[:1] in (['clear'], ['drop'])
    if sub == 'branch':
        return 'D' in letras or ('--delete' in resto and '--force' in resto)
    return False


def envio(p):
    if p[:2] != ['git', 'push']:
        return False
    args = p[2:]
    forcado = bool({'f', 'd'} & curtas(args)) or any(
        a.startswith(('--force', '--delete', '--mirror')) or a.startswith(('+', ':')) for a in args)
    if forcado and os.environ.get('CC_ALLOW_FORCE_PUSH') != '1':
        return True
    protegidos = set(os.environ.get('CC_PROTECT_BRANCHES', 'main:master').split(':'))
    posicionais = [a for a in args if not a.startswith('-')]
    destinos = {re.sub(r'^refs/heads/', '', a.split(':')[-1].lstrip('+')) for a in posicionais[1:]}
    return bool(destinos & protegidos)


def arquivo_de_senhas(alvo):
    nome = os.path.basename(alvo)
    return bool(re.match(r'^\.env(\..+)?$', nome)) and not nome.endswith(('.example', '.sample'))


def segredo(p):
    nome, args = os.path.basename(p[0]), p[1:]
    if nome == 'git' and args[:1] == ['add']:
        return any(arquivo_de_senhas(a) for a in args[1:])
    if nome not in LEITORES:
        return False
    alvos = [a for a in args if not a.startswith('-')]
    if nome in ('grep', 'sed', 'awk'):
        alvos = alvos[1:]  # o primeiro é o que procurar, não o arquivo
    return any(arquivo_de_senhas(a) for a in alvos)


REGRAS = {'apagar': apagar, 'envio': envio, 'segredo': segredo}
MOTIVOS = {'apagar': 'apagaria arquivos ou mudanças sem volta',
           'envio': 'force-push, apagar ramo remoto ou envio direto para o ramo principal',
           'segredo': 'mostraria ou adicionaria o arquivo de senhas'}


def conferir(tipo, comando):
    for pedaco in pedacos(comando):
        p = limpar(pedaco)
        # `bash -c "..."`: confere também o comando que vai dentro
        if p[:1] and os.path.basename(p[0]) in ('sh', 'bash', 'zsh') and '-c' in p[1:-1]:
            conferir(tipo, p[p.index('-c') + 1])
        if p and REGRAS[tipo](p):
            print(f'BLOCKED: {MOTIVOS[tipo]}: {" ".join(p)[:200]}\nPergunte ao Pablo antes.', file=sys.stderr)
            sys.exit(2)


if __name__ == '__main__':
    conferir(sys.argv[1], sys.stdin.read())
