// Acrescenta telas de lousa no meio de uma aula pronta (JSON em docs/falas). Sem --gravar, só mostra.
// Formato: { "<questionId>": [ { "depois": 5, "titulo": "...", "linhas": ["..."], "fala": "..." } ] }
// "depois" = número da tela (começa em 1) depois da qual a nova entra, contado na aula como está hoje.
// Uso: npx tsx scripts/inserir-telas.mts docs/falas/<arquivo>.json [--gravar]
import { createRequire } from 'node:module';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';

const req = createRequire(import.meta.url);
req('@next/env').loadEnvConfig(process.cwd());
const { PrismaClient } = req('@prisma/client');
const { falas, telas, linhasDoTexto, MAX_CENAS }: typeof import('../lib/aula-lousa/do-robo') = req('../lib/aula-lousa/do-robo');

type Nova = { depois: number; titulo: string; linhas: string[]; fala: string };
type Conteudo = { lousa: { cenas: unknown[] } };

const arquivo = process.argv[2];
if (!arquivo || arquivo.startsWith('--')) throw new Error('Uso: npx tsx scripts/inserir-telas.mts <arquivo.json> [--gravar]');
const PEDIDOS: Record<string, Nova[]> = JSON.parse(readFileSync(arquivo, 'utf8'));
const semEspaco = (s: string) => s.replace(/\s/g, '');

const prisma = new PrismaClient();
try {
  const linhas: { questionId: string; conteudo: Conteudo }[] = await prisma.explicacaoPronta.findMany({
    where: { questionId: { in: Object.keys(PEDIDOS) } },
    select: { questionId: true, conteudo: true },
  });
  if (linhas.length !== Object.keys(PEDIDOS).length) throw new Error(`achei ${linhas.length} de ${Object.keys(PEDIDOS).length} aulas`);

  const novas = linhas.map(({ questionId, conteudo }) => {
    const montadas = PEDIDOS[questionId].map((n) => {
      const fala = falas(n.fala);
      if (semEspaco(fala.map(([, f]) => f).join(' ')) !== semEspaco(n.fala)) throw new Error(`${questionId} "${n.titulo}": fala cortada`);
      const cenas = telas(n.titulo, n.linhas.flatMap((l) => linhasDoTexto(l)), fala);
      if (cenas.length !== 1) throw new Error(`${questionId} "${n.titulo}": não cabe em 1 tela`);
      return { depois: n.depois, cena: cenas[0] };
    });
    const cenas = conteudo.lousa.cenas.flatMap((cena, i) => [cena, ...montadas.filter((m) => m.depois === i + 1).map((m) => m.cena)]);
    if (cenas.length !== conteudo.lousa.cenas.length + montadas.length) throw new Error(`${questionId}: posição fora da aula`);
    if (cenas.length > MAX_CENAS) throw new Error(`${questionId}: ${cenas.length} telas, máximo ${MAX_CENAS}`);
    console.log(`${questionId}: ${conteudo.lousa.cenas.length} -> ${cenas.length} telas`);
    return { questionId, antes: conteudo, depois: { ...conteudo, lousa: { ...conteudo.lousa, cenas } } };
  });

  if (!process.argv.includes('--gravar')) {
    console.log('Ensaio: nada foi gravado.');
  } else {
    const pasta = `${homedir()}/backups-prepenem`;
    mkdirSync(pasta, { recursive: true });
    const copia = `${pasta}/explicacoes-antes-telas-novas-${Date.now()}.json`;
    writeFileSync(copia, JSON.stringify(novas.map((n) => ({ questionId: n.questionId, conteudo: n.antes }))));
    await prisma.$transaction(novas.map((n) => prisma.explicacaoPronta.update({ where: { questionId: n.questionId }, data: { conteudo: n.depois } })));
    console.log(`Gravado. Cópia do antes: ${copia}`);
  }
} finally {
  await prisma.$disconnect();
}
