# Plano: consertar as explicações (30/11/2026)

Pedido do Pablo: "conserta e faz o plano para consertar", com agentes e economia de token.
É o resto da fase F4 de `docs/plano-2026-11-29-aulas-design-ia.md`.

## Etapas
| # | O quê | Quem | Custo estimado |
|---|---|---|---|
| 1 | Exportar as questões com defeito para 3 arquivos | script `scripts/banca/exportar.ts` | 0 |
| 2 | Reescrever só o trecho com defeito | 3 `executor` (Sonnet), 1 arquivo cada | ~110 mil cada |
| 3 | Simular, validar, copiar o antigo, gravar e refazer a aula de lousa | script `scripts/banca/aplicar.ts` | 0 |
| 4 | Conferir conta e fato do que mudou | 1 `revisor-de-fatos` | ~80 mil |
| 5 | Reler como quem não sabe | 2 `aluno-do-zero` (Haiku) | ~100 mil |
| 6 | Cada família vira regra no `scripts/banca/regras.ts` e acha o resto das 1.011 | eu | baixo |
| 7 | Lotes seguintes (achados do script), repetindo 1 a 5 | levas de até 4 | medir no 1º lote |

## Regras
- Aluno-do-zero em todas as 1.011 não (~14 mil tokens por questão): amostra e script.
- Agente não grava no banco. Só o `aplicar.ts`, com simulação antes.
- Gabarito, número de passos e desenhos não mudam. Gabarito suspeito: o agente avisa, eu decido.
- Aula de lousa feita à mão não é sobrescrita: sai listada para eu ajustar.
- Pedido ao agente: objetivo, arquivo, limite, resposta em até 10 linhas.

## Famílias do 1º lote
- **errada**: explicação errada ou confusa.
- **palavra**: palavra difícil sem explicar no momento em que aparece.
- **pulo**: passo pulado ou "por isso" sem o porquê.

## Resultado do lote 1 (30/11)
- 41 explicações gravadas, 40 aulas refeitas. Palavra difícil solta: 30 para 19 questões. Passo longo: 108 para 116 (explicar alonga).
- Custo medido: 3 executores 290 mil + 2ª rodada ~40 mil + revisor 62 mil + 2 alunos 112 mil.
- Aprendi: executor que explica cria letra ou sigla nova sem dizer o que é (5 de 10 tropeços). Pôr isso no pedido.
- Lote 2 (30/11, sem agente): 23 explicações; palavra sem explicar 19 para 0 (peça "antes"), tabela inexistente 4 para 0. A aula à mão do trapézio já explicava o 40.
