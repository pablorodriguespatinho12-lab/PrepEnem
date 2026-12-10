---
name: verificacao-local
description: "Use ao verificar comportamento real da UI no navegador com Playwright, ou ao precisar de sessão autenticada local no PrepEnem. Evita redescobrir o formato do cookie/JWT do NextAuth — isso custou ~8 chamadas de ferramenta uma vez."
---

# Verificação local no navegador — PrepEnem

Ler código não prova comportamento. Duas vezes neste projeto o diagnóstico
"óbvio" pelo código estava errado e só o navegador mostrou a verdade (o flip
do flashcard sob reduced-motion; o dashboard "mostrando 0%" que na verdade
renderizava certo). Mas autenticar custa caro se for redescoberto — este
documento existe para isso não acontecer de novo.

## Subir o dev server

```bash
nohup npm run dev > /tmp/.../scratchpad/dev-server.log 2>&1 &
disown
sleep 8 && tail -5 /tmp/.../scratchpad/dev-server.log
```

Sempre em background com log em arquivo. Ao terminar:
achar o PID com `ss -ltnp | grep 3000` e encerrar pelo número (`lsof` mente aqui).

### Antes de acreditar em qualquer medição: um servidor só

Três sintomas custaram uma hora numa sessão e todos tinham a mesma causa —
**servidores de dev órfãos acumulados**. Página renderizando em branco, rota
respondendo 404 sem compilar, `_next/static/chunks/main-app.js` em 404.

`lsof -t -i:3000` **mente** aqui: ele não enxergou os processos. Use `ss`:

```bash
ss -ltnp | grep -E ':300[0-9]'      # mostra PID real de cada porta
kill -9 <pids>
```

O que gera os órfãos: cada `npm run dev` que acha a porta ocupada sobe na
seguinte (3001, 3002...) e o log diz `⚠ Port 3000 is in use`. **Sempre
confira a linha `- Local:` do log** — se não for `:3000`, você está medindo
um servidor e testando outro.

Duas regras que evitam tudo isso:

1. **Nunca rode `npm run build` com o dev server no ar.** O build sobrescreve
   `.next/` e o dev passa a servir chunks que não existem mais. Pare o dev,
   rode o build, suba o dev de novo.
2. **Rota nova criada com o dev já rodando pode ficar 404 pra sempre** — o
   watcher não a registra. Resolve com `touch app/<rota>/page.tsx`. E **um
   `touch` em lote (`find ... -exec touch {} +`) não funciona**: o watcher
   debounce e ignora. Toque um arquivo por vez, com pausa.

## Sessão autenticada — sem tocar na senha de ninguém

Não tente fazer login pela tela nem peça a senha ao usuário. Gere um JWT
válido direto, com o mesmo segredo que o app usa:

```js
const { loadEnvConfig } = require('@next/env');
loadEnvConfig(process.cwd());
const { PrismaClient } = require('@prisma/client');
const { encode } = require('next-auth/jwt');
const prisma = new PrismaClient();
const user = await prisma.user.findUnique({ where: { username: 'pablo123' } });
const token = await encode({
  token: {
    name: user.name, email: user.email ?? user.username, sub: user.id,
    id: user.id, role: user.role, themeColor: user.themeColor,
    lastValidated: Date.now(),          // senão o callback jwt revalida na hora
  },
  secret: process.env.NEXTAUTH_SECRET,
  maxAge: 86400,                        // NÃO use 3600 — expira no meio da sessão
});
```

### As duas pegadinhas que custaram tempo

1. **Nome do cookie.** `NEXTAUTH_URL` deste projeto é `https://...`, então o
   NextAuth espera o prefixo seguro. Usar `next-auth.session-token` retorna
   `{"error":"Não autenticado"}` sem explicar nada. O certo:

   ```js
   await context.addCookies([{
     name: '__Secure-next-auth.session-token',   // com o prefixo!
     value: token, domain: 'localhost', path: '/',
     httpOnly: true, secure: true, sameSite: 'Lax',
   }]);
   ```

2. **`maxAge` curto expira no meio do trabalho.** O sintoma é `JWTExpired`
   no log do dev server e a página voltando a renderizar deslogada — parece
   bug da aplicação e não é. Use 86400.

Grave o token num arquivo do scratchpad e **apague ao terminar** — não deixe
credencial de sessão sobrando no disco.

## Janela por cima da tela: fotografe a tela inteira

26/11/2026: a aula abria com o fundo claro chapado (`content-visibility: hidden`
esconde os filhos, e a cor do próprio elemento continua). Todas as fotos eram só
de `.lousa-quadro`. Mudou aula, diálogo ou algo que esconde o fundo: uma foto da
página inteira, abrindo pelo botão numa prova de verdade, no modo escuro.

## Playwright

Já está em `node_modules` (não precisa instalar). Rode via `node -e`.

### Simular estados sem mexer no banco

Para testar estado vazio, conta nova, ou qualquer cenário que não existe nos
dados reais, intercepte a resposta da API em vez de escrever no Neon
(lembre: [[prisma-neon-safety]] — o Neon é o mesmo banco de produção):

```js
await page.route('**/api/stats', async (route) => {
  const res = await route.fetch();
  const body = await res.json();
  body.dominadas = []; body.reforcar = [];    // força o estado vazio
  await route.fulfill({ response: res, json: body });
});
```

### Layout cortado: meça camada por camada antes do segundo palpite

Em 23/10/2026 o quadro do tutor vazava no celular e dois palpites pelo código
(`w-fit`, tirar `overflow`) não mudaram nada. Resolveu medir no navegador,
subindo do elemento até a caixa: `offsetWidth`, `scrollWidth`,
`style.transform` e a largura `min-content` (clone com `width:min-content`).
A medição mostrou que a fórmula do KaTeX quebra linha e o filho estava com
`flex-none`. Dois fatos que valem guardar: `ResizeObserver` não dispara quando
só o conteúdo vaza (a caixa não muda de tamanho), e `grid place-items-center`
gruda no topo um filho mais alto que a caixa; `flex items-center` centraliza.

### Conteúdo que nasce invisível é bug, não teste mal feito

Até 05/10/2026 o dashboard usava `.gsap-reveal` (opacity 0 no CSS, revelado
pelo ScrollTrigger). No navegador do Pablo o efeito rodava antes de os dados
chegarem e o cartão "Estudo Atual", com o botão Iniciar Treino, ficava
invisível para sempre: o "buraco" que ele viu. No headless a corrida caía
para o outro lado e o cartão aparecia. Foi removido. Se algo some só no
navegador dele, procure `opacity: 0` à espera de animação antes de qualquer
outra causa.

### Playwright

Está em `devDependencies` desde 05/10/2026 (antes estava instalado solto e o
`npm install` o removeu). Se reclamar de "Executable doesn't exist", rode
`npx playwright install chromium-headless-shell`. Para não gravar nada na
conta durante o teste, intercepte o POST com `page.route(...).fulfill(...)`.

### Medir em vários instantes revela corrida

Snapshots em `t=200ms / 700ms / 1700ms` mostram o valor subindo conforme os
dados chegam (`[] → 4 → 18`). Um snapshot único no instante errado vira
diagnóstico falso de "mostra 0".

## Regra que veio disso tudo

Antes de afirmar que um bug existe ou foi corrigido, reproduza no navegador.
E se não reproduzir localmente, considere que produção pode estar rodando
código anterior ao último push antes de sair caçando causa no código atual.
Ver [[decisoes-prepenem]] (validar em produção depois do push).
**Prova pronta nova (questões escritas à mão ou reais com explicação pronta):**
antes de dizer "está no site", `scripts/varrer-prova.mts <idDaProva>` (com
`DB_CONFIRMED=1`: o db-guard barra todo `scripts/`, mas este só abre o navegador).
Marca errado de propósito, abre todos os passos e procura fórmula quebrada, LaTeX
cru, passo sem desenho e letra certa diferente do banco. Em 10/11/2026: 160
questões, 840 passos, ~15 min; `--ate=5 --largura=390` para o celular.

Desenho novo da aula (fórmulas, figura): fotografar nos 2 lugares onde ele aparece, o cartão da explicação na prova (`varrer-prova.mts --fotos=`) e a aula "Não sei isso: ver a aula", que é mais larga (`scripts/foto-aula.mts`). Em 18/11/2026 as fórmulas ficaram minúsculas na aula porque só o cartão tinha sido fotografado; e 2 colunas fixas espremeram o cartão: use colunas `auto-fit`.

Em prova com reforço, errar troca "Próxima" por "Tentar uma parecida" e o varredor trava (17/11/2026): use `--so-escada --fotos=<pasta>` para abrir só as questões novas `d2-escada-` com foto do 1º passo; a última de cada prova ainda fica sem varrer.

`scripts/varrer-telas.mts` (antes `geral.cjs` no scratchpad): abre as telas em
1366 px e 375 px, com o cookie da sessão, e **devolve `{}` a todo POST/PUT/DELETE
em `/api/**`** (menos `/api/caneta`, que só converte conta): assim nada grava na
conta do Pablo. Anota erro de JS, `console.error`, HTTP ≥ 400, overflow lateral
e tela quase vazia. Duas armadilhas: a primeira página depois de subir o dev
fica no círculo de carregar (compilação + Neon acordando), e um 500 isolado com
"Can't reach database server" é o Neon dormindo, não bug: rode de novo antes de
caçar. `MathText` vira `<div>`: dentro de `<p>` dá aviso de hidratação.

**Bateria de QA** (`npm run test:qa`, sem banco real; ver `QA-REPORT.md`): teste de tela confere antes se ela redireciona no `useEffect`. `/treino` sem parâmetro vai para `/provas`; em 27/11/2026 o teste passava ou falhava pela velocidade.

