/* Organiza o Banco de Questões (Pablo, 02/12/2026: "organize todas elas bem organizado").
   O campo `origem` do banco tem 25+ textos soltos ("Manual", "Banco ENEM do dia 2",
   "ITA 2025"...). Aqui eles viram poucos grupos e o `nivel` vira um rótulo.
   Função pura: o teste trava as regras. */

export type GrupoDeFonte = 'enem' | 'vestibulares' | 'escada' | 'revisao' | 'outras';

export const GRUPOS_DE_FONTE: { id: GrupoDeFonte; rotulo: string; dica: string }[] = [
  { id: 'enem', rotulo: 'ENEM', dica: 'Provas e banco do ENEM' },
  { id: 'vestibulares', rotulo: 'Vestibulares', dica: 'ITA, IME, Fuvest, Unicamp, Unesp' },
  { id: 'escada', rotulo: 'Escada', dica: 'Fácil até Nível acima' },
  { id: 'revisao', rotulo: 'Revisão final', dica: 'Revisão, reforço e aquecimento' },
  { id: 'outras', rotulo: 'Outras', dica: 'Escritas à mão e geradas' },
];

const VESTIBULAR = /\b(ita|ime|imo|fuvest|unicamp|unesp)\b/i;

export function grupoDaQuestao(origem: string | null | undefined, nivel: string | null | undefined): GrupoDeFonte {
  const o = (origem ?? '').trim();
  if (nivel === 'cume' || VESTIBULAR.test(o)) return 'vestibulares';
  if (/^(revis[aã]o|refor[cç]o|aquecimento)/i.test(o)) return 'revisao';
  if (/^(escada|ia degrau|ia n[ií]vel acima)/i.test(o) || nivel === 'acima') return 'escada';
  if (/enem/i.test(o)) return 'enem';
  return 'outras';
}

export const NIVEIS: { id: string; rotulo: string }[] = [
  { id: 'facil', rotulo: 'Fácil' },
  { id: 'medio', rotulo: 'Médio' },
  { id: 'dificil', rotulo: 'Difícil' },
  { id: 'juncao', rotulo: 'Junção' },
  { id: 'modelo_enem', rotulo: 'Nível ENEM' },
  { id: 'vestibular', rotulo: 'Vestibular' },
  { id: 'acima', rotulo: 'Nível acima' },
  { id: 'cume', rotulo: 'Cume' },
];

export function contarPor<T>(itens: T[], chave: (item: T) => string): Record<string, number> {
  const contagem: Record<string, number> = {};
  for (const item of itens) {
    const k = chave(item);
    contagem[k] = (contagem[k] ?? 0) + 1;
  }
  return contagem;
}
