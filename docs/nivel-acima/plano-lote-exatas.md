# Lote: levar o padrão aprovado às questões de nível acima (só exatas)

Ok do Pablo em 08/12/2026 (caixinha): "Sim, e descansa". Ele não testa uma por uma; usa o botão "Não entendi" ao estudar.

## Limites que ele aprovou
- Só Matemática e Física. Biologia, Química e Humanas ficam de lado.
- Questão que ele já respondeu **não muda de alternativa**.
- Primeiro o site mostra os blocos; depois as questões, em levas pequenas.

## Passos
1. Tocador da aula no site: blocos com nome e botões, tabela de contas alinhada. Conferir na tela, build, push.
2. Contar no banco as questões de exatas de nível acima e separar as já respondidas.
3. Leva 1 (poucas questões): escrever pela receita (`padrao-aprovado.md`), `conferir`, aluno-do-zero, revisor-de-fatos,
   cópia de segurança, gravar. Medir o custo da leva antes de seguir.
4. Levas seguintes; as 8 marcas "Não entendi" abertas entram na primeira.

## Feito em 08/12/2026
- Passo 1: blocos no site (PR 128, Vercel ok). Tela nova leva `bloco: "Nome"`; só vale se TODAS as telas tiverem.
  Contas alinhadas: usar `tx` com `ancora` `end`/`start` nas colunas (não precisou de peça nova).
- Passo 2 (SQL): exatas de nível acima = 92 (Matemática 55, Física 37); já respondidas por ele = 5 (Matemática).
- Falta: passo 3. Gravar no banco já foi negado ao modo automático antes (30/11): se negar, ele roda com `!`.

## Orquestração do passo 3 (pedido dele, 08/12/2026: econômico, estruturado, sem erro; aluno do zero em TUDO)
Levas de 5 questões (92 = 19 levas). Ordem do barato ao caro; leva só é gravada depois dos 6 itens.
1. `escritor` (um só, reaproveitado com SendMessage) escreve as 5 pela receita; recebe colado o trecho das regras.
2. Programa, custo zero: `validarLousa`, conta verdadeira, bloco em todas as telas, nada fora da tela (400 x 280),
   variável antes do "=". Falha nova que programa pega vira teste.
3. `revisor-de-fatos`: conta e gabarito das 5.
4. `aluno-do-zero` (Haiku): lê as 5; EU confiro cada reclamação e anoto o erro dele no arquivo do agente.
5. Eu fotografo 1 ou 2 aulas da leva no site.
6. Cópia do antes em `~/backups-prepenem/`, gravar, conferir por SQL.

Começar pelas marcadas "Não entendi" (`d2-escada-mat-ita-ari-00b` tinha 8 marcas em 04/12).
Custo medido em 24/11 (outra frente): aluno do zero 14 mil tokens/questão, gabarito 8,6 mil/questão. Para 92 só o
aluno dá ~1,3 milhão. O custo de escrever é palpite (?): medir `/usage` antes e depois da leva 1 e decidir o ritmo.
A divisão em 5 e a ordem são escolha minha, sem estudo externo citado (?).
Na 1ª leva, antes de tudo: fazer o programa que transforma o texto da aula nas telas do site (ainda não existe).


## Leva 1 (08/12/2026): as aulas já aprovadas em papel
- No site: roldana (din-01), trem (cin-01), turma (est-01), cartões (com-01), bolo (fun-00a). Conferido por foto em 2.
- Programa: `scripts/amostra-para-lousa.mts` (mede o HTML aprovado) e `scripts/gravar-lousa-amostra.ts` (grava com cópia).
  Cópia do antes: `~/backups-prepenem/lousa-amostra-antes-2026-12-08T16h55.json`. Custo de agente: zero.
- Falta quadrados (pla-01): as alternativas aprovadas (contas) não batem com as do banco em C, D e E; ele nunca respondeu,
  então trocar no banco e conferir cópias de texto na explicação.
- Falta álcool (ari-00b, 8 marcas "Não entendi") e lago: a aula aprovada só existe no artefato; salvar o HTML no repositório.
- 08/12 14h: quadrados gravado com as alternativas em conta (A a E trocadas; nunca respondida). Erro meu na 1ª gravação:
  o programa só pintava retângulo e tudo de amarelo (ponte do trem saiu amarela, 4º quadrado sem cor). Depois de copiar
  desenho, comparar COR a cor com o texto da tela ("azul", "amarela", "vermelha").
- 08/12 14h40: álcool (ari-00b) e lago (acima-mat-03) no site; 8 marcas "Não entendi" fechadas. Sem a tela final de
  alternativas (não batiam com o banco). HTML em `amostra-alcool.html` e `amostra-lago.html`.
- **Feitas 8 de 92. Faltam 84, todas precisam de texto novo** (não há mais aula aprovada em papel).

## Leva 2 (08/12/2026): cubo, espelho, fio, caixas, função
- Escritas (`montar-leva-2.py`), conferidor 0 achados, revisor-de-fatos 0 erros de conta, aluno-do-zero lido e consertado.
- Custo: escritor 140 mil, revisor 59 mil, aluno 63 mil tokens (262 mil para 5 aulas).
- GRAVADAS em 08/12 15h30 (SQL: 5 de 5; cópia `lousa-amostra-antes-2026-12-08T18h32.json`); 62 telas fotografadas.
- Defeito achado nas fotos: negrito grudava a palavra vizinha ("volumeaumenta"). Conversor consertado, com trava em
  `amostra-para-lousa.mts`; 13 de 13 convertidas com o mesmo texto e nº de telas do banco.
- **Falta regravar as 13** (negado à trava automática): `! bash docs/nivel-acima/regravar-copiadas.sh --gravar`.

## Levas 3 e 4 (08/12/2026)
- 10 aulas (`montar-leva-3.py`, `montar-leva-4.py`), 2 escritores em paralelo; revisor: contas 10 de 10, 2 frases consertadas;
  aluno-do-zero: 19 pontos, devolvidos aos mesmos escritores. 103 telas fotografadas.
- Conversor: parte caminho de grade, junta pintura em faixas e não gruda linha de mais de 80 letras.
- GRAVADAS as 23 em 08/12 16h40 (cópia `lousa-amostra-antes-2026-12-08T19h39.json`). **23 de 92; faltam 69.** Próxima: leva 5.

## Todas as 69 restantes (pedido dele, 08/12: "já faz tudo as de exatas")
- Lotes 05 a 18 (5 cada, o 18 com 4), dados em `<scratchpad>/lotes/lote-NN.json`; pedido em `pedido-escritor-lote.md`.
- Ondas de 4 escritores (05-08, 09-12, 13-16, 17-18). Por onda: converter, revisor-de-fatos, aluno-do-zero, conserto,
  fotos, somar pares em `regravar-copiadas.sh`, commit. Ele grava com 1 comando.

## FECHADO em 09/12/2026: 92 de 92
- As 69 restantes: lotes 05-10 (Física) e 11-18 (Matemática; os 3 `cmwz...` só existem no banco, ver `questoes-so-no-banco.json`).
  Pacotes de questões: `separar-lotes.py` → `lotes/`. Lista gravada: `pares-novas-69.txt`; comando: `gravar-novas-69.sh --gravar`.
- Conferência: revisor-de-fatos 69 de 69 gabaritos; aluno-do-zero ~87 travas, todas devolvidas e consertadas; 778 telas
  olhadas por programa (texto encavalado); depois de gravar, rota real do site leu 92 de 92 (`scripts/_ler-aula-real.mts`).
- Gravadas em 09/12 12h21 (cópia `lousa-amostra-antes-2026-12-09T12h21.json`); as 3 sem ficha ganharam ficha nova.
- Achados no caminho: conversor pintava cor clara de preto (16 aulas, corrigido); "Mostrar tudo" sumia o amarelo com
  "reduzir movimento" (CSS, corrigido); `texto-amostra.cjs` achatava fração riscada ("73").
- Enunciados com furo (não mexidos, precisam do ok dele): pneu `d2-escada-fis-ter-02`, campanha `cmwz9ebf9000p12thg3zd8fad`.
