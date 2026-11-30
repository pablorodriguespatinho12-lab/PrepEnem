import { expect, test } from 'vitest';
import { validarVisual } from './especificacao';

test('célula de tabela mostra a frase inteira (30/11/2026: cortava em 60 letras)', () => {
  const frase = 'De 10 °C para 15 °C a quebra sobe de 8,0 para 10,5, o maior valor de todos os intervalos.';
  const v = validarVisual({ tipo: 'tabela', cabecalho: ['Passo', 'O que fazer'], linhas: [['Juntando', frase]] });
  expect(v?.tipo === 'tabela' && v.linhas[0][1]).toBe(frase);
});
