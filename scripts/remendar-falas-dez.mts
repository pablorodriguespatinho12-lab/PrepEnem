// Dá a cada tela com conta nova a frase dela, em 10 aulas (piloto, 30/11/2026).
// Só mexe na fala das telas listadas. Sem --gravar, apenas mostra o que mudaria.
// Uso: npx tsx scripts/remendar-falas-dez.mts [--gravar]
import { createRequire } from 'node:module';
import { mkdirSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';

const req = createRequire(import.meta.url);
req('@next/env').loadEnvConfig(process.cwd());
const { PrismaClient } = req('@prisma/client');
const { falas }: typeof import('../lib/aula-lousa/do-robo') = req('../lib/aula-lousa/do-robo');

/** id da questão → índice da tela (começa em 0) → frase nova. */
const FRASES: Record<string, Record<number, string>> = {
  'd2-banco-mat-p26-02': {
    7: 'Com 2 trilhas e depois 3, cada letra faz par com cada número: são 2 × 3 pares.',
    9: 'Exemplo pequeno: 2 × 5 = 10, e 10 ÷ 2 devolve o 5. Aqui é igual: L × M = 84 ÷ 12 = 7.',
    12: 'Conferindo: 4 × 7 × 1 × 3 dá 84 caminhos, o total da questão.',
  },
  'd2-banco-qui-est-06': {
    6: '116 ÷ 116 = 1 vez. Para 8 × 44, comece por 8 × 40 = 320. Faltam 8 × 4 = 32, e dá 352 g.',
    13: 'A letra D igualou a massa do gás à do butano. A letra E fez 2 × 8 = 16 pacotes, contando os 2 duas vezes.',
  },
  'd2-banco-qui-ph-04': {
    5: 'Em 0,1 × 0,004, faça 1 × 4 = 4. As casas depois da vírgula são 1 + 3 = 4. Dá 0,0004 mol.',
    7: 'Dados da base: n = C × V, com C = 0,1 mol/L e V = 4 mL, que são 0,004 L.',
    8: 'Dados do ácido: 20 mL são 0,02 L, e 1 mol dele pesa 90 g.',
    9: '20 ÷ 4 = 5. O mesmo tanto de mols está em um volume 5 vezes maior: 0,1 ÷ 5 = 0,02 mol/L.',
    14: 'A letra D usou a concentração da base, 0,1 mol/L. A letra E errou a vírgula e achou 0,2 mol/L.',
  },
  'd2-banco-qui-ph-11': {
    6: 'No chá, cabem 2 garrafas de 500 mL em 1 L: 30 × 2 = 60 g. É a massa dividida pelo volume.',
    7: 'Massa e volume: refrigerante, 35 g em 0,35 L. Suco, 22 g em 0,2 L. Energético, 27 g em 0,25 L.',
    8: 'Chá, 30 g em 0,5 L. Achocolatado, 18 g em 0,2 L. O suco já deu 22 × 5 = 110.',
    9: 'Energético: 27 × 4 = 108. Refrigerante: 10 g a cada 100 mL, então 10 × 10 = 100. Achocolatado: 18 × 5 = 90.',
    10: 'Chá: 30 × 2 = 60. O maior de todos é o suco, com 110 g em cada litro.',
    12: 'No achocolatado, 18 × 5 = 90 g/L: menos que o suco.',
    14: 'A letra D, o chá, fica em só 60 g/L. A letra E, o achocolatado, tem 90 g/L: menos que o suco.',
  },
  'd2-banco-qui-ph-14': {
    4: 'Menos água com o mesmo sal deixa o caldo mais salgado.',
    6: '200 ÷ 16: cabem 12 vezes (16 × 12 = 192) e sobram 8, meio 16. Dá 12,5 g/L: massa dividida pelo volume.',
    7: 'Os dados: 10 g/L em 2 L no começo, e 1,6 L no fim.',
    8: 'O sal: 10 × 2 = 20 g. Divida pelo volume do fim: 20 ÷ 1,6, o mesmo que 200 ÷ 16.',
    13: 'A letra D acha que nada muda. A letra E é o sal da panela toda, 20 g, não o de cada litro.',
  },
  'd2-banco-qui-ph-15': {
    5: 'Em 0,1 × 0,025, faça 1 × 25 = 25. As casas depois da vírgula são 1 + 3 = 4. Dá 0,0025 mol.',
    7: 'Do enunciado: 25 mL são 0,025 L, e 1 mol de vitamina C pesa 176 g.',
    8: '1 000 ÷ 25 = 40: cabem 40 porções. Cada uma vale 17,6 ÷ 40 = 0,44 g de vitamina C.',
    9: '0,44 g são 440 mg, porque 1 g tem 1 000 mg.',
    13: 'A letra C esqueceu casas depois da vírgula. A letra E achou que cada vitamina C gasta 2 NaOH, mas é 1 para 1.',
  },
  'd2-escada-fis-ita-ond-00c': {
    5: 'O som anda mais depressa no ar quente: vel = 331 + 0,6 · tem. Aqui você só vê o nome dela.',
    7: 'm/s quer dizer metros por segundo: é a unidade da velocidade.',
    9: '17 − 16 = 1 cm e 51 − 50 = 1 cm: neste exemplo, os dois níveis têm a mesma folga.',
    11: 'Pelo caminho errado, vel = 0,64 · 500 = 320 m/s, e a temperatura sairia negativa.',
    19: '34 cm são 34 ÷ 100 = 0,34 m. A onda inteira é o dobro: lam = 2 · 0,34 = 0,68 m.',
  },
  'd2-escada-mat-ita-com-00b': {
    4: 'Recorrência é quando cada termo sai dos anteriores: a(n) = a(n−1) + a(n−2).',
    6: 'Queremos a chance de exatamente 5 acesas, contando só os painéis aprovados.',
    11: '256 · 16 = 4 096: esse é o total de painéis com 12 lâmpadas.',
    13: 'Chamando de a(n) os aprovados com n lâmpadas: a(12) = a(11) + a(10).',
    15: 'Some sempre os dois anteriores: a(4) = 8, a(5) = 13 e a(6) = 21.',
    16: 'A mesma soma segue: a(7) = 34, a(8) = 55 e a(9) = 89.',
    17: 'Mais três somas: 144, 233 e, com 12 lâmpadas, 377.',
    18: 'Então T = 377 painéis aprovados.',
    22: 'Assim todo painel aprovado entra nessa contagem: nenhum fica de fora.',
    24: '336 ÷ 6 = 56, então N = 56 painéis.',
    26: '7 · 53 = 371 e 7 · 54 = 378. O 377 fica entre os dois, então 7 não divide 377.',
  },
  'd2-escada-mat-ita-fun-00a': {
    5: 'A reta das vendas diz quantos bolos saem em cada preço. Aqui você só vê o nome dela.',
    7: 'Mais dados: a R$ 28 saem 88 bolos por semana. Cada bolo custa R$ 10 e o gasto fixo é R$ 300.',
    8: 'E há um limite: o preço máximo permitido é R$ 25.',
    13: 'Com p = 24, temos 4 · 24 = 96. Então 200 − 96 = 104 bolos, como diz o enunciado.',
    16: 'Continuando: p = 40 dá 30 · 40 = 1 200, e p = 50 dá 0.',
    18: 'A outra conta, 200 − 4p = 0, dá p = 50. É a segunda raiz.',
    22: 'L = 1 500 − 300 = 1 200 reais de lucro.',
  },
  'd2-escada-mat-ita-pla-00d': {
    5: 'O custo de cada canteiro é o preço do metro quadrado vezes a área.',
    7: 'Flores em PAB: R$ 40 por m². Grama em PCD: R$ 10. Pedras em PBC e PDA: R$ 25. Total: R$ 5 700.',
    8: 'A distância pedida sai em metros.',
    11: 'g é o gasto com as pedras, em reais. b é o lado AB, em metros.',
    13: 'São 10 vezes a área gr da grama, mais g, o gasto com as pedras.',
    17: 'Metade de 24 é 12: o lado AD, que é o l, mede 12 m.',
    21: 'O outro triângulo de pedras, PBC, tem base BC = 12.',
    24: 'Com x = 8, dá 48 + 72 = 120, o mesmo total. Então g = 25 · 120 = 3 000 reais.',
    26: 'Teste com y = 5: a área é 20 · 5 ÷ 2 = 50 m².',
    27: 'O custo das flores nesse teste é 40 · 50 = 2 000 reais.',
    30: 'Junte: 400y − 100y = 300y, e 1 200 + 3 000 = 4 200. Tire 4 200 dos dois lados: 300y = 1 500, e y = 5 m.',
  },
};

/** Letra trocada no banco: o lado "l" saiu como "h". Chave: id → telas (começam em 0). */
const LETRAS: Record<string, { telas: number[]; de: RegExp; para: string }> = {
  'd2-escada-mat-ita-pla-00d': { telas: [16, 17], de: /2h\b/g, para: '2l' },
};

type Cena = { tipo: string; fala: [number, string][]; desenho?: { k: string; s?: string }[] };

function comLetraCerta(cena: Cena, i: number, id: string): Cena {
  const troca = LETRAS[id];
  if (!troca?.telas.includes(i)) return cena;
  const corrige = (s: string) => s.replace(troca.de, troca.para);
  return {
    ...cena,
    fala: cena.fala.map(([t, f]) => [t, corrige(f)]),
    desenho: cena.desenho?.map((d) => (d.s ? { ...d, s: corrige(d.s) } : d)),
  };
}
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
      if (!frase) return comLetraCerta(cena, i, questionId);
      const fala = falas(frase);
      const dito = fala.map(([, f]) => f).join(' ');
      if (dito.replace(/\s/g, '') !== frase.replace(/\s/g, '')) throw new Error(`${questionId} tela ${i + 1}: frase cortada (${dito})`);
      return comLetraCerta({ ...cena, fala }, i, questionId);
    });
    return { questionId, antes: conteudo, depois: { ...conteudo, lousa: { ...conteudo.lousa, cenas } } };
  });

  const total = Object.values(FRASES).reduce((s, t) => s + Object.keys(t).length, 0);
  if (!gravar) {
    console.log(`Ensaio: ${total} telas em ${novas.length} aulas mudariam. Nada foi gravado.`);
  } else {
    const pasta = `${homedir()}/backups-prepenem`;
    mkdirSync(pasta, { recursive: true });
    const copia = `${pasta}/explicacoes-antes-falas-dez-${Date.now()}.json`;
    writeFileSync(copia, JSON.stringify(novas.map((n) => ({ questionId: n.questionId, conteudo: n.antes }))));
    await prisma.$transaction(novas.map((n) => prisma.explicacaoPronta.update({ where: { questionId: n.questionId }, data: { conteudo: n.depois } })));
    console.log(`Gravado: ${total} telas em ${novas.length} aulas. Cópia do antes: ${copia}`);
  }
} finally {
  await prisma.$disconnect();
}
