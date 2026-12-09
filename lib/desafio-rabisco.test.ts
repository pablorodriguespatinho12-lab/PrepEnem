import { describe, expect, it } from 'vitest';
import { validarRabisco } from './desafio-rabisco';

const ok = { desafio: 'geometria-plana-Desafio 1', tracos: [{ cor: '#c0392b', pontos: [[10, 10], [200.123, 150]] }] };

describe('validarRabisco', () => {
  it('aceita rabisco bom e arredonda para 1 casa', () => {
    expect(validarRabisco(ok)?.tracos[0].pontos[1]).toEqual([200.1, 150]);
  });
  it('recusa lixo, cor fora da lista, ponto fora da figura e lista vazia', () => {
    expect(validarRabisco(null)).toBeNull();
    expect(validarRabisco({ ...ok, tracos: [] })).toBeNull();
    expect(validarRabisco({ ...ok, tracos: [{ cor: 'red', pontos: [[1, 1]] }] })).toBeNull();
    expect(validarRabisco({ ...ok, tracos: [{ cor: '#c0392b', pontos: [[9999, 1]] }] })).toBeNull();
    expect(validarRabisco({ ...ok, tracos: [{ cor: '#c0392b', pontos: [[NaN, 1]] }] })).toBeNull();
    expect(validarRabisco({ ...ok, desafio: '' })).toBeNull();
  });
});
