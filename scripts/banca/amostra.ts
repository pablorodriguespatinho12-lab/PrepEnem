import { loadEnvConfig } from '@next/env';
loadEnvConfig(process.cwd());
import { mkdirSync, writeFileSync } from 'fs';
import { PrismaClient } from '@prisma/client';
import { validarExplicacao } from '../../lib/tutor/validar';

// Só leitura: 1 explicação por matéria e tema, como aparece na tela, em lotes para o aluno-do-zero.
// Uso: DB_CONFIRMED=1 npx tsx scripts/banca/amostra.ts <pasta>

const POR_LOTE = 8;
const prisma = new PrismaClient();
// Ordem fixa e espalhada: a mesma rodada sorteia as mesmas questões.
const espalha = (id: string) => [...id].reduce((h, c) => (h * 31 + c.charCodeAt(0)) % 100003, 7);

async function main() {
  const pasta = process.argv[2];
  if (!pasta) throw new Error('faltou a pasta');
  mkdirSync(pasta, { recursive: true });
  const todas = await prisma.explicacaoPronta.findMany({ include: { question: true } });
  const porTema = new Map<string, (typeof todas)[number]>();
  for (const e of [...todas].sort((a, b) => espalha(a.questionId) - espalha(b.questionId))) {
    const chave = `${e.question.materia} | ${e.question.tema}`;
    if (!porTema.has(chave)) porTema.set(chave, e);
  }
  const textos = [...porTema].sort(([a], [b]) => a.localeCompare(b)).map(([tema, { question: q, conteudo }]) => {
    const e = validarExplicacao(conteudo, q.materia);
    const alternativas = [q.alternativaA, q.alternativaB, q.alternativaC, q.alternativaD, q.alternativaE].map((a, i) => `${'ABCDE'[i]}) ${a}`);
    return [
      `## ${q.id} · ${tema}`, 'ENUNCIADO:', q.enunciado, q.imagemUrl ? '(a questão tem imagem)' : '', ...alternativas,
      'EXPLICAÇÃO:', `Ideia: ${e?.ideia}`,
      ...(e?.pecas ?? []).map((p) => `Peça: ${p.termo} = ${p.significado}`),
      ...(e?.passos ?? []).map((p, i) => `[tela ${i + 1}] ${p.titulo}\n${p.texto}${p.visual ? `\n(desenho: ${JSON.stringify(p.visual)})` : ''}`),
    ].filter(Boolean).join('\n');
  });
  for (let i = 0; i < textos.length; i += POR_LOTE) {
    writeFileSync(`${pasta}/lote${i / POR_LOTE + 1}.md`, textos.slice(i, i + POR_LOTE).join('\n\n'));
  }
  console.log(`temas: ${textos.length}; lotes: ${Math.ceil(textos.length / POR_LOTE)}`);
}

main().catch((e) => { console.error(e); process.exit(1); }).finally(() => prisma.$disconnect());
