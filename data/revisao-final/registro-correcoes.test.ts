import { createRequire } from "node:module";
import { describe, expect, it } from "vitest";

const require = createRequire(import.meta.url);
const { conferirRegistro } = require("../../docs/nivel-acima/conferir-registro.cjs");

describe("registro das correções do Pablo", () => {
  it("está completo nos arquivos de hoje", () => {
    expect(conferirRegistro()).toEqual([]);
  });

  it("acusa regra sem espelho no perfil e correção solta no fim", () => {
    const aluno = "## Perfil do Pablo\n- nada\n## O que você nunca faz\n- Tipo 99: solta\n";
    expect(conferirRegistro("53. **regra nova**", aluno)).toHaveLength(2);
  });
});
