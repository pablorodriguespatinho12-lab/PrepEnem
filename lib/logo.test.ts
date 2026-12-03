import { describe, expect, it } from 'vitest';
import { CORES_DA_LOGO, svgDaLogo } from './logo';
import { themeColors } from './theme-colors';

describe('logo acompanha o visual', () => {
  it('todo visual tem cores próprias', () => {
    expect(Object.keys(CORES_DA_LOGO).sort()).toEqual(Object.keys(themeColors).sort());
    const desenhos = Object.keys(themeColors).map(svgDaLogo);
    expect(new Set(desenhos).size).toBe(desenhos.length);
  });

  it('visual desconhecido cai no Jardim', () => {
    expect(svgDaLogo('nao-existe')).toBe(svgDaLogo('jardim'));
  });
});
