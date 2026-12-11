# Plano: varredura de regras, agentes e skills (10/12/2026)

Segue a skill global `plano-do-pablo`. A medida do passo 2 virou o `scripts/claude-config/fiscal.py`.

**Entendi:** achar contradição, regra velha, ponteiro quebrado e prática errada em tudo que instrui o
assistente, julgar com base em pesquisa, consertar e testar.

**Pronto quando:** (1) programa de checagem com 0 ponteiro quebrado; (2) toda contradição confirmada
resolvida ou listada para decisão; (3) travas rodando e pegando um defeito plantado.

**Riscos e travas:** apagar regra dita pelo dono (juntar, nunca apagar; cópia em
`~/backups-prepenem/instrucoes-antes-2026-12-10.tgz`); relatório de agente inventado (conferir cada
achado no arquivo); mexer em permissão (fora do alcance: vira script para o dono rodar).

| # | Passo | Quem | Custo previsto | Prova |
|---|---|---|---|---|
| 0 | Cópia de segurança | eu | feito | tgz no disco |
| 1 | Critérios: documentação oficial e estudos, com link | 1 agente | ~80 mil | `criterios.md` |
| 2 | Medida por programa: tamanho, ponteiro quebrado, regra repetida | eu | baixo | `medida.md` |
| 3 | Leitura: (a) projeto, (b) global e memória | 2 agentes | ~250 mil | achados com arquivo:linha |
| 4 | Conferir cada achado | eu | médio | marcado confirmado/falso |
| 5 | Julgamento (bom e ruim) e segunda opinião (`agy`) | eu | baixo | `relatorio.md` |
| 6 | Consertar por gravidade, 1 assunto por commit | eu | médio | commits |
| 7 | Testar: travas, vitest, aluno cego com defeito plantado | eu + 1 agente | ~60 mil | saída dos comandos |
| 8 | Fechar: fiz X de Y, o que ficou para o dono decidir | eu | baixo | resumo |

Achado sobre arquivo fora do repositório (config global, memória) vai para
`~/.claude/auditoria-2026-12-10.md`, não para este repositório público.
