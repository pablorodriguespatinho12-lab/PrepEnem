/* O que o Pablo escreve ao fechar o dia vira um cartão por livro (30/11/2026). */
export const MARCA_DO_DIA = 'leitura:';
const MAX_LIVROS = 10;
const MAX_TITULO = 80;
const MAX_TEXTO = 2000;

export type EntradaDeLeitura = { livro: string; texto: string };

const aparar = (valor: unknown, max: number) => (typeof valor === 'string' ? valor.trim().slice(0, max) : '');

/* Aceita só livro com texto; o mesmo livro uma vez. */
export function entradasValidas(corpo: unknown): EntradaDeLeitura[] {
  const lista = (corpo as { entradas?: unknown } | null)?.entradas;
  if (!Array.isArray(lista)) return [];
  const porLivro = new Map<string, string>();
  for (const item of lista.slice(0, MAX_LIVROS)) {
    const livro = aparar(item?.livro, MAX_TITULO);
    const texto = aparar(item?.texto, MAX_TEXTO);
    if (livro && texto) porLivro.set(livro, texto);
  }
  return [...porLivro].map(([livro, texto]) => ({ livro, texto }));
}

export function cartaoDoDia({ livro, texto }: EntradaDeLeitura, dia: string) {
  const [, mes, diaDoMes] = dia.split('-');
  return {
    frente: `${livro} · ${diaDoMes}/${mes}: o que você entendeu?`,
    verso: texto,
    dica: `${MARCA_DO_DIA}${dia}`,
  };
}
