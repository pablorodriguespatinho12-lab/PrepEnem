# Plano: terminar as falas das aulas (01/12/2026)

Pablo escolheu a opção 1: consertar as aulas em levas de 20, com cópia antes, ele vê a 1ª leva.
Quando ele disser "continua" numa sessão nova: ler este arquivo e executar a Leva 1.

## Base (marcar "?" no que for palpite)
- [Mayer, contiguidade temporal](https://www.cambridge.org/core/books/abs/multimedia-learning/temporal-contiguity-principle/2236655CB3759154DF148595FF2EC1FC): explicação junto do desenho ganhou em 8 de 8 testes (era com voz; para balão escrito é inferência ?).
- [Ginns 2006](https://doi.org/10.1016/j.learninstruc.2006.10.001): juntar partes relacionadas ajuda, mais em matéria difícil (só o resumo lido).
- [manim-voiceover, GitHub](https://github.com/ManimCommunity/manim-voiceover): cada trecho de fala preso à sua animação.
- Nenhuma fonte compara "tela muda" com "frase repetida" (?). Regra do piloto: toda tela com conta nova ganha a frase dela, dita uma vez.

## Estado de partida
- Piloto das 10 aulas GRAVADO em 30/11 (61 telas, `scripts/remendar-falas-dez.mts`, cópia em `~/backups-prepenem/explicacoes-antes-falas-dez-1796089250748.json`). Falta o ok dele olhando a tela.
- Resto: 356 telas "com conta muda" em 235 aulas (estimativa do programa, pode ter alarme falso; contagem refeita por comando antes de usar).
- 11 achados do aluno-do-zero abertos: lista em `docs/plano-explicacoes-confusas.md`, seção "Aluno do zero em 8 aulas".
- Commits do ramo `quadro-atual` sem push.

## Passos (cada leva = 20 aulas, na ordem de `mudas.json`)
1. Refazer a contagem: copiar `telas10.mts` (pasta de rascunho da sessão antiga, pode ter sumido; reescrever a partir da seção "Aluno do zero" e do critério: tela de lousa com 1 fala igual à da tela anterior e resultado novo depois do "=") e gerar a lista das 235 aulas. Dizer "N telas em M aulas" saído de comando.
2. Para cada leva: listar as telas (antes, tela, fala) num arquivo `docs/` ou rascunho; agente `escritor` (ou eu, se couber em ~30 telas) escreve as frases: curtas, uma por tela, só com o que o aluno já viu, letra da alternativa como "A letra D", conta dita por extenso.
3. Script da leva, copiado de `scripts/remendar-falas-dez.mts` (tem cópia antes, ensaio sem `--gravar`, confere que a frase não foi cortada). Rodar o ensaio com `DB_CONFIRMED=1` (só leitura).
4. `revisor-de-fatos` refaz as contas das frases novas antes de gravar.
5. Pablo grava com `! cd /home/pablo/prepenem-app && npx tsx scripts/remendar-falas-lote1.mts --gravar` (script de banco meu é negado no modo automático; ele roda).
6. Conferir por SQL 5 telas da leva e fotografar 3 telas (só o que mudou). Mostrar a ele.
7. Com o ok na Leva 1, seguir as outras em levas de 20, uma gravação por leva. Os 11 achados do aluno-do-zero entram nas levas das aulas deles (ou numa leva própria).
8. Fim: aluno-do-zero em 8 aulas novas, comparar com 7 de 8 de antes; travar a regra em teste (tela com conta nova sem frase); `git push` depois de `npm run build` e testes; conferir a Vercel.

## Cuidados
- Não gravar sem cópia do antes. Não abrir aba no navegador dele.
- Letra trocada (`2h` por `2l`): a busca já varreu 1.011 aulas e achou 1, corrigida.
- Gastar pouco: sem agente fora o `escritor` e o `revisor-de-fatos`; foto só do que mudou.
