import { describe, expect, it } from 'vitest';
import { numerosSemOrigem } from './origem-dos-numeros';
import type { Cena, Desenho } from './tipos';

const conta = (...pecas: string[]): Desenho[] => pecas.map((s, i) => ({ k: 'tx', x: 100, y: 150, s, t: 0.6 + i * 0.5, ancora: 'middle' }));
const lousa = (desenho: Desenho[]): Cena => ({ tipo: 'lousa', fala: [], desenho });
const papel = (texto: string): Cena => ({ tipo: 'papel', fala: [], rotulo: 'A questão', texto });

describe('numerosSemOrigem (regra 19)', () => {
  it('acha o 5 de "5 × t × t" quando nenhuma tela diz de onde vem', () => {
    const cenas = [papel('Um objeto cai por 3 s.'), lousa(conta('5', '×', '3', '=', '15'))];
    expect(numerosSemOrigem(cenas).map((f) => f.numero)).toEqual(['5']);
  });

  it('aceita número da questão, resultado de conta anterior e 0 ou 1', () => {
    const cenas = [papel('Um carro anda 60 km em 3 h.'), lousa(conta('60', '÷', '3', '=', '20')), lousa(conta('20', '+', '1', '=', '21'))];
    expect(numerosSemOrigem(cenas)).toEqual([]);
  });

  it('o número só vale depois de aparecer: resultado da mesma conta não conta para a esquerda', () => {
    const cenas = [papel('Preço 100.'), lousa(conta('100', '×', '15', '=', '1500'))];
    expect(numerosSemOrigem(cenas).map((f) => f.numero)).toEqual(['15']);
  });

  it('número escrito em cinza ou no título também está na tela', () => {
    const titulo: Desenho = { k: 'tx', x: 200, y: 34, s: 'os 7 dias', t: 0.2 };
    const nota: Desenho = { k: 'tx', x: 200, y: 250, s: 'são 23 alunos', cor: 'cinza', t: 0.3 };
    const cenas = [papel('Uma turma.'), lousa([titulo, nota, ...conta('23', '×', '7', '=', '161')])];
    expect(numerosSemOrigem(cenas)).toEqual([]);
  });

  it('índice de fórmula química vem da fórmula', () => {
    const cenas = [papel('Ácido C₂H₄O₂ e álcool C₂H_6O.'), lousa(conta('4', '+', '6', '−', '2', '=', '8'))];
    expect(numerosSemOrigem(cenas)).toEqual([]);
  });

  it('porcentagem na tela vale como decimal', () => {
    const cenas = [papel('Absorve 90% de 1 000 J.'), lousa(conta('0,9', '×', '1 000', '=', '900'))];
    expect(numerosSemOrigem(cenas)).toEqual([]);
  });

  it('10, 100 e 1 000 que só multiplicam ou dividem são troca de unidade', () => {
    const cenas = [papel('São 15 m.'), lousa(conta('15', '×', '100', '=', '1500'))];
    expect(numerosSemOrigem(cenas)).toEqual([]);
  });

  it('10 numa soma continua pedindo origem', () => {
    const cenas = [papel('São 15 m.'), lousa(conta('15', '+', '10', '=', '25'))];
    expect(numerosSemOrigem(cenas).map((f) => f.numero)).toEqual(['10']);
  });

  it('milhar com espaço e decimal com vírgula são o mesmo número', () => {
    const cenas = [papel('Custa 1 200 reais, com 1,5 de taxa.'), lousa(conta('1200', '×', '1.5', '=', '1800'))];
    expect(numerosSemOrigem(cenas)).toEqual([]);
  });
});
