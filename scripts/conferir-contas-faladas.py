"""Refaz toda conta simples dita nos balões das aulas (a op b op c = r). Só lê o despejo das lousas.

Uso: python3 scripts/conferir-contas-faladas.py <lousas.json>
Só olha cadeia de números sem letra nem parêntese colado: o resto fica de fora (não é "certo", é "não visto").
"""
import json
import re
import sys

NUM = r"\d{1,3}(?: \d{3})+(?:,\d+)?|\d+(?:,\d+)?"
OP = r" ?[+−×÷·] ?| - "
CONTA = re.compile(rf"(?<![\w,.^²³/)(√%−+×÷·-] )(?<![\w,.^²³/)(√−+×÷·-])((?:{NUM})(?:(?:{OP})(?:{NUM}))+) ?= ?({NUM})(?![\d%/^²³]|,\d| \d{{3}}| ?[+−×÷·(/])")
SINAL = {"+": "+", "−": "-", "-": "-", "×": "*", "·": "*", "÷": "/"}


def valor(n):
    return float(n.replace(" ", "").replace(",", "."))


def calcula(expressao):
    python = re.sub(NUM, lambda m: repr(valor(m[0])), expressao)
    for sinal, troca in SINAL.items():
        python = python.replace(sinal, troca)
    return eval(python, {"__builtins__": {}})  # só dígitos e sinais: o regex acima garante


def erradas(texto):
    for m in CONTA.finditer(texto):
        esperado, dito = calcula(m[1]), valor(m[2])
        casas = len(m[2].split(",")[1]) if "," in m[2] else 0
        if abs(esperado - dito) > 0.6 * 10 ** -casas:
            yield m[0], esperado


if __name__ == "__main__":
    aulas = json.load(open(sys.argv[1], encoding="utf-8"))
    vistas, ruins = 0, []
    for aula in aulas:
        for i, cena in enumerate(aula["lousa"]["cenas"]):
            fala = " ".join(f for _, f in cena.get("fala", []))
            vistas += len(CONTA.findall(fala))
            ruins += [(aula["id"], i + 1, conta, round(v, 4)) for conta, v in erradas(fala)]
    print(f"{len(aulas)} aulas: {vistas} contas refeitas, {len(ruins)} não fecham")
    for r in ruins:
        print(*r, sep=" | ")
