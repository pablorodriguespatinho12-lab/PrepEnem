---
name: fracao-riscada-no-dump
description: no texto extraído das amostras, fração riscada vira número colado ("73" = 7/3); não é erro da aula
metadata:
  type: reference
---

`docs/nivel-acima/texto-amostra.cjs` usa `textContent` no `span.corta`: fração riscada sai como "73 [riscado]".
**How to apply:** antes de apontar número estranho em dump `.md`, conferir o `amostra-<id>.html` na mesma pasta.
