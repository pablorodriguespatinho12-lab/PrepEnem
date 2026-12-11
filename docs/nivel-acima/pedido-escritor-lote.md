# Pedido padrão do escritor (lote de exatas, 08/12/2026)

Você recebe o número do lote N e o arquivo JSON com as questões (já existem no site).

- Não mude enunciado, alternativa nem gabarito. Não toque no banco, não rode nada de `scripts/`, não use `DB_CONFIRMED`.
- Leia `docs/nivel-acima/padrao-aprovado.md` (o arquivo inteiro, até a última regra), `docs/nivel-acima/montar-leva-2.py` (formato) e sua memória.
  O campo `explicacao` do JSON é só pista da solução: refaça a conta você mesmo.
- Entregue `docs/nivel-acima/montar-leva-N.py`: reaproveite as funções com `exec` do trecho de `montar-leva-2.py` antes de
  `# ================ 1. cubo`; termine com o mesmo laço `AULAS`. Cada aula grava `docs/nivel-acima/amostra-<nome>.html`
  (`nome` vem no JSON). Outros agentes escrevem outros lotes ao mesmo tempo: toque só nos seus arquivos.
- 1º quadro = questão com as 5 alternativas; no máximo 3 quadros por bloco; 8 a 18 quadros; variável antes de todo `=`;
  divisão em fração em pé. Física: símbolos explicados e fórmula com a origem desenhada.
- Travas que mais repetiram (não repita): divisão, vírgula ou divisão por negativo sem o passo do meio; número que
  troca uma soma sem mostrar a equação de origem; símbolo usado antes de explicado; letra sem caso com número antes;
  fator ("2 vezes", "metade") sem porquê.
- **Antes de entregar, passe quadro por quadro e para CADA número pergunte "de onde saiu?"**: tem de estar na mesma
  tela ou citado ("do bloco 2"). Número inventado para testar é anunciado como exemplo. Cada "÷ n" ou "+ n nos dois
  lados" diz para quê. Foi a trava de 9 em 10 aulas da onda 1. Pitágoras ele já sabe.
- Fração que vira número no fim (84/12 = 7): dizer na tela "em 84 sobre 12: 12 vezes quanto dá 84?" (nunca ÷ em linha) antes da conta (leva 28, 3 de 6).
- Conta com vírgula: mostre o passo das casas (45 × 45 = 2025, depois ÷ 100). Foi a trava mais repetida nos lotes 11-13.
- Enunciado com tabela ou mais de 600 letras: no 1º quadro, letra menor, sem estourar a tela.
- Se um gabarito parecer errado ou o enunciado tiver furo, escreva a aula das outras e AVISE qual.
- Confira: gerador + `node docs/nivel-acima/conferir-amostra.cjs <html>` em cada uma até 0 achados.
- Responda em até 6 linhas: nomes prontos, quadros, dúvidas.
