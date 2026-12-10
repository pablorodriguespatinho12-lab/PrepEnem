#!/usr/bin/env python3
"""Liga o fiscal em todos os chats e fecha os furos das travas. O Pablo roda:

  ! python3 scripts/claude-config/instalar-fiscal.py
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
GLOBAL = Path.home() / '.claude'
DESTINO = GLOBAL / 'fiscal' / 'fiscal.py'
GANCHOS = {'SessionStart': (None, f'python3 {DESTINO} inicio'),
           'PostToolUse': ('Edit|Write|Read|Skill', f'python3 {DESTINO} regra')}


def main():
    if '--sem-travas' not in sys.argv:
        print('1. Fechando os furos das travas...')
        if subprocess.run([sys.executable, str(AQUI / 'aplicar-travas-1012.py')]).returncode != 0:
            sys.exit('PAREI: as travas não passaram no teste. Mande o que apareceu acima para o Claude.')

    print('\n2. Instalando o fiscal...')
    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(AQUI / 'fiscal.py', DESTINO)

    arq = GLOBAL / 'settings.json'
    cfg = json.loads(arq.read_text())
    copia = arq.with_name('settings.json.antes-fiscal')
    if not copia.exists():
        shutil.copy2(arq, copia)
    ganchos = cfg.setdefault('hooks', {})
    for evento, (filtro, comando) in GANCHOS.items():
        lista = ganchos.setdefault(evento, [])
        ja = [g for g in lista for h in g.get('hooks', []) if h.get('command') == comando]
        if ja:
            if filtro:
                ja[0]['matcher'] = filtro  # versão nova pode vigiar mais coisas
            continue
        grupo = {'hooks': [{'type': 'command', 'command': comando, 'timeout': 20}]}
        lista.append({'matcher': filtro, **grupo} if filtro else grupo)
    arq.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + '\n')

    print('3. Guardando o que já é conhecido, para ele só avisar coisa nova...')
    subprocess.run([sys.executable, str(DESTINO), 'aceitar'], cwd=str(RAIZ), check=True)
    print('\nPRONTO. Vale a partir do próximo chat que você abrir.')


if __name__ == '__main__':
    main()
