# Leva 15 de aulas em blocos: dois sistemas, planos de celular, copos de suco, copo de pirâmide e
# vareta na caixa. Receita: docs/nivel-acima/padrao-aprovado.md.
# Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-15.py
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
CINZA = '#999999'
VERMELHO = '#c0392b'

QUESTOES = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-15.json').read_text())}


def raiz(x):
    return f'<span class="rz"><span>{x}</span></span>'


def celulas(linhas, tam=None):
    estilo = 'border:1.5px solid #333;padding:1px 9px'
    letra = f';font-size:{tam}px' if tam else ''
    corpo = ''.join('<tr>' + ''.join(f'<td style="{estilo}">{c}</td>' for c in linha) + '</tr>' for linha in linhas)
    return f'<table style="border-collapse:collapse;margin:6px auto{letra}">{corpo}</table>'


def abre(nome, tam=21, alternativas=None):
    """1º quadro: o enunciado do JSON, palavra por palavra, e as 5 alternativas."""
    q = QUESTOES[nome]
    partes = []
    for bloco in q['enunciado'].split('\n\n'):
        if ' | ' in bloco:
            partes.append(celulas([[c.strip() for c in linha.split('|')] for linha in bloco.split('\n')]))
        else:
            partes.append(f'<div style="margin-top:6px">{bloco.replace(chr(10), "<br>")}</div>')
    opcoes = alternativas or [q[letra] for letra in 'ABCDE']
    letras = ' &nbsp; '.join(f'{l}) {v}' for l, v in zip('ABCDE', opcoes))
    return ('a questão', f'<div style="font-size:{tam}px;line-height:1.35">{"".join(partes)}</div>'
                         f'<div style="font-size:{tam + 1}px;margin-top:12px;line-height:1.5">{letras}</div>')


def caminho(d, cor='#333', fundo='none', w=2.5):
    return f'<path d="{d}" style="fill:{fundo}" stroke="{cor}" stroke-width="{w}"/>'


def oval(cx, cy, rx, ry, fundo='none'):
    kx, ky = round(rx * 0.5523, 1), round(ry * 0.5523, 1)
    return caminho(f'M{cx - rx} {cy} C{cx - rx} {cy - ky} {cx - kx} {cy - ry} {cx} {cy - ry} '
                   f'C{cx + kx} {cy - ry} {cx + rx} {cy - ky} {cx + rx} {cy} '
                   f'C{cx + rx} {cy + ky} {cx + kx} {cy + ry} {cx} {cy + ry} '
                   f'C{cx - kx} {cy + ry} {cx - rx} {cy + ky} {cx - rx} {cy} Z', fundo=fundo)


def tres_enchem(cilindro):
    """Três pontudos cheios despejados enchem o reto de mesma boca e altura."""
    partes = []
    for i in range(3):
        x = 30 + 60 * i
        partes.append(caminho(f'M{x} 8 L{x + 22} 52 L{x + 44} 8 Z', fundo=AMARELO))
    partes.append(seta(215, 30, 262, 30))
    partes.append(quadro(278, 8, 44, 44, cor=AMARELO))
    if cilindro:
        partes.append(oval(300, 8, 22, 5, AMARELO))
    return desenho(66, *partes, largura=370)


# ================ 1. dois sistemas ================
def sistema(nome, linhas):
    return contas((nome, linhas))


def lado_a_lado(*partes):
    return f'<div style="display:flex;justify-content:center;gap:34px">{"".join(partes)}</div>'


TRIO_A = f'x = {fr(5, 3)}, y = 0, z = {fr(7, 3)}'
TRIO_B = 'x = 0, y = 1, z = 2'

sistemas_aula = [
    abre('mat-ita-equ-00b', 19, [QUESTOES['mat-ita-equ-00b']['A'], fr(5, 4), '2', fr(28, 5), fr(4, 5)]),
    ('o que o enunciado dá', lado_a_lado(
        sistema('I', [('x + 2y + z', '4'), ('2x + 3y − z', '1'), ('3x + 5y', '5')]),
        sistema('II', [('x + 2y + z', '4'), ('x + my + nz', '11'), ('kx + y − z', 'm − n')]))
     + '<b>2x</b> é 2 × x, <b>my</b> é m × y<br><b>solução</b>: três números (x, y, z) que fecham as 3 contas<br>'
       '<b>mesmo conjunto solução</b>: o que serve no I serve no II<br>quer: o número <b>k</b>'),
    ('a 3ª do I é repetida', 'some a 1ª com a 2ª, de cada lado do ='
     + contas(('1ª + 2ª', [('x + 2x', '3x'), ('2y + 3y', '5y'), ('z − z', '0'), ('4 + 1', '5')]),
              ('fica', [('3x + 5y', '<b>5</b>')]))
     + 'é a própria 3ª: sobram 2 contas para 3 letras<br>se você <b>escolhe o y</b>, faltam só 2 letras, x e z:<br>'
       '3x + 5y = 5 dá o x, e depois a 1ª dá o z'),
    ('uma solução: escolha y = 1', contas(
        ('3x + 5y = 5', [('3x + 5 × 1', '5'), ('3x + 5 − 5', '5 − 5'), ('3x', '0'), ('x', '<b>0</b> (3 × 0 = 0)')]),
        ('x + 2y + z = 4', [('0 + 2 × 1 + z', '4'), ('z', '4 − 2 = <b>2</b>')]))
     + f'solução <b>B</b>: {TRIO_B}'),
    ('outra solução: escolha y = 0', contas(
        ('3x + 5y = 5', [('3x + 0', '5'), ('x', f'{fr(5, 3)} (÷ 3 nos dois lados)')]),
        ('x + 2y + z = 4', [(f'{fr(5, 3)} + 0 + z', '4'), ('z', f'4 − {fr(5, 3)}'),
                            ('4', f'{fr("4 × 3", 3)} = {fr(12, 3)}'), ('z', f'{fr("12 − 5", 3)} = {fr(7, 3)}')]))
     + f'solução <b>A</b>: {TRIO_A}'),
    ('A e B têm que servir no II', f'<b>A</b>: {TRIO_A}<br><b>B</b>: {TRIO_B}<br>'
     'a 1ª do II é igual à 1ª do I: já serve<br>agora a 2ª do II, com a solução <b>A</b>'
     + contas(('2ª do II', [('x + m × y + n × z', '11')]),
              ('com A', [(f'{fr(5, 3)} + m × 0 + n × {fr(7, 3)}', '11'), (f'{fr(5, 3)} + {fr("7 × n", 3)}', '11')]))
     + 'm × 0 dá 0: o m sumiu, sobra só o <b>n</b>'),
    ('achando o n', contas(
        ('× 3 nos dois lados', [(f'{risca(3)} × {fr(5, risca(3))} + {risca(3)} × {fr("7 × n", risca(3))}', '3 × 11'),
                                ('5 + 7 × n', '33')]),
        ('− 5 nos dois lados', [('7 × n', '33 − 5 = 28')]),
        ('÷ 7 nos dois lados', [(fr(f'{risca(7)} × n', risca(7)), fr(28, 7)), ('n', '<b>4</b> (porque 7 × 4 = 28)')]))),
    ('achando o m', 'a mesma 2ª do II, com a solução <b>B</b> (x = 0, y = 1, z = 2)'
     + contas(('com B', [('0 + m × 1 + n × 2', '11')]),
              ('n = 4', [('m + 4 × 2', '11'), ('m + 8', '11')]),
              ('− 8 nos dois lados', [('m', '11 − 8 = <b>3</b>')]))),
    ('a 3ª do II', 'o lado direito já dá para calcular'
     + contas(('lado direito', [('m − n', '3 − 4'), ('m − n', '<b>−1</b>')]))
     + 'você tem 3 e gasta 4: fica devendo 1'
     + eq(('k × x + y − z', '3ª do II'), '=', ('−1', 'm − n'))),
    ('qual solução mostra o k?', contas(
        ('com B', [('k × 0 + 1 − 2', '−1'), ('1 − 2', '−1 ✓')]))
     + 'com B o k <b>some</b> (k × 0 = 0): não ensina nada sobre ele<br>use a solução <b>A</b>, que tem x diferente de 0'
     + contas(('com A', [(f'k × {fr(5, 3)} + 0 − {fr(7, 3)}', '−1'),
                         (f'{fr("5 × k", 3)} − {fr(7, 3)}', '−1')]))),
    ('o pedaço do k sozinho', f'some {fr(7, 3)} nos dois lados'
     + contas(('+ 7 terços', [(f'{fr("5 × k", 3)} {risca("− " + fr(7, 3))} {risca("+ " + fr(7, 3))}', f'−1 + {fr(7, 3)}')]),
              ('−1 em terços', [('−1', f'−{fr(3, 3)}')]),
              ('fica', [(fr('5 × k', 3), f'{fr("7 − 3", 3)} = {fr(4, 3)}')]))),
    ('deixando o k sozinho', contas(
        ('× 3 nos dois lados', [(f'{risca(3)} × {fr("5 × k", risca(3))}', f'{risca(3)} × {fr(4, risca(3))}'),
                                ('5 × k', '4')]),
        ('÷ 5 nos dois lados', [(fr(f'{risca(5)} × k', risca(5)), fr(4, 5)), ('k', f'<b>{fr(4, 5)}</b>')]))),
    ('a resposta', f'confira na 3ª do II, com A e k = {fr(4, 5)}'
     + contas(('k × x', [(f'{fr(4, 5)} × {fr(5, 3)}', f'{fr("4 × 5", "5 × 3")} = {fr(20, 15)}'),
                         (fr(20, 15), f'{fr("20 ÷ 5", "15 ÷ 5")} = {fr(4, 3)}')]),
              ('conta toda', [(f'{fr(4, 3)} + 0 − {fr(7, 3)}', f'−{fr(3, 3)} = −1 ✓')]))
     + f'k = {fr(4, 5)}: <b>alternativa E</b>'),
]
BLOCOS_SISTEMAS = [('O que a questão dá', 2), ('Soluções do sistema I', 3), ('O n e o m', 3), ('A 3ª do II', 2),
                   ('O k', 3)]


# ================ 2. planos de celular ================
def linha_minutos(*extra):
    return desenho(100, traco(30, 52, 360, 52, w=3),
                   ''.join(traco(x, 44, x, 60) + rotulo(x, 78, n) for x, n in [(30, '0'), (170, '60 min'), (310, '120 min')]),
                   *extra)


C1 = 'C<sub>1</sub>'
C2 = 'C<sub>2</sub>'
TAB_PLANOS = celulas([['', 'por mês', 'minutos incluídos', 'cada minuto a mais'],
                      ['plano 1', 'R$ 30', '60', 'R$ 0,75'],
                      ['plano 2', 'R$ 54', '120', 'R$ 0,50']], 21)

planos_aula = [
    abre('mat-ita-equ-00c', 20),
    ('o que o enunciado dá', TAB_PLANOS
     + '<b>t</b>: os minutos que ela fala no mês (número inteiro)<br>'
       '<b>estritamente mais barato</b>: menor mesmo, empate não vale<br><br>'
       'quer: o <b>menor t</b> em que o plano 2 sai mais barato'),
    ('um exemplo: 70 minutos', f'<b>{C1}</b>: a conta do plano 1 &nbsp; <b>{C2}</b>: a do plano 2'
     + contas(('plano 1', [('minutos a mais', '70 − 60 = 10'), ('preço deles', '10 × 0,75 = 7,50 (vírgula 1 casa)'),
                           (C1, '30 + 7,50 = <b>37,50</b>')]),
              ('plano 2', [(C2, '<b>54</b> (70 não passa de 120)')]))
     + 'aqui o plano 1 é o mais barato'),
    ('onde a situação vira', linha_minutos(rotulo(100, 36, 'plano 1: 30'), rotulo(245, 36, 'plano 1 sobe'),
                                          rotulo(170, 98, 'plano 2: 54 parado até 120'))
     + 'em 120, quanto está o plano 1?<br>75 centavos são <b>50 + 25</b>: 0,75 = 0,50 + 0,25'
     + contas(('em 120', [('a mais', '120 − 60 = 60'), ('60 × 0,75', '60 × 0,50 + 60 × 0,25 = 30 + 15 = 45'),
                          (C1, '30 + 45 = <b>75</b>')]))
     + '75 já passou de 54: a virada está <b>entre 60 e 120</b>'),
    ('a conta do plano 1, com t', 'com 70 minutos foi: 30 + 0,75 × (70 − 60)<br>com t minutos, troque o 70 por t'
     + eq((C1, 'conta 1'), '=', ('30', 'mensal'), '+', ('0,75', 'por minuto'), '×', ('(t − 60)', 'minutos a mais'))),
    ('onde empata', 'empate: o plano 1 chega aos 54 do plano 2'
     + contas(('empate', [(C1, C2), ('30 + 0,75 × (t − 60)', '54')]),
              ('− 30 nos dois lados', [(f'{risca(30)} + 0,75 × (t − 60) {risca("− 30")}', '54 − 30'),
                                       ('0,75 × (t − 60)', '<b>24</b>')]))),
    ('o 0,75 vira fração', '25 centavos cabem 3 vezes em 75 e 4 vezes em 100'
     + eq(('0,75', 'por minuto'), '=', (fr(75, 100), '75 centavos'))
     + eq((fr(75, 100), 'o mesmo'), '=', (fr('75 ÷ 25', '100 ÷ 25'), 'os dois ÷ 25'), '=', (fr(3, 4), '3 de 4'))
     + eq((fr('3 × (t − 60)', 4), '0,75 × (t − 60)'), '=', ('24', 'do empate'))),
    ('os minutos a mais', contas(
        ('× 4 nos dois lados', [(f'{risca(4)} × {fr("3 × (t − 60)", risca(4))}', '4 × 24'), ('3 × (t − 60)', '96')]),
        ('÷ 3 nos dois lados', [(fr(f'{risca(3)} × (t − 60)', risca(3)), fr(96, 3)),
                                (fr(96, 3), f'{fr(90, 3)} + {fr(6, 3)} = 30 + 2 = 32'),
                                ('t − 60', '<b>32</b>')]))),
    ('o minuto do empate', contas(('+ 60 nos dois lados', [(f't {risca("− 60")} {risca("+ 60")}', '32 + 60'),
                                                          ('t', '<b>92</b>')]))
     + linha_minutos(traco(245, 40, 245, 64, VERMELHO, 4), rotulo(245, 32, '92: empate'))
     + 'antes de 92, o plano 1 ainda não chegou aos 54'),
    ('92 e 93, lado a lado', contas(
        ('em 92', [('a mais', '92 − 60 = 32'), ('32 × 0,75', f'{fr("32 × 3", 4)} = {fr(96, 4)} = 24 (4 × 24 = 96)'), (C1, '30 + 24 = 54'),
                   (C2, '54 (empate ✗)')]),
        ('em 93', [('a mais', '93 − 60 = 33'), ('33 × 0,75', '32 × 0,75 + 0,75 = 24 + 0,75 = 24,75'), (C1, '30 + 24,75 = 54,75'),
                   (C2, '<b>54</b> (mais barato ✓)')]))),
    ('a resposta', 'em 92 os dois custam o mesmo<br>no minuto seguinte, o plano 2 já ganha'
     + eq(('t', 'menor número de minutos'), '=', ('93', '92 + 1'))
     + '<b>alternativa C</b>'),
]
BLOCOS_PLANOS = [('O que a questão dá', 3), ('Onde vira', 3), ('Achar o empate', 3), ('A resposta', 2)]


# ================ 3. copos de suco ================
def garrafa(x):
    return (caminho(f'M{x} 62 L{x} 150 L{x + 80} 150 L{x + 80} 62 Z', 'none', AMARELO)
            + traco(x, 22, x, 150) + traco(x + 80, 22, x + 80, 150) + oval(x + 40, 22, 40, 9))


def copo(cx, topo, meia, alt, cheio=True):
    ponta = topo + alt
    partes = []
    if cheio:
        m, y = round(meia * 0.8, 1), round(ponta - alt * 0.8, 1)
        partes.append(caminho(f'M{cx - m} {y} L{cx} {ponta} L{cx + m} {y} Z', fundo=AMARELO))
    partes.append(caminho(f'M{cx - meia} {topo} L{cx} {ponta} L{cx + meia} {topo}'))
    partes.append(oval(cx, topo, meia, 9))
    return ''.join(partes)


def partes_suco():
    return desenho(66, quadro(75, 6, 80, 34, cor=AMARELO), quadro(155, 6, 80, 34, cor=AMARELO),
                   quadro(235, 6, 80, 34, cor=AZUL), rotulo(115, 29, '1 parte'), rotulo(195, 29, '1 parte'),
                   rotulo(275, 29, '1 parte'), rotulo(155, 60, 'concentrado: 2 partes'), rotulo(275, 60, 'água: 1'))


suco_aula = [
    abre('mat-ita-esp-00a', 17),
    ('o desenho', desenho(192, garrafa(60), rotulo(168, 25, '10 cm'), rotulo(36, 90, '24 cm'),
                          rotulo(100, 112, 'até 3/4'), rotulo(100, 172, 'garrafa (cilindro)'),
                          copo(285, 40, 55, 100), rotulo(285, 24, '10 cm'), rotulo(363, 92, '9 cm'),
                          rotulo(285, 172, 'copo (cone)'))
     + '<b>diâmetro</b>: de um lado ao outro, passando no meio<br><b>raio</b>: a metade do diâmetro<br>'
       'o amarelo no copo vai até <b>80% da altura</b>'),
    ('o que o enunciado dá', 'mistura: <b>2 partes</b> de concentrado para <b>1</b> de água<br>'
     'perde-se <b>10%</b> da mistura (10 de cada 100)<br>cada copo: suco até <b>80%</b> da altura<br>'
     'o preço de R$ 0,30 <b>não entra</b> na conta<br><br>quer: quantos copos <b>completos</b>'),
    ('a conta do final', 'se você tem 1 000 de suco e cada copo leva 200,<br>saem 5 copos (5 × 200 = 1 000)'
     + eq(('N', 'número de copos'), '=', (fr('U', 'P'), 'suco útil dividido pela porção'))
     + '<b>U</b>: mistura que dá para usar (depois da perda)<br><b>P</b>: porção de um copo'),
    ('o volume da garrafa', desenho(100, oval(195, 78, 55, 14, AMARELO), traco(140, 22, 140, 78), traco(250, 22, 250, 78),
                                    oval(195, 22, 55, 14), rotulo(305, 56, 'altura'), rotulo(80, 84, 'fundo'))
     + eq(('volume', 'o que cabe'), '=', ('π × raio × raio', 'área do fundo redondo'), '×', ('altura', 'subindo'))
     + '<b>área</b>: quantos quadrados de 1 cm cobrem o fundo<br><b>π</b> ("pi"): número fixo, perto de 3,14; vai se cortar no fim<br>'
       'volume se mede em <b>cm³</b>: cubinhos de 1 cm'),
    ('a altura e o raio', desenho(62, ''.join(quadro(55 + 70 * i, 4, 70, 32, cor=AMARELO if i < 3 else None) for i in range(4)),
                                  ''.join(rotulo(90 + 70 * i, 26, '6 cm') for i in range(4)), rotulo(195, 56, '24 cm em 4 partes'))
     + contas(('altura do suco', [(fr(24, 4), '6 (porque 4 × 6 = 24)'), ('3 partes', '3 × 6 = <b>18 cm</b>')]),
              ('raio', [(fr(10, 2), '<b>5 cm</b> (porque 2 × 5 = 10)')]))),
    ('o concentrado', '<b>G</b>: o concentrado que está na garrafa'
     + contas(('garrafa', [('G', 'π × raio × raio × altura'), ('G', 'π × 5 × 5 × 18'), ('G', 'π × 25 × 18')]),
              ('25 × 18', [('25 × 18', '25 × 10 + 25 × 8'), ('25 × 18', '250 + 200 = 450')]),
              ('fica', [('G', '<b>450π</b> cm³')]))),
    ('pôr a água', partes_suco()
     + contas(('2 partes', [('2 × 1 parte', '450π'), ('1 parte', f'{fr("450π", 2)} = 225π (2 × 225 = 450)')]),
              ('mistura M', [('M', '3 × 225π'), ('M', '<b>675π</b>')]))),
    ('tirar a perda', 'perde 10 de cada 100 da mistura'
     + eq((fr(10, 100), '10%'), '=', (fr('10 ÷ 10', '100 ÷ 10'), 'os dois ÷ 10'), '=', (fr(1, 10), '1 de 10'))
     + contas(('perda', [('perda', f'{fr("675π", 10)} = 67,5π (vírgula 1 casa)')]),
              ('o que sobra', [('U', '675π − 67,5π'), ('675 − 67,5', '608 − 0,5 = 607,5'), ('U', '<b>607,5π</b>')]))),
    ('o copo até 80%', desenho(108, copo(195, 28, 62, 74), rotulo(195, 12, 'boca do copo: 10'),
                               rotulo(285, 55, 'suco'), rotulo(310, 30, 'altura: 9'))
     + 'o suco forma um cone <b>do mesmo formato</b> do copo:<br>a altura fica em 80%, a largura também'
     + contas(('altura do suco', [(fr('80 × 9', 100), f'{fr(720, 100)} = 7,2 cm')]),
              ('largura', [(fr('80 × 10', 100), f'{fr(800, 100)} = 8 cm, raio {fr(8, 2)} = 4 cm')]))),
    ('a porção de um copo', tres_enchem(True)
     + 'fato medido: <b>3 cones cheios</b> enchem 1 cilindro<br>de mesma boca e altura; 1 cone é o cilindro dividido por 3'
     + contas(('cone', [('P', fr('π × 4 × 4 × 7,2', 3))]), ('7,2 por 3', [(fr('7,2', 3), '2,4 (porque 3 × 2,4 = 7,2)')]),
              ('porção', [('P', 'π × 16 × 2,4'), ('16 × 2,4', '16 × 2 + 16 × 0,4 = 32 + 6,4 = 38,4'),
                          ('P', '<b>38,4π</b>')]))),
    ('quantos copos cabem', eq(('N', 'copos'), '=', (fr(f'607,5{risca("π")}', f'38,4{risca("π")}'), 'U dividido por P'))
     + 'quantas vezes 38,4 cabe em 607,5?'
     + contas(('10 copos', [('10 × 38,4', '384')]), ('5 copos', [('5 × 38,4', '192')]),
              ('15 copos', [('15 × 38,4', '384 + 192 = 576')]),
              ('sobra', [('607,5 − 576', '31,5 (não enche outro)')]))),
    ('a resposta', 'um 16º copo pediria mais suco do que existe'
     + contas(('16 copos', [('16 × 38,4', '576 + 38,4 = 614,4 (passa de 607,5)')]))
     + eq(('N', 'copos completos'), '=', ('15', 'cabem inteiros'))
     + '<b>alternativa A</b>'),
]
BLOCOS_SUCO = [('O que a questão dá', 3), ('A conta do final', 2), ('O concentrado', 2), ('Água e perda', 2),
               ('Um copo', 2), ('A resposta', 2)]


# ================ 4. copo de pirâmide ================
def de_ponta(cx):
    return (caminho(f'M{cx - 40} 40 L{cx} 140 L{cx + 40} 40 Z', fundo=AMARELO)
            + caminho(f'M{cx - 50} 15 L{cx} 140 L{cx + 50} 15 Z'))


def virado(cx):
    return (caminho(f'M{cx - 50} 140 L{cx - 42} 120 L{cx + 42} 120 L{cx + 50} 140 Z', fundo=AMARELO)
            + caminho(f'M{cx - 50} 140 L{cx} 15 L{cx + 50} 140 Z'))


CENA = desenho(170, de_ponta(95), rotulo(30, 82, '20 cm'), rotulo(95, 64, 'bebida'), rotulo(163, 46, 'até 16'),
               rotulo(95, 162, 'antes'), virado(285), rotulo(285, 82, 'vazio'), rotulo(355, 70, 'altura T'),
               rotulo(285, 136, 'bebida'), rotulo(365, 132, 'altura L'), rotulo(285, 162, 'depois de virar'))
T3 = 'T × T × T'

piramide_aula = [
    abre('mat-ita-esp-00b', 21),
    ('o desenho', CENA + 'o copo visto de lado; a boca é um quadrado de <b>6 cm</b><br>'
     'virado, o <b>vazio</b> fica em cima: uma pirâmide pequena<br>'
     '<b>L</b>: altura do líquido (a bebida) &nbsp; <b>T</b>: altura do vazio, no topo'),
    ('o que o enunciado dá', 'copo: lado <b>6 cm</b>, altura <b>20 cm</b><br>bebida: até <b>16 cm</b>, com a ponta para baixo<br>'
     'gole: <b>30 mL</b><br><b>1 mL</b> é um cubinho de 1 cm de lado: 1 cm³<br><br>quer: <b>L</b>, a altura da bebida no copo virado'),
    ('o caminho', 'as duas alturas juntas fazem o copo inteiro'
     + eq(('L', 'bebida'), '=', ('20', 'copo'), '−', ('T', 'vazio'))
     + '1º: quanto espaço ficou vazio, em cm³<br>2º: que altura T tem uma pirâmide com esse espaço'),
    ('o copo inteiro', tres_enchem(False)
     + 'fato medido: <b>3 pirâmides cheias</b> enchem 1 bloco<br>de mesma base e mesma altura'
     + contas(('pirâmide', [('volume', fr('lado × lado × altura', 3))]),
              ('copo', [('copo', fr('6 × 6 × 20', 3)), ('copo', fr(720, 3)),
                        ('copo', '<b>240</b> cm³ (3 × 240 = 720)')]))),
    ('a bebida antes do gole', 'a bebida é uma pirâmide do mesmo formato do copo:<br>altura 16 de 20, lado também'
     + contas(('16 de 20', [(fr(16, 20), f'{fr("16 ÷ 4", "20 ÷ 4")} = {fr(4, 5)}')]),
              ('lado', [('lado', f'{fr("4 × 6", 5)} = {fr(24, 5)} = 4,8 (5 × 4,8 = 24)')]),
              ('volume', [('4,8 × 4,8', '4,8 × 4 + 4,8 × 0,8 = 19,2 + 3,84 = 23,04'), (fr('23,04', 3), '7,68 (3 × 7,68 = 23,04)'),
                          ('7,68 × 16', '7,68 × 10 + 7,68 × 6 = 76,8 + 46,08'), ('bebida', '<b>122,88</b> cm³')]))),
    ('o gole e o vazio', contas(
        ('depois do gole', [('sobra', '122,88 − 30'), ('sobra', '<b>92,88</b> cm³')]),
        ('o vazio V', [('V', 'copo − sobra'), ('V', '240 − 92,88'), ('240 − 92,88', '148 − 0,88'),
                       ('V', '<b>147,12</b> cm³')]))
     + 'virar o copo não muda a bebida nem o vazio'),
    ('o lado do vazio', 'no copo, o lado é 6 para altura 20'
     + contas(('lado por altura', [(fr(6, 20), f'{fr("6 ÷ 2", "20 ÷ 2")} = {fr(3, 10)} = 0,3')]))
     + 'o vazio tem o mesmo formato:<br>altura 10 dá lado 0,3 × 10 = 3<br>altura T dá lado <b>0,3 × T</b>'),
    ('o volume do vazio com T', contas(
        ('pirâmide', [('V', fr('0,3 × T × 0,3 × T × T', 3))]),
        ('0,3 × 0,3', [('0,3 × 0,3', f'{fr(3, 10)} × {fr(3, 10)} = {fr(9, 100)} = 0,09'), (fr('0,09', 3), '0,03 (3 × 0,03 = 0,09)')]),
        ('fica', [('V', f'<b>0,03 × {T3}</b>')]))
     + 'teste com T = 10: 0,03 × 10 × 10 × 10 = 0,03 × 1 000 = 30<br>'
       f'pirâmide de lado 3: {fr("3 × 3 × 10", 3)} = {fr(90, 3)} = 30 (3 × 30 = 90) ✓'),
    ('qual é o T?', contas(
        ('V do vazio', [(f'0,03 × {T3}', '147,12')]),
        ('× 100 nos dois lados', [(f'100 × 0,03 × {T3}', '100 × 147,12'), (f'3 × {T3}', '14 712')]),
        ('÷ 3 nos dois lados', [(fr(f'{risca(3)} × {T3}', risca(3)), fr('14 712', 3)),
                                (T3, '<b>4 904</b> (3 × 4 904 = 14 712)')]))
     + 'agora teste alturas'
     + contas(('T = 16', [('16 × 16 × 16', '256 × 16 = 4 096 (pouco)')]),
              ('T = 17', [('17 × 17 × 17', '289 × 17 = 4 913 (quase 4 904)')]))),
    ('a resposta', 'T é quase 17 (4 913 passa só 9 de 4 904)'
     + eq(('L', 'bebida'), '=', ('20', 'copo'), '−', ('17', 'vazio, T'))
     + eq(('L', 'bebida'), '≈', ('3 cm', 'altura'))
     + '<b>≈</b> quer dizer "aproximadamente"<br><b>alternativa B</b>'),
]
BLOCOS_PIRAMIDE = [('O que a questão dá', 3), ('O caminho', 1), ('Quanto cabe e quanto sobra', 3),
                   ('A altura do vazio', 3), ('A resposta', 1)]


# ================ 5. vareta na caixa ================
def bloco_caixa(*extra, altura=150):
    return desenho(altura,
                   traco(100, 50, 250, 50), traco(250, 50, 250, 130), traco(250, 130, 100, 130), traco(100, 130, 100, 50),
                   traco(100, 50, 150, 15), traco(150, 15, 300, 15), traco(300, 15, 250, 50), traco(300, 15, 300, 95),
                   traco(300, 95, 250, 130), traco(100, 130, 150, 95, CINZA, 1.5), traco(150, 95, 300, 95, CINZA, 1.5),
                   traco(150, 95, 150, 15, CINZA, 1.5), *extra)


def grade():
    nomes = 'xyz'
    cortes = [0, 70, 120, 150]
    partes = []
    for linha in range(3):
        for col in range(3):
            x, y = 120 + cortes[col], 20 + cortes[linha]
            w, h = cortes[col + 1] - cortes[col], cortes[linha + 1] - cortes[linha]
            partes.append(quadro(x, y, w, h, cor=AMARELO if linha == col else None))
            nome = f'{nomes[col]}²' if linha == col else ''.join(sorted(nomes[linha] + nomes[col]))
            partes.append(rotulo(x + w / 2, y + h / 2 + 6, nome, 16))
    for i, n in enumerate(nomes):
        meio = (cortes[i] + cortes[i + 1]) / 2
        partes.append(rotulo(120 + meio, 14, n))
        partes.append(rotulo(106, 26 + meio, n))
    return desenho(174, *partes, largura=330)


def arestas():
    """As 12 beiradas, uma cor para cada medida."""
    grupos = [
        (VERMELHO, [(100, 50, 250, 50), (100, 130, 250, 130), (150, 15, 300, 15), (150, 95, 300, 95)]),
        ('#2b6cb0', [(100, 50, 100, 130), (250, 50, 250, 130), (150, 15, 150, 95), (300, 15, 300, 95)]),
        ('#2f855a', [(100, 50, 150, 15), (250, 50, 300, 15), (100, 130, 150, 95), (250, 130, 300, 95)]),
    ]
    return desenho(155, *[traco(*pontos, cor, 3.5) for cor, linhas in grupos for pontos in linhas],
                   rotulo(175, 149, 'x'), rotulo(84, 95, 'y'), rotulo(288, 128, 'z'))


SOMA = 'x + y + z'
PARES = 'xy + yz + xz'

vareta_aula = [
    abre('mat-ita-esp-00c', 18),
    ('o desenho', bloco_caixa(traco(100, 130, 300, 15, VERMELHO, 3), rotulo(175, 147, 'x'), rotulo(84, 95, 'y'),
                              rotulo(286, 130, 'z'), rotulo(212, 80, 'D'))
     + '<b>arestas</b>: as 12 beiradas da caixa, medindo x, y ou z<br>'
       '<b>D</b> (diagonal): de um canto ao canto oposto,<br>é a maior reta que cabe dentro da caixa'),
    ('o que o enunciado dá', 'as 12 arestas somam <b>0,96 m</b><br>as 6 faces somam <b>0,0376 m²</b><br>'
     'o peso de 120 g <b>não entra</b> na conta<br>espuma: <b>1 cm</b> em cada ponta da vareta<br>'
     'quer: <b>V</b>, a maior vareta, em cm inteiros'
     + eq(('V + 1 + 1', 'vareta e 2 espumas'), '≤', ('D', 'diagonal'))
     + '<b>≤</b>: menor ou igual'),
    ('as 12 arestas', arestas()
     + '<b>4 vermelhas</b>, deitadas de lado a lado: medem <b>x</b><br><b>4 azuis</b>, em pé: medem <b>y</b><br>'
       '<b>4 verdes</b>, indo para o fundo: medem <b>z</b><br>4 + 4 + 4 = 12 arestas'),
    ('as arestas, em cm', '1 m tem 100 cm; as respostas são em cm'
     + contas(('em cm', [('0,96 m', '0,96 × 100 = 96 cm (vírgula 2 casas)')]),
              ('4 de cada', [('4x + 4y + 4z', '96')]),
              ('÷ 4 nos dois lados', [(fr('4x + 4y + 4z', 4), fr(96, 4)),
                                      (fr(96, 4), f'{fr(80, 4)} + {fr(16, 4)} = 20 + 4 = 24'),
                                      (SOMA, '<b>24</b>')]))
     + '<b>4x</b> quer dizer 4 × x'),
    ('as faces, em cm²', '<b>1 m²</b> é um quadrado de 100 cm por 100 cm:<br>100 × 100 = 10 000 cm² (a vírgula anda 4 casas)'
     + contas(('em cm²', [('0,0376 m²', '0,0376 × 10 000 = 376 cm²')]),
              ('3 pares de faces', [('2xy + 2yz + 2xz', '376')]),
              ('÷ 2', [(fr('2xy + 2yz + 2xz', 2), fr(376, 2)),
                                      (PARES, '<b>188</b> (2 × 188 = 376)')]))
     + '<b>xy</b> é x × y, a área de uma face<br>2 de cada: tampa e fundo, frente e trás, os 2 lados'),
    ('a diagonal do fundo', desenho(118, quadro(105, 8, 180, 80), traco(105, 88, 285, 8, VERMELHO, 3),
                                    rotulo(195, 108, 'x'), rotulo(92, 54, 'y'), rotulo(180, 40, 'F'))
     + '<b>F</b>: diagonal do fundo da caixa; Pitágoras'
     + eq(('F²', 'F × F'), '=', ('x²', 'x × x'), '+', ('y²', 'y × y'))
     + 'o <b>²</b> quer dizer o número vezes ele mesmo'),
    ('a diagonal da caixa', desenho(118, caminho('M90 90 L290 90 L290 15 Z'), traco(90, 90, 290, 15, VERMELHO, 3),
                                    rotulo(190, 110, 'F (no fundo)'), rotulo(308, 58, 'z'), rotulo(176, 48, 'D'))
     + 'a altura z está em pé sobre o fundo: Pitágoras de novo'
     + eq(('D²', 'D × D'), '=', ('F²', 'do fundo'), '+', ('z²', 'altura'))
     + eq(('D²', 'D × D'), '=', ('x² + y² + z²', 'F² trocado'))),
    ('o quadrado da soma', 'um quadrado de lado <b>x + y + z</b>, cortado em 9' + grade()
     + 'amarelos: x², y², z²<br>brancos: xy, yz e xz, <b>2 vezes cada</b>'),
    ('em equação', 'teste com x = 3, y = 2, z = 1 (exemplo)'
     + contas(('quadrado grande', [('(3 + 2 + 1)²', '6 × 6 = 36')]),
              ('amarelos', [('9 + 4 + 1', '14')]),
              ('brancos', [('2 × (6 + 2 + 3)', '2 × 11 = 22')]),
              ('juntos', [('14 + 22', '36 ✓')]))
     + eq((f'({SOMA})²', 'quadrado grande'), '=', ('D²', 'amarelos'), '+', (f'2 × ({PARES})', 'brancos'))),
    ('os números da caixa', eq((f'({SOMA})²', 'grande'), '=', ('D²', 'quero'), '+', (f'2 × ({PARES})', 'brancos'))
     + 'do bloco 2: x + y + z = <b>24</b> e xy + yz + xz = <b>188</b>'
     + contas(('troca as somas', [('24²', 'D² + 2 × 188'), ('24 × 24', '480 + 96 = 576'), ('2 × 188', '376'),
                                 ('576', 'D² + 376')]),
              ('− 376 nos dois lados', [('576 − 376', 'D²'), ('D²', '<b>200</b>')]))),
    ('o tamanho da diagonal', eq(('D', 'diagonal'), '=', (raiz('200'), 'o número que vezes ele mesmo dá 200'))
     + contas(('14', [('14 × 14', '196 (cabe em 200)')]),
              ('15', [('15 × 15', '225 (passa de 200)')]))
     + 'D está entre <b>14 e 15</b> cm'),
    ('a resposta', eq(('V + 2', 'com as espumas'), '≤', ('D', 'entre 14 e 15'))
     + contas(('V = 12', [('12 + 2', '14, cabe ✓')]),
              ('V = 13', [('13 + 2', '15, não cabe ✗')]))
     + eq(('V', 'maior vareta'), '=', ('12 cm', 'sem a espuma'))
     + '<b>alternativa C</b>'),
]
BLOCOS_VARETA = [('O que a questão dá', 3), ('Tudo em cm', 3), ('A diagonal', 2), ('O quadrado da soma', 2),
                 ('A resposta', 3)]

AULAS = [
    ('mat-ita-equ-00b', 'Amostra no papel: dois sistemas iguais', sistemas_aula, BLOCOS_SISTEMAS),
    ('mat-ita-equ-00c', 'Amostra no papel: os dois planos de celular', planos_aula, BLOCOS_PLANOS),
    ('mat-ita-esp-00a', 'Amostra no papel: os copos de suco', suco_aula, BLOCOS_SUCO),
    ('mat-ita-esp-00b', 'Amostra no papel: o copo de pirâmide', piramide_aula, BLOCOS_PIRAMIDE),
    ('mat-ita-esp-00c', 'Amostra no papel: a vareta na caixa', vareta_aula, BLOCOS_VARETA),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
