---
name: aula-em-blocos-papel
description: Jeito que passou no conferir ao gerar aulas em blocos (amostra-*.html) e converter para a lousa
metadata:
  type: feedback
---

- Reaproveitar funções com `exec` do trecho de `montar-amostras-antigas.py` antes de "# ---------------- álcool"; `montar-leva-2.py` já tem `questao`, `contas` (coluna com variável), `desenho`, `seta`.
  **How to apply:** quadro com desenho + 3 ou mais linhas de conta estoura a altura; encurtar a frase de abertura.
- Na lousa (`amostra-para-lousa.mts`): path só com M L Q C Z, tracejado vira traço cheio (usar cinza), subíndice na legenda pequena fica ilegível (tamanho 6).
- O gancho `db-guard` barra qualquer script de `scripts/`, mesmo o conversor, que só grava JSON; conferir no código que não usa banco antes de responder ao aviso dele.
  **Why:** o banco de desenvolvimento é o mesmo de produção.
