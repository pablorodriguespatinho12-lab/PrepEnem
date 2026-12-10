# Auditoria só leitura das instruções do projeto (10/12/2026)

Ordem: do mais grave ao menos grave. "..." corta o meio de um trecho, sem mudar palavras.
Atalhos: `S/` = `.claude/skills/`, `A/` = `.claude/agents/`, `H/` = `.claude/hooks/`, `N/` = `docs/nivel-acima/`.

## Graves

**1. Hook furado: db-guard não vê script com opção antes do caminho**
- `H/db-guard.sh:27`: `'(tsx|ts-node|node)[[:space:]]+[^[:space:]]*scripts/'`
- `S/decisoes-prepenem/SKILL.md:210`: `npx tsx --env-file=.env scripts/testar-tutor.ts 3 [Matéria]`
- Problema: a regex exige `scripts/` na palavra logo depois de `tsx`, então o comando documentado passa sem aviso no banco de produção (por leitura da regex; o teste não foi executado).
- Conserto: trocar por `(tsx|ts-node|node)([[:space:]]+[^;&|]*)?[[:space:]/]scripts/` e testar os dois formatos.

**2. Regra vencida que apagaria os cabeçalhos de segurança**
- `S/vercel-deploy-checklist/SKILL.md:16,19`: "`next.config.js` deve ficar vazio/mínimo" e "O arquivo correto hoje está vazio (0 linhas)."
- `next.config.js:1,18`: "Cabeçalhos de segurança fixos (12/11/2026, skill seguranca-site-nextjs)." e `async headers() {` (21 linhas).
- Problema: quem seguir o checklist num build quebrado esvazia o arquivo e tira HSTS, X-Frame-Options e o resto.
- Conserto: reescrever o item 1: manter `headers()`; proibir só `outputFileTracingRoot` e `output`.

**3. Push: três regras diferentes**
- `CLAUDE.md:54`: "Push é meu desde 12/11/2026 (o Pablo autorizou sempre), depois de build e testes."
- `S/combinar-skills/SKILL.md:26-27,43`: "no fim UM comando `!` de git para o Pablo" e "commit (push é do Pablo)"
- `.claude/settings.json:12`: `"Bash(git push*)",` (lista `ask`)
- Problema: não dá para empurrar sozinho, deixar para ele e ainda pedir permissão.
- Conserto: corrigir as duas linhas de `combinar-skills` e, por script que ele roda, tirar `git push*` de `ask`.

**4. Questão nova: três moldes de aula obrigatórios ao mesmo tempo**
- `CLAUDE.md:80-81`: "**TODA questão nova leva a explicação em BLOCOS com lousa, no estilo das 92 de exatas**"
- `N/regras-do-pablo.md:24`: "Molde do robô: dados, equação em letras, uma letra por tela, volta na equação, \"Sua vez\""
- `N/regras-do-pablo.md:31`: "tem aula em LOUSA (quadro do Universo Narrado), não o molde do robô"
- Problema: a regra 8 manda o molde que a 15 proíbe, e nenhuma é o molde em blocos de 09/12.
- Conserto: marcar 8, 15, 18 e 24 como vencidas ou dizer a que questões ainda valem, apontando `padrao-aprovado.md`.

**5. aluno-do-zero cobra o que o Pablo mandou apagar**
- `A/aluno-do-zero.md:290-291`: "Cobrar FAV e TOT da questão toda (84 e 504), o porquê do × e o agrupamento em trios"
- `N/padrao-aprovado.md:101-102`: "(REVISTA em 07/12/2026: Pablo mandou apagar o bloco \"todas as ordens\" ... sem 504 nem 84.)"
- Problema: o revisor devolve como falha a aula que segue a regra vigente.
- Conserto: apagar o tipo 54.

**6. Contagem: "e com 6 cartões?" é obrigatório e proibido**
- `N/padrao-aprovado.md:115`: "depois, mostrar que listar não serve em tamanho maior (6 cartões = 720)." e `A/aluno-do-zero.md:299`: "\"E se fossem 6 cartões?\" Cobrar a conta por lugares"
- `N/padrao-aprovado.md:118`: "Pergunta dele no chat (\"e com 6 cartões?\") não vira quadro de resposta"; `:131`: "**Não repetir o mesmo método com número maior**"
- Problema: regras 36 e 37/40 não podem ser cumpridas juntas.
- Conserto: tirar o trecho do número maior da regra 36 e do tipo 57.

**7. Celular: não fotografar e fotografar**
- `N/regras-do-pablo.md:39`: "Por enquanto SÓ computador (1366 px); celular fica para depois, não fotografar nem consertar 390 px"
- `A/inspetor-visual.md:26`: "Fotografe nas larguras 375, 768 e 1440" e `A/escritor.md:43`: "(390 px: quebrar em linhas)"
- Problema: dois agentes recebem ordem oposta à regra 23 (de 24/11; a do escritor é de 26/11).
- Conserto: perguntar qual vale hoje e escrever uma linha só.

**8. Animação em explicação: proibida em um lugar, decisão fechada em outro**
- `N/padrao-aprovado.md:237`: "explicação SEMPRE em papel parado. Nada de animação em pixel"
- `S/decisoes-prepenem/SKILL.md:317`: "O movimento do desenho continua com \"reduzir movimento\", só mais lento (explica, como o flip)."; `:144-145`: "O traço **continua se desenhando com \"reduzir movimento\"**"
- Problema: a skill que se diz fonte de verdade ainda manda animar aula; não diz se a regra 59 alcança lousa e "Aula em desenho".
- Conserto: anotar em `decisoes-prepenem` o alcance da regra 59 (o que ficou vencido e o que continua).

**9. Pedido do escritor manda ler só até a regra 58**
- `N/pedido-escritor-lote.md:6`: "Leia `docs/nivel-acima/padrao-aprovado.md` (regras 1 a 58)"
- `N/padrao-aprovado.md:241`: "**Regra 61 (Pablo, 10/12/2026, planos de celular; vale para TODA questão de Funções):**"
- Problema: 59 (papel parado), 60 (t²) e 61 (f(x)) ficam fora do pedido.
- Conserto: "Leia o arquivo inteiro", sem número.

**10. Porteiro de teste não olha as questões novas**
- `CLAUDE.md:76`: "DEPOIS: `npx vitest run data/revisao-final/nivel-acima-regras.test.ts ...`"
- `data/revisao-final/nivel-acima-regras.test.ts:20`: `const NOVOS = ['fisica-acima-novas.json', 'matematica-aritmetica-novas.json', 'matematica-acima-novas.json'];`
- Problema: o fluxo atual (`montar-leva-N.py`, HTML, banco) não passa por esses 3 JSON; o teste fica verde sem conferir nada novo.
- Conserto: apontar `conferir-amostra.cjs` como trava das aulas em blocos, ou incluir as fontes novas no teste.

**11. Trava prometida que não existe**
- `N/regras-do-pablo.md:40`: "teste da fase 3 (média de telas `eq` entre 70 e 90%, nunca exigir 80% exato por aula)"
- `lib/aula-lousa/equacao.test.ts:16` (único teste de `eq` achado): "põe uma legenda cinza embaixo de cada peça que tem legenda, no mesmo x"
- Problema: busca por "70...90", "média de telas" e "fase 3" nos `*.test.ts` de `lib` e `data` não achou nada.
- Conserto: trocar a coluna "Confere" da regra 24 para "processo" ou escrever o teste.

**12. Stop hook grava PASS quando tsc ou teste estoura o tempo**
- `H/typecheck.sh:44,46`: "# timeout/tsc travado: não trava o fluxo nem grava estado enganoso." / "estado não atualizado."
- `H/verificar-antes-de-parar.sh:45,55,61`: `TIPOS=$(timeout 90 "$TSC" ...` ... `echo "PASS" > "$STATE_DIR/prepenem-typecheck.state"` ... `[ $CODIGO -ne 124 ]`
- Problema: tsc cortado dá `TIPOS` vazio, vira PASS e libera o commit; vitest cortado salva a assinatura e não roda de novo.
- Conserto: guardar o código de saída e, se 124, sair sem gravar PASS nem assinatura.

**13. push-guard barra "commit e push" no mesmo comando**
- `H/push-guard.sh:2,39`: "impede `git push` que não leva nada" / `if [ "$AHEAD" = "0" ]; then`
- `CLAUDE.md:54`: "Push é meu desde 12/11/2026"
- Problema: o hook roda antes do comando; em `git commit ... && git push` ainda há 0 commits à frente e bloqueia um push que levaria o commit.
- Conserto: liberar quando o mesmo comando tem `git commit` antes do `git push`.

**14. DB_CONFIRMED: colar no pedido e proibir**
- `S/distribuir-trabalho/SKILL.md:64`: "Script e guardas da máquina colados no pedido (sem heredoc; `DB_CONFIRMED=1`)"
- `A/escritor.md:37`: "não ponha `DB_CONFIRMED=1` nem contorne por conta própria"
- Problema: o orquestrador manda colar o que o agente é proibido de usar.
- Conserto: na linha do porteiro, "agente não usa `DB_CONFIRMED`; comando barrado volta para mim".

## Médios

**15. Largura de barra: padrão a seguir e violação a reportar**
- `S/animation-system/SKILL.md:26`: "| Barra de progresso | `initial={{ width: 0 }}` → `animate={{ width: '${pct}%' }}`"
- `A/revisor-adversarial.md:44-45`: "animação de width/height/top/left" (decisão desfeita); `S/medir-fluidez/SKILL.md:46`: "Ref + `scaleX` + rAF = 0."
- Conserto: trocar o padrão da barra por `scaleX`.

**16. Duração do flip contradiz a própria tabela**
- `S/animation-system/SKILL.md:38-39`: "500–600ms só para o flip 3D (efeito físico, spring)."
- Mesmo arquivo, tabela: "`duration: 0.42, ease: [0.2, 0.8, 0.2, 1] }}` (firme, sem quique de mola)"
- Conserto: "flip 420 ms, sem mola".

**17. Identidade visual: editorial teal, "em aberto" e Jardim ao mesmo tempo**
- `S/combinar-skills/SKILL.md:50-51`: "editorial, teal Clareza, Fraunces + Source Serif 4 + DM Sans"; `A/inspetor-visual.md:44`: "A direção é editorial: título em Fraunces"
- `S/decisoes-prepenem/SKILL.md:27-28`: "Aberto para o redesign: tipografia, escala ... Nada disso está decidido"; `:38-39`: "verde claro, serifa, pintura na capa, sem pixel. É o **padrão**"
- Problema: Jardim é o padrão e Sora entrou em 26/11; quem audita pela editorial reprova o aprovado.
- Conserto: uma seção "direção atual" em `decisoes-prepenem`; os outros só apontam.

**18. Aula "Antes" com 2 exercícios que não aparecem mais**
- `N/regras-do-pablo.md:22`: "vira aula \"Antes\" (aula + 2 exercícios)"; `A/aluno-do-zero.md:175-176`: "isso é aula \"Antes\" ... com 2 exercícios"
- `S/decisoes-prepenem/SKILL.md:363-365`: "**Sem exercício no meio** ... a aula \"Antes\" mostra só a explicação; os 2 exercícios ficam no JSON, fora da tela."
- Conserto: nos dois, "aula Antes só com a explicação".

**19. Skills citadas no ritual estão desligadas**
- `CLAUDE.md:9`: "`write-a-skill` → `ln-162-skill-reviewer`"; `S/desenhar-skill/SKILL.md:50`: "Validar com `ln-162-skill-reviewer`"
- No disco: `~/.claude/skills-disabled/write-a-skill`, `~/.claude/skills-disabled/ln-162-skill-reviewer` (e `design-taste-frontend`, citada em `S/combinar-skills/SKILL.md:48`).
- Conserto: usar `anthropic-skills:skill-creator` e apagar as outras citações (também em `combinar-skills:19`).

**20. aluno-do-zero: filtro das 7 perguntas e "não fala de layout" matam tipos que ele deve achar**
- `A/aluno-do-zero.md:333`: "Pergunta que nenhuma das 7 gera, não faça."; `:386`: "Não fala de layout, cor ou código."
- Mesmo arquivo `:225`: "**Partes coladas:**"; `:254`: "**Desenho lotado de número.**" (e o agente só lê texto)
- Conserto: tirar os tipos visuais (34, 43) do agente, que o `conferir-amostra.cjs` já cobre em parte, e limitar o filtro às dúvidas de texto.

**21. Teto de quadros em três valores**
- `N/pedido-escritor-lote.md:11`: "8 a 16 quadros"
- `N/padrao-aprovado.md:61`: "cerca de 18 quadros no máximo"; `A/aluno-do-zero.md:274`: "passa de 20 quadros"
- Conserto: um número só em `padrao-aprovado.md`.

**22. "Exemplo só com letras": o escopo divergiu**
- `N/padrao-aprovado.md:126`: "**Exemplo hipotético usa SÓ letras, sem valor (a < b < c)** em todos os quadros de"
- `A/aluno-do-zero.md:308`: "SÓ em questão de contagem e ordem" (e a regra 51 pede o caso com número antes da letra)
- Conserto: escrever o escopo "contagem e ordem" na regra 39.

**23. conferir-amostra afrouxa na tela de alternativas**
- `N/padrao-aprovado.md:23-24`: "pelo menos 14 px entre equações e desenhos ... Quem confere: `node docs/nivel-acima/conferir-amostra.cjs <html>`."
- `N/conferir-amostra.cjs:28,32`: `const minimo = s.querySelector('.al') ? 6 : folga;` e `if (!s.querySelector('.al')) {` (pula a fração; a linha 38 pula a raiz)
- Problema: "0 achados" não garante as regras 12, 19 e 22 nos quadros com alternativas; o tracejado da 12 não é medido.
- Conserto: anotar a exceção nas regras ou checar também esses quadros.

**24. "Tarefa pequena sem skill extra" contra "carregue explicar-ao-pablo sempre"**
- `CLAUDE.md:18-19`: "tarefa pequena = sem agente, sem skill além da que governa o arquivo (e `token-economy`)"
- `CLAUDE.md:20`: "toda mensagem final passa por `explicar-ao-pablo`"; `H/skill-rules.json:3`: `"sempre": ["explicar-ao-pablo"],`
- Conserto: na regra 7, "(e `token-economy`, `explicar-ao-pablo`)".

**25. O hook lembra a skill errada como "sempre"**
- `CLAUDE.md:6`: "**Carregue `token-economy` em TODA tarefa**"
- `H/skill-rules.json:3`: `"sempre": ["explicar-ao-pablo"],`
- Conserto: pôr `token-economy` na lista `sempre`.

**26. Três textos descrevem um db-guard que não é o do disco**
- `S/prisma-neon-safety/SKILL.md:28`: "o `db-guard` barra `tsx scripts/` e `db pull`"; `S/montar-referencia/SKILL.md:52`: "barra **qualquer** comando com"; `S/verificacao-local/SKILL.md:165`: "o db-guard barra todo `scripts/`"
- `H/db-guard.sh:27,31`: `(tsx|ts-node|node)[[:space:]]+[^[:space:]]*scripts/` e "`db pull --print` só lê o schema"
- Conserto: depois do achado 1, uma descrição só, no cabeçalho do hook.

## Menores

**27. CLAUDE.md conta 14 regras; são 28**
- `CLAUDE.md:75`: "`docs/nivel-acima/regras-do-pablo.md` (14 regras, fonte e quem confere cada uma)"
- `N/regras-do-pablo.md:40` e seguintes: a tabela vai até "| 28 |" (`grep -cE '^\| [0-9]+ \|'` = 28)
- Conserto: tirar o número.

**28. Quem busca código: `Explore` ou `explorador`**
- `S/distribuir-trabalho/SKILL.md:17`: "| `Explore` | \"onde está X\", quem chama quem"
- `CLAUDE.md:41`: "`explorador`: busca em mais de 5 arquivos"
- Conserto: trocar `Explore` por `explorador` em `distribuir-trabalho` e `token-economy`.

**29. animation-system ainda ensina o fundo pixel removido**
- `S/animation-system/SKILL.md:30`: "| Mundo pixel (prova e Início, 12/11/2026) | Imagem desenhada uma vez em canvas vira fundo CSS"
- `S/decisoes-prepenem/SKILL.md:603-604`: "**Fundo da serra em pixel REMOVIDO (30/11/2026):** `MundoPixel`, `.mundo-veu` e o CSS `.mundo-pixel`/`.mp-*` já não existiam"
- Conserto: apagar a linha da tabela; marcar em `medir-fluidez` que os casos do mundo pixel são história.

**30. verificacao-local manda usar o comando que ela diz que mente**
- `S/verificacao-local/SKILL.md:23`: "Ao terminar:" / "`kill $(lsof -t -i:3000)`."
- Mesmo arquivo `:31`: "`lsof -t -i:3000` **mente** aqui: ele não enxergou os processos. Use `ss`"
- Conserto: na primeira seção, encerrar pelo PID de `ss -ltnp`.
