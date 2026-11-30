import { loadEnvConfig } from '@next/env';
loadEnvConfig(process.cwd());
import { mkdirSync, readFileSync, writeFileSync } from 'fs';
import { PrismaClient } from '@prisma/client';

// Só leitura: leva as explicações com defeito (lote {inicio-do-id: problema}) para arquivos de conserto.
// Uso: DB_CONFIRMED=1 npx tsx scripts/banca/exportar.ts docs/banca/lote-1.json <pasta> [arquivos=3]

const prisma = new PrismaClient();

async function main() {
  const [lote, pasta, partes = '3'] = process.argv.slice(2);
  if (!lote || !pasta) throw new Error('uso: exportar.ts <lote.json> <pasta> [arquivos]');
  mkdirSync(pasta, { recursive: true });
  const problemas = Object.entries(JSON.parse(readFileSync(lote, 'utf8')) as Record<string, string>);
  const todas = await prisma.explicacaoPronta.findMany({ include: { question: true } });
  const itens = problemas.flatMap(([inicio, problema]) => {
    const achadas = todas.filter((e) => e.questionId === inicio || (!inicio.startsWith('d2-') && !inicio.startsWith('aquec-') && e.questionId.startsWith(inicio)));
    if (achadas.length !== 1) { console.log(`${inicio}: ${achadas.length} questões, fora do lote`); return []; }
    const { questionId, conteudo, question: q } = achadas[0];
    const c = conteudo as Record<string, unknown>;
    return [{
      id: questionId, problema, materia: q.materia, enunciado: q.enunciado,
      alternativas: [q.alternativaA, q.alternativaB, q.alternativaC, q.alternativaD, q.alternativaE],
      respostaCorreta: q.respostaCorreta,
      explicacao: { ideia: c.ideia, pecas: c.pecas, passos: c.passos },
    }];
  });
  const porArquivo = Math.ceil(itens.length / Number(partes));
  for (let i = 0; i * porArquivo < itens.length; i++) {
    writeFileSync(`${pasta}/conserto-${i + 1}.json`, JSON.stringify(itens.slice(i * porArquivo, (i + 1) * porArquivo), null, 1));
  }
  console.log(`exportadas: ${itens.length} de ${problemas.length}`);
}

main().catch((e) => { console.error(e); process.exit(1); }).finally(() => prisma.$disconnect());
