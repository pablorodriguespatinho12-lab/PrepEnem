import { describe, expect, it } from 'vitest';
import { MAX_FALA_DO_RELATO, relatoValido } from './relato';

describe('relatoValido', () => {
  it('aceita um pedido completo e corta fala longa', () => {
    const r = relatoValido({ questionId: 'q1', tela: 9, fala: 'a'.repeat(2000) });
    expect(r?.tela).toBe(9);
    expect(r?.fala).toHaveLength(MAX_FALA_DO_RELATO);
  });

  it.each([null, {}, { questionId: '', tela: 1, fala: '' }, { questionId: 'q', tela: 0, fala: '' }, { questionId: 'q', tela: 1.5, fala: '' }, { questionId: 'q', tela: 1, fala: 3 }])(
    'recusa %j',
    (corpo) => expect(relatoValido(corpo)).toBeNull(),
  );
});
