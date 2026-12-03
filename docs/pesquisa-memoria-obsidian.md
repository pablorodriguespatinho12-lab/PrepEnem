# Claude Code + Obsidian como memória (pesquisa de 03/12/2026)

## Vídeo
[CLAUDE CODE + OBSIDIAN (carlos dev)](https://www.youtube.com/watch?v=QvVL8QhmkPw): pasta de arquivos `.md`
aberta no Obsidian e usada pelo Claude Code como memória. Lido pela legenda automática.
A economia de tokens é afirmada no vídeo, sem medição.

## Fontes
- [Documentação de memória do Claude Code](https://code.claude.com/docs/en/memory): `CLAUDE.md` com menos de 200 linhas;
  do `MEMORY.md` carregam as primeiras 200 linhas ou 25 KB; as outras notas são lidas sob demanda.
- [Anthropic, componentes da memória de agente (06/11/2026)](https://www.anthropic.com/research/components-of-agent-memory):
  "dreaming" = reorganizar as notas fora da tarefa, corrigindo erros.
- [Karpathy, llm-wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): índice + notas ligadas +
  faxina periódica (contradição, nota velha, nota solta). Obsidian só como visualizador.
- [Gloaguen e outros, arXiv 2602.11988](https://arxiv.org/abs/2602.11988): arquivo de contexto aumentou o custo em mais de 20%;
  os gerados por IA reduziram um pouco o acerto; recomendação: só o mínimo.
- [Khatri, arXiv 2607.27250](https://arxiv.org/abs/2607.27250): 288 execuções, a estratégia de contexto não mudou o acerto
  de forma mensurável (limite de 10 a 15 pontos).
- [Onde a wiki no Obsidian para de escalar](https://blog.bilibov.com/claude-code-obsidian-llm-wiki-limits/): índice grande custa em toda consulta.
- GitHub (estrelas em 03/12/2026): `AgriciDaniel/claude-obsidian` 16915, `YishenTu/claudian` 16169,
  `eugeniughelbur/obsidian-second-brain` 5550. Licença MIT. Não testados aqui.
- Fonte de Stanford sobre este tema: não encontrada nesta busca.

## Medido aqui (03/12/2026)
- 83 notas além do `MEMORY.md` na pasta principal, 0 fora do índice, 0 ligações mortas no índice.
- `MEMORY.md`: 85 linhas (limite 200), 10 KB (limite 25 KB).
- 9 linhas do índice dizem "começar aqui".

## Conclusão
Não instalar plugin nem trocar o sistema: ele já é o mesmo do vídeo. O ganho provável (?) está na faxina:
um só "começar aqui" e notas vencidas no `arquivo/`. Obsidian serve para o Pablo enxergar a pasta.

## Segunda rodada: vale para todas as sessões?
- Documentação oficial: a memória automática é por repositório; `~/.claude/CLAUDE.md` e `~/.claude/rules/` valem em todos.
- [Pedido de memória global, issue 83831](https://github.com/anthropics/claude-code/issues/83831) (fechado por inatividade):
  o contorno `autoMemoryDirectory` junta todos os projetos num índice só, com limite de 200 linhas / 25 KB.
- [gethrbr](https://gethrbr.com/blog/claude-code-second-brain): nota do cofre só é lida se o Claude decidir abrir.
- Medido (contagem recursiva): PrepEnem 117 notas (62 de correção), logica-app 42, pasta pessoal 12.
  Quantas das 62 valem em todo projeto: não conferido (?).
- `CLAUDE.md` global 78 linhas + `licoes.md` 27 = 105.
- Julgamento: Obsidian não muda o que o Claude carrega. O que falta é subir correção geral do projeto para o global.
