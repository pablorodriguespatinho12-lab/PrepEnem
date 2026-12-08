#!/usr/bin/env bash
# Converte de novo TODAS as aulas copiadas do papel (13) e grava no banco do site, com cópia do antes.
# Usar quando o conversor (scripts/amostra-medir.js) mudar. Sem --gravar, só simula.
set -euo pipefail
cd "$(dirname "$0")/../.."
pasta="$(mktemp -d)"
pares=(
  d2-escada-fis-ita-din-01=roldana
  d2-escada-fis-ita-cin-01=trem
  d2-escada-mat-ita-est-01=turma
  d2-escada-mat-ita-com-01=cartoes
  d2-escada-mat-ita-fun-00a=bolo
  d2-escada-mat-ita-pla-01=quadrados
  d2-escada-mat-ita-ari-00b=alcool
  d2-acima-mat-03=lago
  d2-escada-mat-ita-esp-01=cubo
  d2-escada-fis-ita-opt-01=espelho
  d2-escada-fis-ita-ele-01=fio
  d2-escada-mat-ita-equ-01=caixas
  d2-escada-mat-ita-fun-00b=funcao
)
for par in "${pares[@]}"; do
  DB_CONFIRMED=1 npx tsx scripts/amostra-para-lousa.mts "docs/nivel-acima/amostra-${par#*=}.html" "$pasta/${par#*=}.json"
done
DB_CONFIRMED=1 npx tsx scripts/gravar-lousa-amostra.ts "$pasta" "${pares[@]}" "$@"
