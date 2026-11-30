import { loadEnvConfig } from '@next/env';
loadEnvConfig(process.cwd());
import { writeFileSync } from 'fs';
import { PrismaClient } from '@prisma/client';
import { conferir, type Conteudo } from './regras';

// Só leitura. Uso: DB_CONFIRMED=1 npx tsx scripts/banca/varrer.ts <saida.json>

const prisma = new PrismaClient();

async function main() {
  const saida = process.argv[2];
  if (!saida) throw new Error('faltou o arquivo de saída');
  const todas = await prisma.explicacaoPronta.findMany({ include: { question: true } });
  const linhas = todas.map(({ question: q, conteudo, modelo }) => ({
    id: q.id, materia: q.materia, tema: q.tema, ano: q.anoProva, modelo,
    achados: conferir({
      enunciado: q.enunciado, imagemUrl: q.imagemUrl, geradaPorIA: q.geradaPorIA, anoProva: q.anoProva,
      alternativas: [q.alternativaA, q.alternativaB, q.alternativaC, q.alternativaD, q.alternativaE],
    }, conteudo as Conteudo),
  }));
  writeFileSync(saida, JSON.stringify(linhas, null, 1));
  const familias = new Map<string, { achados: number; questoes: Set<string> }>();
  for (const l of linhas) {
    for (const a of l.achados) {
      const f = familias.get(a.familia) ?? { achados: 0, questoes: new Set<string>() };
      f.achados += 1;
      f.questoes.add(l.id);
      familias.set(a.familia, f);
    }
  }
  console.log(`explicações: ${linhas.length}; com algum achado: ${linhas.filter((l) => l.achados.length).length}`);
  for (const [nome, f] of familias) console.log(`${nome}: ${f.achados} achados em ${f.questoes.size} questões`);
}

main().catch((e) => { console.error(e); process.exit(1); }).finally(() => prisma.$disconnect());
