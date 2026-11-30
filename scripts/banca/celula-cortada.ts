import { loadEnvConfig } from '@next/env';
loadEnvConfig(process.cwd());
import { PrismaClient } from '@prisma/client';
import { validarExplicacao } from '../../lib/tutor/validar';

// Só leitura: células de tabela que a tela mostra pela metade (cópia cortada de um passo ou de uma peça).
// Uso: DB_CONFIRMED=1 npx tsx scripts/banca/celula-cortada.ts

const prisma = new PrismaClient();

async function main() {
  const todas = await prisma.explicacaoPronta.findMany({ include: { question: true } });
  let celulas = 0;
  const questoes = new Set<string>();
  const porCabecalho = new Map<string, number>();
  for (const { questionId, conteudo, question } of todas) {
    const e = validarExplicacao(conteudo, question.materia);
    if (!e) continue;
    const fontes = [...e.passos.map((p) => p.texto), ...(e.pecas ?? []).map((p) => p.significado)];
    for (const p of e.passos) {
      if (p.visual?.tipo !== 'tabela') continue;
      const tabela = p.visual;
      for (const celula of tabela.linhas.flat()) {
        if (/[.!?:]$/.test(celula)) continue;
        const fonte = fontes.find((f) => celula.length >= 55 && f.startsWith(celula) && /^[\p{L}\p{N},]/u.test(f.slice(celula.length).trimStart()));
        if (!fonte) continue;
        celulas++;
        questoes.add(questionId);
        porCabecalho.set(tabela.cabecalho.join(' / '), (porCabecalho.get(tabela.cabecalho.join(' / ')) ?? 0) + 1);
      }
    }
  }
  console.log(`células cortadas: ${celulas} em ${questoes.size} questões de ${todas.length}`);
  console.log([...porCabecalho].sort((a, b) => b[1] - a[1]).slice(0, 8));
}

main().catch((e) => { console.error(e); process.exit(1); }).finally(() => prisma.$disconnect());
