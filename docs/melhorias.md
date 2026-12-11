- 30/11: aulas de lousa já gravadas cortam o tema da capa em 30 letras (do-antigo corrigido; conferir do-robo e regravar com --refazer).
- 30/11: aula de `d2-escada-mat-ita-equ-00a`, passo "Volta na equação" diz "Daqui a pouco confiro..." e entrega a resposta antes da conta (1 aula; regravar com a explicação).
- 02/12: aluno-do-zero em 8 aulas das levas de falas: 8 de 8 com achado, mas os "bugs" eram 0 de 4 (despejo plano enganou). Restam lacunas de vocabulário e "de onde sai" (tensão, corrente, Ω, côncava, escala, torra; 2 500, 302, 78, 312 sem caminho) e `d2-banco-fis-opt-03` com falas sem sentido nas telas 4 e 6. Pedir de novo ao aluno-do-zero com o despejo das aulas.
- 02/12 (2ª rodada do aluno-do-zero, 7 aulas): 7 de 7 com achado, 45 no total, quase todos "de onde sai"/vocabulário e desenho (não fala). Padrões para uma frente própria: 4 telas "questão parecida?" que repetem a conta da própria questão (Funções, café, geometria, estatística); `÷` e `/` em linha no desenho das fórmulas (6); contas com vírgula sem passo (6). Único "bug": `d2-escada-mat-ita-equ-00a` tela 19, título "P e V com x = 60" ao lado de `0,8 · 3 750 = 3 000` (a conta é certa, o 3 750 é o V sem x; o título confunde). Resolver mexendo no desenho, não na fala.

- 03/12/2026: `scripts/cacar-balao-trocado.py` acha 1.187 telas em 525 aulas com balão sem nenhum número do resultado (amostra de 12: uns 8 reais). Pedem TELA nova, não só fala: `d2-escada-fis-ita-cin-00d` (soma em degraus, divisores), `d2-escada-fis-ita-ond-00b` (Doppler sem construção).

## Outras formas de conferir aula, sem o aluno-do-zero (03/12/2026)
- Refazer por programa toda conta dita: `scripts/conferir-contas-faladas.py` (1901 contas; achou 3 balões com número grudado; zero token de agente).
- Botão "não entendi" no balão: o aluno marca e a lista vem para o conserto. Base: [Worden e outros, ACM 2025](https://dl.acm.org/doi/pdf/10.1145/3698205.3729546), botão de relatar explicação (WPI/ASSISTments, não Stanford).
- Segundo modelo conferindo a própria explicação: no mesmo estudo marcou 13,98% e tirou quase todos os erros; custa token.
- Aberto: na amostra de 15 telas descartadas por vizinho (345), várias têm balão defasado (fala a conta da tela ao lado).
- (08/12) Aulas copiadas do papel (din-01, cin-01, est-01, com-01, fun-00a, pla-01): regravar questão ou lousa a partir de `data/revisao-final` ou `lousa-do-robo.ts` desfaz. Falta trava nesses programas.
- 08/12: questão d2-escada-fis-ter-02 (pneu) usa 30 psi do calibrador como pressão absoluta; com a atmosférica daria cerca de 34,5 psi e não 33 (revisor-de-fatos). Enunciado precisa dizer "considere pressão absoluta".
- 08/12: questão cmwz9ebf9000p12thg3zd8fad (campanha de marketing) não diz que as visualizações crescem junto com o investimento e dá 31,5 compradores; reescrever o enunciado sem mudar as alternativas.

- Enunciado da questão cmoudnnxt003suoz9zpriwdpc (Estatística, imóveis) no banco diz "[300, 400]"; a prova traz "]300, 400]" e falta "do conjunto de" (achado em 10/12/2026, conferir na página antes de mudar).
- Fiscal das regras ainda não lê `.claude/skills/*/referencias/*.md` (10/12/2026): incluir na próxima mudança do fiscal.
- Questão cmoudnnvn0030uoz9oe0iomqg (fantasia, tecidos e pedras): sinais das alternativas C e D no banco estão trocados em relação à imagem da prova (11/12/2026, escritor; gabarito A não muda; conferir na imagem antes de mudar).
