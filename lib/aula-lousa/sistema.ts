// Aula "como achar x e y" (sistema de duas equações), aprovada pelo Pablo em 28/11/2026 numa prévia:
// "não entendi a faz a mesma coisa dos dois lado [...] como você cria a fórmula". Uma história vira as
// duas equações, UM método (deixar o y igual e tirar uma linha da outra), número por número, com o
// porquê e a conferência. Aparece como botão extra nas questões de duas letras; não vai ao banco.
import type { AulaLousa, Cena, Cor, Desenho, Fala } from './tipos';

const QUESTOES_DE_DUAS_LETRAS: ReadonlySet<string> = new Set(
  ['02', '05', '08', '09', '10'].map((n) => `d2-escada-mat-equ-${n}`),
);
/** A tela velha "as fórmulas" que ele não entendeu: sai nas questões que ganham esta aula. */
const FRASE_VELHA = 'mesma conta dos dois lados';

const SEGUNDOS_ENTRE_LINHAS = 0.5;
const SEGUNDOS_ENTRE_FALAS = 2.5;
const TOPO = 36;
const BASE = 268;

type Linha = { altura: number; pecas: (y: number, t: number) => Desenho[] };

const tx = (x: number, y: number, s: string, cor: Cor, tam: number, t: number, ancora: 'start' | 'middle' | 'end' = 'middle'): Desenho =>
  ({ k: 'tx', x, y, s, cor, tam, t, ancora });

/** Linha de texto centrada. */
const L = (s: string, cor: Cor = 'tinta', tam = 26): Linha => ({ altura: tam + 14, pecas: (y, t) => [tx(200, y, s, cor, tam, t)] });

/** Uma equação em colunas, para x, y e o total ficarem um embaixo do outro: [op] ax + by = c. */
function E(a: number, b: number | null, c: number, { op, risca }: { op?: string; risca?: boolean } = {}): Linha {
  const tam = 34;
  return {
    altura: tam + 12,
    pecas: (y, t) => [
      ...(op ? [tx(62, y, op, 'verde', 28, t + 0.3)] : []),
      tx(150, y, `${a}x`, 'azul', tam, t, 'end'),
      ...(b === null ? [] : [tx(177, y, '+', 'tinta', tam, t), tx(250, y, `${b}y`, 'vermelho', tam, t, 'end')]),
      ...(risca ? [{ k: 'linha', x1: 205, y1: y - 6, x2: 258, y2: y - 18, cor: 'tinta', t: t + 0.8, dur: 0.4 } satisfies Desenho] : []),
      tx(284, y, '=', 'tinta', tam, t),
      tx(310, y, String(c), 'tinta', tam, t, 'start'),
    ],
  };
}

const traco: Linha = { altura: 14, pecas: (y, t) => [{ k: 'linha', x1: 40, y1: y - 6, x2: 360, y2: y - 6, cor: 'tinta', t, dur: 0.4 }] };
/** Linha mais alta para a fração em pé. */
const fracao = (s: string): Linha => ({ altura: 66, pecas: (y, t) => [tx(200, y + 8, s, 'tinta', 32, t)] });

const frases = (...f: string[]): Fala[] => f.map((s, i) => [0.2 + i * SEGUNDOS_ENTRE_FALAS, s]);

/** Título em cima e as linhas centradas no espaço que sobra. */
function tela(titulo: string, linhas: Linha[], fala: Fala[]): Cena {
  const ocupa = linhas.reduce((soma, l) => soma + l.altura, 0);
  let topo = TOPO + Math.max(8, (BASE - TOPO - ocupa) / 2);
  const desenho = linhas.flatMap((l, i) => {
    const y = Math.round(topo + l.altura * 0.75);
    topo += l.altura;
    return l.pecas(y, 0.2 + i * SEGUNDOS_ENTRE_LINHAS);
  });
  return { tipo: 'lousa', fala, desenho: [tx(200, 26, titulo, 'verde', 24, 0), ...desenho] };
}

export const AULA_SISTEMA: AulaLousa = {
  cenas: [
    tela('a história', [L('2 pastéis + 3 sucos = 13 reais'), L('5 pastéis + 4 sucos = 22 reais'), L('Quanto custa 1 pastel?', 'verde', 30)],
      frases('Toda conta com x e y é uma história assim:', 'dois pedidos e dois preços que você não sabe.')),
    tela('dar nome ao que não sei', [L('preço de 1 pastel = x', 'azul'), L('preço de 1 suco = y', 'vermelho'), L('2 pastéis = x + x = 2x', 'azul', 30)],
      frases('“2x” só quer dizer 2 vezes o preço do pastel.', 'A letra guarda o lugar do número que falta.')),
    tela('montar a conta', [E(2, 3, 13), E(5, 4, 22), L('1º pedido em cima, 2º embaixo', 'cinza', 22)],
      frases('Leia cada linha em voz alta:', '“2 pastéis mais 3 sucos custam 13”.')),
    tela('o plano: sumir com o suco', [E(2, 3, 13), E(5, 4, 22), L('Duas letras juntas: travou.'), L('Deixe o mesmo tanto de y nas duas:', 'verde', 23), L('uma linha menos a outra apaga o y.', 'verde', 23)],
      frases('Você quer o x.', 'Então o y tem que sair.')),
    tela('que número eu uso?', [E(2, 3, 13, { op: '×4' }), E(5, 4, 22, { op: '×3' }), L('Cada linha pega o número do y da outra.', 'tinta', 22), L('3 × 4 = 12 · 4 × 3 = 12', 'verde')],
      frases('A de cima pega o 4. A de baixo pega o 3.', 'As duas chegam em 12 sucos.')),
    tela('linha de cima × 4', [E(2, 3, 13), L('× 4 em cada número', 'verde'), E(8, 12, 52)],
      frases('Por que dá certo: é fazer o mesmo pedido 4 vezes.', 'Vem 4 vezes mais comida e você paga 4 vezes mais.')),
    tela('linha de baixo × 3', [E(5, 4, 22), L('× 3 em cada número', 'verde'), E(15, 12, 66)],
      frases('Mesma ideia: o 2º pedido 3 vezes.', 'Continua verdade.')),
    tela('tirar uma da outra', [E(15, 12, 66, { risca: true }), E(8, 12, 52, { op: '−', risca: true }), traco, E(7, null, 14), L('15 − 8 = 7 · 12 − 12 = 0 · 66 − 52 = 14', 'cinza', 20)],
      frases('A maior fica em cima. Os dois pedidos têm 12 sucos.', 'Sobram 7 pastéis de diferença,', 'e eles custam os 14 reais de diferença.')),
    tela('achar 1 pastel', [L('7x = 14', 'azul', 30), fracao('x = 14/7'), L('x = 2', 'verde', 36)],
      frases('7 pastéis custam 14.', 'Para saber o preço de 1, reparta os 14 entre os 7.')),
    tela('achar o y: é só trocar', [L('2x + 3y = 13'), L('2 · 2 + 3y = 13', 'azul'), L('4 + 3y = 13'), L('3y = 9'), fracao('y = 9/3 = 3')],
      frases('Você já sabe que x é 2.', 'Ponha o 2 no lugar do x, em qualquer uma das duas linhas.', 'Não precisa riscar nada de novo.')),
    tela('conferir na outra linha', [L('5x + 4y = 22'), L('5 · 2 + 4 · 3'), L('10 + 12 = 22 ✓', 'verde', 32)],
      frases('Se a outra linha fecha,', 'os dois números estão certos.')),
    tela('olhe os dois números do y', [L('iguais: nem multiplica'), L('um cabe no outro: multiplica uma linha', 'tinta', 22), L('têm divisor junto: o menor encontro', 'tinta', 22), L('nada em comum: cruzado')],
      frases('Antes de multiplicar, olhe os dois números do y.', 'O cruzado sempre funciona,', 'mas às vezes dá conta grande à toa.')),
    tela('um cabe no outro', [E(5, 4, 23, { op: '×3' }), E(3, 12, 33), L('4 × 3 = 12', 'verde'), E(15, 12, 69)],
      frases('O 4 vira 12 com um “vezes 3”.', 'Só a linha de cima muda. A de baixo fica como está.')),
    tela('números grandes: 12 e 18', [L('tabuada do maior: 18? 12 não cabe', 'tinta', 22), L('36? cabe: 12 × 3 e 18 × 2', 'verde', 24), E(7, 12, 50, { op: '×3' }), E(5, 18, 64, { op: '×2' })],
      frases('No cruzado você chegaria em 216.', 'Pelo menor encontro chega em 36,', 'um número 6 vezes menor.')),
    tela('qual letra apagar?', [L('A que tem os números mais fáceis.'), L('Apagou o x? Ache o y primeiro.'), L('Depois troque o y e ache o x.', 'verde')],
      frases('Pode apagar qualquer uma das duas.', 'A questão pede x, mas o caminho curto pode passar pelo y.')),
    tela('esse é sempre o melhor?', [L('Quase sempre.'), L('Se uma letra já vem sozinha:'), L('x + 3y = 11', 'azul'), L('x = 11 − 3y, e troque na outra', 'verde', 24)],
      frases('Com a letra sem número na frente, trocar direto é mais curto.', 'Nos outros casos, apagar uma letra ganha.')),
    tela('a receita', [L('1. Escolha a letra mais fácil', 'tinta', 23), L('2. Deixe os dois números iguais', 'tinta', 23), L('3. Sinais iguais: tire. Diferentes: some', 'tinta', 23), L('4. Ache uma letra e troque na outra', 'tinta', 23)],
      frases('São sempre esses 4 passos.', '“Sinais diferentes” é quando um tem + e o outro tem −.')),
    tela('agora a sua questão', [L('Dê nome ao que você não sabe.'), L('Escreva as duas linhas.'), L('Siga os 4 passos.', 'verde', 30)],
      frases('Faça no papel.', 'Número grande é normal.')),
  ],
};

/** Aula extra desta questão, ou null. */
export const aulaDeSistema = (questionId: string | null | undefined): AulaLousa | null =>
  questionId && QUESTOES_DE_DUAS_LETRAS.has(questionId) ? AULA_SISTEMA : null;

const diz = (c: Cena): string => (c.tipo === 'lousa' ? c.desenho.flatMap((d) => (d.k === 'tx' ? [d.s] : [])).join(' ') : '');

/** A aula da própria questão sem a tela velha, quando a questão ganhou a aula nova. */
export const semTelaVelha = (questionId: string | null | undefined, aula: AulaLousa): AulaLousa =>
  aulaDeSistema(questionId) ? { cenas: aula.cenas.filter((c) => !diz(c).includes(FRASE_VELHA)) } : aula;
