# Plano: conferir as explicações confusas (30/11/2026)

Pedido do Pablo: "analise todas" e todo plano baseado em pesquisa de Stanford e GitHub.
Ponto de partida medido: 392 questões com algum alerta (887 "número sem origem", 116 passo comprido).
Aviso: `docs/plano-final-lousa.md` já registrou que a maioria dos "número sem origem" era alarme falso.

## Base

| Fonte | O que mostra | Como uso aqui |
|---|---|---|
| Bridge, Stanford, NAACL 2024 ([artigo](https://arxiv.org/abs/2310.10648), [código](https://github.com/rosewang2008/bridge)) | Decidir antes de escrever (erro, estratégia, intenção): respostas do GPT-4 76% mais preferidas | Cada reescrita começa com: onde trava, estratégia, intenção. (?) o estudo é de correção de erro em tutoria; levar para explicação escrita é inferência minha |
| Tutor CoPilot, Stanford, ensaio sorteado ([artigo](https://arxiv.org/pdf/2410.03017v2)) | +4 pontos de domínio; tutores fizeram mais perguntas que guiam | (?) onde couber, o passo pergunta antes de responder |
| anthropics/claude-cookbooks, GitHub, MIT ([padrões](https://github.com/anthropics/claude-cookbooks/tree/main/patterns/agents)) | Um orquestra, outros executam, um avaliador devolve | `escritor` reescreve, `aluno-do-zero` avalia, `revisor-de-fatos` confere conta |

## Passos

1. Calibrar: 40 das 392, de matérias variadas. Medir quantos alertas são reais.
2. Consertar o medidor com os falsos achados e recontar.
3. Ler todas as 392 em lotes de 20 (2 a 3 agentes por vez), inclusive as de alerta que parecer falso.
4. Reescrever só as reais. Avaliador lê todas as reescritas, no máximo 2 rodadas.
5. Testes, gravar, publicar uma vez por matéria. Informar "conferi X de 392".

Custo em limite: não medido. Medir com `/usage` antes e depois do passo 1.

## Resultado da leitura das falas (30/11/2026, noite)

- Li as 122 telas com aviso (110 com o número na fala, 12 fora). Quase todas a fala explica.
- Contas novas que a fala não cobre (6): `d2-escada-mat-ita-fun-00a` c13, `d2-escada-mat-ita-pla-00d` c30,
  `d2-escada-mat-ita-com-00b` c15, `d2-banco-mat-p26-02` c9, `d2-banco-qui-est-06` c6, `d2-escada-fis-ita-ond-00c` c9.
- Padrão medido: 2381 telas em 792 de 1011 aulas repetem uma frase da tela anterior.
- Causa: `fala.slice(-1)` em `lib/aula-lousa/do-robo.ts` e `quadro-de-conta.ts`, e `falaDaPagina`
  (escolha deliberada: repetir a frase dos números daquela tela).
- Proposta, aguardando o Pablo: cada frase dita uma vez, na tela que mostra os números dela. (?) sem fonte conferida.

## Base conferida e mini plano (30/11/2026)

| Fonte | O que sustenta | Limite |
|---|---|---|
| Mayer, contiguidade temporal ([capítulo](https://www.cambridge.org/core/books/abs/multimedia-learning/temporal-contiguity-principle/2236655CB3759154DF148595FF2EC1FC)) | explicar junto do desenho: melhor em 8 de 8 testes, d = 1,31 (lido no resumo da busca) | narração com som; levar para texto escrito é inferência (?) |
| Ginns 2006, metanálise (Learning and Instruction 16:511, DOI 10.1016/j.learninstruc.2006.10.001) | aproximar partes relacionadas ajuda, sobretudo em material complexo | só o resumo lido, sem número |
| Yue, Bjork e Bjork 2013 ([PDF](https://sites.lifesci.ucla.edu/psych-bjorklab/wp-content/uploads/sites/13/2016/07/YueBjorkBjork2013_redundancy.pdf)) | texto na tela igual à voz atrapalha | NÃO se aplica: a aula não tem som |
| GitHub, [manim-voiceover](https://github.com/ManimCommunity/manim-voiceover) | cada trecho de fala preso à sua animação | prática, não prova |

Medido no navegador (computador, 1366 x 700): 31 aulas, 435 telas, 0 textos sobrepostos, fora do quadro
ou botão fora da tela. Celular não testado. Defeitos de fala vistos em foto: `mat-p26-02` 10/14,
`mat-ita-com-00b` 16/30, `qui-ph-14` 7/14, `mat-ita-pla-00d` 31/33.

Mini plano: (1) cada tela com conta nova ganha a frase dela, dita uma vez; (2) piloto de 10 aulas com as 4 acima,
o Pablo vê antes e depois; (3) com o ok, as demais das 792, com cópia antes; ele grava com `!`.
(?) Nenhuma fonte compara tela muda com frase repetida: por isso a meta é não deixar tela com conta sem frase.

## Aluno do zero em 8 aulas (30/11/2026)

Falas das 10 aulas: `scripts/remendar-falas-dez.mts` (61 telas, ensaiado, grava com `--gravar`).
Achados em 7 de 8 aulas, fora a repetição de fala. Conferido no banco: `cmouei97b006uuoz9nkgyo99s`
(telas 7 e 10: o 300 W por m2 é usado antes de ser calculado, e a multiplicação só está na fala).
Descartado: `d2-banco-fis-ter-16` não está cortada (questão de completar; o arquivo lido não tinha alternativas).
Não conferidos: porcentagem sem passo (`cmouei97b` 9), "÷ 2" sem porquê (`d2-escada-fis-jun-ter-01` 3),
"C=O" sem leitura (`d2-banco-qui-org-18` 5 e 9), "convecção", "denso" (`fis-ter-16` 3 e 8), "cadeia"
(`d2-banco-bio-eco-10` 10), 5 x 0,2 (`cmoudnnt4001wuoz91voej86z` 7), "(+) e (0)" (`d2-medio-nat-15` 4).
