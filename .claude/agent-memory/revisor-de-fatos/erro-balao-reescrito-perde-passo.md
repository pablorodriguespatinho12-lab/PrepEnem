---
name: erro-balao-reescrito-perde-passo
description: Em balões/falas reescritos para dizer a conta, conferir soma parcial seguida do total e passo perdido em balões vizinhos trocados juntos
metadata:
  type: feedback
---

Ao reescrever balão para "dizer a conta da tela", surgiram: soma parada no meio seguida do total (56, depois "84 − 78"); contas citadas sem dizer de que item são; dois balões vizinhos trocados juntos apagando a conta do log.

**Why:** a tela só mostra um pedaço da conta, e o texto novo copia o pedaço.

**How to apply:** conferir se cada número usado depois saiu da frase anterior; quando IDX n e n+1 mudam, comparar a união dos textos antigos com a união dos novos.
