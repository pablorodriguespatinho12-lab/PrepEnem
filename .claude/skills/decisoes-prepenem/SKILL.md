---
name: decisoes-prepenem
description: "Use antes de qualquer mudança de UI, conteúdo gerado por IA, ou visualização de dados no PrepEnem — também ao definir temas/taxonomia ou mexer em animação. Decisões de produto já fechadas, com o motivo de cada uma."
---

# Decisões já tomadas — PrepEnem

Cada item aqui é uma decisão **fechada**, com o motivo. Não são sugestões.
Se algo aqui parecer errado para a tarefa atual, levante a questão com o
usuário em vez de contrariar em silêncio.

## Leia antes de mexer nestes assuntos

Estas decisões também valem; saíram daqui para não serem cortadas em conversa longa (10/12/2026).
Abra o arquivo ANTES de mexer no assunto. Decisão nova do assunto entra nele, não aqui.

| Vai mexer em | Arquivo (nesta pasta) |
|---|---|
| telas, menus e o que fica em cada lugar | `referencias/telas-enxutas.md` |
| treino, prova, aula em desenho, lousa, "Antes", macete | `referencias/treino.md` |

## Identidade visual — o que é trava e o que é aberto

Definido no início do redesign visual (2026-08-05). A distinção importa:
o redesign pode reinventar quase tudo, **menos** os itens abaixo.

**Travado (não se renegocia):**

- **Teal "Clareza" é a base cromática.** `--primary: 189 80% 52%`
  (`app/globals.css:75`, também em `--ring` e `--chart-1`). Toda a paleta
  do redesign se constrói a partir dele.
- **Zero emoji na UI** (ver seção abaixo).
- **Limiares de dado esparso** (`<5` sem %, `5–15` com alerta, `15+` limpa).
- **Exceção do flip no reduced-motion.**
- **Proibição de treemap.**

**Direção atual: modo Jardim (padrão desde 26/11/2026; ver abaixo).** O trecho a seguir é de antes dele.
**Era aberto para o redesign:** tipografia, escala, densidade, elevação, forma
dos componentes, movimento, personalidade visual. Nada disso está decidido
— não trate o estado atual como referência a preservar.

## Referência por tela

O PrepEnem não tem site de referência. Cada tela ganha a sua pela skill
`montar-referencia`, escolhida pelo Pablo olhando, e registrada aqui com data.

- **Modo Jardim = 26/11/2026** (Pablo: "como se fosse um modo do site tem o pixel
  tem os outros... verde claro e na logo deixa ela mais bonita"). É a chave
  `jardim` do tema de cores (`html[data-jardim]`, `app/jardim.css`): verde claro,
  serifa, pintura na capa, sem pixel. É o **padrão** (login e sem escolha; "deixa como modo padrao").
  Os outros temas continuam com pixel.
  Logo (todos os temas): livro com broto, desenho em `lib/logo.ts`; a logo e o ícone
  da aba seguem a cor do visual (Pablo, 03/12/2026). Tema novo ganha cores lá (teste cobra).
  **Jardim vivo (26-27/11/2026, "perfeito"):** menu, Início, Estudar e Questão iguais à prévia
  (`app/jardim-cena.css`, `lib/jardim/`, `components/visual/jardim/`). No Início do Jardim entram 3 cartões
  de número (feitas, acertos, 7 dias), que repetem o Progresso: vem da prévia aprovada, exceção a "um número,
  um lugar". `.so-jardim` / `.fora-jardim` separam o que é só de um tema. Cartões (capa desenhada),
  Redação (faixa e papel pautado) e Progresso (canteiro de 28 dias; planta floresce com 15 questões no dia)
  entraram em 27/11, a 60 fps. Fora da prévia: Cálculo, Mais, login.

- **Menu, Início e Estudar = opção A de 26/11/2026** (Pablo: "pode o A desse
  jeitnho igualzinho cara"; estilos em `app/moderno.css`, letra Sora, números em
  letra pixel). **Substitui** o "Início no jeito Nubank" (21/10), o "Menu: 6
  itens à vista" e a lista em colunas do quadro de 26/11 (a questão continua a B).
  Menu: trilho flutuante no PC e barra embaixo no celular (Início, Estudar,
  Cartões, Redação, Mais; Cálculo e Progresso no trilho, no "Mais" no celular);
  questão aberta no celular fica sem a barra. Início: capa pixel com "Começar" e
  blocos (O que cai hoje, Meta, Revisão, Leitura, Continuar prova, Semana).
  Estudar: capa com "Continuar", 4 ações, uma aba por matéria, uma linha por
  prova e só a do Continuar destacada. Classe de coluna é `m-col4`: `m-4` é
  margem no Tailwind e entortou os blocos.
- **Estudar e questão = quadro de 26/11/2026** (Pablo: "gostei mais do b e
  resolvendo a questao ficou legal"; artefato W2dDsBP45MBwan8yhFqfmD). Lista:
  uma coluna por matéria, Continuar no topo, "Mais jeitos", "Outras provas" e
  "Apagar provas" abrem no clique. Medido: 7,7 telas no PC viraram 1,4
  (1104 px de 800); celular 17 viraram 4,3. Questão: mapa numerado (só já
  respondidas e a atual: o servidor grava em ordem), riscar, "Revisar depois"
  (fica no navegador) e botões fixos embaixo; o fundo de montanhas fica.

- **Fluidez (Pablo, 21/10/2026):** transição de 0,65 s e `scroll-behavior: smooth`.
- **Desenho de química = mapa mental (opção A, Pablo, 07/10/2026):** átomo de
  verdade (núcleo de bolinhas, camadas com elétrons girando, símbolo embaixo),
  linha do átomo até uma etiqueta "H: massa 1", e a soma numa caixa. Nunca seta
  ou bolinha solta fingindo ser átomo. Exemplo: https://claude.ai/artifact/9tM1oPntj5qQ7owQEpA1rM

## Conteúdo gerado por IA
- **Explicação = o artefato dos peixes (Pablo, 22/10/2026: "perfeito, fala
  para a IA fazer exatamente assim"):** uma tela por passo, nada rola (o desenho
  encolhe em `CaberNaCaixa`), pontinhos, Voltar/Próximo. Nome do passo pequeno
  em teal, o texto em destaque, desenho à direita só quando o CARTÃO tem
  700 px ou mais; mais estreito, embaixo (celular e treino em tela grande, onde o
  cartão divide a tela com a questão: lado a lado ali cortava o desenho, 23/10). Ordem:
  A pergunta (visual `legenda`: a fórmula com o que cada pedaço é) → O que
  acontece → Jeito rápido (quadro) → Por que funciona (vértice SEMPRE pelo
  espelho; derivada derruba o passo) → A resposta → Sua vez (opções de tocar).
  Perguntar à IA: ícone discreto no meio, embaixo, abre por cima do passo.
  Artefato de referência: claude.ai/artifact/BkAg7rxYtof11vRoPMmvWu.

- **Zero emoji** em explicações, feedback ou UI. Hierarquia se faz com
  tipografia (peso, tamanho, cor), não com ícone decorativo.
- **Explicações seguem estrutura baseada em evidência.** Wisniewski/Zierer/
  Hattie (2020): feedback de alta informação tem d=0.99, contra d=0.46 do
  meramente corretivo e d=0.24 do reforço. A ordem importa — começar pelo
  erro explora o efeito de hipercorreção:
  1. O que a questão pedia de fato
  2. Por que a alternativa marcada falha (**começa pelo erro**)
  3. Caminho passo a passo, com o raciocínio explícito
  4. O princípio por trás (feedback de processo, não de resultado)
  5. Como reconhecer uma questão parecida
- **Proibido**: elogio, tom motivacional genérico, "É importante notar",
  parágrafo-preview ("Vamos analisar..."), conclusão vazia que só repete o
  que já foi dito.
- **Testar prompt de explicação contra questões reais** (só leitura no banco):
  `npx tsx --env-file=.env scripts/testar-tutor.ts 3 [Matéria]`. Imprime a
  explicação e mede passos, visual, frase longa, emoji e frase proibida.
- **Questão do ENEM sem texto-base:** 14 estavam assim (ENEM 2021/2023 D1) e
  foram corrigidas em 06/10/2026 com autorização do Pablo
  (`scripts/corrigir-texto-base.ts`, dados em `scripts/data/`). Também tinham
  alternativa com palavra trocada (Q75: "negação" em vez de "conjugação").
  O PDF do INEP usa fonte codificada: extrair texto devolve lixo. A fonte boa
  é a imagem da página em `public/questoes-imagens/<id>.webp`. Gabarito: conferir
  com o `..._GB_impresso_...pdf` oficial. `faltaTextoBase()` continua no
  prompt como rede de segurança.
- **Caminhos únicos da IA (07/10/2026):** questão gerada (treino, simulado,
  banco) só entra pelo `lib/questoes-geradas.ts` (validação estrita +
  resolução por outro modelo; gabarito inválido descarta, nunca vira 'A').
  Resposta repetível vai pelo `lib/cache-ia.ts` (chave = hash do prompt; a
  explicação foi de 10.838 ms para 41 ms). Toda `pedirJson` tem prazo total de
  50 s (a Vercel mata aos 60 s). Molécula usa massa da tabela fixa; ponto
  "raiz/vértice" fora da curva é descartado. Questão errada vira cartão em
  "Meus erros · matéria" (`api/flashcards/do-erro`). Contexto do aluno (erros
  no assunto, Feynman) vai só na conversa, nunca na explicação (quebraria o cache).
  Pelo mesmo motivo, erro da IA que o CÓDIGO consegue consertar vai no
  validador, não no prompt: mudar o prompt zera o cache inteiro (ex.: peça com
  a explicação no termo, `separarTermo`, 21/10/2026).
  **Espaço do prompt (21/10/2026):** a explicação reserva `maxTokens: 4000` e
  a Groq gratuita aceita 8.000 tokens/min, então prompt + questão cabem em
  ~4.000. Regra nova sem corte deu 413 em 4 de 9 questões (modelo reserva, 20
  a 35 s). Saída: o prompt da explicação usa `formatoVisualSem(['cena',
  'fatias'])` (-1.350 caracteres) e o validador barra os dois. Com a fila de
  regras dentro (termo sem parêntese, palavra técnica explicada, só fórmula
  do médio, "você" no seuErro, passo-pergunta responde) ficou 14.110 contra
  14.765 de antes: 0 x 413 em 9 questões, 2 a 8 s. Regra nova: corte antes.
  Medir: o tamanho sai de `promptExplicacao(...).length`.
- **"Não pode falhar" (Pablo, 21/10/2026): o CÓDIGO garante, não o prompt.**
  Primeiro passo sem desenho recebe tabela de reserva (peças termo × o que é,
  ou os passos) em `comAlgumDesenho`; chulo vira palavra limpa ("caga" →
  "solta") e frase com palavrão sai (`semPalavraChula`, também em conceito do
  dia, flashcard gerado e lição; questão gerada com palavrão é descartada;
  "Cu" é o cobre e fica); inglês que escapa vira português (endosperm,
  genotype); 429 espera uma 3ª vez (20 s) dentro do prazo de 50 s. Não dá para
  garantir por código: erro de conteúdo ("núcleo poligênico" no lugar de
  núcleos polares, "espermatozoide" em planta). Esses vão para a fila do prompt.
- **Segunda IA confere antes de guardar (21/10/2026, `lib/tutor/conferir.ts`):**
  gera → o verificador (qwen, outro modelo) lista só erro de CONTEÚDO → se
  achou, gera de novo com os erros no prompt. Falhou ou sem tempo: fica a
  primeira (nunca tela de erro). Prazo único de 55 s. Dentro do cache, chave
  `explicacao-conferida`: cada questão é conferida uma vez. Medir com
  `scripts/medir-conferencia.ts` (o verificador é o juiz: ler os marcados).
  Medido em 50 questões (21/10/2026): 43 geradas, 7 caíram no limite da Groq
  (teste em rajada). Erros reais lidos à mão: 5 de 43 (~12%: "benzina",
  "Conselho de Geografia" sem Nacional, dengue por "tosse", "trocado de
  planta", ciganos "nômades"); 1 alarme falso. A geração nova corrigiu 3 e
  falhou em 2 por cota; por isso o erro agora é TROCADO direto no texto
  (`aplicarCorrecoes`) e só gera de novo o que não achou. "Correta: X" no
  trecho é sobre o gabarito: achou ENEM 2021 Q113 (id cmoudnnu2002auoz9dskgmqnx)
  com C no banco e conta dando D (31,25 L). **Resolvido em 02/11/2026 (Pablo
  autorizou):** o gabarito C estava certo (gabarito oficial `2021_GB_impresso_D2_CD5`);
  o TEXTO no banco é que tinha perdido "80% de conversão" e trazia D = 32 no
  lugar de 64. Lição: conta que não fecha com o gabarito, olhar primeiro a
  página escaneada (`public/questoes-imagens/<id>.webp`), não o gabarito.
  Varredura das 88 questões de resposta numérica (explicação que termina em
  outra alternativa): mais 3 com a EXPLICAÇÃO errada e o gabarito certo
  (2021 Q99, 2022 Q99, 2022 Q153), corrigidas; versão antiga guardada fora do
  git. As 679 de resposta em texto não entram nessa varredura.
- **Deck de livro (Pablo, 15/10/2026, artefato https://claude.ai/artifact/6PoWDVkq5cr9xN4v3EkeBR):**
  matéria "Livros", frente = título curto, verso = 1 ou 2 frases. Frase de
  capítulo (`Flashcard.capitulo`) fica trancada até "Li o capítulo N"
  (`FlashcardDeck.capituloLido`). Primeiro: O Cavalo e Seu Menino
  (`scripts/seed-livro-cavalo.ts`). O campo "digite a frase exata" ficou de fora.
- **Lembrete de leitura (Pablo, 21/10/2026):** cartão no canto ao entrar no
  site (`components/lembrete-leitura.tsx`), livros em `data/leituras.ts`.
  Página muda no − e + (fica no navegador); fechado, só volta na próxima visita.
  Plano dele: blocos de 5 páginas, começando com 4 e subindo 1 por dia.
- **Flashcards seguem o princípio da informação mínima do SuperMemo**: um
  fato por card, resposta o mais curta possível, sem enumeração longa
  (quebre em cards separados ou use cloze). Ver [[flashcard-pattern]].

## Redação

As decisões de Redação (correção, trios, treino por partes, coringas, Me ajuda) estão em
`redacao.md`, nesta pasta. **Leia esse arquivo antes de mexer em qualquer coisa de Redação.**
Em uma linha: a IA levanta evidência e o código dá a nota; flashcards e redações-modelo
usam só o Trio 1 (Drummond + Pacto, Rui Barbosa, Dom Hélder).

## Trilha de Cálculo

As decisões da Trilha de Cálculo (lições escritas à mão, cena antes da fórmula, sem múltipla
escolha, nível acima) estão em `calculo.md`, nesta pasta. **Leia antes de mexer em Cálculo.**

## Visualização de dados

- **Dado esparso é ruído, não informação.** Numa amostra binária pequena,
  uma resposta a mais muda a taxa em 20-33 pontos:
  - `< 5` questões: **não mostra %** — mostra "poucos dados"
  - `5–15`: mostra a % **com indicador de baixa confiança**
  - `15+`: mostra a % limpa
  - Em todos os casos, **o n fica visível** ("73% · 15 questões", nunca o
    número solto). Implementado em `TaxaAcerto` (`app/progresso/page.tsx`).
- **Sem treemap** para comparar desempenho entre matérias/subtemas. Área
  visual não permite comparação precisa entre categorias (Nielsen Norman
  Group) — e comparar taxa de acerto é exatamente esse caso de uso.

## Animação

- `prefers-reduced-motion` é respeitado, **exceto no flip do flashcard** —
  ali a rotação comunica o estado (a carta virou, o conteúdo mudou), não é
  decoração. Sob reduced-motion o flip fica mais curto e sem bounce
  (`{ duration: 0.25, ease: 'easeOut' }`), mas continua visível.
- **Partículas de fundo e parallax respeitam sempre** — esses são
  decorativos e são exatamente o tipo de movimento que a diretriz mira.
- **Fundo da serra em pixel REMOVIDO (30/11/2026):** `MundoPixel`, `.mundo-veu` e o
  CSS `.mundo-pixel`/`.mp-*` já não existiam em tela nenhuma e saíram do código. Os
  trechos abaixo sobre o fundo (dia e noite, véu, vento nas árvores) são histórico.
- **Mundo pixel (Pablo, 12/11/2026, votos 1B 2A 3A 4A na prévia
  https://claude.ai/artifact/QVn75VnVMV9JmptgX1pJXG; gosto na skill global
  `design-do-pablo`):** Início com anéis e luz atrás do bloco (`AnelInicio`);
  prova com a serra em pixel no fundo e o dia e a noite passando (`MundoPixel`,
  ciclo de 6 min), questão num `.px-cartao`, botões "Mundo animado" e "Tela
  cheia" (esconde o menu, `html[data-imersivo]`); alternativa afunda 4 px com
  borda de pixel e faíscas (`.px-alt`); acerto/erro abre anéis (`.px-anel`);
  fim da prova é a casinha acesa (`CenaFim`). Desenho em canvas UMA vez
  (`lib/pixel/desenho.ts`), movimento só CSS. **Exceção ao "respeitam sempre":**
  ele pediu "bastante animação" e, no mesmo dia, "deixa como padrão do site; quem
  quiser muda nas configurações". O mundo nasce ANIMADO mesmo com reduzir
  movimento no sistema; desliga em Perfil > "Mundo pixel animado"
  (`useMundoAnimado`, guardado no navegador). Não há botão disso na prova. A seleção da alternativa anima sempre (0,25 s),
  como o flip. As regras animadas levam `!important` porque a regra geral do
  reduced-motion também leva; o mesmo faltava na aula em desenho (água parada no
  PC dele) e foi corrigido no mesmo dia. Letra da alternativa em sans: sozinho,
  o "A" da Jersey 10 parece "Â".
  **Site inteiro (mesmo dia, "literalmente tudo"):** o `AppLayout` põe o
  `MundoPixel` no fundo de toda tela, com um véu `.mundo-veu` da cor da página a
  84% por cima (texto cinza segue AA mesmo sobre o pinheiro mais escuro; a 78%
  dava 4,1:1). Substituiu as partículas. A prova aberta tem o mundo dela, forte,
  sem véu. **Cartão da questão translúcido (13/11/2026, "transparente para ver o
  fundo, mas que dê para ler"):** `.px-cartao` a 75% e `.px-alt` a 70%, SEM
  backdrop-filter (desfoque sobre fundo animado repinta todo quadro); o cinza dentro
  do cartão fica mais forte para manter AA sobre o pior pixel do fundo
  (`scripts/contraste-cartao.py`). Medido no build: prova parada 99 ms de composição
  em 3 s, marcar alternativa 35 a 47 ms com CPU 4× mais lenta.
  **Letras em pixel (mesmo dia, "até as letras e as palavras"):** com
  `html[data-letra-pixel]` (padrão; desliga em Perfil > "Letras em pixel",
  `useLetraPixel`) só palavra curta vira pixel: títulos (h1-h3) em Jersey 10,
  botões, menu e rótulos em Jersey 15 (size-adjust 125%), sem negrito inventado
  (`font-synthesis: none`). Frase, enunciado, alternativa e cartão ficam na letra
  normal: com pixel em tudo ele "não estava conseguindo ler" (print de /provas,
  mesmo dia). Pixelify Sans foi testada e caiu: "C" vira "O" e "5" vira "8" em
  negrito ("15%" lia "18%"). **Flip em CSS** (`.cartao-flip`, 0,45 s nos dois
  modos), não em framer: roda no compositor e não trava ao virar.
  **Mais vivo (Pablo, 14/11/2026: "deixa mais animado tudo, as árvores, coloca até
  personagens dependendo da questão"):** pinheiros com vento em rajadas (camadas
  `mp-vento` só com as árvores entortadas, `arvoresAoVento`); personagem da matéria em pé
  EM CIMA do cartão da prova (do lado não cabe: ~45 px na tela dele), anda, pisca, pula no
  acerto e coça a cabeça no erro (`components/pixel/personagem.tsx`, folha de 4 quadros em
  `lib/pixel/personagem.ts`). Desenho da aula: brilhos piscando. **Sem interação de
  mouse** (luz no cursor, faíscas, onda de luz): ele testou e disse "não gostei" (14/11).
  Vento: ele pediu as árvores "sempre se movimentando" (14/11), então é contínuo, mesmo
  custando mais (medido: rajada +31%, contínuo +85% de composição parada, sem tarefa longa).
  Jaleco branco sumia no fundo claro: roupa de cena nunca da cor da lousa; braço com contorno.
  **Cena da situação da questão (Pablo, 14/11/2026: "personagem no sentido de: se a
  questão fala de um menino puxando uma corda, desenha o menino, pixelado, se mexendo,
  bem fluido"):** desenho em pixel da HISTÓRIA do enunciado, embaixo dele, na tela da
  questão. Kit em `components/visual/cenas-questoes.tsx` (pessoa que respira e pisca,
  chama de 3 quadros, bolhas e gotas andando 1 pixel por passo); mapa questão → cena em
  `data/revisao-final/cenas-das-questoes.json`. Feito: as 8 de Química Orgânica da prova
  por conteúdo; as outras esperam ele aprovar o jeito.
- **Flashcard é a opção A, escolhida pelo Pablo em 05/10/2026** (entre A "flip
  firme" e B "revelar embaixo, pergunta fica na tela"): flip 3D de 0,42 s sem
  mola, pilha atrás, saída para o lado da resposta, Espaço vira e 1/2 respondem.
- Detalhes de implementação e padrões em uso: [[animation-system]].

## Taxonomia de temas

- Temas usam **nomes de conteúdo reconhecíveis** pelo estudante
  ("Estequiometria", "Geometria Analítica"), não jargão de competência da
  matriz do INEP.
- **Categorias temáticas foram rejeitadas** ("Esporte e Sociedade", "Temas
  Culturais e Sociais"). Essas são categorias de *tema de prova*, não de
  conteúdo disciplinar — a questão vai para o tema de conteúdo mais próximo,
  senão a navegação por tema deixa de servir ao propósito (achar o que
  estudar).
- Taxonomia em `lib/tema-taxonomy.ts`; o campo `subtema` original fica
  intacto no banco, `tema` é populado a partir dele.

## Infraestrutura

- **Neon é o mesmo banco de dev e de produção.** Não há banco separado.
  Qualquer script que escreve, escreve em produção — descoberto quando o
  script de geração de imagens atualizou produção antes do deploy. Ver
  [[prisma-neon-safety]] para o checklist antes de escrever.
- **AWS não será configurada.** As credenciais eram do bucket da Abacus (não
  do usuário) e o bucket já responde 403. Upload de PDF degrada com mensagem
  clara (`lib/aws-client.ts`, 503) em vez de estourar 500. As questões com
  imagem usam `public/questoes-imagens/` pré-renderizado e o `pdf-proxy`
  busca do INEP — nenhum dos dois depende de S3.
- **Login e cadastro não esperam a sessão** (`components/app-layout.tsx`):
  esperar `/api/auth/session` acordava o Neon e deixava 6,7 s de círculo antes
  do formulário (06/10/2026). A conta é reconferida no banco a cada 30 min
  (`SESSION_REVALIDATE_INTERVAL_MS`), não a cada minuto. A primeira consulta
  com o Neon dormindo leva ~3 s (medido no ar); as seguintes, ~0,5 s.
- **`AUTH_TRUST_HOST` não é necessário.** É conceito do Auth.js v5; este
  projeto usa NextAuth v4, onde a variável não tem efeito.
- **Validar em produção depois do push, nunca só local.** Já houve caso de
  bug reportado em produção que não reproduzia local — porque produção
  rodava código de antes do push. Ver [[vercel-deploy-checklist]].
