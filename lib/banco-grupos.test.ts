import { describe, expect, it } from 'vitest';
import { contarPor, grupoDaQuestao } from './banco-grupos';

describe('grupoDaQuestao', () => {
  it.each([
    ['ITA 2025', 'dificil', 'vestibulares'],
    ['Unicamp 2024', null, 'vestibulares'],
    ['Fuvest 2024', 'vestibular', 'vestibulares'],
    ['Unesp 2025', null, 'vestibulares'],
    ['IME 2024', null, 'vestibulares'],
    ['Elaboração própria', 'cume', 'vestibulares'],
    ['Revisão do dia 2', 'medio', 'revisao'],
    ['Reforço do dia 2', 'medio', 'revisao'],
    ['Aquecimento da Revisão final', 'facil', 'revisao'],
    ['Escada', 'facil', 'escada'],
    ['IA Degrau', 'medio', 'escada'],
    ['IA Nível acima (estilo ITA, IME, Fuvest e Unicamp)', 'acima', 'vestibulares'],
    ['Elaboração própria', 'acima', 'escada'],
    ['Banco ENEM do dia 2', 'modelo_enem', 'enem'],
    ['ENEM 2022 D1 Q13', 'dificil', 'enem'],
    ['Manual', 'medio', 'outras'],
    ['IA Gerada', 'facil', 'outras'],
    [null, null, 'outras'],
  ])('%s + %s = %s', (origem, nivel, esperado) => {
    expect(grupoDaQuestao(origem, nivel)).toBe(esperado);
  });
});

describe('contarPor', () => {
  it('conta por chave', () => {
    expect(contarPor(['a', 'b', 'a'], (x) => x)).toEqual({ a: 2, b: 1 });
  });
});
