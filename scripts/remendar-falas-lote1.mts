// Dá a cada tela com conta nova a frase dela, Leva 1 (20 aulas, 01/12/2026).
// Só mexe na fala das telas listadas. Sem --gravar, apenas mostra o que mudaria.
// Uso: npx tsx scripts/remendar-falas-lote1.mts [--gravar]
import { createRequire } from 'node:module';
import { mkdirSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';

const req = createRequire(import.meta.url);
req('@next/env').loadEnvConfig(process.cwd());
const { PrismaClient } = req('@prisma/client');
const { falas }: typeof import('../lib/aula-lousa/do-robo') = req('../lib/aula-lousa/do-robo');

/** id da questão → índice da tela (começa em 0) → frase nova. */
const FRASES: Record<string, Record<number, string>> = {
  'd2-escada-fis-cin-02': {
    11: 'Dividir por 5/3 é multiplicar por 3/5: 120 × 3 = 360, e 360 ÷ 5 = 72 km/h.',
  },
  cmoudnnvq0031uoz9kuy4qy0e: {
    10: 'Divida o gasto pelos 100 usuários: 420 ÷ 100 = 4,2.',
    12: 'Divida o gasto pelos 80 usuários: 184 ÷ 80 = 2,3.',
  },
  cmoudnnwy003guoz9p71tqbky: {
    9: 'Com d = 1: 200 + 40 × 1 = 240. Depois, 19 × 240 = 4 800 − 240 = 4 560.',
    10: 'Com d = 5: 20 − 5 = 15, e 200 + 40 × 5 = 400. Então 15 × 400 = 6 000.',
    11: 'Com d = 10: 20 − 10 = 10, e 200 + 40 × 10 = 600.',
    12: '10 × 600 = 6 000. Agora d = 20: 20 − 20 = 0.',
    13: 'Com d = 20: 200 + 40 × 20 = 1 000, e 0 × 1 000 = 0. O topo, 6 240, vem com d = 7 ou 8.',
  },
  cmoudnnxw003tuoz9b423le8g: {
    12: 'Para o S: 19 + 3 = 22, que é V.',
  },
  cmoudnny3003wuoz9m5duhqi7: {
    7: 'Some tudo: 54 + 216 = 270, e 270 + 243 = 513.',
  },
  cmoudnnyj0043uoz9b6fxv5oq: {
    10: 'Com φ: 8 + 5 = 13. Soltos: 5 + 3 = 8. Então N = 13φ + 8.',
  },
  'd2-reforco-fis-ele-03': {
    6: '60 × 150 = 9 000 Wh, e 9 000 Wh são 9 kWh.',
  },
  'd2-escada-mat-ita-gra-00c': {
    29: 'Z = 126 ÷ 6 = 21. Conferindo: 6 × 21 = 126.',
  },
  cmouei9a7008buoz9pc6gjwo0: {
    10: 'V = 334 000 cm². Para m², divida por 10 000: 334 000 ÷ 10 000 = 33,4 m².',
  },
  cmoudnny5003xuoz9lfwve3i0: {
    11: 'Se 5 × x = 100, então x = 100 ÷ 5 = 20.',
  },
  cmouei98a007cuoz9s7o0yw3p: {
    11: '2009: 1 350 ÷ 270 = 5. 2011: 1 800 ÷ 450 = 4.',
    12: '2013: 3 240 ÷ 540 = 6.',
  },
  cmoudnnxa003luoz9nsyu6s9y: {
    13: '120 ÷ 400 = 0,30. E 0,30 × 100 = 30 por cento.',
  },
  cmouei98e007euoz9q8aszqui: {
    10: 'A distância é 50 − 20 = 30 km.',
  },
  cmouei97l006zuoz9r06gmpfl: {
    13: '4 200 ÷ 2 000 = 2,1.',
  },
  'd2-escada-mat-ita-equ-00d': {
    13: 'Em 5 + r + 1 = 0, dá r = −6. Se 3 é raiz de x² + tx + r, então 9 + 3t + r = 0.',
  },
  'd2-escada-mat-ita-equ-00a': {
    20: '10x = 600, então x = 600 ÷ 10 = 60 kg.',
  },
  'd2-escada-fis-cin-05': {
    8: 'a = 12 ÷ 8. Para simplificar, divida o de cima por 4: 12 ÷ 4 = 3.',
    9: 'Embaixo, 8 ÷ 4 = 2. Então a = 3 ÷ 2: 2 cabe 1 vez em 3 e sobra metade, 1,5 m/s².',
  },
};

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
    const copia = `${pasta}/explicacoes-antes-falas-lote1-${Date.now()}.json`;
    writeFileSync(copia, JSON.stringify(novas.map((n) => ({ questionId: n.questionId, conteudo: n.antes }))));
    await prisma.$transaction(novas.map((n) => prisma.explicacaoPronta.update({ where: { questionId: n.questionId }, data: { conteudo: n.depois } })));
    console.log(`Gravado: ${total} telas em ${novas.length} aulas. Cópia do antes: ${copia}`);
  }
} finally {
  await prisma.$disconnect();
}
