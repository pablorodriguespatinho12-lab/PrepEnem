// Validação do rabisco de desafio antes de gravar (entrada do navegador não é confiável).
export type TracoRabisco = { cor: string; pontos: [number, number][] };

export const CORES_RABISCO = ['#c0392b', '#1f5fbf', '#1e8449'] as const;
export const LARGURA_FIGURA = 420;
export const ALTURA_FIGURA = 300;
const MAX_TRACOS = 300;
const MAX_PONTOS_POR_TRACO = 2000;
const MAX_ID = 80;

export const MAX_ANOTACAO = 5000;

export type RabiscoValido = { desafio: string; tracos: TracoRabisco[]; anotacao: string | null };

function pontoValido(p: unknown): p is [number, number] {
  return (
    Array.isArray(p) &&
    p.length === 2 &&
    typeof p[0] === 'number' && Number.isFinite(p[0]) && p[0] >= -50 && p[0] <= LARGURA_FIGURA + 50 &&
    typeof p[1] === 'number' && Number.isFinite(p[1]) && p[1] >= -50 && p[1] <= ALTURA_FIGURA + 50
  );
}

/** Devolve o rabisco limpo ou null se qualquer parte for inválida (nada é "consertado" em silêncio). */
export function validarRabisco(corpo: unknown): RabiscoValido | null {
  if (!corpo || typeof corpo !== 'object') return null;
  const { desafio, tracos, anotacao } = corpo as { desafio?: unknown; tracos?: unknown; anotacao?: unknown };
  if (anotacao !== undefined && anotacao !== null && (typeof anotacao !== 'string' || anotacao.length > MAX_ANOTACAO)) return null;
  if (typeof desafio !== 'string' || desafio.length === 0 || desafio.length > MAX_ID) return null;
  if (!Array.isArray(tracos) || tracos.length === 0 || tracos.length > MAX_TRACOS) return null;
  const limpos: TracoRabisco[] = [];
  for (const t of tracos) {
    if (!t || typeof t !== 'object') return null;
    const { cor, pontos } = t as { cor?: unknown; pontos?: unknown };
    if (typeof cor !== 'string' || !(CORES_RABISCO as readonly string[]).includes(cor)) return null;
    if (!Array.isArray(pontos) || pontos.length === 0 || pontos.length > MAX_PONTOS_POR_TRACO) return null;
    if (!pontos.every(pontoValido)) return null;
    limpos.push({ cor, pontos: pontos.map(([x, y]) => [Math.round(x * 10) / 10, Math.round(y * 10) / 10] as [number, number]) });
  }
  return { desafio, tracos: limpos, anotacao: typeof anotacao === 'string' && anotacao.trim() ? anotacao : null };
}

/** Anotação digitada: devolve {desafio, texto} ou null. Texto vazio é válido (apaga a anotação). */
export function validarAnotacao(corpo: unknown): { desafio: string; texto: string } | null {
  if (!corpo || typeof corpo !== 'object') return null;
  const { desafio, texto } = corpo as { desafio?: unknown; texto?: unknown };
  if (typeof desafio !== 'string' || desafio.length === 0 || desafio.length > MAX_ID) return null;
  if (typeof texto !== 'string' || texto.length > MAX_ANOTACAO) return null;
  return { desafio, texto };
}
