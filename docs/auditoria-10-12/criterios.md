# Critérios para auditar CLAUDE.md, skills, subagentes, hooks e memória

Pesquisa de 10/12/2026. Entre aspas: frase da página aberta (em inglês). "?" = palpite sem fonte.
Fontes: [MEM] https://code.claude.com/docs/en/memory · [BP] https://code.claude.com/docs/en/best-practices
[SK] https://code.claude.com/docs/en/skills · [SUB] https://code.claude.com/docs/en/sub-agents · [HK] https://code.claude.com/docs/en/hooks-guide

## Tamanho e quantidade

1. Cada CLAUDE.md com menos de 200 linhas (`wc -l`). [MEM]: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence."
2. `@import` não conta como economia: somar os importados. [MEM]: imports "don't reduce its context cost".
3. MEMORY.md até 200 linhas e 25 KB, uma linha por item. [MEM]: "first 200 lines or 25KB"; "keep one line per entry... merge or drop stale entries". Vale também para memória de subagente [SUB].
4. Regra carregada sob demanda cabe no teto (`wc -m`): 40.000 caracteres em janela de 200 mil. [MEM]: "Claude receives only the start of it".
5. SKILL.md com menos de 500 linhas; o essencial no topo. [SK]: "Keep `SKILL.md` under 500 lines"; após compactar, "can keep only the start of an invoked skill".
6. Descrições de skill: caso de uso primeiro, até 1.536 caracteres; lista cabe em 1% da janela (`/doctor`, `/skill-doctor`). [SK]: "Claude Code drops some descriptions".
7. Menos regras ao mesmo tempo. IFScale: "even the best frontier models only achieve 68% accuracy at the max density of 500 instructions", com viés para as primeiras. https://arxiv.org/abs/2507.11538 (tarefa de palavras-chave, não de código).

## O que entra e o que sai

8. Só o que não se descobre lendo o repositório; sem mapa de pastas. [BP]: "Claude reads the repo itself. Only write down what isn't in there."
9. Arquivo de contexto não é ganho automático: "does not generally improve task success rates, while increasing inference cost by over 20% on average"; visão geral do repositório "not helpful"; práticas fora do padrão são úteis. https://arxiv.org/abs/2602.11988
10. Procedimento raro vai para skill ou regra com `paths`. [MEM]: usar skills para o que "don't need to be in context all the time". Falha medida em 35% dos arquivos ("Skill Leakage"). https://arxiv.org/html/2606.15828
11. Não repetir em texto o que linter ou formatador já cobra: "Lint Leakage", 62% dos arquivos; "Context Bloat", 42% (percentuais do resumo; a tabela do artigo dá os mesmos números como contagem). https://arxiv.org/html/2606.15828
12. Regra concreta e verificável. [MEM]: "Use 2-space indentation" é melhor que "format code nicely".
13. Sem empilhar IMPORTANT ou caixa alta. [BP]: "piling on emphasis mostly makes Claude over-apply the rule".
14. Todo caminho, comando e link citado existe. ctxlint: "File references in context that don't exist in your project". https://raw.githubusercontent.com/YawLabs/ctxlint/HEAD/README.md
15. Mesma regra em um lugar só. Redundância entre arquivos de instrução: ? (a fonte [MEM] só diz que a memória automática pula o que o CLAUDE.md já diz).

## Contradição

16. Nenhum par de regras opostas entre global, projeto, regras, skills e memória. [MEM]: "Claude may pick one arbitrarily"; entre usuário e projeto, "Neither set overrides the other".
17. Não contar com hierarquia para resolver conflito: separação sistema/usuário "fails to establish a reliable instruction hierarchy" https://arxiv.org/abs/2502.15851 ; melhor modelo aberto "only achieves 48% accuracy" em conflitos https://arxiv.org/abs/2502.08745
18. Rodar `/doctor prompt-audit` periodicamente. [MEM]: acha referência inexistente, contradição e instrução feita para modelo antigo; não muda nada sozinho.
19. Contraprova a registrar: em 1.650 sessões, tamanho e conflito não tiveram efeito detectável; a obediência caiu ao longo da sessão ("5.6% lower odds of compliance per step", achado exploratório; 2 projetos TypeScript). https://arxiv.org/abs/2605.10039

## Hooks e subagentes

20. Regra sem exceção vira hook ou regra de bloqueio, não texto. [BP]: "If something has to happen every time, make it a hook, a deny rule, or a managed setting". Preferência não vira hook.
21. Bloqueio real usa hook de comando com `exit 2` (ou `deny`); hook com modelo não é determinístico. [HK] e [BP]: "A `prompt` or `agent` hook asks *another model* to decide".
22. Testar cada hook disparando o caso proibido; ler `claude --debug`. [HK]: campo fora do lugar é ignorado "without reporting an error".
23. Subagente: descrição curta, detalhe no corpo. [SUB]: "Those descriptions take up context, so keep them short."
24. Ferramentas mínimas; "somente leitura" com Bash não é. [SUB]: "The subagent can still change files through Bash."
25. Regra que o subagente precisa vai no pedido: Explore e Plan não leem CLAUDE.md. [SUB]: "restate it in the prompt".

## Como testar se o agente obedece

26. Começar com "20-50 simple tasks drawn from real failures". https://anthropic.com/engineering/demystifying-evals-for-ai-agents
27. Testar quando a regra deve e quando não deve agir: "One-sided evals create one-sided optimization." (mesmo link)
28. Várias tentativas por caso, corretor por programa quando der, nota no resultado e não no caminho, e ler as conversas. (mesmo link)
29. Comparar com e sem a skill, em sessão nova. [SK]: "run each one in a fresh session with the skill available and again with it turned off".
30. Medir duas coisas separadas: disparou? fez certo? [SK]: "Seeing a skill trigger tells you Claude found it, not that it did what you intended."
31. Testar no meio e no fim de sessão longa, não só no começo (decorre do item 19). Ver o que carregou com o hook `InstructionsLoaded` [MEM].
32. Revisor em contexto limpo. [BP]: "A fresh reviewer does help, because it hasn't seen your reasoning".

## Linters prontos (li o README; não instalei nem testei)

- ctxlint: caminhos quebrados, contradições, redundância, tokens, hooks mortos, segredos. (link no item 14)
- agnix: CLAUDE.md, SKILL.md, hooks, MCP; "788" regras, 516 estrelas. https://github.com/agent-sh/agnix
- skillsaw: contradições, linguagem fraca, orçamento de instruções, sem limites descritos. https://raw.githubusercontent.com/stbenjam/skillsaw/HEAD/README.md

Conferência (10/12/2026, segundo agente reabriu 6 páginas): 6 de 6 existem; 2 frases tinham sido cortadas e foram completadas. Os itens com outras fontes não foram reabertos.
