import { loadEnvConfig } from '@next/env';
loadEnvConfig(process.cwd());
import { existsSync, readFileSync, writeFileSync } from 'fs';
import { PrismaClient } from '@prisma/client';
import { validarLousa } from '../lib/aula-lousa/validar';
import { VERSAO_EXPLICACAO } from '../lib/tutor/pronta';
import type { AulaLousa, Cena } from '../lib/aula-lousa/tipos';

// Grava no site as aulas aprovadas em papel (saída de amostra-para-lousa.mts). Só troca `conteudo.lousa`;
// a 1ª tela é a questão do banco. Guarda cópia do antes.
// Se existir <arquivo>.alts.json ({alternativaA..E}), troca também as alternativas, só em questão nunca respondida.
// Uso: DB_CONFIRMED=1 npx tsx scripts/gravar-lousa-amostra.ts <pasta> <idDaQuestao=arquivo>... [--gravar]

const prisma = new PrismaClient();

async function main() {
  const [pasta, ...resto] = process.argv.slice(2);
  const gravar = resto.includes('--gravar');
  const pares = resto.filter((a) => a.includes('=')).map((a) => a.split('='));
  if (!pasta || pares.length === 0) throw new Error('faltou <pasta> <id=arquivo>');

  const antes: Record<string, unknown> = {};
  const novos: { id: string; conteudo: object; alts: Record<string, string> | null }[] = [];
  for (const [id, nome] of pares) {
    const q = await prisma.question.findUnique({ where: { id } });
    const e = await prisma.explicacaoPronta.findUnique({ where: { questionId: id } });
    if (!q) throw new Error(`${id}: questão não encontrada`);
    // Questão antiga sem ficha de explicação (3 em 08/12/2026): cria com o texto que ela já tem.
    const base = (e?.conteudo as object | undefined) ?? {
      ideia: `A resposta é a alternativa ${q.respostaCorreta}.`,
      passos: [{ titulo: 'Como resolver', texto: q.explicacao ?? 'Veja a aula.' }],
    };
    const arquivoAlts = `${pasta}/${nome}.alts.json`;
    const alts: Record<string, string> | null = existsSync(arquivoAlts) ? JSON.parse(readFileSync(arquivoAlts, 'utf8')) : null;
    if (alts && (await prisma.userProgress.count({ where: { questionId: id } })) > 0) throw new Error(`${id}: já respondida, alternativa não muda`);
    const nova = { ...q, ...alts };
    const { cenas } = JSON.parse(readFileSync(`${pasta}/${nome}.json`, 'utf8')) as AulaLousa;
    const papel: Cena = {
      tipo: 'papel',
      bloco: cenas[0].bloco,
      rotulo: q.tema ?? q.materia,
      texto: q.enunciado,
      alternativas: [nova.alternativaA, nova.alternativaB, nova.alternativaC, nova.alternativaD, nova.alternativaE],
      fala: [[0.3, 'Primeiro, leia a questão.']],
    };
    const aula = validarLousa({ cenas: [papel, ...cenas] });
    // O porteiro corta calado: conferir que nada sumiu.
    const contar = (c: Cena[]) => c.map((x) => (x.tipo === 'lousa' ? x.desenho.length : 0)).join();
    if (!aula || contar(aula.cenas) !== contar([papel, ...cenas])) throw new Error(`${id}: o porteiro cortou tela ou traço`);
    const limpo = aula.cenas[0];
    if (limpo.tipo !== 'papel' || limpo.texto.length < q.enunciado.trim().length - 20) throw new Error(`${id}: enunciado cortado`);
    antes[id] = alts
      ? { conteudo: e?.conteudo ?? null, alternativas: [q.alternativaA, q.alternativaB, q.alternativaC, q.alternativaD, q.alternativaE] }
      : e?.conteudo ?? null;
    novos.push({ id, conteudo: { ...base, lousa: aula }, alts });
    console.log(`${id}: ${aula.cenas.length} telas`);
  }

  if (!gravar) return console.log('Simulação: nada gravado.');
  const copia = `${process.env.HOME}/backups-prepenem/lousa-amostra-antes-${new Date().toISOString().slice(0, 19).replace(/[:T]/g, '-')}.json`;
  writeFileSync(copia, JSON.stringify(antes));
  console.log(`Cópia: ${copia}`);
  for (const { id, conteudo, alts } of novos) {
    if (alts) await prisma.question.update({ where: { id }, data: alts });
    await prisma.explicacaoPronta.upsert({
      where: { questionId: id },
      update: { conteudo },
      create: { questionId: id, versao: VERSAO_EXPLICACAO, conteudo, revisada: true },
    });
    // As marcas "Não entendi" eram das telas antigas: a aula trocou, saem da fila.
    const { count } = await prisma.relatoAula.updateMany({ where: { questionId: id, resolvido: false }, data: { resolvido: true } });
    if (count) console.log(`${id}: ${count} marcas "Não entendi" fechadas`);
  }
  console.log(`Gravadas: ${novos.length}`);
}

main().catch((e) => { console.error(e); process.exit(1); }).finally(() => prisma.$disconnect());
