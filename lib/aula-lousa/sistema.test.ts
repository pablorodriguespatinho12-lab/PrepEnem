import { describe, expect, it } from 'vitest';
import { AULA_SISTEMA, aulaDeSistema, semTelaVelha } from './sistema';
import { validarLousa } from './validar';
import type { AulaLousa } from './tipos';

describe('aula de sistema (x e y)', () => {
  it('passa pelo porteiro sem perder tela, peça, texto nem fala', () => {
    expect(validarLousa(AULA_SISTEMA)).toEqual(AULA_SISTEMA);
  });

  it('tem 18 telas e nenhuma usa a frase que o Pablo não entendeu', () => {
    expect(AULA_SISTEMA.cenas).toHaveLength(18);
    expect(JSON.stringify(AULA_SISTEMA)).not.toContain('dois lados');
  });

  it('a conta do exemplo fecha (x = 2, y = 3)', () => {
    expect([2 * 2 + 3 * 3, 5 * 2 + 4 * 3]).toEqual([13, 22]);
  });

  it('o traço da subtração não corta nenhuma linha da conta', () => {
    const tirar = AULA_SISTEMA.cenas[7];
    if (tirar.tipo !== 'lousa') throw new Error('tela 8 não é lousa');
    const traco = tirar.desenho.find((d) => d.k === 'linha' && d.x2 - d.x1 > 200);
    if (traco?.k !== 'linha') throw new Error('sem traço');
    for (const d of tirar.desenho) {
      if (d.k !== 'tx') continue;
      const [topo, chao] = [d.y - (d.tam ?? 28) * 0.7, d.y + (d.tam ?? 28) * 0.25];
      expect(traco.y1 > chao || traco.y1 < topo, d.s).toBe(true);
    }
  });

  it('só aparece nas questões de duas letras', () => {
    expect(aulaDeSistema('d2-escada-mat-equ-02')).toBe(AULA_SISTEMA);
    expect(aulaDeSistema('d2-escada-mat-equ-01')).toBeNull();
    expect(aulaDeSistema(undefined)).toBeNull();
  });

  it('tira a tela velha das fórmulas só onde há a aula nova', () => {
    const aula: AulaLousa = {
      cenas: [
        { tipo: 'lousa', fala: [], desenho: [{ k: 'tx', x: 0, y: 0, s: 'faça a mesma conta dos', t: 0 }, { k: 'tx', x: 0, y: 0, s: 'dois lados', t: 0 }] },
        { tipo: 'lousa', fala: [], desenho: [{ k: 'tx', x: 0, y: 0, s: 'o que eu tenho', t: 0 }] },
      ],
    };
    expect(semTelaVelha('d2-escada-mat-equ-05', aula).cenas).toHaveLength(1);
    expect(semTelaVelha('d2-escada-mat-equ-01', aula).cenas).toHaveLength(2);
  });
});
