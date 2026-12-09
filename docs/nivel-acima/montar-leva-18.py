# Leva 18 de aulas em blocos: gramado em L, luas sobre os catetos, círculo no painel e praça em
# quatro triângulos. Receita: docs/nivel-acima/padrao-aprovado.md.
# Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-18.py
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
VERDE = '#c4e3b0'
CINZA = '#999999'
VERMELHO = '#c0392b'
Q2 = '<sup>2</sup>'

QUESTOES = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-18.json').read_text())}


def linha(s):
    return f'<div class="eq"><span class="op">{s}</span></div>'


def raiz(x):
    return f'<span class="rz"><span>{x}</span></span>'


def celulas(linhas, tam=None):
    estilo = 'border:1.5px solid #333;padding:1px 9px'
    letra = f';font-size:{tam}px' if tam else ''
    corpo = ''.join('<tr>' + ''.join(f'<td style="{estilo}">{c}</td>' for c in linha) + '</tr>' for linha in linhas)
    return f'<table style="border-collapse:collapse;margin:6px auto{letra}">{corpo}</table>'


def abre(nome, tam=21):
    """1º quadro: o enunciado do JSON, palavra por palavra, e as 5 alternativas."""
    q = QUESTOES[nome]
    partes = []
    for bloco in q['enunciado'].split('\n\n'):
        if ' | ' in bloco:
            partes.append(celulas([[c.strip() for c in linha.split('|')] for linha in bloco.split('\n')]))
        else:
            partes.append(f'<div style="margin-top:6px">{bloco}</div>')
    letras = ' &nbsp; '.join(f'{l}) {q[l]}' for l in 'ABCDE')
    return ('a questão', f'<div style="font-size:{tam}px;line-height:1.35">{"".join(partes)}</div>'
                         f'<div style="font-size:{tam}px;margin-top:14px;line-height:1.5">{letras}</div>')


def forma(pontos, cor='none', borda='#333', w=2.5):
    d = ' L'.join(f'{round(x, 1)} {round(y, 1)}' for x, y in pontos)
    return f'<path d="M{d} Z" style="fill:{cor}" stroke="{borda}" stroke-width="{w}"/>'


def arco_pontos(c, r, a1, a2, n=30):
    """Pontos de um arco; ângulos em graus, 0 para a direita, 90 para cima."""
    return [(c[0] + r * math.cos(math.radians(a1 + (a2 - a1) * k / n)),
             c[1] - r * math.sin(math.radians(a1 + (a2 - a1) * k / n))) for k in range(n + 1)]


# ================ A. gramado em L ================
def gramado(cor_l=VERDE, casa='casa', dentro=''):
    # 40 m por 30 m em 5 px por metro; casa 15 m por 10 m no canto de cima, à direita
    x, y = 90, 22
    l = [(x, y), (x + 125, y), (x + 125, y + 50), (x + 200, y + 50), (x + 200, y + 150), (x, y + 150)]
    return desenho(195, forma(l, cor_l), quadro(x + 125, y, 75, 50, tracejado=True),
                   rotulo(x + 162, y + 31, casa), rotulo(x + 162, 15, '15 m'), rotulo(x + 224, y + 31, '10 m'),
                   rotulo(x + 100, 190, '40 m'), rotulo(x - 26, y + 80, '30 m'),
                   rotulo(x + 90, y + 100, dentro, 19), largura=390)


def grade(x, y, colunas, linhas, tam=26, cor=VERDE):
    return ''.join(quadro(x + tam * c, y + tam * l, tam, cor=cor) for c in range(colunas) for l in range(linhas))


gram = [
    abre('mat-ita-pla-00a', 19),
    ('o desenho', gramado(dentro='gramado') + 'um retângulo grande <b>menos</b> o canto da casa<br>'
                  'em verde: onde vai a grama'),
    ('o que o enunciado dá', 'grama: <b>40 por 30</b>, sem o canto de <b>15 por 10</b><br>'
                             '<b>1</b> pacote: <b>6</b> placas &nbsp; <b>1</b> placa: <b>1,5 m²</b><br>'
                             'comprar <b>10%</b> de área a mais<br>'
                             '<b>m²</b>: um quadrado de 1 m de lado<br><br>'
                             'quer: <b>P</b>, quantos <b>pacotes</b><br>(preço e desconto não mudam quantos pacotes)'),
    ('de onde vem a área', 'um retângulo de 4 m por 3 m, cortado em quadrados de 1 m'
     + desenho(95, grade(143, 6, 4, 3))
     + '3 fileiras com 4 em cada'
     + eq(('área', 'quadrados dentro'), '=', ('4 × 3', 'lado × lado'), '=', ('12 m²', 'quadrados'))),
    ('o retângulo grande e o canto', gramado() + contas(
        ('retângulo grande', [('R', '40 × 30'), ('R', '<b>1200 m²</b>')]),
        ('canto da casa', [('K', '15 × 10'), ('K', '<b>150 m²</b>')]))),
    ('a área do gramado', gramado(dentro='1050 m²')
     + eq(('G', 'gramado'), '=', ('R', 'retângulo grande'), '−', ('K', 'canto'))
     + eq(('G', 'gramado'), '=', ('1200 − 150', 'm²'), '=', ('<b>1050</b>', 'm²'))),
    ('quanto é 10% de 1050', '<b>10%</b> quer dizer <b>10 de cada 100</b>'
     + contas(('a folga', [('F', f'{fr(10, 100)} × 1050'), ('F', fr('10 × 1050', 100)), ('F', fr(10500, 100))]),
              ('÷ 100 em cima e embaixo', [('F', f'{fr("10500 ÷ 100", "100 ÷ 100")} = {fr(105, 1)}'), ('F', '<b>105 m²</b>')]))),
    ('a área para comprar', desenho(70, quadro(25, 8, 300, 36, cor=VERDE), quadro(325, 8, 40, 36, cor=AMARELO),
                                    rotulo(175, 64, 'gramado: 1050'), rotulo(345, 64, 'folga: 105'))
     + eq(('C', 'comprar'), '=', ('G', 'gramado'), '+', ('F', 'folga'))
     + eq(('C', 'comprar'), '=', ('1050 + 105', 'm²'), '=', ('<b>1155</b>', 'm²'))),
    ('quanto cobre 1 pacote', desenho(62, ''.join(quadro(60 + 46 * i, 6, 40, cor=VERDE) for i in range(6))
                                      + ''.join(rotulo(80 + 46 * i, 32, '1,5') for i in range(6)))
     + '6 placas de 1,5 m² cada<br>sem a vírgula: 6 × 15 = 90<br>1,5 é 15 ÷ 10; por isso o 90 também é ÷ 10'
     + eq(('1 pacote', 'cobre'), '=', ('6 × 1,5', 'm²'), '=', (fr(90, 10), '90 ÷ 10'), '=', ('<b>9</b>', 'm²'))),
    ('a conta dos pacotes', contas(('exemplos', [('1 pacote', '1 × 9 = 9 m²'), ('2 pacotes', '2 × 9 = 18 m²'),
                                                 ('3 pacotes', '3 × 9 = 27 m²')]),
                                   ('P pacotes', [('P × 9', '1155')]))
     + '<b>÷ 9</b> nos dois lados, para o P ficar sozinho'
     + linha(f'{fr("P × " + risca(9), risca(9))} = {fr(1155, 9)}')
     + linha(f'P = {fr(1155, 9)}')),
    ('quantos 9 cabem em 1155', 'tire de 1155 em partes fáceis'
     + '<div style="font-size:19px;line-height:1.3">100: 9 × 200 = 1800 passa de 1155<br>20: 9 × 30 = 270 passa de 255<br>8: 9 × 9 = 81 passa de 75</div>'
     + contas(('100 pacotes', [('100 × 9', '900'), ('falta', '1155 − 900 = 255')]),
              ('mais 20', [('20 × 9', '180'), ('falta', '255 − 180 = 75')]),
              ('mais 8', [('8 × 9', '72'), ('falta', '75 − 72 = <b>3</b>')]),
              ('ao todo', [('cabem', '100 + 20 + 8 = <b>128</b>')]))),
    ('sobrou grama faltando', desenho(60, ''.join(quadro(40 + 62 * i, 6, 56, 30, cor=VERDE) for i in range(4))
                                      + quadro(288, 6, 56, 30, tracejado=True),
                                      rotulo(160, 54, '128 pacotes: 1152 m²'), rotulo(316, 54, '3 m²'))
     + contas(('com 128', [('cobre', '128 × 9 = 1152 m²'), ('falta', '1155 − 1152 = 3 m²')]),
              ('com 129', [('cobre', '1152 + 9 = 1161 m²')]))
     + 'não se vende pedaço de pacote:<br>para os 3 m², vai <b>mais 1 pacote inteiro</b>'),
    ('a resposta', eq(('P', 'pacotes'), '=', ('128 + 1', 'o dos 3 m²'), '=', ('<b>129</b>', 'pacotes'))
     + '1161 m² cobre os 1155 m² que precisava<br><br><b>alternativa C</b>'),
]
BLOCOS_GRAM = [('O que a questão dá', 3), ('A área do gramado', 3), ('A folga de 10%', 2), ('Os pacotes', 2),
               ('A resposta', 3)]

# ================ B. luas sobre os catetos ================
CX, CY, U = 195, 108, 9
Y_ = (CX - 8.5 * U, CY)
Z_ = (CX + 8.5 * U, CY)
X_ = (Y_[0] + 64 / 17 * U, CY - 120 / 17 * U)
MY = ((X_[0] + Y_[0]) / 2, (X_[1] + Y_[1]) / 2)
MZ = ((X_[0] + Z_[0]) / 2, (X_[1] + Z_[1]) / 2)


def ang(c, p):
    return math.degrees(math.atan2(c[1] - p[1], p[0] - c[0]))


def entre(a1, a2):
    """Caminho curto de a1 até a2."""
    return a1, a1 + ((a2 - a1 + 180) % 360 - 180)


A_X, A_Y, A_Z = ang((CX, CY), X_), 180, 0
# semicírculos para fora: 180 graus, passando longe do triângulo
SEMI_XY = arco_pontos(MY, 4 * U, ang(MY, X_), ang(MY, X_) + 180)
SEMI_XZ = arco_pontos(MZ, 7.5 * U, ang(MZ, Z_), ang(MZ, Z_) + 180)
GAMA_XY = arco_pontos((CX, CY), 8.5 * U, *entre(A_Y, A_X))
GAMA_ZX = arco_pontos((CX, CY), 8.5 * U, *entre(A_Z, A_X))
GAMA = arco_pontos((CX, CY), 8.5 * U, 0, 360, 60)


def luas(lua=ROSA, fino='none', tri='none', numeros=('8', '', '17'), gama=True, extra=''):
    if gama or lua != 'none':
        partes = [forma(SEMI_XY + GAMA_XY, lua), forma(SEMI_XZ + GAMA_ZX, lua),
                  forma(GAMA_XY, fino), forma(GAMA_ZX, fino), forma([X_, Y_, Z_], tri)]
    else:
        partes = [forma(SEMI_XY), forma(SEMI_XZ), forma([X_, Y_, Z_], tri)]
    if gama:
        partes.append(forma(GAMA, 'none', CINZA, 2) + rotulo(CX + 8.5 * U + 8, CY + 52, 'Γ', 20))
    partes += [rotulo(X_[0] - 2, X_[1] - 8, 'X'), rotulo(Y_[0] - 12, CY + 12, 'Y'), rotulo(Z_[0] + 12, CY + 12, 'Z'),
               rotulo(MY[0] + 13, MY[1] + 10, numeros[0]), rotulo(MZ[0] - 8, MZ[1] + 18, numeros[1]),
               rotulo(CX, CY + 17, numeros[2]), extra]
    return desenho(190 if gama else 125, *partes, largura=370)


retangulo_xyz = desenho(
    140,
    forma([(95, 20), (295, 20), (295, 120), (95, 120)], 'none', CINZA, 2),
    forma([(95, 20), (95, 120), (295, 20)], AMARELO),
    traco(95, 120, 295, 20), traco(95, 20, 295, 120, CINZA, 2),
    rotulo(82, 20, 'Y'), rotulo(82, 128, 'X'), rotulo(308, 20, 'Z'),
    rotulo(195, 62, 'meio'), rotulo(134, 56, '8,5'), rotulo(255, 56, '8,5'), rotulo(134, 100, '8,5'), largura=340)

lunulas = [
    abre('mat-ita-pla-00b', 20),
    ('o desenho', luas()
     + '<b>semicírculo</b>: metade de um círculo<br><b>Γ</b> (gama): nome da linha redonda de diâmetro YZ<br>'
       '<b>em rosa</b>: a área que a questão quer'),
    ('o que o enunciado dá', 'canto reto (90°) em <b>X</b><br><b>XY = 8</b> cm &nbsp; <b>YZ = 17</b> cm<br>'
                             '<b>diâmetro</b>: a linha que atravessa o círculo pelo meio<br>'
                             '<b>π</b> (pi): o número dos círculos, perto de 3,14<br><br>'
                             'quer: <b>F</b>, a área das duas partes <b>de fora</b> de Γ, em cm²'),
    ('o teorema de Pitágoras', 'falta o lado XZ; o canto reto deixa usar Pitágoras'
     + eq((f'HIP{Q2}', 'maior lado'), '=', (f'CAT{Q2}', 'um lado do canto'), '+', (f'CAT{Q2}', 'o outro'))
     + f'o <b>{Q2}</b> quer dizer o número vezes ele mesmo<br>aqui: HIP é YZ, os CAT são XY e XZ'),
    ('com os números', contas(
        ('Pitágoras', [(f'17{Q2}', f'8{Q2} + XZ{Q2}')]),
        ('cada quadrado', [(f'17{Q2}', '17 × 17 = 289'), (f'8{Q2}', '8 × 8 = 64')]),
        ('troca', [('289', f'64 + XZ{Q2}')]),
        ('− 64 nos dois lados', [('289 − 64', f'{risca(64)} + XZ{Q2} − {risca(64)}'), ('225', f'XZ{Q2}')]))
     + 'o − 64 tira o 64 de perto do XZ'),
    ('a raiz', 'a <b>raiz</b> desfaz o ²: que número vezes ele mesmo dá 225?<br>15 × 15 = 225'
     + linha(f'{raiz("XZ" + Q2)} = {raiz(225)}')
     + linha(f'XZ = <b>15 cm</b>')
     + luas(lua='none', numeros=('8', '15', '17'), gama=False)),
    ('por que Γ passa pelo X', 'complete o triângulo até virar um retângulo' + retangulo_xyz
     + 'as 2 diagonais são iguais (17) e se cortam no meio<br>metade de 17: 8,5 + 8,5 = 17<br>'
       'do meio de YZ: Y, Z e X ficam a 8,5, o raio de Γ'),
    ('o que cai dentro de Γ', luas(lua=ROSA, fino=AZUL, tri=AMARELO, numeros=('', '', ''))
     + 'a metade de Γ de cima de YZ =<br>triângulo (amarelo) + 2 pedaços finos (azul)<br>'
       'cada semicírculo = pedaço azul + parte rosa'),
    ('a equação em letras', '<div style="font-size:20px;line-height:1.35">números inventados: metade de Γ = 10, triângulo = 6<br>'
                            'azul: 10 − 6 = 4<br>se os 2 semicírculos juntos dessem 9, rosa: 9 − 4 = 5</div>'
                            '<b>P</b>, <b>M</b>: semicírculos de XY e de XZ<br><b>H</b>: metade de Γ &nbsp; <b>T</b>: triângulo'
     + eq(('azul', 'pedaços finos'), '=', ('H', 'metade de Γ'), '−', ('T', 'triângulo'))
     + eq(('F', 'rosa'), '=', ('P + M', '2 semicírculos'), '−', ('(H − T)', 'menos o azul'))),
    ('semicírculo de XY', 'círculo inteiro: <b>π × r²</b>, com <b>r</b> = raio (metade do diâmetro)<br>'
                          'semicírculo: a metade disso'
     + contas(('o raio', [('r', f'{fr(8, 2)} = 4, pois 4 + 4 = 8')]),
              ('o semicírculo', [('P', fr(f'π × 4{Q2}', 2)), ('P', f'{fr("16 × π", 2)}, pois 4 × 4 = 16'),
                                 ('P', '<b>8π</b>, pois 8 + 8 = 16')]))),
    ('semicírculo de XZ', contas(
        ('o raio', [('r', f'{fr(15, 2)} = 7,5, pois 7,5 + 7,5 = 15')]),
        ('r vezes r', [('75 × 75', '75 × 70 + 75 × 5'), ('75 × 75', '5250 + 375 = 5625'),
                       (f'7,5{Q2}', f'{fr("75 × 75", "10 × 10")} = {fr(5625, 100)} = 56,25')]),
        ('metade', [('M', fr('56,25 × π', 2)), ('metade de 56', '28'), ('metade de 0,25', '0,125 (0,125 + 0,125 = 0,25)'),
                    ('M', '<b>28,125π</b>')]))
     + '7,5 é 75 ÷ 10, e ele entra 2 vezes'),
    ('a metade de Γ', contas(
        ('o raio', [('r', f'{fr(17, 2)} = 8,5, pois 8,5 + 8,5 = 17')]),
        ('r vezes r', [('85 × 85', '6800 + 425 = 7225'), (f'8,5{Q2}', f'{fr(7225, 100)} = 72,25')]),
        ('metade', [('H', fr('72,25 × π', 2)), ('metade de 72', '36'), ('metade de 0,25', '0,125'),
                    ('H', '<b>36,125π</b>')]))
     + 'o π fica escrito, sem trocar por 3,14'),
    ('somar os dois menores', contas(('catetos', [('P + M', '8π + 28,125π'), ('P + M', '<b>36,125π</b>')]),
                                     ('metade de Γ', [('H', '<b>36,125π</b>')]))
     + 'são iguais: <b>P + M = H</b><br>é Pitágoras de novo, agora com os raios:'
     + contas(('raios', [(f'4{Q2} + 7,5{Q2}', '16 + 56,25 = 72,25'), (f'8,5{Q2}', '72,25')]))),
    ('tirar o azul', 'tirar um parêntese com "menos", num exemplo:<br>10 − (7 − 2) = 10 − 5 = 5<br>10 − 7 + 2 = 5, o mesmo'
     + contas(('a rosa', [('F', 'P + M − (H − T)'), ('F', '36,125π − (36,125π − T)'),
                          ('F', f'{risca("36,125π")} − {risca("36,125π")} + T'), ('F', 'T')]))
     + 'sobra só o triângulo'),
    ('a resposta', luas(lua=ROSA, tri=AMARELO, numeros=('8', '15', ''), gama=False)
     + 'rosa = triângulo amarelo, metade do retângulo 8 por 15<br>8 × 15 = 120 e 60 + 60 = 120'
     + eq(('F', 'rosa'), '=', (fr('8 × 15', 2), 'o triângulo'), '=', (fr(120, 2), '8 × 15'), '=', ('<b>60 cm²</b>', 'alternativa A'))),
]
BLOCOS_LUNULAS = [('O que a questão dá', 3), ('O lado que falta', 3), ('Dentro e fora de Γ', 3),
                  ('Os semicírculos', 3), ('A resposta', 3)]

# ================ C. círculo no painel ================
# painel com catetos desenhados em 21 por 20 (sem escrever os valores), 8 px por cm
PX, PY, E = 112, 175, 8
V0 = (PX, PY)
V1 = (PX + 21 * E, PY)
V2 = (PX, PY - 20 * E)
O = (PX + 6 * E, PY - 6 * E)
TOQUE = (O[0] + 6 * E * 20 / 29, O[1] - 6 * E * 21 / 29)


def painel(fundo=ROSA, circ=AMARELO, a='a', b='b', c='29', r='r'):
    return desenho(198, forma([V0, V1, V2], fundo),
                   f'<circle cx="{O[0]}" cy="{O[1]}" r="{6 * E}" style="fill:{circ}" stroke="#333" stroke-width="2.5"/>',
                   traco(O[0], O[1], TOQUE[0], TOQUE[1]), rotulo(O[0] + 4, O[1] - 22, r),
                   rotulo(PX - 14, PY - 80, a), rotulo(PX + 84, PY + 19, b), rotulo(PX + 104, PY - 90, c),
                   largura=340)


def tres_triangulos():
    return desenho(198, forma([O, V0, V2], AZUL), forma([O, V0, V1], AMARELO), forma([O, V1, V2], VERDE),
                   traco(O[0], O[1], PX, O[1]), traco(O[0], O[1], O[0], PY), traco(O[0], O[1], TOQUE[0], TOQUE[1]),
                   rotulo(PX + 24, O[1] - 6, 'r'), rotulo(O[0] + 10, PY - 18, 'r'), rotulo(O[0] + 12, O[1] - 26, 'r'),
                   rotulo(PX - 14, PY - 80, 'a'), rotulo(PX + 84, PY + 19, 'b'), rotulo(PX + 104, PY - 90, '29'),
                   largura=330)


def quadradao(textos, lados):
    # quadrado de lado (3 + 4), com os 4 pedaços
    x, y, m, n = 125, 24, 60, 80
    return desenho(172, quadro(x, y, m, m, cor=AZUL), quadro(x + m, y + m, n, n, cor=VERDE),
                   quadro(x + m, y, n, m, cor=AMARELO), quadro(x, y + m, m, n, cor=AMARELO),
                   rotulo(x + 30, y + 36, textos[0]), rotulo(x + 100, y + 106, textos[1]),
                   rotulo(x + 100, y + 36, textos[2]), rotulo(x + 30, y + 106, textos[2]),
                   rotulo(x + 30, 17, lados[0]), rotulo(x + 100, 17, lados[1]),
                   rotulo(x - 14, y + 36, lados[0]), rotulo(x - 14, y + 106, lados[1]), largura=320)


circulo = [
    abre('mat-ita-pla-00c', 20),
    ('o desenho', painel()
     + '<b>amarelo</b>: círculo pintado, encosta nos 3 lados<br><b>rosa</b>: sem pintura, é o que se quer<br>'
       '<b>a</b> e <b>b</b>: os lados do canto reto (catetos)<br><b>r</b>: raio, do centro até a beirada do círculo'),
    ('o que o enunciado dá', 'canto reto: o lado maior (hipotenusa) é <b>29</b> cm<br>'
                             'os 3 lados somados: <b>70</b> cm<br><b>π</b> (pi), o número dos círculos: <b>3,14</b><br><br>'
                             'quer: <b>F</b>, a área <b>fora</b> do círculo, em cm²'
     + eq(('F', 'fora'), '=', ('T', 'painel todo'), '−', ('C', 'círculo'))),
    ('os catetos juntos', 'cada cateto sozinho não foi dado'
     + contas(('os 3 lados', [('a + b + 29', '70')]),
              ('− 29 nos dois lados', [(f'a + b + {risca(29)} − {risca(29)}', '70 − 29'), ('a + b', '<b>41</b>')]))
     + 'o − 29 deixa só os catetos'),
    ('o que falta para a área', 'o triângulo é metade de um retângulo a por b'
     + desenho(95, forma([(135, 8), (135, 80), (255, 80)], ROSA), quadro(135, 8, 120, 72, tracejado=True),
               rotulo(121, 48, 'a'), rotulo(195, 93, 'b'))
     + eq(('T', 'painel'), '=', (fr('a × b', 2), 'metade do retângulo'))
     + 'basta saber quanto dá <b>a × b</b>'),
    ('um quadrado de lado a + b', 'exemplo com a = 3 e b = 4: lado 3 + 4 = 7'
     + quadradao(('9', '16', '12'), ('3', '4'))
     + contas(('pedaços', [('7 × 7', '9 + 16 + 12 + 12'), ('49', '49 ✓')]))),
    ('o mesmo com letras', quadradao(('a²', 'b²', 'a × b'), ('a', 'b'))
     + f'<b>{Q2}</b> quer dizer vezes ele mesmo'
     + eq((f'(a + b){Q2}', 'quadrado todo'), '=', (f'a{Q2} + b{Q2}', 'azul e verde'), '+', ('2 × a × b', '2 amarelos'))),
    ('entram os números', f'Pitágoras: <b>a{Q2} + b{Q2} = 29{Q2}</b> &nbsp; e do bloco 2: <b>a + b = 41</b>'
     + contas(('troca', [(f'41{Q2}', f'29{Q2} + 2 × a × b')]),
              ('41 = 40 + 1', [(f'41{Q2}', '40 × 41 + 1 × 41'), (f'41{Q2}', '1640 + 41 = <b>1681</b>')]),
              ('29 = 30 − 1', [(f'29{Q2}', '30 × 29 − 1 × 29'), (f'29{Q2}', '870 − 29 = <b>841</b>')]))),
    ('achar a × b', contas(
        ('troca', [('1681', '841 + 2 × a × b')]),
        ('− 841 nos dois lados', [('1681 − 841', f'{risca(841)} + 2 × a × b − {risca(841)}'), ('840', '2 × a × b')]))
     + '<b>÷ 2</b> nos dois lados, para tirar o 2'
     + linha(f'{fr(840, 2)} = {fr(risca(2) + " × a × b", risca(2))}')
     + linha('a × b = <b>420</b> (pois 420 + 420 = 840)')),
    ('a área do painel', painel(fundo=ROSA, circ=ROSA, r='')
     + eq(('T', 'painel'), '=', (fr('a × b', 2), 'metade do retângulo'), '=', (fr(420, 2), 'a × b = 420'), '=', ('<b>210</b>', 'cm²'))
     + 'porque 210 + 210 = 420'),
    ('cortar do centro', tres_triangulos()
     + '3 triângulos; em todos, a altura é <b>r</b><br>(o raio chega reto, a 90°, onde o círculo encosta)'
     + eq(('T', 'painel'), '=', (fr('a × r', 2), 'azul'), '+', (fr('b × r', 2), 'amarelo'), '+', (fr('29 × r', 2), 'verde'))),
    ('o r aparece 3 vezes', 'exemplo com r = 2 e lados 3, 4 e 5:'
     + contas(('um a um', [('3×2 + 4×2 + 5×2', '6 + 8 + 10 = 24')]),
              ('junto', [('(3 + 4 + 5) × 2', '12 × 2 = 24 ✓')]))
     + eq(('T', 'painel'), '=', (fr('(a + b + 29) × r', 2), 'os lados juntos'))
     + eq(('T', 'painel'), '=', (fr('70 × r', 2), 'o enunciado dá 70'), '=', ('35 × r', '35 + 35 = 70'))),
    ('achar o raio', contas(('painel', [('210', '35 × r')]))
     + '<b>÷ 35</b> nos dois lados, para o r ficar sozinho'
     + linha(f'{fr(210, 35)} = {fr(risca(35) + " × r", risca(35))}')
     + 'quantos 35 cabem em 210? 35 × 6 = 210'
     + linha('r = <b>6 cm</b>')),
    ('a área do círculo', f'área do círculo: <b>π × r{Q2}</b>'
     + contas(('r vezes r', [(f'6{Q2}', '6 × 6 = 36')]),
              ('sem a vírgula', [('300 × 36', '10800'), ('14 × 36', '504'), ('314 × 36', '10800 + 504 = 11304')]),
              ('2 casas: ÷ 100', [('C', f'3,14 × 36 = {fr(11304, 100)}'), ('C', '<b>113,04 cm²</b>')]))),
    ('a resposta', painel(a='', b='', c='29', r='6').replace('max-width:340px', 'max-width:260px')
     + '210 × 100 = 21000 e 113,04 × 100 = 11304'
     + contas(('em centésimos', [('210 − 113,04', f'{fr("21000 − 11304", 100)} = {fr(9696, 100)}')]),
              ('fora', [('F', '210 − 113,04'), ('F', '<b>96,96 cm²</b>')]))
     + '<b>alternativa B</b>'),
]
BLOCOS_CIRCULO = [('O que a questão dá', 3), ('Os catetos', 2), ('O quadrado de a + b', 3), ('A área do painel', 2),
                  ('O raio', 3), ('A resposta', 2)]

# ================ D. praça ================
A_, B_, C_, D_ = (80, 160), (310, 160), (310, 22), (80, 22)
PP = (165, 102)


PEDRA = '#d6d6d6'


def praca(cores=(AMARELO, PEDRA, VERDE, PEDRA), extra=(), lados=('', ''), p=PP):
    """cores na ordem PAB, PBC, PCD, PDA; AB embaixo."""
    pares = ((A_, B_), (B_, C_), (C_, D_), (D_, A_))
    return desenho(
        185, *[forma([p, u, v], cor) for (u, v), cor in zip(pares, cores)],
        f'<circle cx="{p[0]}" cy="{p[1]}" r="4" style="fill:#333"/>', rotulo(p[0] + 4, p[1] - 9, 'P'),
        rotulo(66, 170, 'A'), rotulo(324, 170, 'B'), rotulo(324, 24, 'C'), rotulo(66, 24, 'D'),
        rotulo(195, 178, lados[0]), rotulo(40, 96, lados[1]), *extra, largura=370)


def altura(x1, y1, x2, y2, nome, dx=0, dy=0):
    return (traco(x1, y1, x2, y2, VERMELHO, 3)
            + rotulo((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, nome, 18))


CLARO = ('none', AZUL, 'none', AZUL)
com_x = praca(cores=CLARO, lados=('20 m', '12 m'),
              extra=(altura(80, PP[1], PP[0], PP[1], 'E', 0, -6), altura(PP[0], PP[1], 310, PP[1], '20 − E', 10, -6)))
com_y = (altura(PP[0], PP[1], PP[0], 160, 'y', -12, 5), altura(PP[0], 22, PP[0], PP[1], '12 − y', -30, 5))

pracas = [
    abre('mat-ita-pla-00d', 19),
    ('o desenho', praca()
     + '<b>amarelo</b> PAB: flores &nbsp; <b>verde</b> PCD: grama<br><b>cinza</b> PBC e PDA: pedras<br>'
       'quer: a distância de <b>P</b> até o lado <b>CD</b> (o de cima)'),
    ('o que o enunciado dá', 'volta toda da praça (perímetro): <b>64</b> m<br><b>AB = AD + 8</b><br><br>'
     + celulas([['canteiro', 'preço de 1 m²'], ['flores', 'R$ 40'], ['grama', 'R$ 10'], ['pedras', 'R$ 25']])
     + 'custo total: <b>R$ 5 700</b><br><b>m²</b>: um quadrado de 1 m de lado'),
    ('a volta da praça', 'lados opostos são iguais: a volta tem 2 AB e 2 AD'
     + contas(('a volta', [('AB + AD + AB + AD', '64')]),
              ('2 vezes o par', [('2 × (AB + AD)', '64')]))
     + '<b>÷ 2</b> nos dois lados, para ficar um par só'
     + linha(f'{fr(risca(2) + " × (AB + AD)", risca(2))} = {fr(64, 2)}')
     + linha('AB + AD = <b>32</b> (pois 32 + 32 = 64)')),
    ('cada lado', contas(
        ('o par', [('AB + AD', '32')]),
        ('AB é AD + 8', [('AD + 8 + AD', '32'), ('2 × AD + 8', '32')]),
        ('− 8 nos dois lados', [(f'2 × AD + {risca(8)} − {risca(8)}', '32 − 8'), ('2 × AD', '24')]),
        ('÷ 2 nos dois lados', [(fr(risca(2) + ' × AD', risca(2)), fr(24, 2)), ('AD', '<b>12 m</b> (12 + 12 = 24)')]),
        ('o outro', [('AB', '12 + 8 = <b>20 m</b>')]))),
    ('pedras: um exemplo', com_x.replace('max-width:370px', 'max-width:290px')
     + '<div style="font-size:20px;line-height:1.3">área do triângulo: metade de <b>base × altura</b><br>'
       '<b>E</b>: distância de P até AD, o lado esquerdo<br>exemplo: <b>E = 3</b> m, e 20 − 3 = 17 m até BC<br>12 × 17 = 120 + 84 = 204 (12 × 10 e 12 × 7)</div>'
     + contas(('E = 3', [('PDA', f'{fr("12 × 3", 2)} = {fr(36, 2)} = 18'), ('PBC', f'{fr("12 × 17", 2)} = {fr(204, 2)} = 102'),
                         ('as duas', '18 + 102 = <b>120 m²</b>')]))),
    ('pedras: com qualquer E', '<div style="font-size:20px;line-height:1.35">outro exemplo, E = 8 (e 20 − 8 = 12):<br>'
                               'PDA: 12 × 8 = 96, metade 48 &nbsp; PBC: 12 × 12 = 144, metade 72<br>48 + 72 = <b>120</b> de novo<br>'
                               'metade de 12 é 6. No PBC, com 8: 6 × (20 − 8) = 6 × 12 = 72<br>'
                               'o 6 vezes cada um: 6 × 20 − 6 × 8 = 120 − 48 = 72<br>'
                               'com E: 6 × (20 − E) = 120 − 6 × E</div>'
     + contas(('as duas', [('pedras', '6 × E + 6 × (20 − E)'), ('pedras', f'{risca("6 × E")} + 120 − {risca("6 × E")}'),
                           ('pedras', '<b>120 m²</b>')]))
     + 'o E some: não importa onde P está'),
    ('o custo das pedras', praca(cores=(('none', AZUL, 'none', AZUL)), lados=('20 m', '12 m'))
     + 'cada m² de pedra custa R$ 25<br>25 × 100 = 2500 &nbsp; e &nbsp; 25 × 20 = 500'
     + eq(('pedras', 'reais'), '=', ('25 × 120', 'preço × área'), '=', ('2500 + 500', 'em partes'), '=', ('<b>3000</b>', 'reais'))),
    ('a distância y', praca(extra=com_y, lados=('20 m', ''))
     + '<b>y</b>: distância de P até AB (onde estão as flores)<br>os dois pedaços juntos dão AD = 12 m<br>'
       'então até CD sobra <b>12 − y</b>: é o que se pede'),
    ('o custo das flores', 'exemplo: se y fosse 3'
     + contas(('exemplo', [('área', f'{fr("20 × 3", 2)} = {fr(60, 2)} = 30 m²'), ('custo', '40 × 30 = 1200 reais')]),
              ('com y', [('área', f'{fr("20 × y", 2)}'), ('área', '10 × y (metade de 20 é 10)'),
                         ('flores', '40 × 10 × y'), ('flores', '<b>400 × y</b>')]))),
    ('o custo da grama', 'mesmo exemplo, y = 3: altura 12 − 3 = 9'
     + contas(('exemplo', [('área', f'{fr("20 × 9", 2)} = {fr(180, 2)} = 90 m²'), ('custo', '10 × 90 = 900 reais')]),
              ('com y', [('área', '10 × (12 − y)'), ('grama', '10 × 10 × (12 − y)'), ('grama', '100 × (12 − y)'),
                         ('grama', '<b>1200 − 100 × y</b>')]))
     + '100 vezes o 12 e vezes o y; com 3: 1200 − 300 = 900 ✓'),
    ('o total', eq(('flores', '400 × y'), '+', ('grama', '1200 − 100 × y'), '+', ('pedras', '3000'), '=', ('5700', 'total'))
     + contas(('os números', [('400×y + 1200 − 100×y + 3000', '5700')]),
              ('junta os y', [('400 × y − 100 × y', '300 × y')]),
              ('junta o resto', [('1200 + 3000', '4200')]),
              ('fica', [('300 × y + 4200', '5700')]))),
    ('achar o y', contas(
        ('− 4200 nos dois lados', [(f'300 × y + {risca(4200)} − {risca(4200)}', '5700 − 4200'), ('300 × y', '1500')]))
     + '<b>÷ 300</b> nos dois lados, para o y ficar sozinho'
     + linha(f'{fr(risca(300) + " × y", risca(300))} = {fr(1500, 300)}')
     + linha(f'y = {fr("1500 ÷ 100", "300 ÷ 100")} = {fr(15, 3)} = <b>5 m</b>')
     + 'porque 3 × 5 = 15'),
    ('a resposta', praca(extra=(altura(PP[0], PP[1], PP[0], 160, '5', -12, 5), altura(PP[0], 22, PP[0], PP[1], '7', -12, 5)),
                         lados=('20 m', '12 m'))
     + eq(('até CD', 'o pedido'), '=', ('12 − y', 'o que sobra'), '=', ('12 − 5', 'y = 5'), '=', ('<b>7 m</b>', 'alternativa C'))
     + 'conferindo: 2000 + 700 + 3000 = 5700 ✓<br>(400 × 5, 100 × 7 e as pedras)'),
]
BLOCOS_PRACA = [('O que a questão dá', 3), ('Os lados', 2), ('As pedras', 3), ('Flores e grama', 3), ('A resposta', 3)]

AULAS = [
    ('mat-ita-pla-00a', 'Amostra no papel: o gramado em L', gram, BLOCOS_GRAM),
    ('mat-ita-pla-00b', 'Amostra no papel: as luas no triângulo', lunulas, BLOCOS_LUNULAS),
    ('mat-ita-pla-00c', 'Amostra no papel: o círculo no painel', circulo, BLOCOS_CIRCULO),
    ('mat-ita-pla-00d', 'Amostra no papel: a praça em quatro', pracas, BLOCOS_PRACA),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
