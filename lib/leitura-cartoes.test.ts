import { describe, expect, test } from 'vitest';
import { cartaoDoDia, entradasValidas } from './leitura-cartoes';

describe('cartões da leitura', () => {
  test('livro sem texto não vira cartão', () => {
    const corpo = { entradas: [{ livro: 'Nárnia', texto: '  ' }, { livro: 'Cartas', texto: ' entendi isto ' }] };
    expect(entradasValidas(corpo)).toEqual([{ livro: 'Cartas', texto: 'entendi isto' }]);
  });
  test('corpo estranho não quebra', () => {
    expect(entradasValidas(null)).toEqual([]);
    expect(entradasValidas({ entradas: [null, 3, { livro: 1, texto: 'x' }] })).toEqual([]);
  });
  test('frente leva livro e data; a marca guarda o dia', () => {
    expect(cartaoDoDia({ livro: 'Nárnia', texto: 'a' }, '2026-11-30')).toEqual({
      frente: 'Nárnia · 30/11: o que você entendeu?', verso: 'a', dica: 'leitura:2026-11-30',
    });
  });
});
