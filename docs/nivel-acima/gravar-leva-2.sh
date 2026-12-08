#!/usr/bin/env bash
# Leva 2: converte as 5 aulas em telas, simula e grava no banco do site (com cópia do antes).
# Quem roda é o Pablo: ! bash docs/nivel-acima/gravar-leva-2.sh
set -euo pipefail
cd "$(dirname "$0")/../.."
pasta="$(mktemp -d)"
for nome in cubo espelho fio caixas funcao; do
  DB_CONFIRMED=1 npx tsx scripts/amostra-para-lousa.mts "docs/nivel-acima/amostra-$nome.html" "$pasta/$nome.json"
done
pares=(
  d2-escada-mat-ita-esp-01=cubo
  d2-escada-fis-ita-opt-01=espelho
  d2-escada-fis-ita-ele-01=fio
  d2-escada-mat-ita-equ-01=caixas
  d2-escada-mat-ita-fun-00b=funcao
)
DB_CONFIRMED=1 npx tsx scripts/gravar-lousa-amostra.ts "$pasta" "${pares[@]}"
DB_CONFIRMED=1 npx tsx scripts/gravar-lousa-amostra.ts "$pasta" "${pares[@]}" --gravar
