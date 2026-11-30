import { describe, expect, test } from 'vitest';
import { cartaoDoDia, entradasValidas } from './leitura-cartoes';

describe('fechar o dia de leitura', () => {
  test('entra quem avançou ou escreveu; parado e sem texto fica fora', () => {
    const corpo = { entradas: [
      { livro: 'A', de: 10, ate: 10, texto: ' ' },
      { livro: 'B', de: 10, ate: 25 },
      { livro: 'C', de: 10, ate: 10, texto: ' reli ' },
    ] };
    expect(entradasValidas(corpo)).toEqual([
      { livro: 'B', de: 10, ate: 25, texto: '' },
      { livro: 'C', de: 10, ate: 10, texto: 'reli' },
    ]);
  });
  test('página para trás, zero, quebrada ou em texto é recusada', () => {
    const ruins = [{ de: 20, ate: 10 }, { de: 0, ate: 5 }, { de: 1.5, ate: 5 }, { de: '1', ate: 5 }];
    expect(entradasValidas({ entradas: ruins.map((r) => ({ livro: 'A', ...r })) })).toEqual([]);
    expect(entradasValidas(null)).toEqual([]);
  });
  test('cartão leva livro e data', () => {
    expect(cartaoDoDia({ livro: 'Nárnia', texto: 'a' }, '2026-11-30')).toEqual({
      frente: 'Nárnia · 30/11: o que você entendeu?', verso: 'a',
    });
  });
});
