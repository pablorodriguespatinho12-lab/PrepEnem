"""Refaz docs/nivel-acima/lotes/lote-NN.json (11 em diante) com as questões ainda sem aula.

A pasta temporária some quando o computador reinicia (08/12/2026), por isso mora no projeto.
`nome` = id sem "d2-escada-" ou "d2-". Uso: python3 docs/nivel-acima/separar-lotes.py
"""
import glob
import json
import re
from pathlib import Path

AQUI = Path(__file__).parent
RAIZ = AQUI.parent.parent

# Questões que já tinham aula copiada do papel antes do lote 05 (pares de regravar-copiadas.sh)
JA_NO_SITE = set(re.findall(r'^\s+(d2-[a-z0-9-]+)=', (AQUI / 'regravar-copiadas.sh').read_text(), re.M)[:23])

questoes = {}
for arquivo in sorted(glob.glob(str(RAIZ / 'data/revisao-final/**/*.json'), recursive=True)):
    dados = json.loads(Path(arquivo).read_text())
    if not isinstance(dados, list):
        continue
    for q in dados:
        if not isinstance(q, dict) or 'enunciado' not in q:
            continue
        exata = q.get('materia') in ('Matemática', 'Física')
        acima = q.get('nivel') == 'acima' or Path(arquivo).name == 'acima-matematica.json'
        if exata and acima:
            questoes[q['id']] = q

for q in json.loads((AQUI / 'questoes-so-no-banco.json').read_text()):
    questoes[q['id']] = {**q, 'materia': 'Matemática'}

com_aula = {p.stem.removeprefix('amostra-') for p in AQUI.glob('amostra-*.html')}
faltam = sorted((i for i in questoes if i not in JA_NO_SITE and re.sub(r'^d2-(escada-)?', '', i) not in com_aula), key=lambda i: (questoes[i]['materia'] != 'Física', i))
campos = ('enunciado', 'A', 'B', 'C', 'D', 'E', 'resposta', 'explicacao')
(AQUI / 'lotes').mkdir(exist_ok=True)
for n, inicio in enumerate(range(0, len(faltam), 5), start=11):
    lote = [
        {'id': i, 'nome': re.sub(r'^d2-(escada-)?', '', i), **{c: questoes[i].get(c) for c in campos}}
        for i in faltam[inicio:inicio + 5]
    ]
    (AQUI / 'lotes' / f'lote-{n:02d}.json').write_text(json.dumps(lote, ensure_ascii=False, indent=1))
    print(f'lote-{n:02d}:', ' '.join(q['nome'] for q in lote))
print('questões:', len(questoes), '| nos lotes:', len(faltam))
