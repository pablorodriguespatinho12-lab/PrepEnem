---
name: aula-em-blocos-papel
description: Jeito que passou no conferir ao gerar aulas em blocos (amostra-*.html) e converter para a lousa
metadata:
  type: feedback
---

- Reaproveitar funções com `exec` do trecho de `montar-amostras-antigas.py` antes de "# ---------------- álcool"; `montar-leva-2.py` já tem `questao`, `contas` (coluna com variável), `desenho`, `seta`.
  **How to apply:** quadro com desenho + 3 ou mais linhas de conta estoura a altura; encurtar a frase de abertura.
- Em `eq()`, `<sub>` solta da letra (vira "VM2"): embrulhar o valor em `<span>`. O conferidor não pega; ver a foto (ver `montar-leva-05.py`).
- Dentro de SVG (`rotulo`) `<sup>` também quebra (conferidor dá 0): usar `a²`. Letra de distância "x" se confunde com ×: usar outra maiúscula.
- Dentro de SVG (`rotulo`) `<sub>` quebra o texto: usar `d₁`. O conferidor dá 0 achados mesmo assim e não vê rótulo sobreposto nem onda cortada; abrir a foto (2º argumento dele).
- 4 `eq()` com legenda num quadro (ou 3 com 2 linhas de texto) estouram a altura; `contas()` em coluna cabe cerca de 10 linhas (troque o "=" por "≤" para desigualdade).
- Conferir por programa que o texto do 1º quadro e as 5 alternativas batem com o JSON do lote (tirar as tags e comparar sem espaços).
- Fração em pé gasta 2 linhas: acima de 5 linhas com fração em `contas()` estoura; juntar a cadeia na mesma linha (a/b = (a÷k)/(b÷k) = r).
- `conferir-amostra.cjs` lê 1/5 = 2/10 como "simplificou sem ÷": para decimal, escrever "10 ÷ 5 = 2, então 1 ÷ 5 = 0,2".
- Linha de `contas()` com cadeia de frações mais observação quebra no meio e o conferidor dá 0: mandar a observação ou o decimal para a linha de baixo.
- Ampliar fração (1/5 vira 6/30) também dispara o "sem ÷": pôr a prova de volta na tela, (6÷6)/(30÷6) (ver `montar-leva-10.py`).
- `contas()` põe "=" em toda linha: lado direito começando com "≈" vira "= ≈" na tela, e o conferidor não pega.
- Na lousa (`amostra-para-lousa.mts`): path só com M L Q C Z, tracejado vira traço cheio (usar cinza), subíndice na legenda pequena fica ilegível (tamanho 6).
- O gancho `db-guard` barra qualquer script de `scripts/`, mesmo o conversor, que só grava JSON; conferir no código que não usa banco antes de responder ao aviso dele.
  **Why:** o banco de desenvolvimento é o mesmo de produção.
- Linha de `contas()` que começa com ">" sai "= >" e o conferidor dá 0: inequação vai em `eq()` ou em frase.
- Frase concatenada sem `<br>` no fim gruda na seguinte ("baentão") e o conferidor dá 0: ver a foto. Tabela larga de times cabe deitada (ver `montar-leva-14.py`).
- Rótulo de SVG em cima de oval (boca de copo): deixar 15 px de folga; o conferidor não vê a sobreposição.
- Regra de três composta: mostrar antes "cães × gramas × dias = ração" e dividir antes por agora explica por que as inversas ficam do lado dos dias (`montar-leva-17.py`).
- Cone ou pirâmide semelhante: calcular altura e lado do sólido menor e aplicar a fórmula direto; dispensa o "cubo da razão" (`montar-leva-15.py`).
- Enunciado com 2 tabelas e 700+ letras cabe no 1º quadro com texto 16,5px e tabela 15,5px (`montar-leva-13.py`); 18px estoura.
- Desenho em escala com detalhe pequeno (cantos sujos de 18 px): recortar o viewBox (`svg('55 0 280 222', ...)`) e borda vermelha fina; `desenho()` fixa 390 de largura e deixa o detalhe invisível. Só arcos com M L (polígono de `arco_pontos`), sem `A` (lousa). Ver `montar-leva-19.py`.
- Alternativas que são gráficos: redesenhar os 5 em um único SVG no 1º quadro (`montar-leva-22.py`), conferir o texto do lote contra a página (lote do est-q trocava `]300, 400]` por `[300, 400]`), e o gráfico do exemplo tem forma DIFERENTE da resposta.
- Enunciado do lote com "√3" ou "[IMAGEM]": trocar por `.rz` (o conferidor exige no 1º quadro) e pela figura redesenhada da página em public/questoes-imagens (`montar-leva-23.py`).
- Rótulo contra traço se confere por programa: bbox de cada `text` contra pontos de `getPointAtLength` (x `getScreenCTM`) de path/line; o conferidor não vê isso (leva 24).
- Planificação de octaedro: nomear pontas em 3 pares contrários; pular de face troca 1 ponta pelo contrário, oposta troca as 3. Tronco de cone: completar o cone e tirar a ponta (`montar-leva-25.py`).
- Rótulo no meio de linha tracejada (diâmetro "D = 10 cm"): abrir o vão pelo tamanho do texto; o conferidor dá 0 mesmo atravessado.
- Toda letra (b, x, p, F, "dia 0") só aparece depois de um caso com número na tela anterior ou na mesma (trava do lote 26; ver `montar-leva-27.py`).
- Questão com `[IMAGEM]`: conferir as alternativas do JSON contra a página (mat-com-q1 trocava os sinais de C e D). Mapa de trechos com n caminhos e prismas aninhados prontos em `montar-leva-28.py`.
