---
name: aula-em-blocos-papel
description: Jeito que passou no conferir ao gerar aulas em blocos (amostra-*.html) e converter para a lousa
metadata:
  type: feedback
---

- Reaproveitar funções com `exec` do trecho de `montar-amostras-antigas.py` antes de "# ---------------- álcool"; `montar-leva-2.py` já tem `questao`, `contas` (coluna com variável), `desenho`, `seta`.
  **How to apply:** quadro com desenho + 3 ou mais linhas de conta estoura a altura; encurtar a frase de abertura.
- Dentro de SVG (`rotulo`) `<sub>` quebra o texto: usar `d₁`. O conferidor dá 0 achados mesmo assim e não vê rótulo sobreposto nem onda cortada; abrir a foto (2º argumento dele).
- 4 `eq()` com legenda num quadro (ou 3 com 2 linhas de texto) estouram a altura; `contas()` em coluna cabe cerca de 10 linhas (troque o "=" por "≤" para desigualdade).
- Na lousa (`amostra-para-lousa.mts`): path só com M L Q C Z, tracejado vira traço cheio (usar cinza), subíndice na legenda pequena fica ilegível (tamanho 6).
- O gancho `db-guard` barra qualquer script de `scripts/`, mesmo o conversor, que só grava JSON; conferir no código que não usa banco antes de responder ao aviso dele.
  **Why:** o banco de desenvolvimento é o mesmo de produção.
