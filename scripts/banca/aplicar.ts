import { loadEnvConfig } from '@next/env';
loadEnvConfig(process.cwd());
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import { PrismaClient, type Prisma } from '@prisma/client';
import { validarExplicacao } from '../../lib/tutor/validar';

// Grava os consertos (feito-*.json de uma pasta). Sem --gravar só simula.
// A aula de lousa feita pelo gerador sai junto, para ser refeita com lousa-do-robo; a feita à mão fica.
// Uso: DB_CONFIRMED=1 npx tsx scripts/banca/aplicar.ts <pasta> [--gravar]

type Passo = { visual?: { tipo?: string } | null };
type Conserto = { id: string; explicacao: { ideia: unknown; pecas: unknown; passos: Passo[] }; aviso?: string };

const MARCAS_DO_GERADOR = ['A aula segue a conta dela', 'Vamos pela ideia dela e depois'];
const prisma = new PrismaClient();

function motivoParaRecusar(antigo: Record<string, unknown>, novo: Record<string, unknown>, materia: string): string | null {
  const antes = (antigo.passos ?? []) as Passo[];
  const depois = (novo.passos ?? []) as Passo[];
  if (antes.length !== depois.length) return `passos ${antes.length} para ${depois.length}`;
  const trocado = antes.findIndex((p, i) => (p.visual?.tipo ?? null) !== (depois[i].visual?.tipo ?? null));
  if (trocado >= 0) return `desenho do passo ${trocado + 1} mudou de tipo`;
  if (validarExplicacao(antigo, materia) && !validarExplicacao(novo, materia)) return 'não passa no validador';
  return null;
}

async function main() {
  const [pasta] = process.argv.slice(2);
  const gravar = process.argv.includes('--gravar');
  if (!pasta) throw new Error('uso: aplicar.ts <pasta> [--gravar]');
  const consertos = readdirSync(pasta).filter((f) => /^feito-.*\.json$/.test(f))
    .flatMap((f) => JSON.parse(readFileSync(join(pasta, f), 'utf8')) as Conserto[]);
  const repetidas = consertos.map((c) => c.id).filter((id, i, ids) => ids.indexOf(id) !== i);
  if (repetidas.length) throw new Error(`mesma questão em dois feito-*.json: ${repetidas.join(', ')}`);
  const linhas = await prisma.explicacaoPronta.findMany({ where: { questionId: { in: consertos.map((c) => c.id) } }, include: { question: true } });
  const porId = new Map(linhas.map((l) => [l.questionId, l]));
  const aGravar: { id: string; conteudo: Record<string, unknown> }[] = [];
  const copias: Record<string, unknown> = {};
  const semLousa: string[] = [];
  const aMao: string[] = [];
  for (const { id, explicacao, aviso } of consertos) {
    if (aviso) console.log(`AVISO ${id}: ${aviso}`);
    const linha = porId.get(id);
    if (!linha) { console.log(`recusada ${id}: não está no banco`); continue; }
    const antigo = linha.conteudo as Record<string, unknown>;
    const { ideia, pecas, passos } = explicacao;
    const novo: Record<string, unknown> = { ...antigo, ideia, pecas, passos };
    if (JSON.stringify([antigo.ideia, antigo.pecas, antigo.passos]) === JSON.stringify([ideia, pecas, passos])) continue;
    const motivo = motivoParaRecusar(antigo, novo, linha.question.materia);
    if (motivo) { console.log(`recusada ${id}: ${motivo}`); continue; }
    const capa = (antigo.lousa as { cenas?: { fala?: [number, string][] }[] } | undefined)?.cenas?.[0]?.fala?.[0]?.[1] ?? '';
    if (MARCAS_DO_GERADOR.some((m) => capa.includes(m))) { delete novo.lousa; semLousa.push(id); }
    else if (antigo.lousa) aMao.push(id);
    copias[id] = antigo;
    aGravar.push({ id, conteudo: novo });
  }
  console.log(`consertos: ${consertos.length} · a gravar: ${aGravar.length} · aula a refazer: ${semLousa.length} · aula à mão para ajustar: ${aMao.length}`);
  writeFileSync(join(pasta, 'refazer-lousa.txt'), semLousa.join(','));
  if (aMao.length) console.log(`à mão: ${aMao.join(',')}`);
  if (!gravar) { console.log('Simulação: nada gravado.'); return; }
  const destino = join(homedir(), 'backups-prepenem');
  mkdirSync(destino, { recursive: true });
  const arquivo = join(destino, `explicacoes-antes-conserto-${new Date().toISOString().slice(0, 16).replace(':', 'h')}.json`);
  writeFileSync(arquivo, JSON.stringify(copias));
  for (const { id, conteudo } of aGravar) {
    await prisma.explicacaoPronta.update({ where: { questionId: id }, data: { conteudo: conteudo as Prisma.InputJsonValue } });
  }
  console.log(`Cópia: ${arquivo}\nGravadas: ${aGravar.length}`);
}

main().catch((e) => { console.error(e); process.exit(1); }).finally(() => prisma.$disconnect());
