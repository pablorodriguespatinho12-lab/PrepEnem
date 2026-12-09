#!/usr/bin/env bash
# Converte as 69 aulas novas (lista em pares-novas-69.txt) e grava no banco do site, com cópia do antes.
# Sem --gravar, só simula. Rodar só depois de o site no ar aceitar 140 desenhos (lib/aula-lousa/validar.ts).
set -euo pipefail
cd "$(dirname "$0")/../.."
pasta="$(mktemp -d)"
mapfile -t pares < docs/nivel-acima/pares-novas-69.txt
echo "Convertendo ${#pares[@]} aulas (uns minutos)..."
for par in "${pares[@]}"; do
  DB_CONFIRMED=1 npx tsx scripts/amostra-para-lousa.mts "docs/nivel-acima/amostra-${par#*=}.html" "$pasta/${par#*=}.json" > /dev/null
done
DB_CONFIRMED=1 npx tsx scripts/gravar-lousa-amostra.ts "$pasta" "${pares[@]}" "$@"
