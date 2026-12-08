import { loadEnvConfig } from '@next/env';
loadEnvConfig(process.cwd());
import { readFileSync, writeFileSync } from 'fs';
import { PrismaClient } from '@prisma/client';
import { validarLousa } from '../lib/aula-lousa/validar';
import type { AulaLousa, Cena } from '../lib/aula-lousa/tipos';

// Grava no site as aulas aprovadas em papel (saída de amostra-para-lousa.mts). Só troca `conteudo.lousa`;
// a 1ª tela é a questão do banco. Guarda cópia do antes.
// Uso: DB_CONFIRMED=1 npx tsx scripts/gravar-lousa-amostra.ts <pasta> <idDaQuestao=arquivo>... [--gravar]

const prisma = new PrismaClient();

async function main() {
  const [pasta, ...resto] = process.argv.slice(2);
  const gravar = resto.includes('--gravar');
  const pares = resto.filter((a) => a.includes('=')).map((a) => a.split('='));
  if (!pasta || pares.length === 0) throw new Error('faltou <pasta> <id=arquivo>');

  const antes: Record<string, unknown> = {};
  const novos: { id: string; conteudo: object }[] = [];
  for (const [id, nome] of pares) {
    const q = await prisma.question.findUnique({ where: { id } });
    const e = await prisma.explicacaoPronta.findUnique({ where: { questionId: id } });
    if (!q || !e) throw new Error(`${id}: questão ou explicação não encontrada`);
    const { cenas } = JSON.parse(readFileSync(`${pasta}/${nome}.json`, 'utf8')) as AulaLousa;
    const papel: Cena = {
      tipo: 'papel',
      bloco: cenas[0].bloco,
      rotulo: q.tema ?? q.materia,
      texto: q.enunciado,
      alternativas: [q.alternativaA, q.alternativaB, q.alternativaC, q.alternativaD, q.alternativaE],
      fala: [[0.3, 'Primeiro, leia a questão.']],
    };
    const aula = validarLousa({ cenas: [papel, ...cenas] });
    // O porteiro corta calado: conferir que nada sumiu.
    const contar = (c: Cena[]) => c.map((x) => (x.tipo === 'lousa' ? x.desenho.length : 0)).join();
    if (!aula || contar(aula.cenas) !== contar([papel, ...cenas])) throw new Error(`${id}: o porteiro cortou tela ou traço`);
    const limpo = aula.cenas[0];
    if (limpo.tipo !== 'papel' || limpo.texto.length < q.enunciado.trim().length - 20) throw new Error(`${id}: enunciado cortado`);
    antes[id] = e.conteudo;
    novos.push({ id, conteudo: { ...(e.conteudo as object), lousa: aula } });
    console.log(`${id}: ${aula.cenas.length} telas`);
  }

  if (!gravar) return console.log('Simulação: nada gravado.');
  const copia = `${process.env.HOME}/backups-prepenem/lousa-amostra-antes-${new Date().toISOString().slice(0, 16).replace(':', 'h')}.json`;
  writeFileSync(copia, JSON.stringify(antes));
  console.log(`Cópia: ${copia}`);
  for (const { id, conteudo } of novos) {
    await prisma.explicacaoPronta.update({ where: { questionId: id }, data: { conteudo } });
  }
  console.log(`Gravadas: ${novos.length}`);
}

main().catch((e) => { console.error(e); process.exit(1); }).finally(() => prisma.$disconnect());
