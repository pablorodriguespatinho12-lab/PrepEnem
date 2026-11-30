import { describe, expect, it } from 'vitest';
import { respostaPorExtenso } from './resposta-por-extenso';
import { validarExplicacao } from './tutor/validar';

describe('resposta por extenso', () => {
  it('troca a alternativa e deixa a letra da equação', () => {
    expect(respostaPorExtenso('3 km². Letra B.')).toBe('3 km². Alternativa B.');
    expect(respostaPorExtenso('A letra A é a altura. Letra Aberta')).toBe('A letra A é a altura. Letra Aberta');
  });
  it('vale para a explicação gravada', () => {
    const e = validarExplicacao({ ideia: 'Some.', passos: [{ titulo: 'A resposta', texto: 'Letra D, 675 cm².' }] });
    expect(e?.passos[0].texto).toBe('Alternativa D, 675 cm².');
  });
});
