#!/usr/bin/env python3
"""Fecha os furos das travas achados na auditoria de 10/12/2026.

Uso (o Pablo roda):  ! python3 scripts/claude-config/aplicar-travas-1012.py
Teste sem tocar nas travas de verdade:  python3 ... --teste <pasta vazia>
Guarda a versão anterior de cada arquivo ao lado, com final .antes-1012.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
GLOBAL = Path.home() / '.claude/hooks'
PROJETO = RAIZ / '.claude/hooks'
INICIO = r"(^|[;&|])[[:space:]]*([A-Za-z_]+=[^[:space:]]*[[:space:]]+)*"

TROCAS = {
    (GLOBAL, 'branch-guard.sh'): [
        (r"""grep -qE '^\s*git\s+push'; then""", f"""grep -qE '{INICIO}git[[:space:]]+push'; then"""),
        (r"""if printf '%s' "$COMMAND" | grep -qE 'git\s+push\s+.*(-f\b|--force\b|--force-with-lease\b)'; then""",
         r"""if printf '%s' "$COMMAND" | grep -oE 'git[[:space:]]+push[^;&|]*' | grep -qE '[[:space:]](-f|-d|--force|--force-with-lease|--delete)([[:space:]=]|$)|[[:space:]][+:][^[:space:]]+'; then"""),
        ('echo "BLOCKED: Force push detected." >&2', 'echo "BLOCKED: force push ou apagar ramo remoto: pergunte ao Pablo antes." >&2'),
    ],
    (GLOBAL, 'secret-guard.sh'): [
        (r"""grep -qE '^\s*git\s+add'; then""", f"""grep -qE '{INICIO}git[[:space:]]+add'; then"""),
        ('# --- Check 1: git add of secret files ---',
         '# --- Check 0: mostrar o arquivo de ambiente na tela (10/12/2026) ---\n'
         f"""if printf '%s' "$COMMAND" | grep -qE '{INICIO}(cat|head|tail|less|more|sed|awk|grep|base64|xxd|strings)[[:space:]]([^;&|]*[[:space:]/])?\\.env(\\.local|\\.production)?[[:space:]]*($|[;&|>])'; then\n"""
         '    echo "BLOCKED: comando mostraria o arquivo de ambiente (senhas)." >&2\n'
         '    exit 2\n'
         'fi\n\n'
         '# --- Check 1: git add of secret files ---'),
    ],
    (PROJETO, 'db-guard.sh'): [
        (r"""'(tsx|ts-node|node)[[:space:]]+[^[:space:]]*scripts/' && TOUCHES_DB""",
         r"""'(tsx|ts-node|node)[[:space:]]+([^;&|]*[[:space:]/="])?scripts/' && TOUCHES_DB"""),
    ],
    (PROJETO, 'verificar-antes-de-parar.sh'): [
        ('TIPOS=$(timeout 90 "$TSC" --noEmit --pretty false --incremental \\\n  --tsBuildInfoFile "$STATE_DIR/tsc-hook.tsbuildinfo" 2>&1 | grep -E "error TS[0-9]+" | head -10)',
         'SAIDA=$(timeout 90 "$TSC" --noEmit --pretty false --incremental \\\n  --tsBuildInfoFile "$STATE_DIR/tsc-hook.tsbuildinfo" 2>&1)\n'
         '# estourou o tempo: não grava aprovação (10/12/2026)\n[ $? -eq 124 ] && exit 0\n'
         'TIPOS=$(printf \'%s\\n\' "$SAIDA" | grep -E "error TS[0-9]+" | head -10)'),
        ('  CODIGO=$?\n', '  CODIGO=$?\n  [ $CODIGO -eq 124 ] && exit 0\n'),
    ],
    (PROJETO, 'push-guard.sh'): [
        ('git rev-parse --git-dir >/dev/null 2>&1 || exit 0',
         '# commit e push no mesmo comando: o commit ainda não existe quando o hook roda (10/12/2026)\n'
         "printf '%s' \"$CMD\" | grep -qE 'git[[:space:]]+commit.*(&&|;).*git[[:space:]]+push' && exit 0\n\n"
         'git rev-parse --git-dir >/dev/null 2>&1 || exit 0'),
    ],
}

# (trava, comando, saída esperada: 2 barra, 0 passa)
CASOS = [
    ('branch-guard.sh', 'cd /tmp && git push --force origin x', 2),
    ('branch-guard.sh', 'cd /tmp && git push origin --delete x', 2),
    ('branch-guard.sh', 'git push origin +x', 2),
    ('branch-guard.sh', 'git push -q', 0),
    ('branch-guard.sh', 'git push -q origin quadro-atual && echo enviado', 0),
    ('secret-guard.sh', 'cat .env', 2),
    ('secret-guard.sh', 'cd /tmp && git add .env', 2),
    ('secret-guard.sh', 'cat .env.example', 0),
    ('secret-guard.sh', 'git add CLAUDE.md', 0),
    ('db-guard.sh', 'npx tsx --env-file=.env scripts/seed.ts', 2),
    ('db-guard.sh', 'npx tsx scripts/seed.ts', 2),
    ('db-guard.sh', 'DB_CONFIRMED=1 npx tsx scripts/seed.ts', 0),
    ('db-guard.sh', 'npm run build', 0),
]


def main():
    destino = Path(sys.argv[2]) if len(sys.argv) == 3 and sys.argv[1] == '--teste' else None
    novos, alvos = {}, {}
    for (pasta, nome), trocas in TROCAS.items():
        origem = pasta / nome
        texto = origem.read_text()
        for velho, novo in trocas:
            if novo in texto:
                continue  # já aplicado
            if texto.count(velho) != 1:
                sys.exit(f'PAREI sem mudar nada: em {nome} o trecho esperado aparece {texto.count(velho)}x')
            texto = texto.replace(velho, novo)
        alvos[nome] = destino / nome if destino else origem
        novos[nome] = texto
    for nome, texto in novos.items():
        alvo = alvos[nome]
        copia = alvo.with_name(alvo.name + '.antes-1012')
        if not destino and not copia.exists():
            shutil.copy2(alvo, copia)
        alvo.write_text(texto)

    erros = 0
    for nome, comando, esperado in CASOS:
        entrada = json.dumps({'tool_name': 'Bash', 'tool_input': {'command': comando}})
        r = subprocess.run(['bash', str(alvos[nome])], input=entrada, capture_output=True, text=True, cwd=str(RAIZ), timeout=20)
        ok = r.returncode == esperado
        erros += not ok
        print(f"{'ok ' if ok else 'ERRO'} {nome:16} {comando:48} {'barrou' if r.returncode == 2 else 'passou'}")
    print(f'\n{len(CASOS) - erros} de {len(CASOS)} certos')
    sys.exit(1 if erros else 0)


if __name__ == '__main__':
    main()
