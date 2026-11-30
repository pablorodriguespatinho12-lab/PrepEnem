/* Fechar o dia (30/11/2026): por livro, de que página até qual, e o que ele entendeu.
   O que foi escrito vira cartão; as páginas vão para o histórico. */
const MAX_LIVROS = 10;
const MAX_TITULO = 80;
const MAX_TEXTO = 2000;
const MAX_PAGINA = 99999;

export type EntradaDeLeitura = { livro: string; de: number; ate: number; texto: string };

const aparar = (valor: unknown, max: number) => (typeof valor === 'string' ? valor.trim().slice(0, max) : '');
const ehPagina = (n: unknown): n is number => Number.isInteger(n) && (n as number) >= 1 && (n as number) <= MAX_PAGINA;

/* Entra o livro que avançou ou que ganhou texto; o mesmo livro uma vez. */
export function entradasValidas(corpo: unknown): EntradaDeLeitura[] {
  const lista = (corpo as { entradas?: unknown } | null)?.entradas;
  if (!Array.isArray(lista)) return [];
  const porLivro = new Map<string, EntradaDeLeitura>();
  for (const item of lista.slice(0, MAX_LIVROS)) {
    const livro = aparar(item?.livro, MAX_TITULO);
    const texto = aparar(item?.texto, MAX_TEXTO);
    const de: unknown = item?.de;
    const ate: unknown = item?.ate;
    if (!livro || !ehPagina(de) || !ehPagina(ate) || ate < de) continue;
    if (ate > de || texto) porLivro.set(livro, { livro, de, ate, texto });
  }
  return [...porLivro.values()];
}

export function cartaoDoDia({ livro, texto }: Pick<EntradaDeLeitura, 'livro' | 'texto'>, dia: string) {
  const [, mes, diaDoMes] = dia.split('-');
  return { frente: `${livro} · ${diaDoMes}/${mes}: o que você entendeu?`, verso: texto };
}
