import type { Cena } from './tipos';

export interface Bloco {
  nome: string;
  inicio: number;
  total: number;
}

/**
 * Blocos com nome (padrão aprovado pelo Pablo, 12/2026): telas seguidas com o mesmo `bloco`.
 * Aula antiga, com alguma tela sem bloco, devolve lista vazia e fica como estava.
 */
export function blocosDa(cenas: Cena[]): Bloco[] {
  if (cenas.some((c) => !c.bloco)) return [];
  return cenas.reduce<Bloco[]>((blocos, c, i) => {
    const ultimo = blocos.at(-1);
    return ultimo && ultimo.nome === c.bloco
      ? [...blocos.slice(0, -1), { ...ultimo, total: ultimo.total + 1 }]
      : [...blocos, { nome: c.bloco as string, inicio: i, total: 1 }];
  }, []);
}
