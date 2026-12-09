# Leva 13 de aulas em blocos: canteiro no triângulo (acima-mat-09), folha dobrada (10), bolinhas na água (11),
# cantos do cubo (12) e cápsulas da farmácia (mat-ita-ari-00a). Receita: docs/nivel-acima/padrao-aprovado.md.
# Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-13.py
import json
import math
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

_eq = eq


def eq(*pecas):
    # sem o span, o valor com subíndice vira pedaços soltos dentro da caixa flexível
    return _eq(*[p if isinstance(p, str) else (f'<span>{p[0]}</span>', p[1]) for p in pecas])


AZUL = '#bcd9f5'
VERDE = '#bfe3b4'
ROSA = '#f5c6bd'
CINZA = '#999999'
VERMELHO = '#c0392b'

QUESTOES = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-13.json').read_text())}


def abre(nome):
    q = QUESTOES[nome]
    return questao(q['enunciado'], [q[letra] for letra in 'ABCDE'])


def raiz(x, cortada=False):
    return f'<span class="rz{" corta" if cortada else ""}"><span>{x}</span></span>'


def poli(pontos, cor='none', borda='#333', w=2.5):
    d = 'M' + ' L'.join(f'{round(x, 1)} {round(y, 1)}' for x, y in pontos) + ' Z'
    return f'<path d="{d}" style="fill:{cor}" stroke="{borda}" stroke-width="{w}"/>'


def circulo(x, y, r, cor='none', w=2.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="{w}"/>'


def canto_reto(x, y, dx, dy):
    return traco(x + dx, y, x + dx, y + dy, w=1.5) + traco(x + dx, y + dy, x, y + dy, w=1.5)


# ================ 1. canteiro no triângulo ================
def terreno(topo=12, esc=11):
    """Vértices do terreno 13-14-15 (base 14; o topo fica 5 para a direita e 12 para cima)."""
    x0, y0 = 195 - 7 * esc, topo + 12 * esc

    def p(x, y):
        return (round(x0 + x * esc, 1), round(y0 - y * esc, 1))

    return p


T = terreno()
E, D, C, O = T(0, 0), T(14, 0), T(5, 12), T(6, 4)
FE, FB, FD = T(30 / 13, 72 / 13), T(6, 0), T(9.2, 6.4)


def lados():
    return rotulo(112, 70, '13') + rotulo(278, 70, '15') + rotulo(195, 164, '14')


def tres_triangulos():
    return (poli([E, C, O], AZUL) + poli([C, D, O], ROSA) + poli([E, D, O], VERDE)
            + traco(*O, *FE, VERMELHO) + traco(*O, *FB, VERMELHO) + traco(*O, *FD, VERMELHO))


def altura_cena(*extra, esquerda='P', direita='14 − P', alto='H'):
    pe = T(5, 0)
    return desenho(168, poli([E, D, C]), traco(*C, *pe, VERMELHO), canto_reto(pe[0], pe[1], 9, -9),
                   rotulo(112, 70, '13'), rotulo(278, 70, '15'), rotulo(145, 164, esquerda),
                   rotulo(230, 164, direita), rotulo(pe[0] + 18, 95, alto), *extra, largura=390)


canteiro = [
    abre('acima-mat-09'),
    ('o desenho', desenho(168, poli([E, D, C]), circulo(O[0], O[1], 44, AMARELO),
                          traco(*O, *FB, VERMELHO), circulo(O[0], O[1], 2, '#333'), lados(), rotulo(O[0] + 12, 128, 'R'))
     + 'o <b>canteiro</b> é o círculo amarelo: encosta nos <b>3 lados</b><br>'
       '<b>raio R</b>: do centro do círculo até a borda dele'),
    ('o que o enunciado dá', 'lados do terreno: <b>13 m</b>, <b>14 m</b> e <b>15 m</b><br>'
                             'o círculo encosta nos 3 lados<br><br>quer: o raio, <b>R</b>'),
    ('antes: área de um triângulo', desenho(100, quadro(115, 8, 160, 70), poli([(115, 78), (275, 78), (190, 8)], AMARELO),
                                            traco(190, 8, 190, 78, VERMELHO), rotulo(195, 97, 'base'), rotulo(310, 48, 'altura'))
     + 'o triângulo amarelo é <b>metade</b> do retângulo:<br>cada pedaço branco repete um pedaço amarelo'
     + eq(('ÁREA', 'do triângulo'), '=', (fr('base × altura', 2), 'metade do retângulo'))),
    ('ligue o centro aos cantos', desenho(168, tres_triangulos(), lados(), largura=380)
     + 'o terreno vira <b>3 triângulos</b>, um em cada lado<br>'
       'o raio chega no lado em <b>canto reto</b>:<br>ele é a <b>altura</b> dos três (linhas vermelhas)'),
    ('somando os três', 'exemplo: se R fosse 2, o verde teria área ' + fr('14 × 2', 2) + ' (base 14, altura 2)'
     + contas(('com o R', [('ÁREA', f'{fr("13 × R", 2)} + {fr("14 × R", 2)} + {fr("15 × R", 2)}'),
                           ('ÁREA', fr('13 × R + 14 × R + 15 × R', 2))]),
              ('13 + 14 + 15 = 42', [('ÁREA', fr('42 × R', 2))]),
              ('42 ÷ 2 = 21 (2 × 21 = 42)', [('ÁREA', '<b>21 × R</b>')]))),
    ('falta a área do terreno', altura_cena()
     + 'trace a <b>altura H</b> até o lado de 14<br><b>P</b>: o pedaço da esquerda; sobra <b>14 − P</b> na direita<br>'
       '(exemplo: se P fosse 4, sobrariam 14 − 4 = 10)'),
    ('Pitágoras dos dois lados', altura_cena()
     + '<b>²</b> é o número vezes ele mesmo (13² = 13 × 13 = 169)'
     + contas(('esquerda', [('H² + P²', '13²'), ('H² + P²', '169')]),
              ('direita (15 × 15 = 225)', [('H² + (14 − P)²', '225')]))),
    ('o mesmo H² nos dois', 'deixe o H² sozinho em cada um'
     + contas(('esquerda: − P² dos dois lados', [(f'H² + {risca("P²")} − {risca("P²")}', '169 − P²'), ('H²', '169 − P²')]),
              ('direita: − (14 − P)²', [('H²', '225 − (14 − P)²')]))
     + eq(('169 − P²', 'H² pela esquerda'), '=', ('225 − (14 − P)²', 'H² pela direita'))),
    ('abrindo o (14 − P)²', 'cada pedaço vezes cada pedaço'
     + contas(('', [('(14 − P)²', '(14 − P) × (14 − P)'),
                    ('(14 − P)²', '14 × 14 − 14 × P − P × 14 + P × P'),
                    ('(14 − P)²', '196 − 28 × P + P²')]))
     + '14 × P duas vezes: 14 + 14 = 28 vezes o P<br>(menos vezes menos dá mais: + P²)'),
    ('o P² some', contas(('a igualdade de antes', [('169 − P²', '225 − (196 − 28 × P + P²)')]),
                         ('o menos troca os sinais', [('169 − P²', '225 − 196 + 28 × P − P²')]),
                         ('225 − 196 = 29', [('169 − P²', '29 + 28 × P − P²')]),
                         ('+ P² dos dois lados', [(f'169 {risca("− P²")} {risca("+ P²")}', f'29 + 28 × P {risca("− P²")} {risca("+ P²")}'),
                                                  ('169', '<b>29 + 28 × P</b>')]))),
    ('achando o P', contas(('', [('29 + 28 × P', '169')]),
                           ('− 29 dos dois lados', [(f'{risca(29)} + 28 × P − {risca(29)}', '169 − 29'), ('28 × P', '140')]),
                           ('÷ 28 dos dois lados', [(fr(f'{risca(28)} × P', risca(28)), fr(140, 28)),
                                                    ('P', '<b>5</b> (porque 28 × 5 = 140)')]))
     + 'o pedaço da direita: 14 − 5 = <b>9</b>'),
    ('achando a altura', altura_cena(esquerda='5', direita='9')
     + 'a raiz √ desfaz o ²: acha o número que, vezes ele mesmo, dá 144'
     + contas(('esquerda (5 × 5 = 25)', [('H²', '13² − 5²'), ('H²', '169 − 25 = 144')]),
              ('raiz dos dois lados', [(raiz('H²'), raiz(144)), ('H', '<b>12</b> (12 × 12 = 144)')]))),
    ('a área do terreno', altura_cena(esquerda='5', direita='9', alto='12')
     + eq(('ÁREA', 'do terreno'), '=', (fr('14 × 12', 2), 'base × altura, metade'), '=', (fr(168, 2), '14 × 12 = 168'), '=',
          ('84', '2 × 84 = 168'))),
    ('achando o raio', 'a área do bloco 5 e a soma do bloco 2 são o <b>mesmo terreno</b>'
     + contas(('', [('21 × R', '84')]),
              ('÷ 21 dos dois lados', [(fr(f'{risca(21)} × R', risca(21)), fr(84, 21)),
                                       ('R', '<b>4</b> (porque 21 × 4 = 84)')]))),
    ('a resposta', desenho(168, tres_triangulos(), lados(), rotulo(O[0] + 14, 130, '4'), largura=250)
     + contas(('conferindo (base × 4 ÷ 2)', [('de 13', '52 ÷ 2 = 26 (2 × 26 = 52)'), ('de 14', '56 ÷ 2 = 28 (2 × 28 = 56)'),
                                         ('de 15', '60 ÷ 2 = 30 (2 × 30 = 60)'), ('os três', '26 + 28 + 30 = 84 ✓')]))
     + eq(('R', 'raio do canteiro'), '=', ('4 m', 'alternativa A'))),
]
BLOCOS_CANTEIRO = [('O que a questão dá', 3), ('Três triângulos', 3), ('A altura do terreno', 3), ('Achar o corte', 3),
                   ('Área e raio', 3), ('A resposta', 1)]


# ================ 2. folha dobrada ================
def folha(x0, y0, esc=12):
    def p(x, y):
        return (round(x0 + x * esc, 1), round(y0 - y * esc, 1))

    return p


F = folha(123, 164)
FA, FB_, FC, FD_, FM, FP, FQ = F(0, 0), F(12, 0), F(12, 12), F(0, 12), F(6, 12), F(0, 7.5), F(12, 1.5)


def letras_folha(a=True):
    return ((rotulo(FA[0] - 12, FA[1] + 8, 'A') if a else '') + rotulo(FB_[0] + 14, FB_[1] + 8, 'B')
            + rotulo(FC[0] + 12, FC[1] + 6, 'C') + rotulo(FD_[0] - 12, FD_[1] + 6, 'D') + rotulo(FM[0], FM[1] - 6, 'M'))


def triangulo_pdm(dp='12 − X', pm='X', dm='6'):
    return desenho(175, quadro(123, 20, 144), poli([FP, FD_, FM], AMARELO), canto_reto(FD_[0], FD_[1], 10, 10),
                   circulo(*FP, 3, '#333'), rotulo(FD_[0] - 12, 26, 'D'), rotulo(FM[0], 14, 'M'),
                   rotulo(FP[0] - 12, FP[1] + 6, 'P'), rotulo(FA[0] - 12, 170, 'A'),
                   rotulo(95, 50, dp), rotulo(174, 53, pm), rotulo(159, 14, dm), largura=390)


dobra = [
    abre('acima-mat-10'),
    ('o desenho', desenho(180, quadro(123, 20, 144), traco(*FP, *FQ, VERMELHO), circulo(*FP, 3, '#333'),
                          circulo(*FM, 3, '#333'), seta(FA[0] + 6, FA[1] - 8, FM[0] - 3, FM[1] + 10, CINZA),
                          letras_folha(), rotulo(FP[0] - 12, FP[1] + 6, 'P'), rotulo(215, 108, 'dobra'))
     + 'o canto <b>A</b> sobe até cair em <b>M</b>, o meio do lado de cima<br>a linha vermelha é o vinco da dobra'),
    ('o que o enunciado dá', 'folha quadrada: os 4 lados têm <b>12 cm</b><br>M é o <b>meio</b> de CD<br>'
                             'P está no lado AD, em cima do vinco<br><br>'
                             'quer: a distância de A até P<br>vamos chamar de <b>X</b>'),
    ('o que a dobra faz', desenho(180, quadro(123, 20, 144), traco(*FP, *FQ, CINZA), traco(*FA, *FP, VERMELHO, 5),
                                  traco(*FP, *FM, VERMELHO, 5), letras_folha(), rotulo(FP[0] - 12, FP[1] + 6, 'P'),
                                  rotulo(108, 130, 'X'), rotulo(177, 58, 'X'))
     + 'na dobra, o pedaço <b>PA</b> gira em volta de P<br>e deita em cima de <b>PM</b>, sem esticar'
     + eq(('PM', 'depois de dobrar'), '=', ('PA', 'antes'), '=', ('X', 'o pedido'))),
    ('os outros dois lados', triangulo_pdm()
     + 'o lado AD mede 12; se X fosse 4 (exemplo), PD seria 12 − 4 = 8'
     + contas(('o que sobra', [('PD', '12 − X')]),
              ('metade de CD', [('DM', f'{fr(12, 2)} = 6 (porque 2 × 6 = 12)')]))),
    ('Pitágoras', triangulo_pdm()
     + 'em D há <b>canto reto</b> (canto da folha)<br>o lado deitado em frente a ele é <b>PM</b>, a hipotenusa<br>'
       '<b>²</b> é o número vezes ele mesmo (6² = 6 × 6 = 36)'
     + eq(('HIP²', 'hipotenusa'), '=', ('CAT²', 'um cateto'), '+', ('CAT²', 'o outro'))),
    ('com os lados desta folha', triangulo_pdm()
     + eq(('X²', 'PM²'), '=', ('(12 − X)²', 'PD²'), '+', ('6²', 'DM²'))
     + eq(('X²', 'PM²'), '=', ('(12 − X)²', 'PD²'), '+', ('36', '6 × 6'))),
    ('abrindo o (12 − X)²', 'cada pedaço vezes cada pedaço'
     + contas(('', [('(12 − X)²', '(12 − X) × (12 − X)'),
                    ('(12 − X)²', '12 × 12 − 12 × X − X × 12 + X × X'),
                    ('(12 − X)²', '144 − 24 × X + X²')]))
     + '12 × X duas vezes: 12 + 12 = 24 vezes o X<br>menos vezes menos dá mais; teste com X = 2 (exemplo):<br>'
       '(12 − 2) × (12 − 2) = 100 e 144 − 48 + 4 = 100 ✓'),
    ('o X² some', contas(('troca na conta', [('X²', '144 − 24 × X + X² + 36')]),
                         ('144 + 36 = 180', [('X²', '180 − 24 × X + X²')]),
                         ('− X² dos dois lados', [(f'{risca("X²")} − {risca("X²")}', f'180 − 24 × X {risca("+ X²")} {risca("− X²")}'),
                                                  ('0', '180 − 24 × X')]),
                         ('+ 24 × X dos dois lados', [('0 + 24 × X', f'180 {risca("− 24 × X")} {risca("+ 24 × X")}'),
                                                      ('24 × X', '<b>180</b>')]))),
    ('achando o X', 'divida <b>os dois lados</b> por 24'
     + eq((fr(f'{risca(24)} × X', risca(24)), 'sobra o X'), '=', (fr(180, 24), 'o outro lado'))
     + eq(('X', 'distância'), '=', (fr('180 ÷ 12', '24 ÷ 12'), '12 × 15 = 180'), '=', (fr(15, 2), '12 × 2 = 24'))
     + eq(('X', 'distância'), '=', ('7,5', '2 × 7 = 14, sobra 1: meio'))),
    ('a resposta', contas(('PD', [('12 − X', '12 − 7 − 0,5 = 5 − 0,5 = 4,5')]),
              ('tira-prova', [('4,5²', '4,5 × 4,5; sem vírgula: 45 × 45 = 2025'),
                              ('4,5²', '20,25 (1 casa + 1 casa = 2 casas)'),
                              ('20,25 + 36', '56,25'),
                              ('7,5²', '75 × 75 = 5625; 2 casas: 56,25 ✓')]))
     + eq(('PA', 'de A até P'), '=', ('7,5 cm', 'alternativa A'))),
]
BLOCOS_DOBRA = [('O que a questão dá', 3), ('O que a dobra faz', 2), ('Pitágoras', 2), ('Achar o X', 3), ('A resposta', 1)]


# ================ 3. bolinhas na água ================
def copo(x, nivel, bolas=0, w=80, base=150):
    """Copo de lado: 10 px por cm (largura 8 cm, bola de 4 cm). 2 bolas no fundo e a 3ª em cima."""
    topo = base - nivel * 10
    lugares_ = [(20, 20), (60, 20), (40, 54.6)]
    return (quadro(x, topo, w, nivel * 10, cor=AZUL) + traco(x, 12, x, base) + traco(x, base, x + w, base)
            + traco(x + w, base, x + w, 12)
            + ''.join(circulo(x + dx, base - dy, 20, AMARELO) for dx, dy in lugares_[:bolas]))


bolinhas = [
    abre('acima-mat-11'),
    ('o desenho', desenho(175, copo(70, 10), copo(235, 12, 3), rotulo(48, 105, '10'), rotulo(345, 40, '?'),
                          rotulo(115, 170, 'antes'), rotulo(280, 170, 'depois'))
     + 'as 3 bolinhas vão para o fundo e a água <b>sobe</b><br><b>cilindro</b>: o formato de lata, base redonda'),
    ('o que o enunciado dá', 'raio da base do cilindro: <b>4 cm</b><br>água no começo: <b>10 cm</b> de altura<br>'
                             '<b>3</b> bolinhas, cada uma com raio <b>2 cm</b><br>'
                             '<b>π</b> (lê-se "pi"): número do círculo, aqui <b>3</b><br><br>quer: a altura nova da água, <b>H</b>'),
    ('por que a água sobe', desenho(155, copo(150, 10, 3), quadro(150, 30, 80, 20, cor=ROSA),
                                    rotulo(290, 45, 'sobe: ΔH'), rotulo(125, 105, '10'), largura=380)
     + 'as bolinhas tomam um lugar que era da água<br>essa água vai para cima e forma a faixa rosa'
     + eq(('V<sub>faixa</sub>', 'a água que subiu'), '=', ('V<sub>bolas</sub>', 'o espaço das 3 bolinhas'))),
    ('o espaço de 1 bolinha', desenho(112, quadro(70, 8, 80, 80), circulo(110, 48, 40, AMARELO), rotulo(166, 54, '4'),
                                      quadro(240, 8, 80, 27), quadro(240, 35, 80, 27, cor=AMARELO),
                                      quadro(240, 62, 80, 26, cor=AMARELO),
                                      rotulo(110, 108, 'bola na lata justa'), rotulo(280, 108, '2 de 3 partes'))
     + 'a altura é 2 raios: 2 + 2 = 4<br>a bola ocupa <b>2 de cada 3</b> partes da lata justa<br>'
       '(descoberta de Arquimedes)<br><b>cm³</b>: cubinhos de 1 cm de lado'),
    ('a conta de 1 bolinha', 'lata: área do fundo (π × raio × raio) vezes a altura'
     + contas(('lata justa', [('L', '3 × 2 × 2 × 4'), ('L', '12 × 4 = 48 cm³')]),
              ('1 parte das 3', [(fr('L', 3), f'{fr(48, 3)} = 16 (porque 3 × 16 = 48)')]),
              ('a bola: 2 partes', [('V<sub>1</sub>', '2 × 16'), ('V<sub>1</sub>', '<b>32 cm³</b>')]))),
    ('as 3 bolinhas', desenho(50, ''.join(circulo(135 + 60 * i, 24, 20, AMARELO) + rotulo(135 + 60 * i, 30, '32') for i in range(3)))
     + eq(('V<sub>bolas</sub>', 'as três'), '=', ('3 × 32', '3 bolinhas'), '=', ('96', 'cm³'))
     + 'a fórmula pronta dá o mesmo para 1 bolinha:'
     + contas(('', [('V<sub>1</sub>', fr('4 × π × 2 × 2 × 2', 3)),
                    ('V<sub>1</sub>', f'{fr("12 × 8", 3)} = {fr(96, 3)} = 32 ✓ (3 × 32 = 96)')]))),
    ('o fundo do cilindro', desenho(140, quadro(131, 6, 64, cor=AMARELO), quadro(195, 6, 64), quadro(131, 70, 64),
                                    quadro(195, 70, 64), circulo(195, 70, 64, w=3), rotulo(110, 42, '4'),
                                    rotulo(163, 42, '4 × 4'))
     + 'o círculo vale mais ou menos 3 quadrados de lado igual ao raio:<br>esse 3 é o π<br><b>cm²</b>: quadradinhos de 1 cm de lado'
     + eq(('B', 'área do fundo'), '=', ('3 × 4 × 4', 'π × raio × raio'), '=', ('3 × 16', '4 × 4 = 16'), '=', ('48', 'cm²'))),
    ('a faixa, camada por camada', desenho(100, quadro(150, 70, 90, 20, cor=ROSA), quadro(150, 50, 90, 20, cor=ROSA),
                                          rotulo(300, 85, '1 cm: 48'), rotulo(300, 65, '1 cm: 48'))
     + 'cada camada de 1 cm de altura guarda <b>48 cm³</b><br>(os 48 quadradinhos do fundo, 1 cm de altura)'
     + contas(('1 cm de subida', [('V<sub>faixa</sub>', '48 × 1')]), ('2 cm (exemplo)', [('V<sub>faixa</sub>', '48 × 2')]),
              ('ΔH cm', [('V<sub>faixa</sub>', '48 × ΔH')]))),
    ('achando a subida', contas(('faixa = bolinhas', [('48 × ΔH', '96')]),
                                ('÷ 48 dos dois lados', [(fr(f'{risca(48)} × ΔH', risca(48)), fr(96, 48)),
                                                         ('ΔH', '<b>2 cm</b> (porque 48 × 2 = 96)')]))
     + '48 e 96: do fundo e das 3 bolinhas'),
    ('a resposta', desenho(155, copo(150, 12, 3), quadro(150, 30, 80, 20, cor=ROSA), rotulo(260, 45, '2'),
                           rotulo(125, 105, '10'), largura=390)
     + eq(('H', 'altura nova'), '=', ('10', 'de antes'), '+', ('ΔH', 'subiu'))
     + eq(('H', 'altura nova'), '=', ('10 + 2', 'ΔH = 2'), '=', ('12 cm', 'alternativa E'))),
]
BLOCOS_BOLINHAS = [('O que a questão dá', 3), ('Por que sobe', 1), ('O volume das bolinhas', 3), ('A faixa de água', 3),
                   ('A resposta', 1)]


# ================ 4. cantos do cubo ================
def cubo_cantos(x, y, lado, pintado=True):
    """Cubo em perspectiva com os cantos da frente marcados."""
    d = lado * 0.4
    k = lado * 0.3
    corpo = (poli([(x, y + d), (x + lado, y + d), (x + lado, y + d + lado), (x, y + d + lado)])
             + poli([(x, y + d), (x + d, y), (x + lado + d, y), (x + lado, y + d)])
             + poli([(x + lado, y + d), (x + lado + d, y), (x + lado + d, y + lado), (x + lado, y + d + lado)]))
    cor = ROSA if pintado else 'none'
    for cx, sx in ((x, 1), (x + lado, -1)):
        for cy, sy in ((y + d, 1), (y + d + lado, -1)):
            corpo += poli([(cx, cy), (cx + sx * k, cy), (cx, cy + sy * k)], cor)
    return corpo


def canto(x, y, nomes=('3', '3', '3'), base_cor=AMARELO):
    """Pirâmide do canto: o canto reto é (x, y)."""
    a, b, c = (x + 90, y), (x + 45, y - 38), (x, y - 80)
    return (poli([(x, y), a, b], base_cor) + poli([(x, y), a, c]) + traco(*b, *c) + traco(x, y, *b, CINZA)
            + canto_reto(x, y, 9, -9) + rotulo(x + 48, y + 18, nomes[0]) + rotulo(x + 36, y - 20, nomes[1])
            + rotulo(x - 12, y - 38, nomes[2]))


def tres_piramides():
    """Cubo de lado 3 repartido em 3 pirâmides com a ponta no mesmo canto (da frente, embaixo)."""
    def cubo(x0):
        def p(i, j, k):
            return (x0 + 62 * i + 26 * j, 100 - 62 * k - 22 * j)
        return p

    partes = ''
    faces = [(AZUL, [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)]),
             (ROSA, [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)]),
             (VERDE, [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)])]
    for n, (cor, face) in enumerate(faces):
        p = cubo(30 + 125 * n)
        for i, j, k in [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]:
            for outro in [(1 - i, j, k), (i, 1 - j, k), (i, j, 1 - k)]:
                partes += traco(*p(i, j, k), *p(*outro), CINZA, 1)
        partes += poli([p(*v) for v in face], cor)
        partes += ''.join(traco(*p(0, 0, 0), *p(*v), w=1.8) for v in face)
        partes += rotulo(p(0, 0, 0)[0] + 44, 120, f'{n + 1}ª')
    return partes


def cubinho(x, y=10, a=18, d=7):
    return (quadro(x, y, a, cor=AMARELO) + poli([(x, y), (x + d, y - d), (x + a + d, y - d), (x + a, y)], AMARELO, w=1.5)
            + poli([(x + a, y), (x + a + d, y - d), (x + a + d, y + a - d), (x + a, y + a)], AMARELO, w=1.5))


cantos = [
    abre('acima-mat-12'),
    ('o desenho', desenho(188, cubo_cantos(130, 14, 110), rotulo(185, 185, '10'), rotulo(112, 118, '10'))
     + '<b>aresta</b>: linha da beirada do cubo<br>os cantos em rosa são cortados fora (são <b>8</b> ao todo,<br>'
       '4 na frente e 4 atrás)'),
    ('o que o enunciado dá', 'cubo com arestas de <b>10 cm</b><br><b>8</b> cantos cortados<br>'
                             'em cada canto, as 3 arestas medem <b>3 cm</b><br>e formam cantos retos<br><br>'
                             'quer: o volume que <b>sobra</b>, <b>V</b>'),
    ('o plano', desenho(142, cubo_cantos(150, 6, 80), rotulo(195, 139, 'cubo inteiro menos 8 pontas'))
     + '<b>P</b>: o volume de 1 ponta cortada'
     + eq(('V', 'o que sobra'), '=', ('CUBO', 'inteiro'), '−', ('8 × P', 'as 8 pontas'))),
    ('o cubo inteiro', '<b>cm³</b>: cubinhos de 1 cm de lado'
     + desenho(52, ''.join(cubinho(65 + 26 * i) for i in range(10)), rotulo(195, 47, '1 fila: 10 cubinhos'))
     + 'um andar tem 10 filas; o cubo tem 10 andares'
     + contas(('1 andar', [('A', '10 × 10 = 100')]),
              ('10 andares', [('CUBO', '100 × 10'), ('CUBO', '<b>1 000 cm³</b>')]))),
    ('olhando uma ponta', desenho(130, canto(150, 105))
     + 'a ponta é uma <b>pirâmide</b>: uma base e um bico<br><b>base</b>: a face em frente ao bico (o triângulo amarelo)<br>'
       'altura: a aresta de <b>3</b> que sobe em canto reto'),
    ('a base da ponta', desenho(100, quadro(155, 8, 80), poli([(155, 8), (155, 88), (235, 88)], AMARELO),
                                rotulo(140, 54, '3'), rotulo(195, 100, '3'))
     + 'o triângulo é <b>metade</b> de um quadrado de lado 3'
     + eq(('B', 'área da base'), '=', (fr('3 × 3', 2), 'metade'), '=', (fr(9, 2), '3 × 3 = 9'), '=', ('4,5', '2 × 45 = 90'))
     + '4,5 tem 1 casa: 2 × 4,5 volta a ser 9,0'),
    ('por que a pirâmide leva ÷ 3', desenho(125, tres_piramides())
     + 'um cubo de lado 3 se reparte em <b>3 pirâmides iguais</b><br>com o bico no mesmo canto (na frente, embaixo, à esquerda)<br>'
       '<b>base</b> de cada uma: a face colorida, em frente ao bico'),
    ('então', contas(('cubo de lado 3', [('C', '3 × 3 × 3 = 27')]),
                     ('3 × 9 = 27', [(fr('C', 3), f'{fr(27, 3)} = 9')]),
                     ('área 3 × 3 = 9', [('PIRÂMIDE', f'{fr("9 × 3", 3)} = {fr(27, 3)} = 9 ✓')]))
     + eq(('PIRÂMIDE', 'volume'), '=', (fr('área da base × altura', 3), 'um terço'))),
    ('o volume de 1 ponta', desenho(115, canto(150, 92, nomes=('3', '', '3')), rotulo(295, 70, 'área da base 4,5'))
     + contas(('4,5 tem 1 casa', [('4,5 × 3', '45 × 3 = 135, 1 casa: 13,5')]),
              ('135 ÷ 3 = 45, 1 casa', [('P', fr('4,5 × 3', 3)), ('P', fr('13,5', 3)), ('P', '<b>4,5</b>')]))
     + 'confere: metade da área 9, metade do volume 9'),
    ('as 8 pontas', contas(('4,5 tem 1 casa', [('8 × P', '8 × 4,5'), ('8 × P', '45 × 8 = 360, 1 casa: 36,0'), ('8 × P', '<b>36</b>')]),
                           ('o que sobra', [('V', '1 000 − 8 × P'), ('V', '1 000 − 36'), ('V', '<b>964</b>')]))
     + '1 000 é o cubo (bloco 2) e 4,5 é uma ponta (bloco 4)'),
    ('a resposta', desenho(150, cubo_cantos(140, 8, 98))
     + eq(('V', 'o que sobra'), '=', ('964 cm³', 'alternativa E'))),
]
BLOCOS_CANTOS = [('O que a questão dá', 3), ('O plano', 2), ('A ponta', 2), ('Volume da pirâmide', 3), ('A resposta', 2)]


# ================ 5. cápsulas da farmácia ================
def tabela(linhas):
    celula = 'border:2px solid #333;padding:0 10px'
    corpo = ''.join('<tr>' + ''.join(f'<td style="{celula}">{c}</td>' for c in l) + '</tr>' for l in linhas)
    return f'<table style="margin:5px auto;border-collapse:collapse;font-size:15.5px;line-height:1.22">{corpo}</table>'


def questao_farmacia():
    q = QUESTOES['mat-ita-ari-00a']
    texto, tab1, tab2, fim = q['enunciado'].split('\n\n')
    t1 = [linha_.split(' | ') for linha_ in tab1.split('\n')]
    t2 = [linha_.split(' | ') for linha_ in tab2.split('\n')]
    alternativas = ' &nbsp; &nbsp; '.join(f'{letra}) {q[letra]}' for letra in 'ABCDE')
    return ('a questão', f'<div style="font-size:16.5px;line-height:1.3">{texto}</div>{tabela(t1)}{tabela(t2)}'
                         f'<div style="font-size:16.5px;line-height:1.3">{fim}</div>'
                         f'<div style="font-size:17px;margin-top:6px">{alternativas}</div>')


def capsula(x, y, w=150, h=44):
    return (quadro(x, y, w * 0.5, h, cor=AMARELO) + quadro(x + w * 0.5, y, w * 0.375, h, cor=AZUL)
            + quadro(x + w * 0.875, y, w * 0.125, h, cor=ROSA))


def notas(novas=0, mais=0):
    """10 quadradinhos de R$ 10 de ferro; 'novas' vêm do fornecedor novo; 'mais' são as metades a pagar."""
    corpo = ''.join(quadro(45 + 30 * i, 8, 30, cor=ROSA if i < novas else None) + rotulo(60 + 30 * i, 29, '10', 15)
                    for i in range(10))
    return corpo + ''.join(quadro(45 + 30 * i, 50, 15, 30, cor=AMARELO) + rotulo(53 + 30 * i, 70, '5', 14)
                           for i in range(mais))


farmacia = [
    questao_farmacia(),
    ('o desenho', desenho(120, capsula(120, 20), rotulo(157, 82, 'cálcio'), rotulo(157, 100, '200 mg'),
                          rotulo(228, 82, 'zinco'), rotulo(228, 100, '150 mg'), rotulo(290, 14, 'ferro 50 mg'))
     + '1 cápsula leva os três pós<br>1 frasco leva <b>30 cápsulas</b><br><br>'
       'quer: quantos <b>reais a mais</b> os pós de 1 frasco vão custar'),
    ('o plano', '<b>Δ</b>: quanto mudou o custo, em reais, em 1 cápsula<br>(subiu: +; caiu: −)'
     + eq(('ΔCÁPSULA', '1 cápsula'), '=', ('ΔCÁLCIO', 'cálcio'), '+', ('ΔZINCO', 'zinco'), '+', ('ΔFERRO', 'ferro'))
     + eq(('ΔFRASCO', 'o pedido'), '=', ('30', 'cápsulas'), '×', ('ΔCÁPSULA', '1 cápsula'))),
    ('miligrama vira grama', 'o preço é por <b>grama</b> e a massa vem em <b>mg</b><br><b>1 g = 1 000 mg</b>: divida por 1 000'
     + contas(('cálcio', [('g', f'{fr(200, 1000)} = {fr("200 ÷ 100", "1000 ÷ 100")} = {fr(2, 10)} = 0,2')]),
              ('zinco', [('g', f'{fr(150, 1000)} = {fr("150 ÷ 10", "1000 ÷ 10")} = {fr(15, 100)} = 0,15')]),
              ('ferro', [('g', f'{fr(50, 1000)} = {fr("50 ÷ 10", "1000 ÷ 10")} = {fr(5, 100)} = 0,05')]))
     + '÷ 10: a vírgula anda 1 casa (2 vira 0,2)<br>÷ 100: anda 2 casas (15 vira 0,15; 5 vira 0,05)'),
    ('custo de hoje: cálcio e zinco', '<b>1 casa</b>: 1 algarismo depois da vírgula (0,2)<br>multiplique sem a vírgula e depois ÷ 10 (2 casas: ÷ 100)'
     + contas(('cálcio', [('custo', '0,2 × 600'), ('custo', f'2 × 600 = 1200, 1 casa: {fr(1200, 10)}'),
                          ('custo', '<b>120</b> reais (120 × 10 = 1200)')]),
              ('zinco', [('custo', '0,15 × 400'), ('custo', f'15 × 400 = 6000, 2 casas: {fr(6000, 100)}'),
                         ('custo', '<b>60</b> reais (60 × 100 = 6000)')]))),
    ('custo de hoje: ferro', contas(('ferro', [('custo', '0,05 × 2 000'), ('custo', f'5 × 2000 = 10000, 2 casas: {fr(10000, 100)}'),
                                             ('custo', '<b>100</b> reais (100 × 100 = 10000)')]))
     + 'em 1 cápsula, hoje:<br>cálcio <b>120</b>, zinco <b>60</b>, ferro <b>100</b>'),
    ('cálcio sobe 10%', '<b>10%</b> quer dizer 10 de cada 100'
     + contas(('10% de 120', [('ΔCÁLCIO', f'{fr(10, 100)} × 120'), ('ΔCÁLCIO', f'{fr("10 × 120", 100)} = {fr(1200, 100)}'),
                              ('ΔCÁLCIO', '<b>+12</b> (porque 12 × 100 = 1200)')]))),
    ('zinco cai 20%', 'o custo do zinco é 60; como cai, entra com <b>−</b>'
     + contas(('20% de 60', [('queda', f'{fr(20, 100)} × 60'), ('queda', f'{fr("20 × 60", 100)} = {fr(1200, 100)}'),
                             ('queda', '12 (porque 12 × 100 = 1200)')]),
              ('', [('ΔZINCO', '<b>−12</b>')]))),
    ('ferro: só uma parte muda', desenho(46, notas(4))
     + 'os R$ 100 de ferro em 10 pedaços de R$ 10<br><b>40%</b> vem do novo (rosa); o resto fica igual'
     + contas(('40% de 100', [('parte nova', f'{fr("40 × 100", 100)} = {fr(4000, 100)}'),
                              ('parte nova', '<b>40</b> reais (40 × 100 = 4000)')]))),
    ('o novo cobra 50% a mais', desenho(86, notas(4, mais=4))
     + 'só nos 40 reais da parte rosa: 50% a mais é meio pedaço<br>a mais em cada um (amarelo)'
     + contas(('50% de 40', [('ΔFERRO', f'{fr("50 × 40", 100)} = {fr(2000, 100)}'),
                             ('ΔFERRO', '<b>+20</b> (porque 20 × 100 = 2000)')]))),
    ('1 cápsula', contas(('', [('ΔCÁPSULA', 'ΔCÁLCIO + ΔZINCO + ΔFERRO')]),
                         ('blocos 3 e 4', [('ΔCÁPSULA', '+12 − 12 + 20')]),
                         ('12 sobe e 12 cai', [('ΔCÁPSULA', f'{risca("+12")} {risca("− 12")} + 20'),
                                               ('ΔCÁPSULA', '<b>+20</b> reais')]))),
    ('o frasco', desenho(70, ''.join(quadro(65 + 26 * i, 6 + 20 * j, 20, 12, cor=AMARELO) for i in range(10) for j in range(3)))
     + '30 cápsulas, cada uma <b>20 reais</b> mais cara'
     + eq(('ΔFRASCO', 'o pedido'), '=', ('30 × 20', 'cápsulas × reais'), '=', ('600', '3 × 2 = 6, dois zeros'))),
    ('a resposta', eq(('ΔFRASCO', 'aumento de 1 frasco'), '=', ('600 reais', 'alternativa D'))),
]
BLOCOS_FARMACIA = [('O que a questão dá', 3), ('Custo de hoje', 3), ('O que muda', 2), ('O ferro', 2), ('A resposta', 3)]

AULAS = [
    ('acima-mat-09', 'Amostra no papel: o canteiro no triângulo', canteiro, BLOCOS_CANTEIRO),
    ('acima-mat-10', 'Amostra no papel: a folha dobrada', dobra, BLOCOS_DOBRA),
    ('acima-mat-11', 'Amostra no papel: as bolinhas na água', bolinhas, BLOCOS_BOLINHAS),
    ('acima-mat-12', 'Amostra no papel: os cantos do cubo', cantos, BLOCOS_CANTOS),
    ('mat-ita-ari-00a', 'Amostra no papel: as cápsulas da farmácia', farmacia, BLOCOS_FARMACIA),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
