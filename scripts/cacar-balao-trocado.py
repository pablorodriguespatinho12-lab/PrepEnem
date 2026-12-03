"""Procura tela de lousa cujo balão não diz o resultado que a tela mostra. Só lê o despejo das lousas.

Uso: python3 scripts/cacar-balao-trocado.py <lousas.json> [saida.json]
(o despejo sai de scripts/_despejar-lousas.mts)
"""
import json
import re
import sys

NUMERO = re.compile(r"\d+(?:,\d+)?")
SEM_CONTA = ("a equação", "o que é", "o que eu tenho", "as fórmulas", "questão parecida")
DADO_DIRETO = "o enunciado dá"  # a tela só copia um dado: alarme falso


def numeros(texto):
    junto = re.sub(r"(?<=\d)[  ](?=\d{3}\b)", "", texto)
    junto = re.sub(r",00\b", "", junto)  # "R$ 33,00" diz o 33
    return NUMERO.findall(junto)


def resultado(cena):
    """Números escritos depois do último '=' da tela."""
    textos = [d["s"] for d in cena.get("desenho", []) if d.get("k") == "tx" and d.get("s")]
    # telas de legenda ou de dados não fazem conta
    if textos and textos[0].lower().startswith(SEM_CONTA):
        return []
    iguais = [i for i, s in enumerate(textos) if "=" in s]
    if not iguais:
        return []
    ultimo = iguais[-1]
    cauda = [textos[ultimo].rsplit("=", 1)[1], *textos[ultimo + 1:]]
    return [n for s in cauda for n in numeros(s)]


def achar(aulas):
    for aula in aulas:
        for i, cena in enumerate(aula["lousa"]["cenas"]):
            if cena.get("tipo") != "lousa":
                continue
            alvo = resultado(cena)
            fala = " ".join(f for _, f in cena.get("fala", []))
            falta = [n for n in alvo if n not in numeros(fala)]
            if falta and not fala.lower().startswith(DADO_DIRETO):
                nenhum = len(falta) == len(alvo)
                yield {"id": aula["id"], "tela": i + 1, "falta": falta, "nenhum": nenhum, "fala": fala}


if __name__ == "__main__":
    aulas = json.load(open(sys.argv[1], encoding="utf-8"))
    achados = list(achar(aulas))
    telas = sum(c.get("tipo") == "lousa" for a in aulas for c in a["lousa"]["cenas"])
    fortes = [a for a in achados if a["nenhum"]]
    print(f"{len(aulas)} aulas, {telas} telas de lousa")
    print(f"balão sem NENHUM número do resultado: {len(fortes)} telas em {len({a['id'] for a in fortes})} aulas")
    print(f"balão sem PARTE do resultado: {len(achados) - len(fortes)} telas")
    if len(sys.argv) > 2:
        json.dump(achados, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
