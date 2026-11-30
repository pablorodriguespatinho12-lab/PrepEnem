import { describe, expect, test } from 'vitest';
import { metaDeLeitura } from './meta-leitura';

const dias = (n: number) => Array.from({ length: n }, (_, i) => `2026-12-${String(i + 1).padStart(2, '0')}`);

describe('metaDeLeitura', () => {
  test('sem dia fechado: 15 hoje, 16 no próximo', () => {
    expect(metaDeLeitura([], '2026-11-30')).toEqual({ meta: 15, proxima: 16, fechadoHoje: false });
  });
  test('fechar hoje não muda a meta de hoje', () => {
    expect(metaDeLeitura(['2026-11-30'], '2026-11-30')).toEqual({ meta: 15, proxima: 16, fechadoHoje: true });
  });
  test('sobe 1 por dia fechado, e dia pulado não conta', () => {
    expect(metaDeLeitura(['2026-11-30', '2026-12-05'], '2026-12-09').meta).toBe(17);
  });
  test('dois cartões no mesmo dia contam uma vez', () => {
    expect(metaDeLeitura(['2026-11-30', '2026-11-30'], '2026-12-01').meta).toBe(16);
  });
  test('para em 30', () => {
    expect(metaDeLeitura(dias(25), '2027-01-01')).toEqual({ meta: 30, proxima: 30, fechadoHoje: false });
  });
});
