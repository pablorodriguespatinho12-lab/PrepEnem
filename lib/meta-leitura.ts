/* Plano do Pablo (30/11/2026): 15 páginas; cada dia FECHADO soma 1, até 30.
   Dia pulado não sobe. Dias no formato "AAAA-MM-DD" do fuso de Brasília. */
export const PAGINAS_INICIAIS = 15;
export const TETO_DE_PAGINAS = 30;

export type MetaDeLeitura = { meta: number; proxima: number; fechadoHoje: boolean };

const paginasDepoisDe = (diasFechados: number) => Math.min(TETO_DE_PAGINAS, PAGINAS_INICIAIS + diasFechados);

export function metaDeLeitura(diasFechados: readonly string[], hoje: string): MetaDeLeitura {
  const dias = new Set(diasFechados);
  const antes = [...dias].filter((d) => d < hoje).length;
  const fechadoHoje = dias.has(hoje);
  return { meta: paginasDepoisDe(antes), proxima: paginasDepoisDe(antes + 1), fechadoHoje };
}
