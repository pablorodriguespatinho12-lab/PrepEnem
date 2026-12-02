// Dá a cada tela com conta nova a frase dela, uma leva (JSON em docs/falas, 01/12/2026).
// Só mexe na fala das telas listadas. Sem --gravar, apenas mostra o que mudaria.
// Uso: npx tsx scripts/remendar-falas-lote.mts [--gravar]
import { createRequire } from 'node:module';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';

const req = createRequire(import.meta.url);
req('@next/env').loadEnvConfig(process.cwd());
const { PrismaClient } = req('@prisma/client');
const { falas }: typeof import('../lib/aula-lousa/do-robo') = req('../lib/aula-lousa/do-robo');

/** id da questão → índice da tela (começa em 0) → frase nova, lido do JSON da leva. */
const arquivo = process.argv[2];
if (!arquivo || arquivo.startsWith('--')) throw new Error('Uso: npx tsx scripts/remendar-falas-lote.mts docs/falas/lote-N.json [--gravar]');
const FRASES: Record<string, Record<number, string>> = JSON.parse(readFileSync(arquivo, 'utf8'));

type Cena = { tipo: string; fala: [number, string][]; desenho?: { k: string; s?: string }[] };

type Conteudo = { lousa: { cenas: Cena[] } };

const gravar = process.argv.includes('--gravar');
const prisma = new PrismaClient();
try {
  const linhas: { questionId: string; conteudo: Conteudo }[] = await prisma.explicacaoPronta.findMany({
    where: { questionId: { in: Object.keys(FRASES) } },
    select: { questionId: true, conteudo: true },
  });
  if (linhas.length !== Object.keys(FRASES).length) throw new Error(`achei ${linhas.length} de ${Object.keys(FRASES).length} aulas`);

  const novas = linhas.map(({ questionId, conteudo }) => {
    const pedidos = FRASES[questionId];
    const fora = Object.keys(pedidos).filter((i) => conteudo.lousa.cenas[Number(i)]?.tipo !== 'lousa');
    if (fora.length) throw new Error(`${questionId}: telas ${fora.join(', ')} não são lousa`);
    const cenas = conteudo.lousa.cenas.map((cena, i) => {
      const frase = pedidos[i];
      if (!frase) return cena;
      const fala = falas(frase);
      const dito = fala.map(([, f]) => f).join(' ');
      if (dito.replace(/\s/g, '') !== frase.replace(/\s/g, '')) throw new Error(`${questionId} tela ${i + 1}: frase cortada (${dito})`);
      return { ...cena, fala };
    });
    return { questionId, antes: conteudo, depois: { ...conteudo, lousa: { ...conteudo.lousa, cenas } } };
  });

  const total = Object.values(FRASES).reduce((s, t) => s + Object.keys(t).length, 0);
  if (!gravar) {
    console.log(`Ensaio: ${total} telas em ${novas.length} aulas mudariam. Nada foi gravado.`);
  } else {
    const pasta = `${homedir()}/backups-prepenem`;
    mkdirSync(pasta, { recursive: true });
    const copia = `${pasta}/explicacoes-antes-falas-lote-${Date.now()}.json`;
    writeFileSync(copia, JSON.stringify(novas.map((n) => ({ questionId: n.questionId, conteudo: n.antes }))));
    await prisma.$transaction(novas.map((n) => prisma.explicacaoPronta.update({ where: { questionId: n.questionId }, data: { conteudo: n.depois } })));
    console.log(`Gravado: ${total} telas em ${novas.length} aulas. Cópia do antes: ${copia}`);
  }
} finally {
  await prisma.$disconnect();
}
