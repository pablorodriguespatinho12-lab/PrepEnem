# Leva 2 de aulas em blocos: cubo, espelho, fio, caixas e função (questões que já existem na escada).
# Receita: docs/nivel-acima/padrao-aprovado.md. Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-2.py
import math
import re
from pathlib import Path

# só as funções de desenho do gerador antigo, sem regravar as aulas dele
_base = (Path(__file__).parent / 'montar-amostras-antigas.py').read_text()
exec(_base.split('# ---------------- álcool')[0])

AMARELO = '#f2d675'


def questao(enunciado, alternativas):
    letras = ' &nbsp; '.join(f'{l}) {v}' for l, v in zip('ABCDE', alternativas))
    return ('a questão', f'<div style="font-size:21px;line-height:1.45">{enunciado}</div>'
                         f'<div style="font-size:20px;margin-top:22px;line-height:1.6">{letras}</div>')


def contas(*grupos):
    """Contas em coluna: (nome, [(variável, conta), ...]) por grupo."""
    corpo = ''
    for nome, linhas in grupos:
        corpo += '<tbody>' + ''.join(
            f'<tr><th>{nome if i == 0 else ""}</th><td>{v}</td><td>=</td><td>{c}</td></tr>'
            for i, (v, c) in enumerate(linhas)) + '</tbody>'
    return f'<table class="ct">{corpo}</table>'


def traco(x1, y1, x2, y2, cor='#333', w=2.5):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{cor}" stroke-width="{w}"/>'


def rotulo(x, y, s, tam=17):
    return f'<text x="{x}" y="{y}" style="font-size:{tam}px">{s}</text>'


def seta(x1, y1, x2, y2, cor='#333', w=2.5):
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - 9 * math.cos(a + d), 1), round(y2 - 9 * math.sin(a + d), 1)) for d in (0.5, -0.5)]
    return (traco(x1, y1, x2, y2, cor, w)
            + f'<path d="M{p[0][0]} {p[0][1]} L{x2} {y2} L{p[1][0]} {p[1][1]}" fill="none" stroke="{cor}" stroke-width="{w}"/>')


def desenho(altura, *partes, largura=430):
    return svg(f'0 0 390 {altura}', *partes, estilo=f'max-width:{largura}px')


# ================ 1. cubo ================
def cubo_em(x, y, lado, fundo):
    d = lado * 0.4
    faces = [
        f'M{x} {y + d} L{x + lado} {y + d} L{x + lado} {y + d + lado} L{x} {y + d + lado} Z',
        f'M{x} {y + d} L{x + d} {y} L{x + lado + d} {y} L{x + lado} {y + d} Z',
        f'M{x + lado} {y + d} L{x + lado + d} {y} L{x + lado + d} {y + lado} L{x + lado} {y + d + lado} Z',
    ]
    return ''.join(f'<path d="{f}" style="fill:{fundo}" stroke="#333" stroke-width="2.5"/>' for f in faces)


def andar(x, y):
    return ''.join(quadro(x + 34 * c, y + 34 * l, 34, cor=AMARELO) for c in range(2) for l in range(2))


DOZE = ''.join(quadro(20 + 30 * i, 6, 30) for i in range(10)) + quadro(320, 6, 30, cor=AMARELO)

cubo = [
    questao('Cada aresta de um cubo aumenta 10%. O volume desse cubo aumenta em quantos por cento?',
            ['10%', '21%', '30%', '33,1%', '133,1%']),
    ('o desenho', desenho(140, cubo_em(145, 12, 80, AMARELO), rotulo(185, 134, 'aresta'), rotulo(120, 90, 'aresta'),
                          rotulo(270, 104, 'aresta'))
     + '<b>aresta</b>: cada linha da beirada do cubo<br>todas têm o mesmo tamanho<br><b>volume</b>: o espaço que o cubo ocupa'),
    ('o que o enunciado dá', 'cada aresta aumenta <b>10%</b><br><b>10%</b> quer dizer 10 de cada 100<br><br>'
                             'quer: quantos <b>por cento</b> o <b>volume</b> aumenta'),
    ('de onde vem o volume', 'um cubo de aresta <b>2</b>, cortado em cubinhos, andar por andar'
     + desenho(105, andar(80, 8), andar(242, 8), rotulo(114, 98, 'andar de baixo: 4'), rotulo(276, 98, 'andar de cima: 4'))
     + contas(('cubinhos', [('V', '2 × 2 × 2'), ('V', '<b>8</b>')]))),
    ('a equação do volume', eq(('V', 'volume'), '=', ('A', 'aresta'), '×', ('A', 'aresta'), '×', ('A', 'aresta'))
     + 'a aresta entra <b>3 vezes</b>:<br>comprimento, largura e altura'),
    ('a aresta antes e depois', 'comece com aresta <b>10</b> (a % dá igual em qualquer tamanho)'
     + desenho(60, DOZE, rotulo(170, 56, 'antes: 10 pedaços'), rotulo(335, 56, 'mais 1'))
     + contas(('o que cresce', [('10% de 10', f'{fr(10, 100)} × 10'), ('10% de 10', fr('10 × 10', 100)),('10% de 10', fr(100, 100)), ('10% de 10', '<b>1</b>')]),
              ('aresta nova', [('A<sub>depois</sub>', '10 + 1'), ('A<sub>depois</sub>', '<b>11</b>')]))),
    ('o volume antes', desenho(110, cubo_em(155, 8, 62, 'none'), rotulo(186, 106, '10'), rotulo(135, 68, '10'))
     + contas(('antes', [('V<sub>antes</sub>', '10 × 10 × 10'), ('V<sub>antes</sub>', '100 × 10'),
                         ('V<sub>antes</sub>', '<b>1000</b>')]))),
    ('o volume depois', desenho(115, cubo_em(152, 6, 68, AMARELO), rotulo(186, 111, '11'), rotulo(132, 71, '11'))
     + contas(('depois', [('V<sub>depois</sub>', '11 × 11 × 11'), ('V<sub>depois</sub>', '121 × 11'),
                          ('V<sub>depois</sub>', '1210 + 121'), ('V<sub>depois</sub>', '<b>1331</b>')]))),
    ('quanto o volume aumentou', eq(('ΔV', 'o que aumentou'), '=', ('V<sub>depois</sub>', 'volume novo'), '−', ('V<sub>antes</sub>', 'volume velho'))
     + eq(('ΔV', 'o que aumentou'), '=', ('1331', 'depois'), '−', ('1000', 'antes'))
     + eq(('ΔV', 'o que aumentou'), '=', ('331', 'a mais'))),
    ('quantos de cada 100?', 'o aumento se compara com o volume de <b>antes</b>'
     + eq((fr('ΔV', 'V<sub>antes</sub>'), 'aumento sobre o começo'), '=', (fr(331, 1000), '331 de cada 1000'))
     + eq((fr(331, 1000), 'o de cima'), '=', (fr('331 ÷ 10', '1000 ÷ 10'), 'os dois ÷ 10'), '=', (fr('33,1', 100), '33,1 de cada 100'))
     + '÷ 10: a vírgula anda 1 casa (331 vira 33,1)'),
    ('a resposta', eq(('ΔV', 'o volume aumenta'), '=', ('33,1%', '33,1 de cada 100'))
     + '<b>alternativa D</b>'),
]
BLOCOS_CUBO = [('O que a questão dá', 3), ('O volume', 2), ('Antes e depois', 3), ('O aumento', 3)]

# ================ 2. espelho ================
P = (195, 125)
CINZA = '#999999'


def ponto(angulo, raio):
    """Ângulo em graus a partir da vertical, positivo para a direita."""
    a = math.radians(angulo)
    return round(P[0] + raio * math.sin(a), 1), round(P[1] - raio * math.cos(a), 1)


def arco(a1, a2, raio, nome, folga=17):
    meio = (a1 + a2) / 2
    ini, fim = ponto(a1, raio), ponto(a2, raio)
    ctrl = ponto(meio, raio / math.cos(math.radians((a2 - a1) / 2)))
    lx, ly = ponto(meio, raio + folga)
    return (f'<path d="M{ini[0]} {ini[1]} Q{ctrl[0]} {ctrl[1]} {fim[0]} {fim[1]}" fill="none" stroke="#c0392b" stroke-width="2.5"/>'
            + rotulo(lx, ly + 5, nome))


def espelho_em(giro, cor='#333', w=5):
    x1, y1 = ponto(giro - 90, 70)
    x2, y2 = ponto(giro + 90, 70)
    return traco(x1, y1, x2, y2, cor, w)


def normal(giro, cor=CINZA):
    x, y = ponto(giro, 108)
    return traco(P[0], P[1], x, y, cor, 2)


def chega():
    x, y = ponto(-30, 112)
    mx, my = ponto(-30, 62)
    return seta(x, y, mx, my) + traco(mx, my, P[0], P[1])


def sai(angulo, cor='#333'):
    x, y = ponto(angulo, 108)
    return seta(P[0], P[1], x, y, cor)


def cena_antes(*extra):
    return desenho(155, espelho_em(0), normal(0), chega(), sai(30), rotulo(195, 12, 'normal'), *extra)


espelho = [
    questao('Um raio de luz incide em um espelho plano. Sem mudar o raio incidente, o espelho gira 20°. '
            'Em quantos graus gira o raio refletido?', ['10°', '20°', '40°', '60°', '80°']),
    ('o desenho', cena_antes(rotulo(92, 34, 'chega'), rotulo(298, 34, 'sai'), rotulo(300, 129, 'espelho'))
     + '<b>°</b> é grau, a medida de um giro<br>raio <b>incidente</b>: o que chega<br>raio <b>refletido</b>: o que sai<br><b>normal</b>: linha a 90° do espelho (gira junto com ele)'),
    ('o que o enunciado dá', 'giro do espelho: <b>Δe = 20°</b><br>o raio que chega: <b>fica parado</b><br><br>'
                             'quer: o giro do raio refletido, <b>ΔR</b>'),
    ('a lei da reflexão', cena_antes(arco(-30, 0, 38, 'i'), arco(0, 30, 38, 'r'))
     + eq(('i', 'abertura de chegada'), '=', ('r', 'abertura de saída'))
     + 'é como bola na beirada da sinuca:<br>sai com a mesma abertura com que chegou<br>as duas se medem a partir da <b>normal</b>'),
    ('um começo para testar', cena_antes(arco(-30, 0, 38, '30°'), arco(0, 30, 38, '30°'))
     + 'se a luz chegar a <b>30°</b>, sai a <b>30°</b>'
     + contas(('entre os dois raios', [('T<sub>antes</sub>', '30 + 30'), ('T<sub>antes</sub>', '<b>60°</b>')]))),
    ('o espelho gira 20°', desenho(165, espelho_em(0, CINZA, 3), espelho_em(20), normal(0), normal(20, '#333'), chega(),
                                   arco(0, 20, 78, '20°'), rotulo(190, 12, 'antes'), rotulo(262, 24, 'depois'))
     + 'a normal é presa no espelho:<br>ela <b>gira os mesmos 20°</b><br>(aqui, para longe do raio que chega)'),
    ('a nova chegada', desenho(165, espelho_em(20), normal(20, '#333'), chega(), arco(-30, 20, 40, 'i'))
     + 'o raio ficou parado e a normal se afastou dele'
     + contas(('chegada', [('i', '30 + 20'), ('i', '<b>50°</b>')]), ('saída (i = r)', [('r', '<b>50°</b>')]))),
    ('o novo raio que sai', desenho(165, espelho_em(20), normal(20), chega(), sai(30, CINZA), sai(70),
                                    arco(-30, 20, 34, '50°'), arco(20, 70, 34, '50°'),
                                    rotulo(262, 24, 'antes'), rotulo(325, 90, 'depois'))
     + contas(('entre os dois raios', [('T<sub>depois</sub>', '50 + 50'), ('T<sub>depois</sub>', '<b>100°</b>')]))),
    ('quanto o refletido girou', 'o raio que chega está parado:<br>o que a abertura cresceu foi o <b>refletido</b> que andou'
     + eq(('ΔR', 'giro do refletido'), '=', ('T<sub>depois</sub>', 'abertura nova'), '−', ('T<sub>antes</sub>', 'abertura velha'))
     + eq(('ΔR', 'giro do refletido'), '=', ('100', 'depois'), '−', ('60', 'antes'), '=', ('40°', 'graus'))),
    ('e se não fosse 30°?', 'troque o 30 por <b>i</b>, qualquer chegada'
     + contas(('antes', [('T<sub>antes</sub>', 'i + i')]),
              ('depois', [('T<sub>depois</sub>', '(i + 20) + (i + 20)'), ('T<sub>depois</sub>', 'i + i + 40')]),
              ('o giro', [('ΔR', 'i + i + 40 − (i + i)'), ('ΔR', f'{risca("i + i")} + 40 − ({risca("i + i")})'), ('ΔR', '<b>40°</b>')]))),
    ('a resposta', 'a chegada cresceu 20° <b>e</b> a saída cresceu 20°:<br>20 + 20 = 2 × 20'
     + eq(('ΔR', 'giro do refletido'), '=', ('2', 'vezes'), '×', ('Δe', 'giro do espelho'))
     + eq(('ΔR', 'giro do refletido'), '=', ('2 × 20', 'Δe = 20°'), '=', ('40°', 'alternativa C'))),
]
BLOCOS_ESPELHO = [('O que a questão dá', 3), ('Antes de girar', 2), ('O espelho gira', 3), ('O giro do raio', 2), ('A resposta', 1)]


# ================ 3. fio ================
def fio_em(x, y, comp, alt):
    return (quadro(x, y, comp, alt)
            + f'<circle cx="{x}" cy="{y + alt / 2}" r="{alt / 2}" style="fill:{AMARELO}" stroke="#333" stroke-width="2.5"/>')


def blocos_cobre(x, y, colunas, linhas):
    return ''.join(quadro(x + 36 * c, y + 30 * l, 36, 30, cor=AMARELO) for c in range(colunas) for l in range(linhas))


def metades(x):
    return quadro(x, 8, 56, 40, cor=AMARELO) + traco(x + 28, 8, x + 28, 48)


Rn, Ln, An = 'R<sub>n</sub>', 'L<sub>n</sub>', 'A<sub>n</sub>'

fio = [
    questao('Um fio de cobre tem resistência R. Esse fio é esticado, sem perder nem ganhar material, até ficar com o '
            'dobro do comprimento. A resistência passa a ser:', ['R/2', 'R', '2R', '4R', '8R']),
    ('o desenho', desenho(120, fio_em(70, 30, 260, 44), seta(200, 96, 330, 96), seta(200, 96, 70, 96),
                          rotulo(200, 115, 'comprimento L'), rotulo(55, 20, 'área A'))
     + '<b>resistência R</b>: quanto o fio dificulta a corrente<br><b>L</b>: comprimento do fio<br>'
       '<b>A</b>: área da ponta cortada (em amarelo),<br>o espaço por onde a corrente passa'),
    ('o que o enunciado dá', f'antes: resistência <b>R</b>, comprimento <b>L</b>, área <b>A</b><br>'
                             f'depois: comprimento <b>{Ln} = 2 × L</b><br>o cobre é o mesmo: nem sai nem entra<br><br>'
                             f'quer: a resistência nova, <b>{Rn}</b><br>(o <b>n</b> pequeno quer dizer "novo")'),
    ('fio mais comprido', desenho(70, fio_em(60, 18, 140, 30), fio_em(200, 18, 140, 30), rotulo(130, 66, 'L'), rotulo(270, 66, 'mais L'))
     + 'o dobro de comprimento é como<br><b>2 fios, um depois do outro</b>:<br>a corrente enfrenta a dificuldade 2 vezes<br><br>'
       'mais <b>L</b>, mais <b>R</b>: o L fica <b>em cima</b>'),
    ('fio com a ponta maior', desenho(90, fio_em(90, 12, 200, 30), fio_em(90, 42, 200, 30))
     + '2 fios <b>lado a lado</b>: a ponta tem o dobro de área<br>a corrente ganha 2 caminhos:<br>a dificuldade cai pela metade<br><br>'
       'mais <b>A</b>, menos <b>R</b>: o A fica <b>embaixo</b>'),
    ('a fórmula', eq(('R', 'resistência'), '=', ('ρ', 'o material'), '×', (fr('L', 'A'), 'comprimento sobre área'))
     + '<b>ρ</b> (lê-se "rô"): número que diz o material<br>aqui é cobre antes e depois: <b>ρ não muda</b>'),
    ('esticar o mesmo cobre', 'pense no fio, de lado, feito de <b>6 blocos</b> de cobre'
     + desenho(130, blocos_cobre(30, 12, 3, 2), rotulo(84, 92, 'antes'), blocos_cobre(160, 74, 6, 1), rotulo(268, 124, 'depois'))
     + 'comprimento: de 3 blocos para <b>6</b> (dobrou)<br>ponta: de 2 blocos para <b>1</b> (caiu à metade)'),
    ('a mesma coisa em equação', 'o espaço de cobre é <b>área × comprimento</b><br>e ele não muda ao esticar'
     + eq((An, 'área nova'), '×', (Ln, 'comprimento novo'), '=', ('A', 'área velha'), '×', ('L', 'comprimento velho'))
     + eq((An, 'área nova'), '×', ('2 × L', 'o dobro'), '=', ('A × L', 'o de antes'))),
    ('deixando a área nova sozinha', 'divida <b>os dois lados</b> por 2 × L'
     + eq((fr(f'{An} × {risca("2 × L")}', risca('2 × L')), 'lado de cá'), '=', (fr(f'A × {risca("L")}', f'2 × {risca("L")}'), 'lado de lá'))
     + eq((An, 'área nova'), '=', (fr('A', 2), 'metade de A'))
     + 'o mesmo que os blocos mostraram'),
    ('a fórmula no fio novo', eq((Rn, 'resistência nova'), '=', ('ρ', 'cobre'), '×', (fr(Ln, An), 'novos'))
     + eq((Rn, 'resistência nova'), '=', ('ρ', 'cobre'), '×', (fr('2 × L', fr('A', 2)), 'os valores novos'))),
    ('dividir por uma metade', 'quantas <b>metades</b> cabem em 3 inteiros?'
     + desenho(56, metades(91), metades(167), metades(243))
     + eq((fr(3, fr(1, 2)), '3 dividido por meio'), '=', ('3 × 2', '2 metades em cada'), '=', ('6', 'metades'))
     + eq((fr('2 × L', fr('A', 2)), 'o mesmo jeito'), '=', (fr('2 × L × 2', 'A'), 'vezes 2'), '=', (f'4 × {fr("L", "A")}', '2 × 2 = 4'))),
    ('a resposta', eq((Rn, 'resistência nova'), '=', ('4', '2 do L, 2 do A'), '×', (f'ρ × {fr("L", "A")}', 'é o R de antes'))
     + eq((Rn, 'resistência nova'), '=', ('4R', 'alternativa D'))),
]
BLOCOS_FIO = [('O que a questão dá', 3), ('De onde vem a fórmula', 3), ('Esticar o fio', 3), ('A resistência nova', 2), ('A resposta', 1)]


# ================ 4. caixas ================
def caixa(x, y, nome, cor=AMARELO, lado=34):
    return quadro(x, y, lado, cor=cor) + rotulo(x + lado / 2, y + lado / 2 + 6, nome, 19)


def pesagem(y, a, b, kg):
    return (caixa(105, y, a) + caixa(147, y, b) + traco(100, y + 38, 186, y + 38, w=4)
            + seta(200, y + 20, 232, y + 20) + rotulo(272, y + 26, kg, 20))


MAIS = '+'
caixas = [
    questao('Três caixas, A, B e C, são pesadas de duas em duas: A e B juntas pesam 30 kg, B e C juntas pesam 40 kg e '
            'A e C juntas pesam 50 kg. Quanto pesa a caixa mais pesada?', ['20 kg', '25 kg', '30 kg', '35 kg', '60 kg']),
    ('o desenho', desenho(142, pesagem(2, 'A', 'B', '30 kg'), pesagem(50, 'B', 'C', '40 kg'), pesagem(98, 'A', 'C', '50 kg'))
     + '3 pesagens, sempre com <b>2 caixas</b><br>nenhuma caixa foi pesada sozinha<br><br>quer: o peso da <b>mais pesada</b>'),
    ('as pesagens em equação', '<b>A</b>, <b>B</b> e <b>C</b>: o peso de cada caixa, em kg'
     + contas(('1ª pesagem', [('A + B', '30')]), ('2ª pesagem', [('B + C', '40')]), ('3ª pesagem', [('A + C', '50')]))),
    ('tudo numa balança só', 'ponha as três pesagens juntas'
     + desenho(75, ''.join(caixa(46 + 52 * i, 8, n) for i, n in enumerate('ABBCAC')), traco(40, 46, 346, 46, w=4),
               rotulo(195, 68, 'A 2 vezes, B 2 vezes, C 2 vezes'))
     + eq(('A + B', '1ª'), MAIS, ('B + C', '2ª'), MAIS, ('A + C', '3ª'), '=', ('30 + 40 + 50', 'os três pesos'))),
    ('juntando as letras iguais', '<b>2A</b> quer dizer A + A (2 vezes o A)'
     + contas(('soma', [('2A + 2B + 2C', '30 + 40 + 50'), ('2A + 2B + 2C', '<b>120</b>')]))),
    ('uma caixa de cada', 'são 2 grupos iguais: divida <b>os dois lados</b> por 2'
     + desenho(60, ''.join(caixa(60 + 40 * i, 8, n) for i, n in enumerate('ABC')),
               ''.join(caixa(216 + 40 * i, 8, n, 'none') for i, n in enumerate('ABC')))
     + eq((fr(f'{risca(2)}A + {risca(2)}B + {risca(2)}C', risca(2)), 'lado de cá'), '=', (fr(120, 2), 'lado de lá'))
     + eq(('A + B + C', 'as três juntas'), '=', ('60 kg', 'metade de 120'))),
    ('achando a caixa C', desenho(62, caixa(120, 6, 'A'), caixa(158, 6, 'B'), caixa(196, 6, 'C', 'none'),
                                  rotulo(156, 58, '30 kg (1ª pesagem)'), rotulo(300, 29, '60 kg ao todo'))
     + contas(('1ª pesagem', [('A + B', '30')]), ('as três', [('A + B + C', '60'), ('30 + C', '60')]),
              ('− 30 nos dois lados', [(f'{risca(30)} + C − {risca(30)}', '60 − 30'), ('C', '<b>30 kg</b>')]))),
    ('achando a caixa A', desenho(62, caixa(120, 6, 'A', 'none'), caixa(158, 6, 'B'), caixa(196, 6, 'C'),
                                  rotulo(194, 58, '40 kg (2ª pesagem)'))
     + contas(('2ª pesagem', [('B + C', '40')]), ('as três', [('A + B + C', '60'), ('A + 40', '60')]),
              ('− 40 nos dois lados', [(f'A + {risca(40)} − {risca(40)}', '60 − 40'), ('A', '<b>20 kg</b>')]))),
    ('achando a caixa B', desenho(62, caixa(120, 6, 'A'), caixa(158, 6, 'B', 'none'), caixa(196, 6, 'C'),
                                  rotulo(176, 58, 'A e C: 50 kg (3ª pesagem)'))
     + contas(('3ª pesagem', [('A + C', '50')]), ('as três', [('A + B + C', '60'), ('B + 50', '60')]),
              ('− 50 nos dois lados', [(f'B + {risca(50)} − {risca(50)}', '60 − 50'), ('B', '<b>10 kg</b>')]))),
    ('a resposta', 'A = 20 kg, B = 10 kg, C = 30 kg'
     + contas(('conferindo', [('A + B', '20 + 10 = 30 ✓'), ('B + C', '10 + 30 = 40 ✓'), ('A + C', '20 + 30 = 50 ✓')]))
     + 'a mais pesada é a caixa C: <b>30 kg</b><br><b>alternativa C</b>'),
]
BLOCOS_CAIXAS = [('O que a questão dá', 3), ('Somar as pesagens', 3), ('Cada caixa', 3), ('A resposta', 1)]


# ================ 5. função ================
def maquina(entra, sai_):
    return desenho(75, rotulo(60, 42, entra, 20), seta(95, 36, 140, 36), quadro(145, 8, 100, 56, cor=AMARELO),
                   rotulo(195, 43, 'máquina f', 20), seta(250, 36, 295, 36), rotulo(340, 42, sai_, 20))


MEIO = fr(1, 2)
OUTRO = fr(1, '1 − x')
FM = f'f({MEIO})'


def menos(x):
    return f'−{x}'


def molde(v, dentro):
    return f'<div class="eq"><span class="op">f({v}) + 2 · f({dentro}) = {v}</span></div>'


def linha(s):
    return f'<div class="eq"><span class="op">{s}</span></div>'


CICLO = desenho(130, quadro(30, 20, 70, 40, cor=AMARELO), rotulo(65, 47, '1/2', 21), seta(105, 40, 155, 40),
                quadro(160, 20, 70, 40), rotulo(195, 47, '2', 21), seta(235, 40, 285, 40), quadro(290, 20, 70, 40),
                rotulo(325, 47, '−1', 21), traco(325, 65, 325, 95), traco(325, 95, 65, 95), seta(65, 95, 65, 65),
                rotulo(195, 118, 'voltou ao começo'))

funcao = [
    questao(f'Seja f uma função real definida para todo x real, com x diferente de 0 e de 1, tal que '
            f'f(x) + 2 · f({OUTRO}) = x para todo x do domínio. Qual é o valor de f({MEIO})?',
            [fr(1, 6), MEIO, menos(fr(5, 6)), fr(2, 3), fr(5, 6)]),
    ('o que é f(x)', maquina('x', 'f(x)')
     + '<b>f</b> é como uma máquina: entra um número, sai outro<br><b>f(x)</b>, lê-se "f de x": o que sai quando entra x<br><br>'
       'a questão <b>não conta</b> o que a máquina faz por dentro'),
    ('o que o enunciado dá', 'uma regra que liga <b>duas saídas</b> da máquina'
     + molde('x', OUTRO)
     + 'o ponto <b>·</b> quer dizer vezes<br>vale para qualquer x que não seja 0 nem 1<br>'
       f'quer: <b>{FM}</b>, o que sai quando entra meio'),
    ('pôr meio no lugar de x', 'a regra vale para todo x: escolha o x da pergunta'
     + molde(MEIO, fr(1, f'1 − {MEIO}'))
     + 'falta saber que número é esse de dentro do 2º f'),
    ('o número de dentro', contas(('parte de baixo', [('1 − x', f'1 − {MEIO}'), ('1 − x', MEIO)]))
     + 'quantas metades cabem em 1 inteiro? <b>2</b>'
     + desenho(52, quadro(145, 6, 50, 40, cor=AMARELO), quadro(195, 6, 50, 40))
     + eq((OUTRO, 'o de dentro'), '=', (fr(1, MEIO), '1 dividido por meio'), '=', ('2', 'duas metades'))),
    ('a 1ª equação', molde(MEIO, fr(1, f'1 − {MEIO}'))
     + linha(f'{FM} + 2 · f(2) = {MEIO}')
     + 'apareceu <b>f(2)</b>, que também não se conhece<br>então use a regra de novo, com x = 2'),
    ('pôr 2 no lugar de x', contas(('de dentro', [('1 − x', '1 − 2'), ('1 − x', '−1')]),
                                   ('1 dividido por −1', [(OUTRO, fr(1, '−1')), (OUTRO, '−1')]))
     + '1 − 2: você tem 1 e gasta 2, fica devendo 1 (<b>−1</b>)' + molde('2', '−1')),
    ('pôr −1 no lugar de x', 'apareceu <b>f(−1)</b>: use a regra com x = −1'
     + contas(('de dentro', [('1 − x', '1 − (−1)'), ('1 − x', '2')]), ('1 dividido por 2', [(OUTRO, MEIO)]))
     + 'tirar uma dívida de 1 é ganhar 1: 1 + 1 = 2' + molde('−1', MEIO)),
    ('a roda fechou', 'cada x levou a um número de dentro' + CICLO
     + 'não aparece número novo:<br>são <b>3 equações</b> e <b>3 saídas</b> desconhecidas'),
    ('um nome para cada saída', f'<b>P</b> = {FM} (o pedido) &nbsp; <b>D</b> = f(2) (de dois)<br><b>M</b> = f(−1) (de menos um)'
     + contas(('1ª (x = 1/2)', [('P + 2D', MEIO)]), ('2ª (x = 2)', [('D + 2M', '2')]), ('3ª (x = −1)', [('M + 2P', '−1')]))
     + '<b>2D</b> é 2 · D<br>o plano: escrever M e D usando só o P'),
    ('o M, usando só o P', 'na 3ª, tire <b>2P</b> dos dois lados'
     + contas(('3ª', [('M + 2P', '−1')]),
              ('− 2P', [(f'M + {risca("2P")} − {risca("2P")}', '−1 − 2P'), ('M', '<b>−1 − 2P</b>')]))
     + 'teste com P = 1: M + 2 = −1, então M = −3'),
    ('esse M entra na 2ª', contas(('2ª', [('D + 2M', '2')]),
                                  ('troca o M', [('D + 2 · (−1 − 2P)', '2')]),
                                  ('2 vezes cada um', [('D − 2 − 4P', '2')]))
     + '2 · (−1) = −2: duas dívidas de 1<br>2 · (−2P) = −4P'),
    ('o D, usando só o P', 'some <b>2</b> e <b>4P</b> nos dois lados'
     + contas(('2ª', [('D − 2 − 4P', '2')]),
              ('+ 2 + 4P', [(f'D {risca("− 2 − 4P")} {risca("+ 2 + 4P")}', '2 + 2 + 4P'), ('D', '<b>4 + 4P</b>')]))),
    ('o D entra na 1ª', contas(('1ª', [('P + 2D', MEIO)]),
                               ('troca o D', [('P + 2 · (4 + 4P)', MEIO)]),
                               ('2 vezes cada um', [('P + 8 + 8P', MEIO)]),
                               ('junta os P', [('9P + 8', MEIO)]))
     + 'agora só existe o <b>P</b>'),
    ('tirando o 8', contas(('', [('9P + 8', MEIO)]),
                           ('− 8 nos dois lados', [(f'9P + {risca(8)} − {risca(8)}', f'{MEIO} − 8')]),
                           ('para subtrair, 8 em metades',[('8', f'{fr("8 × 2", 2)} = {fr(16, 2)}')]),
                           ('', [('9P', f'{MEIO} − {fr(16, 2)}'), ('9P', f'{fr("1 − 16", 2)} = {menos(fr(15, 2))}')]))),
    ('deixando o P sozinho', 'divida <b>os dois lados</b> por 9: o 2 de baixo vira 2 · 9'
     + linha(f'{fr(risca(9) + "P", risca(9))} = {menos(fr(15, "2 · 9"))}')
     + eq(('P', 'o pedido'), '=', (menos(fr(15, 18)), '2 · 9 = 18'))
     + eq(('P', 'o pedido'), '=', (menos(fr('15 ÷ 3', '18 ÷ 3')), 'os dois ÷ 3'), '=', (menos(fr(5, 6)), 'simplificado'))),
    ('conferindo: o D', 'com o P achado, calcule o D (<b>D = 4 + 4P</b>)'
     + contas(('o D', [('D', f'4 + 4 · ({menos(fr(5, 6))})'), ('D', f'4 − {fr("4 · 5", 6)}'),
                       ('D', f'{fr("4 · 6", 6)} − {fr(20, 6)}'), ('D', f'{fr("24 − 20", 6)} = {fr(4, 6)}')]))),
    ('a resposta', contas(('conferindo a 1ª', [('P + 2D', f'{menos(fr(5, 6))} + {fr("2 · 4", 6)}'),
                                              ('P + 2D', f'{fr("8 − 5", 6)} = {fr(3, 6)}'),
                                              ('P + 2D', f'{fr("3 ÷ 3", "6 ÷ 3")} = {MEIO} ✓')]))
     + eq((FM, 'o que a questão quer'), '=', (menos(fr(5, 6)), 'é o P'))
     + '<b>alternativa C</b>'),
]
BLOCOS_FUNCAO = [('O que a questão dá', 3), ('Trocar o x por meio', 3), ('A roda de números', 3), ('Três equações', 1),
                 ('Tudo com P', 3), ('Achar o P', 3), ('A resposta', 2)]

AULAS = [
    ('cubo', 'Amostra no papel: o cubo que cresce', cubo, BLOCOS_CUBO),
    ('espelho', 'Amostra no papel: o espelho que gira', espelho, BLOCOS_ESPELHO),
    ('fio', 'Amostra no papel: o fio esticado', fio, BLOCOS_FIO),
    ('caixas', 'Amostra no papel: as três caixas', caixas, BLOCOS_CAIXAS),
    ('funcao', 'Amostra no papel: a função em roda', funcao, BLOCOS_FUNCAO),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
