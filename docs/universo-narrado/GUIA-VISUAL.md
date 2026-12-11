# Guia visual: como o Universo Narrado explica (receita dos cartões)

Pedido do Pablo (11/12/2026): para cada trecho da fala, ver o quadro NO MESMO MINUTO e entender como ele explica e desenha.
Plano: `~/.claude/plans/faz-ai-sorted-harp-of-223d6904-8882-4e0d-a1f9-48e58e7a265d.md` (v3). Cartões ficam FORA do Git (repo público).

## Dados que já existem (por comando, não de cabeça)
- `linha-do-tempo/<ID>.json`: lista de `{t, hora, foto, fala}`. Cada foto já vem com a fala daquele minuto. 6 vídeos têm.
- `bruto/fotos/<ID>/<ID>-<segundos 5 dígitos>.jpg`: miniaturas 320x180 (só localizam o momento; número pequeno pode não ler).
- `bruto/<ID>.capitulos.json`: `[{t, titulo}]` em segundos; `bruto/<ID>.txt`: transcrição `[h:mm:ss] fala`.
- Quadro inteiro de 1 horário: `docs/universo-narrado/tirar-quadro-um.sh <ID> <h:mm:ss>` (conta no teto de 60 por hora).

## Como fazer UM cartão (capítulo, janela de 40 min ou questão)
1. Abrir só o trecho do índice do capítulo (`t` dentro do capítulo). Escolher 4 a 8 momentos-chave: onde o quadro muda de ideia.
2. Ver as fotos em folha de contato (12 por imagem, ex.: `montage` ou Pillow), NUNCA foto a foto.
3. Número ou símbolo ilegível: pedir o quadro inteiro daquele horário com `tirar-quadro-um.sh`. Se ainda não ler, escrever "?".
4. Escrever o cartão com PALAVRAS SUAS. Citação literal só de regra de bolso curta (até 25 palavras) com horário.
5. Legenda automática erra número, sinal, unidade: só vale o que está na foto ou na conta refeita.

## Formato fixo do cartão (o fiscal lê estas marcas)
Arquivo: `docs/universo-narrado/guia-visual/<ID>/<cap-nn>.md`

```
# <ID> · <título do capítulo>
- **Abre com** [h:mm:ss] foto: <ID>-00040.jpg — a pergunta ou o desenho com que ele começa
- **Desenha** [h:mm:ss] foto: <ID>-00210.jpg — ordem em que o quadro se monta, cor por cor
- **Caixa amarela** [h:mm:ss] foto: <ID>-00530.jpg — a fórmula ou regra que ele destaca
- **Erro que ele avisa** [h:mm:ss] foto: <ID>-00700.jpg — ...
- **Usa na questão** [h:mm:ss] foto: <ID>-00900.jpg — banca/ano se disser; o que desenha antes da conta
- **Para o site**: 1 a 3 linhas do que a aula do PrepEnem deve copiar (jeito, não frase)
```
Mínimo 3 linhas com `[h:mm:ss] foto:`. O horário tem de caber no capítulo; o nome da foto tem de existir e começar com o id do vídeo.

## Proibido
- Copiar 15 ou mais palavras seguidas da transcrição (o fiscal compara com `bruto/<ID>.txt`).
- Pôr cartão, foto ou transcrição no Git. No Git só "lição geral por tema", sem horário nem ordem de desenho.
- Chamar `ffmpeg` direto: só pelo `tirar-quadro-um.sh` (teto de 60 por hora; 403/429 = parar 30 min).
- Gravar fora de `guia-visual/` (nada em `.claude/`). Trabalhar da raiz do repo.
- Relatório final com mais de 6 linhas: nomes dos cartões, quantos momentos, dúvidas.

## Ferramenta de folhas e custo medido (11/12/2026, Trigonometria)
- `python3 docs/universo-narrado/folha.py <ID> <inicio_s> <fim_s>` monta folhas de 12 e imprime hora, foto e fala. Usar o passo padrão (1): o índice já
  tem 1 foto a cada ~2,3 min (mediana 140 s); pular de 2 em 2 deixou o quadro longe da fala (erro meu no 1º lote).
- Foto e fala do mesmo minuto às vezes não casam (a foto é tirada na mudança de imagem, a fala corre): anotar a diferença, não forçar.
- Custo medido: Trigonometria inteira (9,3 h de vídeo, 14 cartões por 3 agentes Sonnet) = 334 mil tokens ≈ 36 mil por hora de vídeo.
  Estimativa para os 17 vídeos (~96 h): ~3,5 milhões. Teto do fiscal: 45 mil por hora de vídeo.
