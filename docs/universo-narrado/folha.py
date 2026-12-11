#!/usr/bin/env python3
"""Folhas de contato de um capítulo, com a fala do mesmo minuto.

Uso (da raiz do repo): folha.py <ID> <inicio_s> <fim_s> [passo]
Escolhe uma foto a cada `passo` fotos do índice (padrão: todas as do trecho, no máximo 36), monta folhas de 12
em docs/universo-narrado/guia-visual/_folhas/<ID>-<inicio_s>-<n>.jpg e imprime, por foto: hora, nome do arquivo
e 330 letras da fala. Nome da foto = h + mm + ss sem zero à esquerda da hora (1:03:38 = 10338).
"""
import json, subprocess, sys
from pathlib import Path

BASE = Path('/home/pablo/prepenem-app/docs/universo-narrado')
W, H, POR_FOLHA, COLUNAS = 320, 180, 12, 4


def segundos(hora: str) -> int:
    h, m, s = (int(x) for x in hora.split(':'))
    return h * 3600 + m * 60 + s


def folha(video: str, itens: list[dict], saida: Path) -> None:
    entradas, partes = [], []
    for i, e in enumerate(itens):
        entradas += ['-i', str(BASE / e['foto'])]
        col, lin = i % COLUNAS, i // COLUNAS
        x = '0' if col == 0 else '+'.join(f'w{lin * COLUNAS + c}' for c in range(col))
        y = '0' if lin == 0 else '+'.join(f'h{r * COLUNAS}' for r in range(lin))
        partes.append(f'{x}_{y}')
    filtro = f'xstack=inputs={len(itens)}:layout={"|".join(partes)}'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *entradas, '-filter_complex', filtro, str(saida)], check=True)


def main() -> None:
    video, ini, fim = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    passo = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    indice = json.loads((BASE / f'linha-do-tempo/{video}.json').read_text(encoding='utf-8'))
    itens = [e for e in indice if ini <= segundos(e['hora']) < fim][::passo]
    if not itens:
        sys.exit(f'ALARME: 0 fotos no índice de {video} entre {ini} e {fim}')
    itens = itens[:36]
    saida = BASE / 'guia-visual/_folhas'
    saida.mkdir(parents=True, exist_ok=True)
    for n in range(0, len(itens), POR_FOLHA):
        grupo = itens[n:n + POR_FOLHA]
        arquivo = saida / f'{video}-{ini}-{n // POR_FOLHA + 1}.jpg'
        folha(video, grupo, arquivo)
        print(f'\n=== FOLHA {arquivo} (da esquerda p/ a direita, 4 por linha) ===')
        for k, e in enumerate(grupo, 1):
            nome = e['foto'].split('/')[-1]
            print(f"{k:2d}. {e['hora']} {nome} | {e['fala'][:330].replace(chr(10), ' ')}")


if __name__ == '__main__':
    main()
