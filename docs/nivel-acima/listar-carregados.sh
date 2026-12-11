#!/usr/bin/env bash
# Lista, por amostra, quantos quadros a regra 62 acusa e qual gerador a produz.
# Saída: docs/nivel-acima/carregados.tsv (amostra, quadros, carregados, gerador, quadros acusados)
cd /home/pablo/prepenem-app
saida=docs/nivel-acima/carregados.tsv
: >"$saida"
for f in docs/nivel-acima/amostra-*.html; do
  nome=$(basename "$f" .html)
  o=$(node docs/nivel-acima/conferir-amostra.cjs "$f" 2>/dev/null)
  q=$(echo "$o" | grep -oE '^[0-9]+ quadros' | grep -oE '[0-9]+')
  acusados=$(echo "$o" | grep -i 'carregado' | grep -oE 'quadro [0-9]+' | grep -oE '[0-9]+' | tr '\n' ',')
  c=$(echo "$o" | grep -c -i carregado); outros=$(echo "$o" | grep -E "^ - " | grep -v -i carregado | wc -l)
  ger=$(grep -l "$nome" docs/nivel-acima/montar-*.py 2>/dev/null | head -1 | xargs -r basename)
  printf "%s\t%s\t%s\t%s\t%s\t%s\n" "$nome" "${q:-0}" "$c" "${ger:--}" "${acusados%,}" "$outros" >>"$saida"
done
echo FIM
