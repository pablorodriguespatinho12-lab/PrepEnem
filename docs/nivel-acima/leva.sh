#!/usr/bin/env bash
# Uma leva de aulas em papel, do banco ao site (plano de 11/12/2026: docs/nivel-acima/plano-todas-as-aulas.md).
# Rodar da raiz do repo, com DB_CONFIRMED=1 (exportar lê o banco; gravar escreve em PRODUÇÃO).
#   exportar N id=nome...   cria lotes/lote-N.json
#   conferir N              gera as aulas, confere tela e gabarito, separa o texto cego do final
#   gravar N [--gravar]     converte e grava; sem --gravar é só simulação
set -euo pipefail
passo=${1:?exportar|conferir|gravar}
N=${2:?número da leva}
shift 2
base=docs/nivel-acima
lote=$base/lotes/lote-$N.json
saida=/tmp/claude-1000/leva-$N

[ "${DB_CONFIRMED:-}" = 1 ] || { echo "falta DB_CONFIRMED=1 (o banco é o de produção)"; exit 1; }
[ ! -e "$base/.claude/agent-memory" ] || echo "AVISO: agente gravou memória em $base/.claude (mover para .claude/agent-memory)"
mkdir -p "$saida"

campo() { node -e 'for (const q of require(require("path").resolve(process.argv[1]))) console.log([q.id,q.nome,q.resposta].join(" "))' "$lote"; }

case $passo in
exportar)
  npx tsx scripts/_exportar-lote.mts "$lote" "$@"
  ;;
conferir)
  python3 "$base/montar-leva-$N.py" >/dev/null
  campo | while read -r id nome resposta; do
    html=$base/amostra-$nome.html
    echo "== $nome: $(node $base/conferir-amostra.cjs "$html" "$saida/$nome.png" | grep -E 'achados|^ - ')"
    node $base/texto-amostra.cjs "$html" "$saida/$nome.md" >/dev/null
    sed '/bloco [0-9]*: Conferir/,$d' "$saida/$nome.md" >"$saida/$nome-cego.md"
    sed -n '/bloco [0-9]*: Conferir/,$p' "$saida/$nome.md" >"$saida/$nome-fim.md"
    [ -s "$saida/$nome-fim.md" ] || echo "   SEM bloco Conferir: o texto cego tem a resposta"
    letra=$(grep -oiE 'alternativa [A-E]\b' "$saida/$nome-fim.md" | tail -1 | awk '{print toupper($2)}' || true)
    [ "$letra" = "$resposta" ] || echo "   GABARITO: aula diz '${letra:-nada}', banco diz '$resposta'"
  done
  echo "textos em $saida"
  ;;
gravar)
  pares=()
  while read -r id nome resposta; do
    npx tsx scripts/amostra-para-lousa.mts "$base/amostra-$nome.html" "$saida/$nome.json" >/dev/null
    pares+=("$id=$nome")
  done < <(campo)
  npx tsx scripts/gravar-lousa-amostra.ts "$saida" "${pares[@]}" "$@"
  ;;
*)
  echo "passo desconhecido: $passo"
  exit 1
  ;;
esac
