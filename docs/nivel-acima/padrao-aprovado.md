# Padrão aprovado pelo Pablo para explicar o nível acima (04/12/2026)

Nasceu de um piloto numa questão só (`d2-escada-mat-ita-ari-00b`, mistura com álcool), quadro a quadro, com o voto
dele em cada um. Ordem dele: acertou, anotar o erro e o acerto, para repetir nas outras 111.
Amostra aprovada em papel: https://claude.ai/artifact/9sjAmt9U8tM8zqb4cFreSw

## Receita (nesta ordem)
1. **O que o enunciado dá** e o que quer, uma linha por dado, número em negrito. Nunca tela de "fórmulas".
2. **Equação com palavras abreviadas** (AL álcool, AG água, TQ tanque), legenda embaixo de cada uma, sozinha na tela.
3. **A mesma equação com números**, com a conta do meio à mostra. No máximo poucas linhas por quadro.
4. **Blocos com nome**, 2 ou 3 quadros cada (o bloco de isolar teve 3), com botões para pular de bloco.
5. **Número ou fração nova nasce desenhada** (4 quadrados, 1 sai) antes de entrar em equação.
6. **Linha reta:** cada quadro começa pela última linha do anterior e muda UMA coisa à vista (dividir os dois lados
   desenhado, número riscado).
7. Linha das letras usa a palavra (PARTE); linha dos números já mostra o número, (3/4)^N.
8. "Ou menos" se escreve com ≤ e se lê na tela.
9. **A resposta é a conta montada**, sem conta pesada. Alternativas em forma de equação ou inequação, cada errada
   vinda de um erro real de montagem. O número final, se aparecer, é uma linha pequena ("calculadora").
10. **Todo final que vira conta sem fim para na equação.** As 5 alternativas têm a MESMA forma e mudam UMA peça
    (3/4, 1/4, 5/4; 1/8, 1/10; ≤, ≥): têm que confundir quem não entendeu (Pablo, 04/12/2026).

11. **O 1º quadro é a questão inteira**, como no enunciado (Pablo, 04/12/2026: "abre a questão para eu ler").
12. **Nada colado:** pelo menos 14 px entre equações e desenhos, linha tracejada entre duas equações ("uma literalmente
    colada na outra"). Quem confere: `node docs/nivel-acima/conferir-amostra.cjs <html>` (no quadro das alternativas ele é mais frouxo: olhar a foto).

13. **Desenhe o todo antes do pedaço** (o lago de 12 quadradinhos) e marque o número que o enunciado já dá como
    "o enunciado dá", em equação. "Metade" mostra os dois pedaços. A letra usa a palavra da pergunta (ÁREA).
    Reprovado no piloto do lago: "pq pegar a área do quadro... como você descobriu o lado", "muda o REAL por ÁREA".

14. **Conta de um pedaço: pintar o pedaço dentro do todo** antes da equação, e a palavra diz de quem é
    ("LADO do quadradinho"). Reprovado: "você disse que o lago não é um quadrado, então por que calculou como quadrado?"

15. **Antes de parar na equação, simplifique.** Se a conta fica pequena (50 000/100 000 = 1/2; ao quadrado 1/4;
    12 × 1/4 = 3), vá até o resultado. A regra 9 e a 10 valem só para conta pesada (Pablo, 04/12/2026: "tem como
    simplificar para 1/2... fica mais fácil e nesse caso dá para calcular").

16. **Geometria: o 2º quadro, logo depois da questão, é o desenho da figura inteira**, com cada parte nomeada e a
    pedida pintada, antes de listar dados (Pablo, 04/12/2026: "depois do quadro da questão faz um desenho").

17. **Quando o método que o aluno já conhece serve para o passo (Pitágoras no canto), uma tela mostra ele chegando no
    mesmo número**, e diz o que é lado e o que é área. Sem citar o palpite do aluno (04/12/2026, piloto dos quadrados).

18. **Não numerar pedaço de desenho.** A cor mostra o que é de quem, e a frase diz a contagem (Pablo, 04/12/2026).

19. **Simplificar = três frações na mesma linha:** 4/8 = (4 ÷ 4)/(8 ÷ 4) = 1/2. Legenda ou frase não substitui
    (Pablo, 04/12/2026: "mostra que se dividiu numerador e denominador por 4"). Quem confere: `conferir-amostra.cjs`.

20. **Teorema ganha bloco próprio:** número do lado saindo do enunciado, desenho do corte no lugar certo da figura, o
    teorema com letras sozinho, depois com números, depois a raiz. Espremer num quadro foi reprovado (04/12/2026).

21. **Fórmula na forma curta:** HIP² = CAT² + CAT², raiz com √, e a mesma tela diz o que o ² quer dizer
    (Pablo, 04/12/2026: "coloca hipotenusa ao quadrado, cateto ao quadrado, simplifica").

22. **Operação se VÊ, não se narra:** raiz com o símbolo desenhado nos dois lados, corte com o ² em vermelho riscado,
    raiz simplificada (√50 = √(25 × 2) = 5√2) com os grupos desenhados. Quem confere raiz sem desenho:
    `conferir-amostra.cjs` (Pablo, 04/12/2026).

23. **Valor descoberto volta para o desenho:** mini figura com o número nos lados, na tela que usa esse número
    (Pablo, 04/12/2026).

24. **Um caminho só, cerca de 18 quadros no máximo:** ao trocar de método (Pitágoras no lugar dos triângulos), o antigo
    SAI. Depois de achar o passo, voltar à pergunta: proporção (50/100 = 1/2) e a equação da questão
    (Pablo, 04/12/2026: "cuidado para não ter quadros demais").

**Acerto do piloto 3, para repetir (já na 1ª versão de toda geometria):** desenho logo após a questão; teorema em
bloco próprio e forma curta; raiz desenhada e riscada; mini figura com o valor achado; proporção com ÷; equação da
questão no fim; cerca de 18 quadros.

25. **Símbolo novo se explica na 1ª vez que aparece** (o ² no primeiro quadro com ², não dois depois), e potência de
    raiz mostra o corte antes do número: (5√2)² = 5² × (√2 riscada)² = 25 × 2 (aluno cego, 04/12/2026).

26. **Troca de unidade mostra a multiplicação** (72 km = 72 × 1 000 = 72 000 m) e **equação em letras vem depois de 1, 2, 3
    casos com número** (1 pedaço 1 s, 2 pedaços 2 s) (aluno cego, 04/12/2026, piloto do trem).

27. **Conversão de unidade não leva desenho** (a barra de 60 risquinhos foi reprovada): linha de equação, e o atalho
    que o aluno já conhece entra com a origem (km/h ÷ 3,6 = m/s, vindo de 1 000/3 600). Desenho é para figura do
    problema, não para tabela de medidas (Pablo, 07/12/2026, piloto do trem).

28. **Fórmula que o aluno já conhece entra com o nome dele (VM = ΔS/ΔT) e a inversão é mostrada em linha reta:**
    × ΔT nos dois lados, depois ÷ VM nos dois lados, uma coisa por quadro. Não inventar letras novas (CAMINHO/VEL).

29. **Alternativas com conta pequena mostram conta = valor** (ΔT = 600/72 = 8,3 s), como no banco; só vira equação
    sem resultado quando a conta é pesada (Pablo, 07/12/2026: "reduzir o máximo possível; equação é para muita conta").

30. **Física: grandeza com símbolo e subíndice, não palavra do enunciado** (ΔSₜ do trem, ΔSₚ da ponte, ΔT, VM, em vez
    de TREM, PONTE, TEMPO). O aluno tem que se acostumar com a linguagem da física (Pablo, 07/12/2026). Vale para todas
    as questões de Física; letras-palavra (LADO, ÁREA, AL, AG) continuam em Matemática e Química.

31. **Inverter a fórmula = fazer a operação nos DOIS lados à vista e riscar o que corta** (× ΔT dos dois lados, ΔT de cima
    e de baixo riscados; ÷ VM dos dois lados, VM riscado). Não basta escrever o resultado (Pablo, 07/12/2026: "só mostra
    você multiplicando nos lados e cortando"). Vale para toda isolação, em Física e Matemática.

**Acerto do piloto 4, para repetir em toda Física:** desenho da cena logo após a questão; ΔS com subíndice, ΔT, VM; unidade
convertida em linha de equação com o atalho (÷ 3,6); isolar com a operação nos dois lados e o corte; conta pequena vai até
o valor, inclusive nas alternativas; cerca de 16 quadros.

32. **Símbolo da Física (Δ, subíndice) e a palavra "isolar" se explicam na 1ª tela em que aparecem; toda tela de troca de
    unidade diz POR QUE troca; conta com valor ganha tira-prova (20 × 30 = 600); aproximação usa ≈** (aluno cego no trem,
    07/12/2026).

33. **(REVISTA em 07/12/2026: Pablo mandou apagar o bloco "todas as ordens" e não repetir o método; a resposta vem de
    "em todo trio, 1 ordem crescente em 6", sem 504 nem 84.)** Antes: Probabilidade conta o espaço INTEIRO da questão (TOT = 9 × 8 × 7 = 504; FAV = 84 trios), mesmo que exista um atalho
    por grupo. Usar o atalho (6 filas por trio, 1 crescente) só depois de mostrar que ele vale para os 504, e nunca
    reaproveitar a mesma letra (FAV, TOT) com outro sentido. "×" se explica: cada escolha do 1º abre N do 2º
    (aluno cego nos cartões, 07/12/2026).

34. **Palavra do aluno, não do enunciado:** "fila" soou estranho; na aula é "ordem" (3 cartões em ordem, 6 ordens
    desse trio). Só a questão (1º quadro) fica com as palavras originais (Pablo, 07/12/2026).

35. **O quadro dos dados também desenha a pergunta:** cartões pequenos (9 bastam), 3 saindo, "?" nas vagas e "? < ? < ?
    é crescente?" (Pablo, 07/12/2026: "mostra saindo 3 e que o enunciado quer a probabilidade de esses 3 serem
    crescentes"). Desenho de objetos: pequeno, para não encher a tela.

36. **Contagem: o método que escala vem primeiro, listar só confere.** Vagas com a conta (3 × 2 × 1) antes de escrever as
    ordens (sem repetir o método com número maior, regra 40). Nunca ensinar contando "uma debaixo
    da outra" (Pablo, 07/12/2026).

37. **O quadro explica; não responde a conversa.** Pergunta dele no chat ("e com 6 cartões?") não vira quadro de resposta nem
    conferência por lista. Entra só o que um aluno precisa para a dúvida que SURGE: aqui, "qual é a ordem certa entre
    tantas?" = em cada lugar só 1 cartão serve (1 × 1 × 1), sem procurar (Pablo, 07/12/2026).

38. **"Menor, meio, maior" em abstrato confunde.** Testar cada candidato de cada lugar com os números do exemplo e mostrar
    por que falha (o 2 ficaria à direita do 5, e 2 < 5: ✗); só depois dizer "o menor dos três". (Pablo, 07/12/2026:
    "ficou confuso... pego uma ordem a, b, c; c é menor que b...").

39. **Exemplo hipotético usa SÓ letras, sem valor (a < b < c)** em questão de contagem e ordem, em todos os quadros de raciocínio; número no exemplo confunde
    (Pablo, 07/12/2026: "substitui 257 por a, b, c... não pode colocar valores"). Só a questão e as contas usam números.
    Antes (substituído): nomear os objetos com letras (a = 2, b = 5, c = 7) quando o raciocínio compara posições**: "o a ficaria à
    direita do b, e a < b". Letra embaixo de cada cartão, valor dito uma vez (Pablo, 07/12/2026: "coloca a b c").

40. **Não repetir o mesmo método com número maior** (3 × 2 × 1 e depois 9 × 8 × 7): um método, uma vez; a resposta usa o
    resultado já mostrado (Pablo, 07/12/2026: "apaga o bloco 4, não precisa repetir a mesma coisa").

41. **Quando todos recebem o MESMO valor, a tela diz isso primeiro** (frase do enunciado) e junta com G + G + ... + G =
    20 × G. Não dar casos "se ganhasse 1, se ganhasse 2": parece sequência (Pablo, 07/12/2026, piloto da média: "seria uma
    progressão aritmética ou geométrica?").

42. **A letra é a inicial da palavra que a questão pergunta** ("quantos pontos" = P, não G de ganho) (Pablo, 07/12/2026).

43. **Número achado em outro bloco volta com a conta que o criou** (SOMA DE HOJE = 7 × 30 = 210, "do bloco 2") antes de entrar em
    equação nova (Pablo, 07/12/2026: "uai, da onde veio esses 210").

44. **Conta que serve de passo (antes do gasto fixo) ganha nome próprio (GANHO) e o exemplo nunca dá o mesmo número da
    resposta** (aluno cego no bolo, 07/12/2026).

45. **O 1º quadro mostra a questão inteira COM as 5 alternativas; dado em tabela é desenhado como tabela** (linhas e
    nomes), nunca em 3 caixas soltas que parecem opções (Pablo, 07/12/2026: "uai, mas é só 3 alternativas?").
    Quem confere: `conferir-amostra.cjs`.

46. **Regra de "a cada 1" se diz como frase em par:** "sobe 4 reais, perde 16 vendas" em cima, ÷ 4 nos dois lados, "sobe 1 real,
    perde 4 vendas" embaixo (Pablo, 07/12/2026, piloto do bolo).

47. **No máximo 3 quadros por bloco** (Pablo, 07/12/2026: "não exagere"). Quem confere: `conferir-amostra.cjs`.

48. **Reta se monta do preço zero:** "e se fosse de graça?" dá o 200, depois B = 200 − 4 × P. Nunca 120 − 4 × (P − 20)
    (Pablo, 07/12/2026: "esse P − 20 não entendi").

49. **Falar com "você" e ação, uma frase corrida:** "se você deixar de graça, tira os 20 reais e tem mais 80 vendas"; a conta
    (20 × 4) vem depois, entre parênteses (Pablo, 07/12/2026, ditou a frase).

50. **Variação se escreve com Δ também em Matemática** (ΔP = quanto o preço subiu), SEM explicar o Δ: ele já sabe que é variação
    (Pablo, 07/12/2026: "coloca delta P"; "não precisava explicar, era só adicionar"). Vale sobre a parte do Δ da regra 32.
    Pedido pequeno dele = só o pedido, sem frase nova junto.

51. **Conta com letra nasce de um caso com número, em frase com "você":** "se você vende por R$ 20 e gastou 10, sobram 10",
    depois a mesma conta com P (Pablo, 07/12/2026: "esse aqui ficou confuso, como assim?" no P − 10 solto). Causa e efeito também em frase com
    "você": "preço alto demais faz você não vender nada", não "preço alto demais: ninguém compra" (08/12/2026).

52. **Máximo e mínimo sem testar valores:** os 2 zeros, o meio, e comparar com o limite. Nada de "em 15 dá, em 45 dá".
    Ponto de partida estranho (preço zero) se anuncia como ponto de partida (Pablo, 07/12/2026).

53. **"Máximo permitido" diz de onde vem o número e por que os menores perdem:** o 25 é o teto do enunciado; antes do
    topo, cada passo à direita sobe, então 22 < 23 < 24 < 25 pelo desenho, sem conta (Pablo, 07 e 08/12/2026: "como
    você chegou em 25, se poderia ser 24, 23, 22?"). Os pontos 22, 23, 24, 25 aparecem na subida do morro.
    Ele quer o CAMINHO PELA EQUAÇÃO, não só o desenho (08/12/2026): dizer que a equação não dá 25, dá o topo (30);
    depois "topo cabe no limite? usa o topo : usa o limite", com o caso contrário (limite 40, resposta 30).

54. **Divisão nunca aparece pronta:** antes vem a pergunta ("quantos reais até tirar as 200?") e a conta com a incógnita
    (4 × P = 200); só depois 200 ÷ 4 (Pablo, 08/12/2026: "não entendi o porquê 200 dividido por 4").

55. **Contas em coluna:** nome do grupo à esquerda, um "=" embaixo do outro, uma conta por linha, tracejado só ENTRE
    grupos, nunca entre o nome e a conta dele (Pablo, 08/12/2026: "organiza melhor essas equações, tá bagunçado").
    A variável aparece antes do "=" em TODAS as linhas, nunca em branco (08/12/2026: "antes do igual tem que aparecer
    a variável, tá tudo branco").

56. **Resultado com letra diz o que cada número é** (1600 = ganho no preço 30; 4d² = o que se perde saindo dele) e a
    tela abre com a pergunta que a letra responde. Quadro enxuto: sem frase repetida e sem passo trivial, mas sem
    pular a conta (Pablo, 08/12/2026: "o que quer dizer esses 1600?", "muito poluído, enxuga, mas não demais").

57. **Dúvida extra se responde fora da aula:** pergunta que vai além do que a questão pede (por que o meio é o topo, o que
    acontece saindo do 30) não vira quadro; a aula fica com o necessário para resolver (Pablo, 08/12/2026: "é mais uma
    dúvida, então não coloca nos quadros"). Antes de acrescentar quadro por causa de uma pergunta, decidir qual é o caso.

58. **Ideia física abstrata (os dois corpos andam juntos) ganha desenho que a mostra** (o fio deitado, um arrastando o
    outro), não frase + soma de símbolos. Nada de índice novo (m_T) quando "m = 3 + 1" basta (Pablo, 08/12/2026,
    roldana: "esse aí ficou complicado").

## O que ele reprovou, e o conserto
| Reprovado (fala dele) | Erro meu | Conserto |
|---|---|---|
| "a 1 travou, como assim fórmulas" | fórmulas antes dos dados | receita 1 e 2 |
| "a sete ficou meio confuso" | palavra NOVO + conta + frase juntas | uma coisa por quadro |
| nada de uma equação embaixo da outra até o fim | cadeia de 8 contas iguais | caminho direto |
| "como você tirou do nada 3/4" | consertei dúvida grave com uma frase | quadro com desenho |
| bloco 7: "ficou confusa" | exemplo de fora (6 = 2 × 3) e "passa dividindo" | números da própria questão |
| "para isolar o N não precisa da mesma base?" | escrevi = onde era ≤ e testei sem dizer por quê | ≤ lido na tela |
| "do nada você divide 32 por quatro" | quadro abriu conta nova | receita 6 |
| "não coloca minha ideia, foi um palpite" | escrevi "sua ideia vale quando..." | a aula só explica, nunca cita o palpite do aluno |
| 81/256 "muito difícil e demorado" | terminei em conta de calculadora | receita 9 |

Palavras dele: "o legal da matemática é pensar... fazer conta é calculadora"; "legal você montar, passo a montar".

## Pilotos
| # | Questão | Travas dele | Estado |
|---|---|---|---|
| 1 | mistura com álcool | 9 | aprovado até a conta montada |
| 2 | lago no mapa | 4 (por que um quadradinho e a metade; de quem é o lado; quadrado ou não; simplificar) | aprovado: "entendi tudo, pode ir pro próximo" |
| 3 | quadrados um dentro do outro (`d2-escada-mat-ita-pla-01`) | 8 (desenho no começo; número nos triângulos; ÷ à vista; Pitágoras espremido; forma com ²; raiz visual; valor no desenho; voltar à equação sem excesso) | aprovado: "legal boa entendi esse" (18 quadros, `amostra-quadrados.html`) |
| 5 | cartões em fila (`d2-escada-mat-ita-com-01`) | | amostra `amostra-cartoes.html` https://claude.ai/artifact/2u6VjsgSpmVF5mHWhn8FLS, esperando voto |
| 4 | trem na ponte (`d2-escada-fis-ita-cin-01`) | 5 (barra de unidade; fórmula conhecida e inversão; reduzir até o fim; símbolos da Física; mostrar o corte) | aprovado: "fechou o trem" (16 quadros, `amostra-trem.html`) |
| 6 | média da turma (`d2-escada-mat-ita-est-01`) | 3 (parecia progressão; letra G no lugar de P; de onde veio o 210) | aprovado: "entendi e gostei da questão" (`amostra-turma.html`, https://claude.ai/artifact/XtQ8wwkHkGj3vkASEaAR7z) |
| 7 | bolo de cenoura (lucro máximo com preço limitado) | várias (alternativas, 1 real, P − 20, P − 10, 25, 200 ÷ 4, contas bagunçadas, variável antes do =) | aprovado 08/12: "entendi, o quadro tá bom" (14 quadros, `amostra-bolo.html`) |
| 8 | blocos na roldana (`d2-escada-fis-ita-din-01`) | 1 (massa dos dois juntos: virou o fio deitado) | aprovado 08/12: "entendi tudo" (9 quadros, `amostra-roldana.html`, https://claude.ai/artifact/3j64swzMRrGVQR1NdJRiiq) |

Passa para o lote quando 2 seguidas tiverem no máximo 1 trava.

## Como levar às outras
Antes de chamar o aluno cego: gerar o texto (`node docs/nivel-acima/texto-amostra.cjs <html> <saida.md>`), CONFERIR que o arquivo
existe, e só então chamar (os dois na mesma chamada falharam em 07/12: o agente leu um arquivo que ainda não existia).
Levas pequenas: escrever pela receita, aluno-do-zero (Haiku) lê, conferir cada reclamação, dúvida grave vira quadro,
revisor-de-fatos, amostra, gravar. **Aberto:** o tocador do site não tem blocos nem alternativa em fração desenhada;
trocar alternativas de questão já respondida precisa ser decidido antes de gravar.

**Piloto 5 (cartões, probabilidade) APROVADO em 07/12/2026** ("certo entendi"). As regras 34 a 40 vieram dele neste piloto,
então ainda não conta como piloto com no máximo 1 trava.

**Regra 59 (Pablo, 09/12/2026, robô aspirador `d2-banco-mat-cob-01`):** explicação SEMPRE em papel parado. Nada de animação em pixel nem verbo de clicar ("aperte e veja"); nunca "Você pensou..." com palpite que o aluno não deu. Varredura no banco em 09/12: 6 de 44 questões `d2-banco-mat-*` têm diagrama animado (cob-01, 02, 03, 04, p26-01, p26-02) e 4 de 44 dizem "Aperte" (cob-01, cob-04, p26-01, p26-02); só cob-01 foi refeita.

**Regra 60 (Pablo, 10/12/2026, foguete `d2-banco-mat-p26-13`):** junte as letras: **t²**, **3t²**, **30t**, nunca "3 × t × t". "t² é t × t" aparece só uma vez, como definição. Trava: `conferir-amostra.cjs`.

**Regra 62 (Pablo, 11/12/2026, aula-modelo de Trigonometria, quadro "só depois de tentar"):** quadro enxuto e organizado. No máximo **4 linhas de conta** por quadro (tabela de 2 colunas conta como 2; nota pequena embaixo não conta). Passou disso, DIVIDE em dois quadros, mesmo que passe de 18 no total (o teto de 18 nunca justifica juntar). Ele disse: "está muita coisa escrita num quadro só... esse aqui deixa mais organizado". Trava: `conferir-amostra.cjs` ("quadro carregado").

**Regra 61 (Pablo, 10/12/2026, planos de celular; vale para TODA questão de Funções):** a aula ensina a ENTENDER a questão, não só a conta: quadro "o que é f(x)", cada pedaço da frase ao lado do que vira na função, e a função escrita (f(x), g(x)) antes de calcular.
