## Treino

- **Prova rápida (Pablo, 21/10/2026, dia de cabeça cansada):** fica DENTRO do
  Simulado, num painel que minimiza pela setinha (lembra no navegador), não é
  tela nova. 3-2-1 → 10 questões médias, sem cronômetro: Português 3,
  Matemática 3, Biologia 3, Química 1 (`MISTURA_PROVA_RAPIDA`; o generate
  aceita `mistura`). As questões são montadas durante a contagem.
- **Flashcards antes moram em Provas (Pablo, 22/10/2026):** saíram da prova
  rápida. Em Criar prova, "Flashcards antes: Sem · 5 · 10 · 15" (os do dia);
  vão por `?cartoes=N` e aparecem só antes da 1ª questão.
- **Aquecimento antes da prova (Pablo, 04/11/2026: "como na piscina, primeiro
  aquecer o corpo"):** toda prova Médio, Difícil ou ENEM de Nova prova começa
  com mais fáceis das mesmas matérias, A MAIS (1 a cada 4, mínimo 3; fácil
  antes de médio; nunca real), `lib/aquecimento.ts`. Prova pronta feita à mão
  ganha o aquecimento dela, do conteúdo de cada questão (modelo: 31 fáceis com
  explicação pronta em `data/revisao-final/aquecimento.json`; a prova que as
  usava foi apagada a pedido dele em 10/11/2026, as questões ficam no banco).
- **Provas do dia 2 (Pablo, 10/11/2026):** "Dia 2 · 1 Fácil", "2 Médio",
  "3 Difícil" (escritas à mão) e "4 ENEM real", 40 cada, só os 22 conteúdos que
  mais caem, explicação pronta. A Fácil é o aquecimento das outras. Molde, cotas
  e os tropeços do aluno-do-zero em `data/revisao-final/dia-2/LEIA-ME.md`;
  conferência em `provas-dia-2.test.ts` (inclui texto que o validador cortaria
  calado); gravar com `scripts/criar-provas-dia-2.ts`.
  **Estudar pela questão (Pablo, 11/11/2026):** em toda questão dos 22 conteúdos,
  "Não sei isso: ver a aula" abre a aula de 5 frases e depois o mesmo conteúdo
  no Médio, Difícil e ENEM (`components/simulado/aula-do-tema.tsx`, dados de
  `scripts/gerar-aulas-dia-2.cjs`). Zero IA; exemplo que já está numa prova fica fora.
  **Aula começa pelo desenho (Pablo, 11/11/2026: "preciso de uma imagem"; aprovou a
  mangueira):** 3 telas antes das frases: Em desenho (analogia + o que é o quê), Por que
  faz sentido (+ conta com números que não estão nas provas) e Direta ou inversa
  ("fica mais fácil de entender a lógica"; ex.: mais aperto, menos água). Fonte única
  `lib/aulas-desenho-dados.js`; prévia gerada por `scripts/gerar-aulas-em-desenho.mjs`.
  O movimento do desenho continua com "reduzir movimento", só mais lento (explica, como o flip).
  **Desde 09/12/2026 (regra 59):** explicação NOVA de questão é papel parado; isto vale só para os desenhos antigos.
  **Aula de CADA questão (Pablo, mesmo dia: "cada exercício tem uma aula diferente"):**
  conceito em desenho (do tema) → a explicação pronta DESTA questão, passo a passo, sem
  "A resposta" → "Tentar responder"; o resto do conteúdo fica atrás de "Mais do
  conteúdo". Só explicação pronta (`soPronta`, a rota nunca chama a IA); 160 de 160 têm.
  As 40 reais estão no banco com `tema` vazio: `temaDaQuestao` acha pelo id nos JSON.
- **Provas do dia 2 por conteúdo (Pablo, 12/11/2026: "começa com uma fácil de
  velocidade média, depois média, difícil, ENEM; aí vai para o próximo
  conteúdo"):** 5 provas "Dia 2 por conteúdo · Física/Química/Biologia/
  Matemática 1/Matemática 2" (24, 28, 28, 44, 36), nível `escada` ("Do fácil ao
  ENEM" na lista). As MESMAS 160 questões das 4 por nível, que continuam lá; em
  cada conteúdo, Fácil → Médio → Difícil → ENEM e repete
  (`scripts/criar-provas-dia-2-por-conteudo.ts`). Cada aula abre com uma
  "Palavra-chave" de memória (QUE MACETE, FAMA, VÊ LÁ FORA...), como o
  coringa da redação, nos `docs/revisao-final/dia-2/*.js`.
  Em 14/11 ele entrou na "Dia 2 · 1 Fácil" achando que era a escada: as
  `escada` agora vêm num grupo próprio no topo de Estudar (`lib/provas-grupos.ts`).
  **Aula em desenho em pixel (14/11/2026: "nem todos os desenhos estão em arte de pixel"):**
  o SVG é desenhado pequeno num canvas e ampliado com pixel quadrado; rótulos nítidos por
  cima (`components/visual/desenho-pixel.tsx`). Filtro SVG (feTile) apagava tudo no Chrome
  sem placa de vídeo. Ainda vetor: `molecula`, `processo` e `grafico` da explicação.
- **Equação no quadro (Pablo, 18/11/2026: "a equação montada em quadro, não só texto; e explicar melhor o que é cada letra"):**
  na aula do robô, a tela "A equação em letras" mostra a equação num quadro branco (`components/visual/equacao-quadro.tsx`,
  visual `equacao`), cada letra numa cor, a leitura em palavras embaixo e uma linha "letra = o que ela é" com frase
  completa ("quantos reais vale cada pedaço", nunca "valor de 1 parte"). Saiu a tabela "As letras" e a equação não
  se repete no texto. Gerado por `equacao_no_quadro()` em `montar.py` (leitura = o último parêntese com palavras).
  Junto: o botão "Não sei isso: ver a aula" aparece também em tema sem aula escrita, quando a questão tem a aula do robô.
- **Fórmula nunca cai do céu (Pablo, 12/11/2026, questão da mangueira: "não sei
  de onde saiu esse t ao quadrado"):** explicação escrita à mão não usa fórmula que
  a aula não ensinou sem mostrar de onde ela vem em conta de 4 operações (queda:
  velocidade média 5 × t vezes o tempo = 5 × t × t; subida: (v ÷ 2) × (v ÷ 10)).
  Potência ("t²") se escreve também como "t × t, o tempo vezes ele mesmo". Varridas
  as provas do dia 2 em 12/11: 2 casos (mangueira e balanço), corrigidos no banco.
- **Número antes de letra (Pablo, 12/11/2026, mangueira: "por que colocou o 10
  ali?"):** conta com letra (10 × t) ou regra ("a média é a metade", "distância =
  velocidade × tempo") só DEPOIS da mesma conta com números (1 s, 2 s) e um caso
  do dia a dia (carro a 60 km/h por 2 h). Tabela "segundo a segundo" cuja última
  linha é a letra. O `aluno-do-zero` procura isso (tropeço 7).
- **Antes da questão (Pablo, 12/11/2026: "ela ensinava usando velocidade média, que
  eu não tinha estudado; coloca os exercícios antes"):** conteúdo que a questão cobra
  e a aula do TEMA não ensina vira aula curta + 2 exercícios ANTES da explicação, na
  aula "Não sei isso" (`data/revisao-final/antes-da-questao.json`, `lib/antes-da-questao.ts`).
  Varridas as 240 questões em 13/11 (`scripts/jornada-aula-questoes.py` + `aluno-do-zero`;
  achados em `docs/revisao-final/varredura-conteudo-nao-estudado.md`): 11 aulas "Antes"
  em 30 questões; o resto consertado no texto (palavra explicada na hora, número antes
  da letra). Material novo: rodar a mesma varredura antes de entregar.
  **Sem exercício no meio (Pablo, 14/11/2026: "não precisa colocar questão no meio para ver
  se entendeu, só coloca a explicação"):** a aula "Antes" mostra só a explicação; os 2
  exercícios ficam no JSON, fora da tela. Isômeros (F-P-C) entrou como aula "Antes".
  **Curta e sem rolar (Pablo, 14/11/2026: "não gosto de rolar telas, lembra disso"; "não
  quero explicações muito grandes"):** o jeito que funcionou é uma conta por linha (passo dos
  isômeros). Sem analogia de LEGO ("pode tirar o negócio de lego"). Tabela que repete o
  texto sai. **"Os dados" primeiro (mesmo dia: "gostei desse negócio de coletar dados"):**
  na aula da questão, o passo A pergunta (tabela dos dados) vem logo depois dos desenhos.
  Sem brilhinhos no desenho da aula ("tira esse brilhinho"); a água ferve e o termômetro
  sobe e desce no desenho de Termodinâmica. O boneco de cima do cartão é um mini astronauta.
  **Jeito rápido = o macete (Pablo, 14/11/2026: "vê se essas soluções são o jeito mais
  rápido... isso é muito, muito importante"):** o passo Jeito rápido é o caminho mais curto
  de prova; toda divisão diz o que conta ("quantos 60 cabem em 120? 1 litro dá 60, 2 dão
  120"). Achado na mistura de águas: o atalho estava escondido no Por que funciona. Varredura
  por regex: 25 nas provas do dia 2 e 76 no banco ENEM com divisão sem sentido dito.
  **Macete curinga por conteúdo (mesmo dia: "um jeito curinga que serve para a maioria
  das ocasiões... até o nível ENEM"):** campo `macete` em `aulas.json` (nome, regra, até 4
  passos, exemplo), tela própria na aula da questão logo depois de "Os dados", e no lugar da
  Palavra-chave em "Aula do conteúdo". (VENCIDO nas provas novas desde 17/11: sem macete nem Jeito rápido.) Nas antigas, todo Jeito rápido começa por "Macete de <conteúdo>:"
  e aplica o mesmo macete (teste `data/revisao-final/macetes.test.ts`). Feito: Química (5
  macetes, 28 questões), Física (5, 24), Biologia (6, 28) e Matemática (6, 80): as 160 das provas. Falta o banco ENEM.
- **Passo em linhas (Pablo, 12/11/2026, foto do "Jeito rápido" da mangueira: "deixa
  o texto mais organizado e entendível"):** texto de passo acima de 200 letras vai
  em linhas separadas por `\n` (uma ideia por linha, até 170 letras cada); "A
  resposta" = "Letra X" + uma linha por alternativa errada. Cada figura mostra a
  conta DO SEU passo (a mangueira virou 3 telas: tempo, velocidade, altura). A tela
  (`TelaPasso`) desenha cada linha separada e o validador guarda o `\n`.
  Conferidor: `python3 scripts/conferir-passos-em-linhas.py` (números iguais ao commit).
- **Questão de reforço (Pablo, 12/11/2026: "se eu errar, a próxima é para ver se
  entendi o erro"):** errou na prova, o botão vira "Tentar uma parecida" e vem uma
  questão guardada do MESMO conteúdo (`app/api/provas/reforco`, origem "Reforço do
  dia 2", ids `d2-reforco-*`), com a figura em pixel do caso na tela da questão (sem
  a conta). Não conta na nota nem grava resposta; as já vistas ficam no navegador
  para a próxima vez trazer outra. Rótulo "Reforço · estilo ENEM", nunca "ENEM real".
  Errou o reforço também: segue a prova. Conteúdo em
  `data/revisao-final/dia-2/reforco-*.json` (mesma conferência das provas), gravado
  por `scripts/criar-reforco-dia-2.ts`. Feito (12/11/2026): 80 questões, 20 por
  área (Física, Química, Biologia, Matemática), 3 ou 4 por conteúdo, cada uma com
  figura em pixel própria do tema (`components/visual/figuras-areas.tsx`).
- **Escadas por conteúdo (Pablo, 17/11/2026: "só as provas que eu vou usar"; "conteúdo
  de base antes"):** uma prova por conteúdo, Fácil → Médio → Difícil → ENEM → ITA, 2 de
  cada (`lib/prova-da-escada.ts`, `scripts/criar-provas-escada.ts`). Ordem e "Precisa antes"
  em `data/escadas.ts` (fonte única, também do cronograma). Estudar agrupa por matéria
  (`lib/provas-grupos.ts`); as 15 provas antigas (por nível, por conteúdo do dia 2, amostras)
  ficaram `arquivada` (não apagadas). Questão sem tema ganha tema pelo subtema
  (`lib/tema-pelo-subtema.ts`). **Cronograma:** as 5 matérias (Física, Matemática, Português,
  Biologia, Química) todo dia, sexta segue simulado; o dia avança o degrau da escada.
- **Prova responde na hora (22/10/2026):** o acerto é conferido no navegador
  (a letra certa já vem com a questão) e a resposta é gravada por trás, com
  3 tentativas; "Próxima" avança sem recarregar a prova. Antes: 1,5 s para ver
  certo/errado e a questão anterior voltava sem resposta enquanto carregava.
  O lembrete de leitura não aparece em Provas, Simulado e Treino (cobria o
  Confirmar).

- **Treino do dia (Pablo, 06/10/2026):** 10 questões de cada matéria do dia:
  as do cronograma, depois Português e Matemática (`cotasDoDia`; era 20 e ele
  baixou para 10 no mesmo dia);
  uma matéria por vez, cada uma na escada com cota proporcional (em 10: 2
  fáceis, 3 médias, 2 difíceis, 3 ENEM; desde 03/11/2026). Retoma só treino aberto HOJE, e nunca a sessão do
  simulado (as duas ficam em `TrainingSession`; filtrar `mode`).
- **Conceitos antes do treino, um por vez (Pablo, 07/10/2026):** abrem sozinhos,
  em ordem, com Continuar (`components/treino/conceitos-do-dia.tsx`). Por
  assunto: o que precisa saber ANTES (pré-requisito, `antes`) → o que o assunto
  É, sigla por extenso (`oQueE`: "não me falou o que é MRU") → passos → regra e
  ENEM. Química de átomo e massa usa o desenho `molecula`.
- **Início (06/10/2026, forma nova em 21/10/2026):** sem saudação e sem
  banner; o bloco de cor É o cronograma de hoje (ver "Telas enxutas").
- **Conteúdo atrasado vira o de hoje (Pablo, 15/10/2026):** o dia do
  cronograma só avança com o treino TERMINADO (`concluido`) ou o simulado
  enviado. "Pular este dia" saiu e o `pulado` antigo conta como pendente. O
  rótulo diz o dia de verdade: "Quinta-feira · conteúdo de segunda".
- **Treino é escada, decidida pelo Pablo em 05/10/2026:** resumo do conteúdo
  do dia → questões fáceis → médias → ENEM real por último. Só matérias
  do cronograma do dia. A etapa sai da ORIGEM (`lib/treino-etapas.ts`), não de
  `dificuldade`: as reais do ENEM estão cadastradas como fácil/médio e são as
  mais difíceis da sessão.
- **4 níveis (Pablo, 03/11/2026):** Fácil (pergunta curta "O que é X?"),
  Médio (texto um pouco maior), Difícil (texto longo no jeito do ENEM, NÃO
  real), ENEM (só real: `anoProva` ou origem "ENEM 2022 ..."). Real nunca
  aparece como Fácil, Médio ou Difícil; `modelo_enem` e "ENEM adaptado" não
  são reais (viram Difícil e Médio). Vale no treino, no banco, no simulado e
  em Criar prova (`etapaDaQuestao`).
- **Degraus:** para até 2 questões do ENEM do assunto do dia (assunto no
  subtema/tema, não no enunciado), a IA gera 2 fáceis + 2 médias + 1 difícil (desde 03/11/2026) que
  quebram a questão em peças; ficam no banco com `ancoraId` e a questão do
  ENEM vem logo depois delas. Sem âncora ou sem IA, cai na escada do banco.
- **Explicação e dúvida (05/10/2026):** a IA descreve o desenho em JSON e o
  app desenha (`lib/visual/especificacao.ts`) — gerador de imagem erra eixo e
  número, então nunca imagem gerada para matemática. Desenho antes do texto,
  um passo por vez, a fórmula sai do raciocínio (concreto → desenho →
  símbolo), pergunta de recuperação no fim. Na conversa o tutor não entrega a
  resposta de cara (Bastani et al. 2025: IA que entrega piora o aprendizado),
  corrige sem concordar para agradar e muda de ângulo em vez de repetir.
  Regras e fontes no topo de `lib/tutor/prompts.ts`.
- **Explicação curta e processo desenhado (06/10/2026):** a "ideia" da
  explicação tem 1 ou 2 frases práticas ("A planta precisa de energia.
  Carboidrato é energia."), 2 a 4 passos opcionais. Processo (fotossíntese,
  respiração, digestão) vira o desenho `processo`, animado; processo forçado
  (etapa sem nada entrando nem saindo) é descartado pelo validador. O texto
  antigo das questões importadas (com emoji) fica atrás de "Ver texto completo",
  sem emoji (`lib/explicacao-antiga.ts`).
- **Conceito com nome vira peça com exemplo (Pablo, 18/10/2026: "não sei o
  que é queda livre, me dá um exemplo"):** errou, a explicação abre com o
  conceito central (o que é + exemplo do dia a dia) nas peças; a "ideia" nunca
  é só fórmula e aponta a pegadinha (velocidade para o lado não muda o tempo
  de queda); "seu erro" é a conta com os números do enunciado que dá
  exatamente a alternativa marcada. Testado em 3 questões: antes, o erro
  inventava "√8 ≈ 2,8 arredondado para 2".
- **Aluno do zero (18/10/2026):** o texto gerado é lido pelo agente
  `aluno-do-zero` (só sabe as quatro operações) sobre a jornada de
  `scripts/jornada-do-aluno.mts`. Primeira leitura: ~25 tropeços em palavra ou
  símbolo nunca explicado e 3 de 7 "seu erro" com conta falsa. Daí a regra
  `PALAVRA_NOVA` (símbolo e termo explicados entre parênteses na 1ª vez, conta
  que muda de lado dita em palavras, tudo em português), usada na explicação,
  no conceito e na lição; e o validador que descarta "seu erro" com chute
  ("provavelmente", "arredondado") ou fórmula sem `$`.
- **A IA pede cena (06/10/2026):** questão sobre algo que muda no tempo abre
  com uma `cena`. Medido com 3 questões de Física: antes, só "transformação";
  depois, a queda dos corpos chega com duas bolas caindo. O validador conserta
  o que a IA erra sempre: nome de função vira letra, objeto inventado vira
  bola (nome no rótulo), relógio de queda é cortado no chão. A IA copia o
  EXEMPLO do formato mais do que a regra: para mudar o comportamento, mude o
  exemplo.
- **Exemplo resolvido e nível acima (05/10/2026, pedido do Pablo):** as 3
  primeiras questões de cada matéria (eram 5; 3 desde 07/10/2026) no treino do dia chegam resolvidas
  (gabarito marcado, explicação e tutor abertos) — nunca a do ENEM nem a de
  nível acima (`ehExemploResolvido` em `lib/treino-etapas.ts`). Cada bloco de
  âncora fecha com 1 questão "Nível acima" gerada por IA no estilo
  Fuvest/Unicamp (+ ITA/IME nas exatas), original, autossuficiente, só
  programa do médio, conferida pelo verificador. A gerada nunca se apresenta
  como real.
- **Treino em duas colunas (Pablo, 15/10/2026, artefato
  https://claude.ai/artifact/15stmsNn2K6a3xQEzfwLaj, "A com o quadro do B"):**
  na tela grande (`lg`) a questão fica na esquerda com os botões embaixo, a
  resolução na direita, e a página não rola: só a coluna da direita. A
  explicação mostra UM passo por vez (Próximo / Passo anterior, sem empilhar)
  e o "Não entendeu? Pergunte aqui" fica preso embaixo da coluna. No celular,
  uma coluna só, na ordem de antes. **A direita não rola** (Pablo, mesmo dia):
  o que é sobre a resposta dele (Correto/Incorreto, onde errou, glossário,
  Feynman) vai para a esquerda (`lateral`, portal), o "01 de 41" grande vira
  linha pequena e a conversa rola só dentro dela. Medido: cabe em 1920×1030;
  em 1366×768 passa um pouco quando o passo tem `cena`.
- **Exemplo resolvido sem escolha (Pablo, 07/10/2026):** só a alternativa certa
  aparece, já marcada; a resolução vem ao lado (embaixo no celular). Conta = visual `quadro`
  (abaixo); `transformacao` só deduz fórmula. Questão de uma palavra (acento, sílaba)
  = visual `palavra`, 1 passo só. Questão simples tem resposta pequena.
- **Quadro de escola em toda conta (Pablo, 08/10/2026, foto do quadro do
  Ferretto: "exatamente desse jeito"):** visual `quadro`
  (`components/visual/quadro-escola.tsx`): quadro branco também no escuro,
  dados da questão à esquerda, fórmula geral, o que cada letra é, "troca as
  letras pelos números" com seta laranja, resultado em verde e 1 frase do que
  ele quer dizer. Antes dele, o passo "De onde vem" com números redondos. TODA
  questão tem visual no 1º passo, de qualquer matéria. A conversa com a IA fica
  aberta desde o 1º passo (o "Não entendi" mandava a pergunta para uma conversa
  escondida até o último passo).
- **Forma do quadro = a da prévia (Pablo, 15/10/2026, print do artefato:
  "assim que eu quero"):** `quadro` compacto e inteiro de uma vez, sem
  rótulos, legenda, nota nem botões (a caneta não escreve bloco a bloco). O
  quadro das deduções do Cálculo (`Quadro`, de `transformacao`) também é
  branco, com "Continuar" e os botões fora dele. Conversão de unidade em
  qualquer campo da explicação: o atalho (÷ 3,6), nunca × 1000 ÷ 3600.
  Quadro só com número nos dados (o validador descarta o sem número, que era
  a fórmula três vezes); questão sem número abre com tabela do efeito
  (velocidade 2× → energia 4×). Palavra solta na fórmula vira `\text{}`
  (`palavrasComoTexto`: "massadocorpo"). "De onde vem" sem integral ou derivada.
  Regra de prompt não basta: o CÓDIGO barra (15/10/2026). `semCifrao` tira o
  `$` que a IA põe no quadro; `temCalculo` derruba passo com integral/derivada
  na questão e no resumo; `comCache` revalida o que sai do cache (senão a
  explicação errada fica 30 dias). Erro novo da IA = regra no validador + teste.
- **Quadro primeiro, sem cena na questão (Pablo, 15/10/2026: "o quadro branco
  e a fórmula", depois de ver o carro com gráfico no lugar):** na explicação
  da questão, conta abre com o `quadro` no 1º passo e a `cena` não entra (ela
  fica nas lições de Cálculo). Nos conceitos do dia, o passo da fórmula também
  é `quadro`, e o texto ao lado EXPLICA o desenho, nunca o descreve. Conceitos
  do dia em duas colunas na tela grande (texto à esquerda, desenho à direita).
  Resumo: no máximo 4 assuntos e teto de tokens pelo tamanho do prompt (a Groq
  gratuita recusa acima de 8.000/min; o prompt já tem ~3.600).
- **"Como você fez?" na conversa (Pablo, 15/10/2026: "multiplicar por 1000 não
  dá"):** atalho de cabeça primeiro (km/h ÷ 3,6; vírgula 3 casas) e sempre um
  visual mostrando o atalho. Só a regra não mudou nada em 3 testes; o EXEMPLO
  no prompt mudou os 3 (`scripts/testar-conversa.ts`).
- **Vestibular real, a última do dia (06/10/2026):** 48 questões reais (ITA
  2025, IME 2024, Fuvest 2024/25, Unicamp 2024, Unesp 2025) em
  `data/vestibular`, gravadas com `nivel: 'vestibular'` e `anoProva` vazio
  (`anoProva` marca prova do ENEM). Cada gabarito conferido contra o oficial
  e por resolução própria; o teste guarda uma segunda cópia dos gabaritos.
  Resolução "Resolva comigo": passos de clicar, conta escrita como caneta.
  Gabarito de cursinho resumido por IA veio errado: só fonte oficial.
  Questão nova: `scripts/seed-vestibular.ts` (só cria/atualiza as próprias).
- **Simulado semanal (06/10/2026):** uma matéria, 10, 15 ou 20 questões,
  3 min por questão; sorteadas mas em ordem fácil → média → ENEM
  (`ordenarPorEtapa`). O de 45 a 180 questões saiu.
- "Começar do zero" no treino monta sessão nova; antes só restaurava a mesma.
  Chamava "Recomeçar" e o Pablo apertou achando que voltava de onde parou
  (15/10/2026): o nome diz que sai de onde está. Voltar é automático.
- **Conceito antes do assunto novo (Pablo, 15/10/2026: resistor "sem
  revisar conceito"):** a Revisão de Conceitos cobre só até 4 assuntos do
  cronograma; o treino completa com outros. Na 1ª questão de assunto não
  coberto, o conceito dele vem antes (`lib/conceito-antes.ts`), já buscado
  durante a questão anterior. Falhou a IA, a questão segue sem cartão.
- Sessão aberta só é retomada se for do mesmo dia (horário de Brasília) e não
  for simulado — a de outro dia foi montada para outro dia do cronograma.
- **Flashcards do dia (06/10/2026):** o fim do treino leva a `/flashcards/dia`,
  deck virtual com 10 cartões de cada matéria do treino (errados primeiro,
  depois o assunto do dia; dominados e já respondidos hoje ficam fora).
  Escolha em `lib/flashcards-dia.ts`; o deck não tem modo nem botão de editar.
