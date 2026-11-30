# Plano 29/11: aulas que ensinam, revisão automática, design novo, sem IA

## Contexto
Pablo (voz, 29/11/2026):
- Revisar aula por aula e questão por questão demora; cada uma tem um erro diferente. Quer que **alguém revise por ele** (tipo `aluno-do-zero`), de forma planejada.
- **Tirar a IA (Groq/Gemini) de tudo do estudo.** Redação fica. Volta só em outro plano.
- **Design mais moderno, sem os modos pixel.** Vitrine variada num artefato para ele votar.
- **Usar de verdade os vídeos do Universo Narrado.** Transcrever, fotos do quadro em intervalos que mostram a progressão, foto ligada à fala. Virar uma **aba "Aula"** (o que é o conteúdo, por que existe) ao lado da aba "Exercícios".
- Vídeos (resposta dele): TODA a Matemática (28 h), TODA a Física (14 h), Trigonometria (11 h), FUVEST (12 h), Resolução ENEM 2025 (5 h, `h90ago380xs`), Simulado UN Física + Matemática (8 h 35, `s4ES-q-sOs8`). Os 4 primeiros já têm legenda em `docs/universo-narrado/bruto/`; os 2 últimos não.
- "Mais questões": fora (gasta token).
- Plano salvo e orquestrado pela pesquisa de agentes (`docs/pesquisa-orquestracao-agentes-2026-11-27.md`), gastando o mínimo.

## Regras de orquestração (da pesquisa, valem em todas as fases)
1. **Padrão: eu faço sozinho.** Agente só se as partes são independentes, se a leitura sujaria meu contexto ou se a conferência pede olhos limpos (Stanford; Google+MIT: sequência com vários agentes piorou 39 a 70%).
2. **Modelo pelo trabalho:** ler e achar = `explorador`/`aluno-do-zero` (Haiku); lote braçal já planejado = `executor` (Sonnet); decisão e design = eu (Opus). Nunca Opus em lote mecânico.
3. **Pedido com 4 itens** (Anthropic): objetivo, fonte (trecho colado, não "vá ler"), limite, saída em até 10 linhas.
4. **Levas de até 4 agentes** (429). Um agente por arquivo escrito. Continuar agente vivo com `SendMessage`, não abrir outro (20 mil de arranque cada).
5. **Do barato ao caro:** script → teste → foto minha → agente.
6. **Toda saída conferida por comando** antes de chegar ao Pablo (Berkeley MAST; NYT).
7. **Erro de agente = 1 linha no arquivo dele no mesmo turno** (ACE). Dizer "aprendi: X, gravei em Y".
8. `/usage` antes e depois de cada fase; número no fim.

## Ordem das fases
F0 salvar → F1 IA fora → F2 vitrine (ele vota enquanto sigo) → F3 vídeos em 2º plano → F4 revisão automática → F5 aba Aula.

### F0. Salvar o plano (eu, 2 min)
- Copiar este plano para `docs/plano-2026-11-29-aulas-design-ia.md`, commit.
- Memória `plano-29-11-aulas-design-ia.md` + linha no `MEMORY.md` ("COMEÇAR AQUI").

### F1. Tirar a IA do estudo (eu, inline, ~6 arquivos)
- Interruptor único `lib/ia-no-estudo.ts` (`IA_NO_ESTUDO = false`). O código fica para outro plano.
- `components/tutor/explicacao-tutor.tsx`: sempre `soPronta: true`; sem explicação escrita, mostra "Explicação escrita ainda não feita" e o gabarito. Some o botão "Me explica com desenho"; some o `seu-erro`; some `PergunteAIa` (chat).
- `app/treino/page.tsx`: não chama `/api/treino/resumo`.
- Rotas `app/api/tutor/{explicacao (parte da IA),seu-erro,conversa}`, `treino/resumo`, `calculo/duvida`, `flashcards/gerar`: respondem 404 com o interruptor desligado (defesa no servidor). `redacao/ajuda` fica.
- Antes: `grep` dos textos de botão em testes e e2e (lição: trocar texto quebra teste).
- Conferir: vitest, build, `grep -rn "fetch('/api/tutor/conversa"` só atrás do interruptor; 1 foto da questão sem explicação.

### F2. Vitrine de design (eu, Opus; skill `design-do-pablo` + `artifact-design`)
- Artefato com **6 direções bem diferentes**, todas sem pixel, nas mesmas 3 telas: Início, Questão, Aula nova.
  1. Jardim refinado (o atual, mais limpo). 2. Editorial creme (estilo Hallmark, que ele amou). 3. Empresa moderna (estilo Epic, que ele amou). 4. Escuro com cor viva. 5. Cartões grandes tipo app. 6. Quadro-branco do Universo Narrado (canetas coloridas).
- Proibidos dele: imagem seguindo o cursor, desfoque sobre animação, controle deslizante, contorno azul no clique, e os votados como ruins (5, 8-12 de 26/11).
- Medir 60 quadros/s e testar com `reducedMotion: "reduce"`. Foto de cada opção antes de mandar.
- Depois do voto: tirar "Mundo pixel" e "Letras em pixel" (`app/perfil/page.tsx`, `hooks/use-letra-pixel`), aplicar a escolhida por levas de telas. Fase própria, depois do voto.

### F3. Vídeos do canal (2º plano, scripts; sem agente até o fim)
- `scripts/baixar-legendas.py h90ago380xs s4ES-q-sOs8` e cortar (`cortar-novos.py`, prefixos `res`, `sun`).
- **Fotos com progressão, sem repetir:** script novo `scripts/fotos-por-mudanca.py`: ffmpeg na transmissão em baixa resolução, 1 quadro a cada 20 s, guarda só quando o quadro muda (diferença de imagem > limite) e no máximo 1 a cada 2 min. Conta de saída; 0 = parar.
- **Foto ligada à fala:** `docs/universo-narrado/linha-do-tempo/<video>.json` = lista de {horário, foto, fala daquele trecho (legenda entre esta foto e a próxima)}.
- Resumo de COMO ele ensina cada tema: agentes Haiku, levas de 4, com `RESUMIR.md` e tabela de cobertura (skill `transcrever-universo-narrado`). Os 4 vídeos já resumidos (`resumos/`, `metodos/`) não são relidos.
- Fotos ficam em `docs/` só para estudo (repo público: no site vai o nosso desenho + link do vídeo no horário, nunca a foto do canal).

### F4. Revisão automática ("banca") das 777 explicações escritas
Aluno-do-zero em todas = ~11 milhões de tokens. Não. Plano barato:
1. **Script primeiro** (`scripts/banca/varrer.ts`, segundos): todas as 777 contra as regras que dá para checar (número só no resumo, tabela citada que não existe, passo > 300 letras, número que aparece do nada, letra sem legenda, frase de "boa pergunta"...). Lista por família.
2. **Amostra com olhos limpos:** 1 questão por tema (~40), `aluno-do-zero` (Haiku), 8 questões por agente, levas de 4 (~5 agentes, ~600 mil tokens). Saída: tropeço + trecho + tipo.
3. **Eu agrupo os tropeços em famílias** (mesmo erro em várias). Família que dá para checar vira regra no script do passo 1 e teste em `nivel-acima-regras.test.ts`; aí o script acha todas as outras.
4. **Conserto por família:** `executor` (Sonnet), um por arquivo de dados, levas de 4. Conserto de até 5 linhas: eu.
5. Contas e gabarito: `revisor-de-fatos` só nas que mudaram número.
6. **Para o Pablo:** 1 página (artefato) "X erros em Y famílias, Z consertados" + 5 questões para ele olhar por amostra. Ele não revisa uma por uma.
7. Banco: gravar com script tipo `atualizar-enunciados-acima.ts` (simula, confere banco = git, grava).

### F5. Aba "Aula" (depois de F3 e do voto de F2)
- Por conteúdo: abas **Aula | Exercícios**. Reusar `app/descobrir` (mapa + aulas) e a lousa (`lib/aula-lousa/`, `components/visual/quadro-escola.tsx`).
- Aula segue a ordem do professor (linha do tempo de F3): o que é, por que existe, de onde vem a fórmula, o desenho antes da conta, a questão real. Nossa lousa redesenha o quadro dele; botão "ver no vídeo" abre no horário.
- Piloto: **1 tema** (Combinatória + Probabilidade, maior lacuna, 9,5% do ENEM). Ele vota; depois os outros 20 temas por levas.
- Antes de gravar: `aluno-do-zero`, `revisor-de-fatos`, foto da tela inteira.

## Arquivos principais
- F1: `components/tutor/explicacao-tutor.tsx`, `app/treino/page.tsx`, `app/api/tutor/*/route.ts`, `app/api/calculo/duvida/route.ts`, `app/api/flashcards/gerar/route.ts`, novo `lib/ia-no-estudo.ts`.
- F2: artefato (scratchpad) → depois `app/perfil/page.tsx`, `app/jardim.css`, `app/moderno.css`.
- F3: `scripts/baixar-legendas.py`, `scripts/cortar-novos.py`, novo `scripts/fotos-por-mudanca.py`, `docs/universo-narrado/`.
- F4: novo `scripts/banca/`, `data/revisao-final/**`, `.claude/agents/aluno-do-zero.md`.
- F5: `app/descobrir/`, `data/descobrir/aulas/`, `lib/aula-lousa/`.

## Verificação
- Cada fase: `npx vitest run`, `npm run build` (2º plano, ler "Compiled"), push, Vercel pronta, 1 foto do que mudou.
- F1: questão sem explicação escrita não dispara nenhuma chamada de IA (Playwright ouvindo a rede).
- F2: 60 quadros/s, com e sem "reduzir movimento".
- F3: contagem de fotos por vídeo > 0; id do vídeo no nome bate.
- F4: script antes/depois (nº de erros por família); amostra do aluno-do-zero 2ª rodada sem tropeço grave.
- `/usage` antes e depois de cada fase, no relatório final.
