// Troca LaTeX cru que aparece no quadro de 2 aulas (03/12/2026). Sem --gravar, só mostra.
// Uso: npx tsx scripts/consertar-latex-cru.mts [--gravar]
import { createRequire } from 'node:module';
import { mkdirSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';

const req = createRequire(import.meta.url);
req('@next/env').loadEnvConfig(process.cwd());
const { PrismaClient } = req('@prisma/client');

const IDS = ['d2-banco-mat-cob-13', 'cmuxdlzfh000izcvje50hg8pw'];
const arruma = (s: string): string =>
  s
    .replace('≤ft((L - 2r)/L)²', '((L − 2r) ÷ L)²')
    .replace(/\\frac\{([^{}]+)\}\{([^{}]+)\}/g, '$1 / $2')
    .replace(/\^2/g, '²');

const percorre = (v: unknown, trocas: string[]): unknown => {
  if (typeof v === 'string') {
    const novo = v.includes('\\frac') || v.includes('≤ft') ? arruma(v) : v;
    if (novo !== v) trocas.push(`${v}  ->  ${novo}`);
    return novo;
  }
  if (Array.isArray(v)) return v.map((x) => percorre(x, trocas));
  if (v && typeof v === 'object') return Object.fromEntries(Object.entries(v).map(([k, x]) => [k, percorre(x, trocas)]));
  return v;
};

const prisma = new PrismaClient();
try {
  const linhas: { questionId: string; conteudo: { lousa: unknown } }[] = await prisma.explicacaoPronta.findMany({
    where: { questionId: { in: IDS } },
    select: { questionId: true, conteudo: true },
  });
  if (linhas.length !== IDS.length) throw new Error(`achei ${linhas.length} de ${IDS.length}`);
  const novas = linhas.map((l) => {
    const trocas: string[] = [];
    const lousa = percorre(l.conteudo.lousa, trocas);
    console.log(l.questionId, `${trocas.length} trocas`);
    trocas.slice(0, 4).forEach((t) => console.log('  ', t.slice(0, 150)));
    return { questionId: l.questionId, antes: l.conteudo, depois: { ...l.conteudo, lousa } };
  });
  if (!process.argv.includes('--gravar')) {
    console.log('Ensaio: nada foi gravado.');
  } else {
    const pasta = `${homedir()}/backups-prepenem`;
    mkdirSync(pasta, { recursive: true });
    const copia = `${pasta}/explicacoes-antes-latex-${Date.now()}.json`;
    writeFileSync(copia, JSON.stringify(novas.map((n) => ({ questionId: n.questionId, conteudo: n.antes }))));
    await prisma.$transaction(novas.map((n) => prisma.explicacaoPronta.update({ where: { questionId: n.questionId }, data: { conteudo: n.depois } })));
    console.log(`Gravado. Cópia do antes: ${copia}`);
  }
} finally {
  await prisma.$disconnect();
}
