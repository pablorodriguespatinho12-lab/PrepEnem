#!/usr/bin/env bash
# Converte de novo TODAS as aulas copiadas do papel (23) e grava no banco do site, com cópia do antes.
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
  d2-escada-mat-ita-equ-00d=raizes
  d2-escada-mat-ita-est-00d=apagado
  d2-escada-mat-ita-gra-01=operarios
  d2-escada-fis-ita-ter-01=aquecedor
  d2-escada-mat-ita-ari-01=desconto
  d2-escada-fis-ele-01=chuveiro
  d2-escada-fis-opt-01=projetor
  d2-escada-mat-ita-fun-01=velocidade
  d2-escada-mat-ita-ari-00d=figurinhas
  d2-escada-fis-ita-ond-01=silencio
)
for par in "${pares[@]}"; do
  DB_CONFIRMED=1 npx tsx scripts/amostra-para-lousa.mts "docs/nivel-acima/amostra-${par#*=}.html" "$pasta/${par#*=}.json"
done
DB_CONFIRMED=1 npx tsx scripts/gravar-lousa-amostra.ts "$pasta" "${pares[@]}" "$@"
