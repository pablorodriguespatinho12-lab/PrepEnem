import { loadEnvConfig } from '@next/env';
loadEnvConfig(process.cwd());
import { readFileSync } from 'fs';
import { join } from 'path';
import { PrismaClient } from '@prisma/client';

// Atualiza SÓ o enunciado das questões de nível acima a partir dos JSON da escada
// (não mexe em prova, resposta nem explicação). Sem --gravar só mostra. Uso:
//   DB_CONFIRMED=1 npx tsx scripts/atualizar-enunciados-acima.ts [--gravar]

const ARQUIVOS = ['fisica-acima-novas.json', 'matematica-acima-novas.json', 'matematica-aritmetica-novas.json'];
const prisma = new PrismaClient();

async function main() {
  const gravar = process.argv.includes('--gravar');
  const questoes = ARQUIVOS.flatMap(
    (f) => JSON.parse(readFileSync(join(process.cwd(), 'data/revisao-final/escada', f), 'utf8')) as { id: string; enunciado: string }[],
  );
  const noBanco = await prisma.question.findMany({ where: { id: { in: questoes.map((q) => q.id) } }, select: { id: true, enunciado: true } });
  const atual = new Map(noBanco.map((q) => [q.id, q.enunciado]));
  const mudam = questoes.filter((q) => atual.has(q.id) && atual.get(q.id) !== q.enunciado);
  console.log(`${questoes.length} no arquivo, ${noBanco.length} no banco, ${mudam.length} com enunciado diferente`);
  if (!gravar) return;
  await prisma.$transaction(mudam.map((q) => prisma.question.update({ where: { id: q.id }, data: { enunciado: q.enunciado } })));
  console.log(`${mudam.length} enunciados gravados`);
}

main().finally(() => prisma.$disconnect());
