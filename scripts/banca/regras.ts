// Banca de revisão (F4, plano 29/11): o que dá para achar por programa numa explicação escrita.
// Só aponta; quem decide se é erro é quem confere a amostra.
import { respostaPorExtenso } from '../../lib/resposta-por-extenso';

export type Passo = { titulo?: string; texto?: string };
export type Conteudo = {
  ideia?: string;
  pecas?: { termo: string; significado: string }[];
  passos?: Passo[];
  checagem?: unknown;
  seuErro?: string | null;
  lousa?: unknown;
};
export type Questao = { enunciado: string; alternativas: string[]; imagemUrl: string | null; geradaPorIA: boolean; anoProva: number | null };
export type Achado = { familia: string; trecho: string };

const MAX_PASSO = 300;
const MAX_TRECHO = 140;
const VAZIAS = /boa pergunta|ótima pergunta|vamos analisar|é importante (notar|ressaltar)|vale ressaltar|como sabemos|é fácil (ver|perceber)|obviamente|claramente/i;
// Constantes que o aluno conhece: não contam como "número do nada".
const CONHECIDOS = new Set(['10', '100', '1000', '60', '3600', '24', '180', '360', '90', '12', '30', '365', '10000', '100000', '1000000']);

const corta = (t: string) => t.replace(/\s+/g, ' ').slice(0, MAX_TRECHO);
const textoDosPassos = (c: Conteudo) => (c.passos ?? []).map((p) => `${p.titulo ?? ''}\n${p.texto ?? ''}`);
// "1 000", "1.000" e "1{,}5" viram uma forma só.
const normaliza = (t: string) => t.replace(/\{,\}/g, ',').replace(/(\d)[.   ](?=\d{3}(?!\d))/g, '$1').replace(/\\[,;!]/g, '');
const numeros = (t: string) => normaliza(t).match(/\d+(?:,\d+)?/g) ?? [];

export function numerosDoNada(q: Questao, c: Conteudo): Achado[] {
  const conhecidos = new Set([...CONHECIDOS, ...numeros([q.enunciado, ...q.alternativas].join(' '))]);
  const achados: Achado[] = [];
  for (const bruto of textoDosPassos(c)) {
    const texto = normaliza(bruto);
    for (const m of texto.matchAll(/\d+(?:,\d+)?/g)) {
      const n = m[0];
      if (conhecidos.has(n) || n.length < 2) continue;
      const antes = texto.slice(Math.max(0, m.index - 24), m.index);
      // resultado de conta (depois de "=", "≈", "dá", "fica") tem origem na própria tela
      const resultado = /(=|≈|\\approx|\bdá|\bdão|\bfica|\bsobra[m]?|\bsão)\s*[$(\\a-z{ ]*$/i.test(antes);
      if (!resultado) achados.push({ familia: 'numero-do-nada', trecho: `${n} em: ${corta(texto.slice(Math.max(0, m.index - 60), m.index + 40))}` });
      conhecidos.add(n);
    }
  }
  return achados;
}

// Palavras que o aluno-do-zero não entendeu (30/11/2026). Palavra nova que ele apontar entra aqui.
const DIFICEIS = ['insumo', 'adensar', 'alburno', 'pressões seletivas', 'estoico', 'elipse', 'semieixo', 'frequência fundamental',
  'competitividade', 'autoritário', 'exaltava', 'cerceamento', 'prestígio', 'diâmetro', 'emissor', 'finalidade', 'conectivo',
  'Libras', 'dissacarídeo', 'constante de equilíbrio', 'voltímetro', 'carbonato', 'ácido forte', 'paroquial', 'clerical'];
// Logo depois da palavra: "(...)", ": ...", ", que é", ", ou seja", " é o/a ...".
const EXPLICA = /^\p{L}{0,3}\s*(\(|:|, (que|ou seja|isto é)|,? ?(é|são|quer dizer|significa) )/iu;

export function palavrasSemExplicar(q: Questao, c: Conteudo): Achado[] {
  const naQuestao = [q.enunciado, ...q.alternativas].join(' ').toLowerCase();
  const nasPecas = (c.pecas ?? []).map((p) => p.termo).join(' ').toLowerCase();
  const passos = textoDosPassos(c).join('\n');
  return DIFICEIS.flatMap((palavra) => {
    if (nasPecas.includes(palavra.toLowerCase())) return [];
    const m = new RegExp(`(?<!\\p{L})${palavra}`, 'iu').exec(passos);
    if (!m || EXPLICA.test(passos.slice(m.index + m[0].length))) return [];
    const onde = naQuestao.includes(palavra.toLowerCase()) ? ' (está na questão)' : '';
    return [{ familia: 'palavra-sem-explicar', trecho: `${palavra}${onde}: ${corta(passos.slice(Math.max(0, m.index - 40)))}` }];
  });
}

export function conferir(q: Questao, c: Conteudo): Achado[] {
  const achados: Achado[] = [];
  const todos = [c.ideia ?? '', ...textoDosPassos(c)];
  for (const p of c.passos ?? []) {
    if ((p.texto ?? '').length > MAX_PASSO) achados.push({ familia: 'passo-longo', trecho: `${p.texto?.length} letras: ${p.titulo}` });
  }
  const temTabela = /tabela|quadro|\|/i.test(q.enunciado) || !!q.imagemUrl;
  for (const t of todos) {
    const vazia = t.match(VAZIAS);
    if (vazia) achados.push({ familia: 'frase-vazia', trecho: corta(t.slice(Math.max(0, (vazia.index ?? 0) - 40))) });
    if (!temTabela && /\b(na|da|pela) tabela\b/i.test(t)) achados.push({ familia: 'tabela-que-nao-existe', trecho: corta(t) });
    if (/\bLetra [A-E]\b|alternativa X\b/.test(respostaPorExtenso(t))) achados.push({ familia: 'letra-x', trecho: corta(t) });
    const foraDeFormula = t.split('$').filter((_, i) => i % 2 === 0).join(' ');
    if (/\\(frac|times|cdot|sqrt|div)\b/.test(foraDeFormula)) achados.push({ familia: 'formula-crua', trecho: corta(foraDeFormula) });
    if (t.replace(/(R|US)\$/g, '').split('$').length % 2 === 0) achados.push({ familia: 'cifrao-sem-par', trecho: corta(t) });
  }
  if (q.geradaPorIA && /\n\s*Dados:/.test(q.enunciado)) achados.push({ familia: 'resumo-dados', trecho: corta(q.enunciado.slice(q.enunciado.search(/Dados:/))) });
  return [...achados, ...numerosDoNada(q, c), ...palavrasSemExplicar(q, c)];
}
