## Telas enxutas (06/10/2026, pedido do Pablo: menos coisa num lugar só)

- **Telas novas entram no "Mais"**, a não ser que sejam estudo diário.
  **Treino = Provas (Pablo, 02/11/2026: "tem a mesma função e é até melhor,
  inclui flashcards antes"):** o item Treino do menu e o atalho do Início
  abrem `/provas`, e Provas saiu do "Mais". O treino do dia (`/treino`) fica
  só pelo "Começar" do Início, porque é ele que faz o cronograma andar; o item
  Treino fica aceso nas duas rotas.
  **Passeio do iniciante (02/11/2026):** Vestibular saiu do menu (tela toda
  "Em construção"; as 48 questões reais seguem no treino do dia). Na Redação,
  "Treino por partes" é o cartão grande do topo ("Primeira vez? Comece aqui")
  e a lista de temas virou "Ou escreva a redação inteira". O lembrete de
  leitura aparece só na 1ª tela da visita e some ao trocar de tela (cobria o
  conteúdo em 8 telas); entrou pelo Início, não aparece. Banco mostra o
  enunciado com `MathText` (aparecia `$\log_2$` cru). "Recomeçar" do Treino
  por partes virou "Começar do zero", o nome que já valia no treino.
  **Treino é o lugar único de escolher como treinar (opção B, mesmo dia):**
  eram 6 portas para questões. O topo de `/provas` tem 3 cartões
  (`components/treino/caminhos-do-treino.tsx`): Nova prova (o principal),
  Prova rápida ou simulado (`/simulado`) e Refazer meus erros
  (`/caderno-erros`). Desde 09/11/2026 são 4: "Revisão do dia 2" abre a
  página pronta `public/revisao/dia-2.html` (cópia de `docs/revisao-final/`,
  conferida por `data/revisao-final/cartoes-dia-2.test.ts`). Motivo medido: em
  14 dias o site teve 14 questões respondidas, porque a revisão só existia por link. Simulado e Caderno de Erros saíram do "Mais" e acendem
  o item Treino. A faixa de números das provas saiu (os números ficam em
  Progresso). Ficam fora do Treino só o "Começar" e as Revisões do Início
  (o dia do cronograma) e o Banco de Questões no "Mais".
  2º passeio (conta nova simulada): nome da prova é opcional (vazio vira
  "Matemática e Física", `nomeAutomatico`); Simulado e Criar prova oferecem
  só matérias com questão (`MATERIAS_COM_QUESTOES`: saíram Literatura, Livros
  e Redação do Simulado); a tela do Simulado se chama "Prova rápida ou
  simulado", como o cartão; Simulado e Caderno têm "‹ Treino" no topo; Caderno
  vazio diz "Ainda não há erro para refazer", não "Continue assim".
- **Início:** ver "Referência por tela" (opção A). Enquanto carrega, nunca tela vazia.
- **Progresso = 2 números** (total respondidas e acertos), 06/10/2026.
- **Sem controle deslizante para número (Pablo, 21/10/2026: "muito feio"):**
  quantidade se escolhe com botões (`components/escolha-de-numero.tsx`); saiu
  de criar prova e de gerar flashcards. Skill global `sem-controle-deslizante`.
- **Sem contorno azul ao clicar:** anel de foco só com teclado (`FocoTeclado`,
  classe `usando-teclado`); campo de texto nunca tem anel.
  Números ficam em Progresso; a semana fica atrás de "Ver a semana".
- **Página escaneada da prova só abre sozinha se a questão depende da imagem**
  (`dependeImagem`); nas outras fica atrás de "Ver na página da prova"
  (`components/pagina-da-prova.tsx`, Treino e Simulado, 06/10/2026). A página
  inteira trazia outras 3 questões em volta.
- **Um número, um lugar.** Se a informação já aparece na tela, não repete em
  gráfico (Progresso perdeu a rosca e as barras; ficou a evolução por dia).
  Desde 21/10/2026 a evolução é barra de acertos e erros por dia nos 30 dias
  de calendário (`lib/evolucao-diaria.ts`), sem %: a linha de taxa dava "0%"
  para dia com 1 questão e espaçava igual dias com 9 dias de distância.
- **Cores mais saturadas (Pablo, 21/10/2026):** matérias saíram do pastel e o
  tema Índigo subiu de 42% para 64% de saturação, com AA conferido par a par. Baralho padrão
  usa a cor atual da matéria (`corDoBaralho`), não a gravada no seed.

- **Aba Descobrir (Pablo, 17/11/2026: jeito do canal Universo Narrado, de onde vem a equação):**
  `/descobrir`, no "Mais". Mapa com o plano cartesiano no meio e 6 aulas numeradas na ordem da
  escadinha (`data/descobrir/mapa.ts`); no celular vira lista. Aula = uma tela por passo, sem rolar,
  1 frase, a equação se transforma linha a linha com a operação ao lado, uma tela por letra, e no fim
  "Prove você" (botões do que fazer dos dois lados; o código confere) e "Onde mais isso aparece".
  Aulas escritas à mão em `data/descobrir/aulas/*.tsx` (sem IA), molde em
  `docs/descobrir/amostra-velocidade-media.html` (aprovado). Não usar o jeito da Trilha de Cálculo
  ("não gosto muito da explicação dela"). Lembrete de leitura não aparece na aula (cobria o Próximo).

- **Aula de lousa na questão (Pablo, 20 e 21/11/2026: "amei" a lousa que se desenha + professor de pixel):**
  a questão nova de nível acima abre o "Não sei isso: ver a aula" numa lousa (`components/aula-lousa/`),
  não nas telas de passos. Ordem: capa → a QUESTÃO em papel → o que pede → cada ferramenta só quando a
  questão pede, com o motivo antes → conferindo → "por que as outras letras erram" → o que ficou →
  2 "Prove você" (o 2º mais difícil). É DADO, não HTML: `explicacao.lousa` dentro de
  `ExplicacaoPronta.conteudo` (sem coluna nova), passa por `lib/aula-lousa/validar.ts`; escrita com
  `scripts/banco-enem/lousa.py` (trava texto largo demais) e `lousas_matematica.py`. O traço **continua
  se desenhando com "reduzir movimento"** (o Chrome dele reporta reduce; é o conteúdo da aula); só saem
  deslizar, zoom e boca. Testado em 1366×768, 390×844, 360×640 e 844×390: o diálogo nunca rola.
  Nível acima = **difícil DE VERDADE** (Pablo, 22/11/2026: "muito fácil, muito genérico... pega a questão do ENEM e dificulta mais"): é ORIGINAL, aprendida de exemplos reais
  (ITA, IME, Fuvest, ENEM, Oxford; as reais NÃO entram no site, Pablo 22/11/2026) e JUNTA conteúdos dos degraus anteriores (`precisaAntes`; modelo: ENEM círculos + disco = geom. plana + probabilidade); texto de prova (≥ 600 letras quando couber; as minhas tinham 220 contra 676 do ENEM), tabela ou desenho, 4+ passos, pegadinha de
  unidade, 2 conteúdos juntos. Nunca variação curta de clássico ("nove operários"). Plano: `docs/plano-nivel-acima.md`. (Antes: "mais raciocínio... conta curta": VENCIDA.) Antes de escrever, **procurar no banco se a ideia já existe** (minha
  1ª questão de Estatística repetia a `d2-acima-mat-05`). **Palavra nova da lousa aparece primeiro como
  desenho e só depois com nome** (Pablo, 21/11/2026, "quantas filas? como assim?": a aula contava
  "filas" sem mostrar o que é uma fila nem de onde vem o 3 × 2 × 1); antes de gravar, passar o texto
  pelo agente `aluno-do-zero`. **Listar os casos é só o 1º exemplo; depois vem a conta curta que vale
  para qualquer tamanho** (Pablo, 21/11/2026: "com 7 cartões ninguém lista na prova"): o k! de "k
  cartões", com o caso de número (4 cartões = 24) ANTES da letra k e o "!" dito como fatorial. Nunca
  escrever igualdade falsa só para encurtar (escrevi "9! parado no 3º fator"; 9! vale 362.880).
  **Contar "quantas são crescentes" também é pelos lugares** (1 jeito por lugar = 1), nunca só "listei e
  achei 1" (Pablo, 21/11/2026: "não posso escrever ordem por ordem"). **A fala só explica o conteúdo da
  tela:** nada de "boa pergunta", "isso!", "lê com calma", "viu?" nem resposta à pergunta dele ("fica
  tirado fora de contexto"); a explicação de cada letra no Prove você começa direto no porquê. **Ao
  mudar uma aula por causa de uma dúvida dele, refazer o quadro inteiro, não colar tela nova.** Frase de
  contagem diz entre o quê ("só 1 deste trio"). Até ~300 letras de fala por tela (`lousa.py` avisa):
  fala comprida faz o balão crescer e a lousa encolher.
  **Aula nova começa pelo canal (Pablo, 21/11/2026: "tem que ser baseado naqueles vídeos"; ~60 h, 9 vídeos):
  ANTES de escrever, `grep -n -i -- palavra docs/universo-narrado/capitulos/*.txt` e ler o trecho; a ficha
  leva `canal='arquivo [h:mm:ss]'` ou `'fora do canal: motivo'` e `montar.py` barra sem isso.** Eu li esta
  regra na memória no começo da sessão e escrevi 14 aulas pelo meu jeito; só depois conferi (a porcentagem
  e a média tinham que ser refeitas). Ids `d2-escada-xxx-ita-` entram no degrau ITA
  antes das antigas (`lib/prova-da-escada.ts`).
  **ESCOPO = TODA questão de Matemática e Física (Pablo, 22/11/2026: "tudo que eu te falei para corrigir é para fazer em todos os exercícios de matemática e física... levar a sério").** Regras que valem em todas as lousas: (1) a equação vem MONTADA antes de resolver e a conta sai A PARTIR dela; (2) letra = INICIAL da palavra (T terras, D dias, C cidades; clássicas ficam: v t F m h Q U i P E, x incógnita; `lib/aula-lousa/letras.ts`); (3) **3 telas**: "as letras" (só `letra = palavra`, sem explicar), "a equação" (só ela) e "por quê" (a explicação), nunca tudo numa tela (`telasDaEquacao` em do-robo.ts); (4) fração em pé em tudo. Gerador do robô refaz as lousas; as feitas à mão (grandezas, geometria, ITA) o script NÃO sobrescreve (impressão da capa). **Molde antigo (sem equação) ainda falta: 187 lousas (Física 133, Matemática 54); piloto de 6 gravado em 22/11/2026; o resto segue `docs/aula-robo-do-antigo.md` + `scripts/aplicar-aulas-robo.ts`.** **Escada: Fácil → Médio → Difícil → Junção → ENEM → Nível acima (ITA) (Pablo: depois do ENEM "voltou para difícil"); selo "Junção" em vez de "Difícil" (`rotuloDaQuestao`).** `scripts/criar-provas-escada.ts` REGRAVA a explicação inteira (apaga lousa e letras trocadas): não rodar com --gravar sem reaplicar os scripts de lousa.
  **Equação já montada e VISUAL (Pablo, 22/11/2026, caderno dele):** em Grandezas/regra de três a lousa
  não usa "equação em letras": tabela com os dados um embaixo do outro (antes em cima, agora embaixo),
  uma tela por coluna (direta ou inversa do x), a equação DESENHADA em frações empilhadas, a
  simplificação também desenhada (nunca "8/10 = 4/5" em texto corrido), VOLTA no quadro da equação já
  simplificada e as setinhas ↑ "inversa/direta" nas frações. Gerador `lib/aula-lousa/regra-de-tres.ts`,
  fichas em `data/lousas/regra-de-tres.ts` (6 questões). **Princípio para as outras matérias**
  (geometria etc., "mesmo quando a questão não dá valores"): ler o que a questão pede, DESENHAR a figura
  (quadrado, triângulo...), marcar os lados/altura/diagonal com o nome ou o valor, montar a equação a
  partir dos lados e deixar a figura pequena no canto enquanto a conta roda. Exemplo dele: quadrado de
  lado l, diagonal desenhada, l√2. **Fração sempre em pé (Pablo, 22/11/2026, tela "juntando as frações": "coloca a equação em pé, mesmo somando ou só multiplicando em partes, em todos os quadros"):** texto `a/b` de equação (tem "=" ou é fração sozinha) é desenhado cima-traço-baixo na hora de mostrar (`lib/aula-lousa/fracoes.ts`, `components/aula-lousa/texto-com-fracoes.tsx`), em TODAS as lousas, gravadas ou novas; `espaco.ts` empurra as linhas para baixo e encolhe se não couber. Frase com 9/10 fica texto. Não escrever fração como "a/b" em frase de equação sem "="; raiz com letra "L√3/2" e soma "(4+3+2)/12" entram inteiras em cima da barra. Geometria: 1ª lousa gravada em 22/11/2026 (aspersor `d2-banco-mat-p26-07`; `lib/aula-lousa/geometria.ts`, `data/lousas/geometria.ts`; pelo aluno-do-zero: 'ao quadrado' = vezes ele mesmo, D único, L maiúsculo, caso de número antes da letra, ≤300 letras de fala por tela). Falta o ok do Pablo para as outras.
