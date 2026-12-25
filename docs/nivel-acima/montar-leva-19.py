# Leva 19 de aula em blocos: o robô aspirador (probabilidade com área, Geometria Plana).
# Receita: docs/nivel-acima/padrao-aprovado.md. Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-19.py
import json
import math
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

_eq = eq


def eq(*pecas):
    # sem o span, o valor com expoente vira pedaços soltos dentro da caixa flexível
    return _eq(*[p if isinstance(p, str) else (f'<span>{p[0]}</span>', p[1]) for p in pecas])


AZUL = '#bcd9f5'
ROSA = '#f5b8c4'
CINZA = '#999999'
Q2 = '<sup>2</sup>'

QUESTOES = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-19.json').read_text())}
Q = QUESTOES['mat-cob-01']


def abre():
    """1º quadro: o enunciado do JSON, palavra por palavra, e as 5 alternativas."""
    partes = ''.join(f'<div style="margin-top:6px">{p}</div>' for p in Q['enunciado'].split('\n'))
    letras = ' &nbsp; '.join(f'{l}) {Q[l]}' for l in 'ABCDE')
    return ('a questão', f'<div style="font-size:21px;line-height:1.4">{partes}</div>'
                         f'<div style="font-size:21px;margin-top:18px;line-height:1.5">{letras}</div>')


def forma(pontos, cor='none', borda='#333', w=2.5):
    d = ' L'.join(f'{round(x, 1)} {round(y, 1)}' for x, y in pontos)
    return f'<path d="M{d} Z" style="fill:{cor}" stroke="{borda}" stroke-width="{w}"/>'


def arco_pontos(c, r, a1, a2, n=24):
    """Pontos de um arco; ângulos em graus, no sentido da tela (y para baixo)."""
    return [(c[0] + r * math.cos(math.radians(a1 + (a2 - a1) * k / n)),
             c[1] + r * math.sin(math.radians(a1 + (a2 - a1) * k / n))) for k in range(n + 1)]


def arco_do_canto(cx, cy, sx, sy, r):
    """Arco do círculo de raio r, centrado a r de cada parede, dentro do quadradinho r por r do canto (cx, cy)."""
    o = (cx + sx * r, cy + sy * r)
    a1 = math.degrees(math.atan2(-sy, 0))
    a2 = math.degrees(math.atan2(0, -sx))
    return o, arco_pontos(o, r, a1, a1 + ((a2 - a1 + 180) % 360 - 180))


def sujo_do_canto(cx, cy, sx, sy, r, cor=ROSA, borda='#c0392b'):
    """Quadradinho menos o quarto de círculo: o que o robô não alcança."""
    _, arco = arco_do_canto(cx, cy, sx, sy, r)
    return forma([(cx, cy)] + arco, cor, borda, 1.5)


def quarto_do_canto(cx, cy, sx, sy, r, cor=AZUL):
    o, arco = arco_do_canto(cx, cy, sx, sy, r)
    return forma([o] + arco, cor)


def circulo(cx, cy, r, cor='none'):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2.5"/>'


# sala quadrada em escala: 0,9 px por cm (lado 180 px, raio 18 px)
X0, Y0, LADO, R = 105, 22, 180, 18
CANTOS = [(X0, Y0, 1, 1), (X0 + LADO, Y0, -1, 1), (X0, Y0 + LADO, 1, -1), (X0 + LADO, Y0 + LADO, -1, -1)]


def sala(rotulos=(), robo=True, cantos=True, extra='', largura=340):
    partes = [quadro(X0, Y0, LADO, LADO)]
    if robo:
        partes.append(circulo(X0 + R, Y0 + LADO - R, R, AZUL))
    if cantos:
        partes += [sujo_do_canto(cx, cy, sx, sy, R) for cx, cy, sx, sy in CANTOS]
    partes += [rotulo(X0 + LADO / 2, Y0 - 6, '2 m'), rotulo(X0 - 26, Y0 + LADO / 2 + 5, '2 m'), *rotulos, extra]
    return svg('55 0 280 222', *partes, estilo=f'max-width:{largura}px')


def canto_grande(cx, cy, r, comprimento=210, altura=150):
    """Parede de cima e parede da esquerda a partir da quina (cx, cy)."""
    return (traco(cx - 6, cy, cx + comprimento, cy, w=4) + traco(cx, cy - 6, cx, cy + altura, w=4))


# ================ aula ================
PARTE_UM_QUARTO = (quadro(X0 + 80, 8, 80, 80, cor=ROSA) + quadro(X0, 8, 80, 80) + quadro(X0, 88, 80, 80)
                   + quadro(X0 + 80, 88, 80, 80))

# canto ampliado: 3,5 px por cm, raio 70 px
CZ, CY0, RG = 120, 20, 70
OG = (CZ + RG, CY0 + RG)

fig_centro = svg('100 0 190 170', canto_grande(CZ, CY0, RG), quadro(CZ, CY0, RG, RG, cor=AMARELO, tracejado=True),
    circulo(OG[0], OG[1], RG, AZUL + ';fill-opacity:.6'), f'<circle cx="{OG[0]}" cy="{OG[1]}" r="3.5" style="fill:#333"/>',
    rotulo(OG[0] + 28, CY0 + 40, '20 cm', 15), rotulo(CZ + 33, OG[1] - 7, '20 cm', 15), rotulo(CZ + 10, CY0 + 18, 'Q', 17),
    estilo='max-width:240px')

# o círculo do robô cortado em 4 partes iguais, e o quarto que cabe no quadradinho
fig_corte = desenho(
    150, circulo(195, 75, 55), traco(195, 20, 195, 130), traco(140, 75, 250, 75),
    forma([(195, 75)] + arco_pontos((195, 75), 55, -180, -90), AZUL), rotulo(171, 59, 'L', 22),
    rotulo(195, 148, 'círculo: 4 partes iguais', 14), largura=250)

fig_quarto = desenho(
    150, circulo(80, 75, 55), traco(80, 20, 80, 130), traco(25, 75, 135, 75),
    forma([(80, 75)] + arco_pontos((80, 75), 55, -180, -90), AZUL),
    rotulo(52, 55, 'L', 22), rotulo(80, 148, 'círculo: 4 partes iguais', 14),
    seta(155, 75, 200, 75),
    quadro(215, 20, 110, 110, tracejado=True), quarto_do_canto(215, 20, 1, 1, 110),
    rotulo(270, 148, 'o quadradinho', 14),
    largura=400)

# quadradinho ampliado: 7 px por cm, lado 140 px; o 100 volta para o desenho
QZ, QY, QL = 125, 12, 140
fig_sobra = svg(
    '100 0 190 170', quarto_do_canto(QZ, QY, 1, 1, QL), sujo_do_canto(QZ, QY, 1, 1, QL), quadro(QZ, QY, QL, QL, tracejado=True),
    rotulo(QZ + 90, QY + 100, 'L', 22), rotulo(QZ + 90, QY + 124, '300 cm²', 16),
    rotulo(QZ + 31, QY + 17, '100 cm²', 12), rotulo(QZ + 14, QY + 40, 'N', 17),
    estilo='max-width:280px')


rotulos_100 = [rotulo(cx - sx * 28, cy + (12 if sy > 0 else -4), '100 cm²', 13) for cx, cy, sx, sy in CANTOS]
SALA_100 = sala(rotulos=rotulos_100, largura=250)

aula = [
    abre(),
    ('o desenho', sala(rotulos=(rotulo(X0 + LADO / 2, Y0 + LADO / 2 - 20, 'sala', 20)))
     + '<b>azul</b>: o robô redondo, com a borda nas paredes<br><b>vermelho</b>: o fundo dos 4 cantos, que ele não alcança'),
    ('o que o enunciado dá', 'sala quadrada: lado <b>2 m</b><br>robô redondo: <b>raio 20 cm</b> '
                             '(o raio vai do centro até a borda)<br>'
                             '<b>π</b> (pi): o número dos círculos; aqui <b>π = 3</b><br>'
                             'a migalha cai <b>ao acaso</b>: qualquer ponto do chão tem a mesma chance<br><br>'
                             'quer: <b>P</b>, a chance de a migalha cair no vermelho'),
    ('um exemplo de chance', desenho(176, PARTE_UM_QUARTO, rotulo(X0 + 120, 54, 'suja', 20), largura=300)
     + 'exemplo: se o sujo fosse <b>1</b> de <b>4</b> partes iguais da sala'
     + eq(('P', 'chance de cair no sujo'), '=', (fr(1, 4), '1 parte em 4 partes'))),
    ('a chance com letras', 'a mesma conta, com os nomes da questão'
     + eq(('P', 'chance'), '=', (fr('S', 'T'), 'sujo sobre total'))
     + '<b>S</b>: chão <b>sujo</b>, o que o robô não alcança<br><b>T</b>: chão <b>total</b>, a sala inteira'),
    ('o chão da sala toda', '<b>1 m = 100 cm</b>: o raio veio em cm, então a sala também<br>chão total: <b>T = LADO × LADO</b>'
     + contas(('o lado', [('LADO', '2 × 100'), ('LADO', '<b>200 cm</b>')]),
              ('chão total', [('T', '200 × 200'), ('T', '2 × 100 × 2 × 100'),
                              ('T', '4 × 10 000'), ('T', '<b>40 000 cm²</b>')]))
     + '2 × 2 = 4 e 100 × 100 = 10 000<br><b>cm²</b>: quadradinhos de 1 cm de lado que cabem'),
    ('a área do círculo', desenho(120, circulo(195, 60, 50, AZUL), traco(195, 60, 245, 60), f'<circle cx="195" cy="60" r="3" style="fill:#333"/>',
                                   rotulo(220, 52, 'r', 18), largura=300)
     + eq(('C', 'área do círculo'), '=', ('π', 'pi, aqui 3'), '×', ('r²', 'raio × raio'))
     + f'<b>r{Q2}</b> é <b>r × r</b>: o {Q2} quer dizer o número vezes ele mesmo'),
    ('a área do robô', 'o robô tem raio <b>r = 20 cm</b>'
     + contas(('r vezes r', [('r²', '20 × 20'), ('r²', '2 × 10 × 2 × 10'), ('r²', '4 × 100'), ('r²', '<b>400</b>')]),
              ('o círculo', [('C', '3 × 400'), ('C', '3 × 4 × 100'), ('C', '12 × 100'), ('C', '<b>1 200 cm²</b>')]))
     + '2 × 2 = 4 e 10 × 10 = 100'),
    ('um quarto do círculo', fig_corte
     + 'o círculo de <b>1 200 cm²</b> em 4 partes iguais: quanto vale <b>1</b> parte, <b>L</b>?'
     + contas(('4 partes', [('4 × L', '1 200 cm²')]),
              ('1 parte', [('L', fr('1 200', 4)), ('L', fr('12 × 100', 4)), ('L', '3 × 100, pois 12 ÷ 4 = 3'),
                           ('L', '<b>300 cm²</b>')]))),
    ('o quadradinho do canto', fig_centro
     + 'a borda encosta nas paredes: o centro fica a <b>20 cm</b> de cada uma<br>'
       '<b>Q</b> (amarelo): o quadrado de 20 por 20, da quina até o centro'
     + contas(('Q: quadradinho', [('Q', '20 × 20'), ('Q', '<b>400 cm²</b>')]))),
    ('o quarto no quadradinho', fig_quarto
     + 'no quadradinho cabe <b>1</b> dessas 4 partes: <b>L = 300 cm²</b>'),
    ('o sujo do canto', fig_sobra
     + '<b>N</b>: o que o robô <b>não alcança</b> em 1 canto (amarelo)'
     + contas(('N de 1 canto', [('N', 'Q − L'), ('N', '400 cm² − 300 cm²'), ('N', '<b>100 cm²</b>')]))),
    ('os 4 cantos', SALA_100
     + 'os 4 cantos são iguais: mesmo robô, mesmas 2 paredes<br>'
     + '<b>S</b>: o sujo dos 4 cantos juntos'
     + contas(('o sujo', [('S', 'N + N + N + N'), ('S', '4 × 100 cm²'), ('S', '<b>400 cm²</b>')]))),
    ('a chance com números', eq(('P', 'chance'), '=', (fr('S', 'T'), 'sujo sobre total'))
     + eq(('P', 'chance'), '=', (fr(400, '40 000'), 'S dos 4 cantos, T da sala'))
     + 'S = 400 cm² (bloco 6) &nbsp; T = 40 000 cm² (bloco 3)<br>a unidade é a mesma em cima e embaixo: fica só o número'),
    ('quantos 400 cabem em 40 000?', 'para a fração ficar pequena, divida em cima e embaixo pelo mesmo número'
     + '<br>40 000 ÷ 400 = 100, pois 400 × 100 = 40 000'
     + eq((fr(400, '40 000'), 'a chance'), '=', (fr('400 ÷ 400', '40 000 ÷ 400'), 'os dois ÷ 400'), '=', (fr(1, 100), '1 em 100'))),
    ('a resposta', 'por cento (<b>%</b>) quer dizer <b>de cada 100</b>'
     + eq(('P', 'chance'), '=', (fr(1, 100), '1 de cada 100'), '=', ('1%', 'por cento'))
     + '<b>alternativa B</b>'),
]
BLOCOS = [('O que a questão dá', 3), ('A chance', 2), ('A sala toda', 1), ('O círculo do robô', 3), ('Um canto', 3),
          ('Os 4 cantos', 1), ('A resposta', 3)]

AULAS = [('mat-cob-01', 'Amostra no papel: o robô aspirador e os cantos', aula, BLOCOS)]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    # o 1º quadro tem de ser o enunciado e as alternativas do JSON, sem tirar nem pôr
    texto = re.sub(r'\s+', '', re.sub(r'<[^>]+>', '', quadros[0][1])).replace('&nbsp;', '')
    esperado = re.sub(r'\s+', '', Q['enunciado'] + ''.join(f'{l}){Q[l]}' for l in 'ABCDE'))
    assert texto == esperado, (texto, esperado)
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
