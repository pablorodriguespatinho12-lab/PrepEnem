import { describe, expect, it } from 'vitest';
import { blocosDa } from './blocos';
import { comEnunciadoAtual } from './quadro-da-questao';
import type { Cena } from './tipos';
import { validarLousa } from './validar';

const tela = (bloco?: string): Cena => ({ tipo: 'lousa', fala: [[0.3, 'Oi!']], desenho: [{ k: 'tx', x: 200, y: 40, s: 'a', t: 0.2 }], ...(bloco ? { bloco } : {}) });

describe('blocos da aula', () => {
  it('junta telas seguidas do mesmo bloco', () => {
    expect(blocosDa([tela('A questão'), tela('A questão'), tela('O peso')])).toEqual([
      { nome: 'A questão', inicio: 0, total: 2 },
      { nome: 'O peso', inicio: 2, total: 1 },
    ]);
  });

  it('aula antiga (alguma tela sem bloco) não ganha botões', () => {
    expect(blocosDa([tela(), tela()])).toEqual([]);
    expect(blocosDa([tela('A'), tela()])).toEqual([]);
  });

  it('o validador guarda o nome do bloco', () => {
    const aula = validarLousa({ cenas: [tela('O peso'), tela('O peso'), tela('A resposta')] });
    expect(aula?.cenas.map((c) => c.bloco)).toEqual(['O peso', 'O peso', 'A resposta']);
  });

  it('o quadro da questão remontado continua no mesmo bloco', () => {
    const papel: Cena = { tipo: 'papel', fala: [[0.3, 'Leia.']], rotulo: 'A questão', texto: 'velho', bloco: 'A questão' };
    const nova = comEnunciadoAtual({ cenas: [papel, tela('O peso')] }, 'texto novo', ['1', '2']);
    expect(nova.cenas[0].bloco).toBe('A questão');
  });
});
