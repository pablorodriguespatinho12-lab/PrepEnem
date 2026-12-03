/** Pedido de "não entendi" vindo da aula: devolve os campos limpos, ou null se não presta. */
export const MAX_FALA_DO_RELATO = 600;
const MAX_TELA = 200;
const MAX_ID = 80;

export type Relato = { questionId: string; tela: number; fala: string };

export function relatoValido(corpo: unknown): Relato | null {
  if (!corpo || typeof corpo !== 'object') return null;
  const { questionId, tela, fala } = corpo as Record<string, unknown>;
  if (typeof questionId !== 'string' || !questionId || questionId.length > MAX_ID) return null;
  if (typeof tela !== 'number' || !Number.isInteger(tela) || tela < 1 || tela > MAX_TELA) return null;
  if (typeof fala !== 'string') return null;
  return { questionId, tela, fala: fala.slice(0, MAX_FALA_DO_RELATO) };
}
