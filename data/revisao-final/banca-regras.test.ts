import { describe, expect, it } from 'vitest';
import { palavrasSemExplicar, type Questao } from '../../scripts/banca/regras';

const q: Questao = { enunciado: 'x', alternativas: [], imagemUrl: null, geradaPorIA: false, anoProva: null };

describe('banca: palavra difícil', () => {
  it('aponta a palavra solta', () => {
    expect(palavrasSemExplicar(q, { passos: [{ texto: 'O alburno leva água.' }] })).toHaveLength(1);
  });
  it('aceita explicada na hora ou nas peças', () => {
    expect(palavrasSemExplicar(q, { passos: [{ texto: 'O alburno (a madeira nova) leva água.' }] })).toHaveLength(0);
    expect(palavrasSemExplicar(q, { pecas: [{ termo: 'Alburno', significado: 'x' }], passos: [{ texto: 'O alburno leva água.' }] })).toHaveLength(0);
  });
});
