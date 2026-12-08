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
