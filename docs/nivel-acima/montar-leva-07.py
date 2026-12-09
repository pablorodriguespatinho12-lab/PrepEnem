# Leva 07 de aulas em blocos: baterias em paralelo, protoboard, cubo de resistores, sonar e sirene que gira.
# Receita: docs/nivel-acima/padrao-aprovado.md. Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-07.py
import math
import re
from pathlib import Path

exec((Path(__file__).parent / 'montar-leva-2.py').read_text().split('# ================ 1. cubo')[0])

_eq = eq


def eq(*pecas):
    """Embrulha o valor em <span> para o <sub> não soltar da letra."""
    return _eq(*[p if isinstance(p, str) else (f'<span>{p[0]}</span>', p[1]) for p in pecas])


VERMELHO = '#c0392b'
AZUL = '#2e6da4'
CINZA = '#999999'


def questao_longa(enunciado, alternativas, tam=17):
    letras = ' &nbsp;&nbsp; '.join(f'{l}) {v}' for l, v in zip('ABCDE', alternativas))
    return ('a questão', f'<div style="font-size:{tam}px;line-height:1.3;text-align:left">{enunciado}</div>'
                         f'<div style="font-size:19px;margin-top:10px">{letras}</div>')


def p(texto, tam=21):
    return f'<div style="font-size:{tam}px;line-height:1.4">{texto}</div>'


def zigue(x1, y1, x2, y2, cor='#333'):
    """Resistor desenhado como zigue-zague entre dois pontos."""
    dx, dy = x2 - x1, y2 - y1
    comp = math.hypot(dx, dy)
    ux, uy = dx / comp, dy / comp
    pts = [(0, 0), (.28, 0)] + [(.32 + .072 * i, 6 if i % 2 == 0 else -6) for i in range(6)] + [(.72, 0), (1, 0)]
    d = ' L'.join(f'{round(x1 + dx * t - uy * h, 1)} {round(y1 + dy * t + ux * h, 1)}' for t, h in pts)
    return f'<path d="M{d}" fill="none" stroke="{cor}" stroke-width="2.5"/>'


def bola(x, y, r=4, cor='#333'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="{cor}"/>'


def pilha(x, y):
    """Bateria em pé: traço comprido (+) em cima, curto embaixo."""
    return traco(x - 14, y - 4, x + 14, y - 4) + traco(x - 7, y + 4, x + 7, y + 4, w=5)


# ================ 1. duas baterias ================
def ramo_bateria(x, fem, r):
    return (traco(x, 14, x, 28) + pilha(x, 32) + traco(x, 36, x, 48) + zigue(x, 48, x, 112) + traco(x, 112, x, 122)
            + rotulo(x - 34, 36, fem) + rotulo(x - 34, 86, r))


def circuito(direita):
    return (ramo_bateria(80, '16 V', '1,5 Ω') + ramo_bateria(180, '4 V', '3 Ω')
            + traco(80, 14, direita, 14) + traco(80, 122, direita, 122))


CENA_1 = desenho(135, circuito(290), traco(290, 14, 290, 30), zigue(290, 30, 290, 106), traco(290, 106, 290, 122),
                 quadro(262, 40, 78, 66, cor='none', tracejado=True), rotulo(318, 34, 'água'), rotulo(310, 74, 'R'))

q1 = [
    questao_longa('Duas baterias reais, uma de força eletromotriz 16 V e resistência interna 1,5 Ω e outra de 4 V e 3 Ω, são '
                  'ligadas em paralelo (positivo com positivo, negativo com negativo). Entre os terminais comuns liga-se um '
                  'resistor de imersão, de resistência R ajustável, mergulhado em 100 g de água. Toda a potência dissipada em R '
                  'vira calor na água, sem perdas. O valor de R é ajustado para a maior potência possível no resistor. Considere '
                  'o calor específico da água igual a 4 200 J/(kg · °C). O tempo, em segundos, para a água subir 6 °C é:',
                  ['24,2', '72,9', '100,8', '70', '70 000'], 19),
    ('o desenho', CENA_1 + p('<b>paralelo</b>: as pontas de cima juntas, as de baixo juntas<br>'
                            '<b>terminais</b>: essas duas pontas comuns<br><b>R</b>: o resistor dentro da água, que você regula<br>'
                            'a <b>potência</b> dele é o calor que ele solta a cada segundo<br><b>Ω</b> (ohm): unidade de resistência; calor se mede em joules (<b>J</b>)')),
    ('o que o enunciado dá', p('bateria 1: <b>16 V</b> e <b>1,5 Ω</b><br>bateria 2: <b>4 V</b> e <b>3 Ω</b><br>'
                              'água: <b>100 g</b>, subir <b>6 °C</b><br>calor específico: <b>c = 4 200 J/(kg · °C)</b><br>'
                              'R regulado para a <b>maior potência</b><br><br>quer: o tempo, <b>Δt</b>', 23)),
    ('uma bateria real', desenho(70, pilha(90, 30), traco(90, 8, 90, 26), traco(90, 8, 150, 8), zigue(150, 8, 250, 8),
                                 rotulo(48, 36, '10 V'), rotulo(200, 34, '2 Ω por dentro'))
     + p('ela empurra com <b>E</b> volts, mas tem um resistor <b>r</b> por dentro<br>'
         '<b>I</b> é a corrente (em ampères, A); um resistor gasta <b>r × I</b> volts<br>'
         'se saem 3 A de uma bateria de 10 V e 2 Ω:')
     + contas(('gasta por dentro', [('r × I', '2 × 3 = 6 V')]), ('sai nas pontas', [('V', '10 − 6 = 4 V')]))),
    ('duas valem uma', p('as duas juntas se comportam como <b>uma bateria só</b>,<br>com um <b>E</b> e um <b>r</b>. '
                         'Dois testes descobrem os dois:', 23)
     + p('<b>teste 1</b>, nada ligado nas pontas: não sai corrente,<br>nada se gasta por dentro, e a ponta mostra o <b>E</b>', 22)
     + p('<br><b>teste 2</b>, um fio sem resistência nas pontas:<br>só o <b>r</b> segura a corrente', 22)),
    ('teste 1: a corrente que roda', svg('30 0 180 130', circuito(180), seta(100, 64, 160, 64, VERMELHO), rotulo(126, 57, 'I roda'), estilo='max-width:150px')
     + p('a de 16 V empurra a corrente contra a de 4 V<br><b>em fila</b>: um depois do outro, no mesmo caminho (somam)', 18)
     + contas(('sobra', [('V<sub>sobra</sub>', '16 − 4 = 12 V')]),
              ('em fila', [('r<sub>volta</sub>', '1,5 + 3 = 4,5 Ω')]),
              ('corrente', [('I', f'{fr(12, "4,5")} = {fr("12 × 10", "4,5 × 10")}'),
                            ('I', f'{fr(120, 45)} = {fr("120 ÷ 15", "45 ÷ 15")} = {fr(8, 3)} A')]))),
    ('teste 1: o E das duas juntas', p('a bateria de 16 V gasta <b>r × I</b> por dentro<br>1,5 é 1 + metade: 1 × 8 = 8 e metade de 8 = 4<br>então 1,5 × 8 = 8 + 4 = 12', 18)
     + contas(('gasta', [('r × I', f'1,5 × {fr(8, 3)}'), ('r × I', f'{fr("1,5 × 8", 3)} = {fr("8 + 4", 3)} = {fr(12, 3)}'),
                         ('r × I', '<b>4 V</b>, pois 3 × 4 = 12')]),
              ('nas pontas', [('E', '16 − 4'), ('E', '<b>12 V</b>')]),
              ('conferindo na outra', [('E', f'4 + 3 × {fr(8, 3)} = 4 + 8 = 12 ✓')]))
     + p('na de 4 V a corrente entra ao contrário: o gasto soma', 19)),
    ('teste 2: um fio nas pontas', p('com o fio, as pontas ficam com <b>0 V</b>:<br>cada bateria gasta tudo no próprio r (r × I = E)', 18)
     + contas(('bateria 1', [('1,5 × I₁', '16'), ('I₁', f'{fr(16, "1,5")} = {fr("16 × 10", "1,5 × 10")}'),
                             ('I₁', f'{fr(160, 15)} = {fr("160 ÷ 5", "15 ÷ 5")} = {fr(32, 3)} A')]),
              ('bateria 2', [('3 × I₂', '4'), ('I₂', f'{fr(4, 3)} A')]),
              ('os dois no fio', [('I<sub>fio</sub>', f'{fr(32, 3)} + {fr(4, 3)} = {fr(36, 3)}'),
                                   ('I<sub>fio</sub>', '<b>12 A</b>, pois 3 × 12 = 36')]))),
    ('o r das duas juntas', desenho(70, pilha(100, 30), traco(100, 8, 100, 26), traco(100, 8, 150, 8), zigue(150, 8, 250, 8),
                                    rotulo(58, 36, '12 V'), rotulo(200, 34, 'r = ?'))
     + p('a bateria única, com o fio, dá os mesmos <b>12 A</b>')
     + contas(('no fio', [('r × I<sub>fio</sub>', 'E'), ('r × 12', '12')]),
              ('÷ 12 nos dois lados', [(f'{fr("r × " + risca(12), risca(12))}', fr(12, 12)), ('r', '<b>1 Ω</b>')]))
     + p('agora o circuito é: <b>12 V</b>, <b>1 Ω</b> por dentro, e o R')),
    ('a potência no resistor', p('cada ampère leva <b>V</b> joules por segundo ao resistor:')
     + eq(('P', 'potência (J por segundo)'), '=', ('V', 'tensão no R'), '×', ('I', 'corrente'))
     + p('a tensão no R é o que sobra depois do 1 Ω de dentro:')
     + contas(('se saem 2 A', [('gasto', '1 × 2 = 2 V'), ('V', '12 − 2 = 10 V')]),
              ('com qualquer I', [('V', '12 − 1 × I'), ('P', '(12 − I) × I')]))),
    ('o topo do morro', desenho(135, '<path d="M60 112 Q195 -70 330 112" fill="none" stroke="#333" stroke-width="2.5"/>',
                                traco(40, 112, 350, 112, CINZA), traco(195, 21, 195, 112, VERMELHO),
                                rotulo(60, 130, 'I = 0'), rotulo(195, 130, 'I = 6'), rotulo(330, 130, 'I = 12'),
                                rotulo(195, 14, 'maior P'))
     + p('<b>P</b> é zero em dois casos:<br><b>I = 0</b> (não passa nada) e <b>12 − I = 0</b>, ou seja, I = 12<br>'
         'o morro é igual dos dois lados: o topo fica no meio')
     + contas(('meio', [('I', f'{fr("0 + 12", 2)} = {fr(12, 2)}'), ('I', '<b>6 A</b>, pois 2 × 6 = 12')]))),
    ('a maior potência', contas(('tensão no R', [('V', '12 − 1 × 6'), ('V', '<b>6 V</b>')]),
                                ('potência', [('P', '6 × 6'), ('P', '<b>36 W</b>')]),
                                ('o R que faz isso', [('R × I', 'V'), ('R × 6', '6'), ('R', '<b>1 Ω</b>, igual ao r')]))
     + p('<b>W</b> (watt) é 1 joule por segundo:<br>o resistor solta <b>36 J a cada segundo</b>')),
    ('o calor que a água pede', p('c = 4 200 quer dizer:')
     + desenho(70, quadro(60, 10, 80, 50, cor=AMARELO), rotulo(100, 40, '1 kg'), seta(150, 35, 200, 35),
               rotulo(280, 40, '+1 °C pede 4 200 J'))
     + eq(('Q', 'calor (J)'), '=', ('m', 'massa (kg)'), '×', ('c', 'calor específico'), '×', ('Δθ', 'quanto esquenta'))
     + p('o c usa kg, então troque: 1 000 g = 1 kg')
     + contas(('massa', [('m', f'{fr(100, 1000)} = {fr("100 ÷ 100", "1000 ÷ 100")} = {fr(1, 10)} kg')]))),
    ('quanto calor', eq(('Q', 'calor'), '=', (fr(1, 10), 'kg'), '×', ('4 200', 'c'), '×', ('6', '°C'))
     + contas(('um décimo', [('Q', f'{fr("4 200", 10)} × 6'), ('Q', '420 × 6, pois 10 × 420 = 4 200'),
                             ('Q', '<b>2 520 J</b>')]))),
    ('a resposta', p('36 J em 1 s, 72 J em 2 s: tempo × potência = calor')
     + contas(('o tempo', [('36 × Δt', '2 520')]),
              ('÷ 36 nos dois lados', [(fr(f'{risca(36)} × Δt', risca(36)), fr('2 520', 36)),
                           ('Δt', '<b>70 s</b>, pois 36 × 7 = 252')]),
              ('tira-prova', [('36 × 70', '2 520 ✓')]))
     + p('<b>alternativa D</b>', 25)),
]
B1 = [('O que a questão dá', 3), ('A bateria por dentro', 2), ('Teste 1: nada ligado', 2), ('Teste 2: um fio', 2),
      ('A maior potência', 3), ('A água e o tempo', 3)]


# ================ 2. protoboard ================
def placa(sem=(), extra=''):
    """Cada barra é uma linha da placa."""
    ys = {1: 14, 2: 62, 5: 106, 4: 134, 3: 180}
    s = ''
    for n, y in ys.items():
        x1, x2 = {5: (240, 330), 4: (50, 150)}.get(n, (40, 350))
        s += traco(x1, y, x2, y, w=6) + rotulo(x1 - 24, y + 5, f'linha {n}', 14)

    def res(nome, x, a, b):
        return zigue(x, ys[a], x, ys[b]) + rotulo(x + 24, (ys[a] + ys[b]) / 2 + 5, nome, 15)

    s += (res('R1', 70, 1, 2) + res('R5', 100, 2, 4) + res('R6', 100, 4, 3) + zigue(185, ys[2], 185, ys[3])
          + rotulo(166, 126, 'R2', 15))
    if 'R3' not in sem:
        s += res('R3', 260, 2, 5)
    if 'R4' not in sem:
        s += ('<path d="M305 62 L305 84 Q325 104 345 84 L345 62" fill="none" stroke="#333" stroke-width="2.5"/>'
              + rotulo(325, 88, 'R4', 15))
    return desenho(192, s, extra, largura=390)


TABELA_PLACA = ''.join(
    f'<tr><th style="text-align:left;font-weight:400;border:1.5px solid #555;padding:0 6px;white-space:nowrap">Linha {n}</th>'
    f'<td style="text-align:left;border:1.5px solid #555;padding:0 6px">{c}</td></tr>'
    for n, c in [(1, 'fio positivo e uma ponta de R1'),
                 (2, 'outra ponta de R1; uma ponta de R2; uma ponta de R3; as duas pontas de R4; uma ponta de R5'),
                 (3, 'outra ponta de R2; uma ponta de R6; fio negativo'),
                 (4, 'outra ponta de R5; outra ponta de R6'), (5, 'outra ponta de R3')])

q2 = [
    questao_longa('Numa aula de eletrônica, um aluno monta um circuito numa protoboard, placa em que todos os furos de uma mesma '
                  'linha estão ligados entre si por dentro e formam um único ponto do circuito. Os fios de uma fonte contínua de '
                  '18 V ocupam as linhas 1 (positivo) e 3 (negativo), e os seis resistores são encaixados como mostra a tabela. Os '
                  'fios e a fonte são ideais, e nenhum outro fio ou peça toca a placa.'
                  f'<table style="border-collapse:collapse;margin:5px 0;line-height:1.2">{TABELA_PLACA}</table>'
                  'R1 = 0,10 kΩ; R2 = 300 Ω; R3 = 0,15 kΩ; R4 = 0,47 kΩ; R5 = 60 Ω; R6 = 90 Ω.<br>'
                  'Qual é, em miliampères (mA), a corrente que passa pelo resistor R6?',
                  ['17,9 mA', '30 mA', '45 mA', '90 mA', '60 mA'], 16),
    ('o desenho', placa(extra=rotulo(210, 38, 'fonte de 18 V nas linhas 1 e 3', 15))
     + p('cada barra é uma linha: <b>um ponto só</b> do circuito<br>quer: a corrente em <b>R6</b>', 23)),
    ('tudo na mesma unidade', p('<b>Ω</b> (ohm) mede resistência; <b>k</b> é mil: 1 kΩ = 1 000 Ω')
     + contas(('em Ω', [('R1', '0,10 × 1 000 = <b>100 Ω</b>'), ('R3', '0,15 × 1 000 = <b>150 Ω</b>'),
                        ('R4', '0,47 × 1 000 = <b>470 Ω</b>')]),
              ('já em Ω', [('R2', '<b>300 Ω</b>'), ('R5', '<b>60 Ω</b>'), ('R6', '<b>90 Ω</b>')]),
              ('a fonte', [('V', '<b>18 V</b>')]))
     + p('na resposta: 1 A = 1 000 mA')),
    ('R4: as duas pontas juntas', placa(sem=('R3',), extra=rotulo(325, 48, 'curto', 18))
     + p('as duas pontas de R4 estão na <b>linha 2</b>:<br>é o mesmo ponto, não há diferença de tensão entre elas<br>'
         'sem tensão, <b>não passa corrente</b>: R4 sai (curto)', 22)),
    ('R3: ponta solta', placa(sem=('R4',), extra=rotulo(300, 129, 'fim: nada mais', 16))
     + p('a outra ponta de R3 vai à <b>linha 5</b>, onde não há mais nada<br>a corrente não tem para onde seguir<br>'
         '<b>não passa corrente</b>: R3 sai (aberto)', 22)),
    ('R5 e R6: em fila', desenho(60, zigue(50, 20, 170, 20), zigue(170, 20, 290, 20), bola(170, 20), rotulo(110, 50, 'R5 = 60 Ω'),
                                 rotulo(230, 50, 'R6 = 90 Ω'), seta(300, 20, 350, 20, VERMELHO))
     + p('na linha 4 só há os dois: o que passa por um passa pelo outro<br>se passar <b>1 A</b>, cada um gasta (V = R × I):')
     + contas(('com 1 A', [('V5', '60 × 1 = 60 V'), ('V6', '90 × 1 = 90 V'), ('V', '60 + 90 = 150 V')]),
              ('o ramo', [('R<sub>ramo</sub>', f'{fr("V", "I")} = {fr(150, 1)} = <b>150 Ω</b>')]))
     + p('<b>V</b> é tensão (volts), <b>I</b> é corrente (ampères)', 19)),
    ('dois caminhos lado a lado', desenho(100, traco(100, 12, 290, 12, w=5), traco(100, 88, 290, 88, w=5),
                                          zigue(140, 12, 140, 88), zigue(250, 12, 250, 88), rotulo(92, 55, 'R2: 300'),
                                          rotulo(312, 55, 'ramo: 150'), largura=300)
     + p('invente <b>300 V</b> entre as barras, só para testar:<br>300 divide certo por 300 e por 150 (I = V ÷ R)', 19)
     + contas(('por R2', [('I₂', f'{fr(300, 300)} = 1 A, pois 300 × 1 = 300')]),
              ('pelo ramo', [('I<sub>ramo</sub>', f'{fr(300, 150)} = 2 A, pois 150 × 2 = 300')]),
              ('os dois juntos', [('I', '1 + 2 = 3 A'), ('R<sub>par</sub>', f'{fr(300, 3)} = <b>100 Ω</b>, pois 3 × 100 = 300')]))),
    ('o circuito que sobrou', desenho(80, bola(40, 40), zigue(40, 40, 190, 40), zigue(190, 40, 340, 40), bola(190, 40), bola(340, 40),
                                      rotulo(115, 22, 'R1 = 100 Ω'), rotulo(265, 22, 'par = 100 Ω'), rotulo(45, 70, 'linha 1'),
                                      rotulo(190, 70, 'linha 2'), rotulo(335, 70, 'linha 3'))
     + p('R1 e o par estão em fila: as resistências somam')
     + contas(('tudo', [('R<sub>total</sub>', '100 + 100'), ('R<sub>total</sub>', '<b>200 Ω</b>')]))),
    ('a corrente da fonte', eq(('I', 'corrente total'), '=', (fr('V', 'R<sub>total</sub>'), 'tensão sobre resistência'))
     + contas(('total', [('I', fr(18, 200)), ('I', f'{fr("18 ÷ 2", "200 ÷ 2")} = {fr(9, 100)}'),
                         ('I', '<b>0,09 A</b>')]))
     + p('÷ 100 anda a vírgula 2 casas: 9,0 vira 0,90 e depois 0,09', 19)),
    ('a tensão no par', contas(('linhas 2 e 3', [('V<sub>par</sub>', 'R<sub>par</sub> × I'), ('V<sub>par</sub>', '100 × 0,09'),
                                                 ('V<sub>par</sub>', f'{fr("100 × 9", 100)} = <b>9 V</b>')]),
                               ('tira-prova', [('V1 + V<sub>par</sub>', '9 + 9 = 18 V ✓')]))
     + p('R1 também é 100 Ω com 0,09 A: gasta 9 V<br>o ramo de R5 e R6 recebe os <b>9 V</b> inteiros')),
    ('a corrente em R6', p('R6 está no ramo de <b>150 Ω</b>, com <b>9 V</b>')
     + contas(('no ramo', [('I6', fr(9, 150)), ('I6', f'{fr("9 ÷ 3", "150 ÷ 3")} = {fr(3, 50)}'),
                           ('I6', f'{fr("3 × 2", "50 × 2")} = {fr(6, 100)}'), ('I6', '<b>0,06 A</b>')]),
              ('em mA', [('I6', '0,06 × 1 000'), ('I6', '<b>60 mA</b>')]))),
    ('a resposta', contas(('R2 leva', [('I₂', f'{fr(9, 300)} = {fr("9 ÷ 3", "300 ÷ 3")} = {fr(3, 100)}'),
                                      ('I₂', '0,03 A = 30 mA')]),
                          ('tira-prova', [('I₂ + I6', '30 + 60 = 90 mA ✓')]))
     + p('90 mA é a corrente da fonte (0,09 × 1 000)<br><br>em R6 passam <b>60 mA</b>: <b>alternativa E</b>', 24)),
]
B2 = [('O que a questão dá', 3), ('Quem não conduz', 2), ('Juntar resistores', 3), ('Corrente e tensão', 3), ('R6', 1)]

# ================ 3. cubo de resistores ================
V = {'P': (120, 165), 'a': (230, 165), 'c': (120, 60), 'e': (230, 60),
     'b': (170, 125), 'd': (280, 125), 'f': (170, 20), 'Q': (280, 20)}
SAI = [('P', 'a'), ('P', 'b'), ('P', 'c')]
MEIOS = [('a', 'd'), ('a', 'e'), ('b', 'd'), ('b', 'f'), ('c', 'e'), ('c', 'f')]
CHEGA = [('d', 'Q'), ('e', 'Q'), ('f', 'Q')]


def cubo_r(c1='#333', c2='#333', c3='#333'):
    s = ''.join(traco(*V[i], *V[j], cor, 3.5) for lista, cor in ((SAI, c1), (MEIOS, c2), (CHEGA, c3)) for i, j in lista)
    s += ''.join(bola(*xy) for xy in V.values())
    return s + rotulo(102, 180, 'P', 22) + rotulo(298, 20, 'Q', 22)


N1 = [(120, 20), (120, 85), (120, 150)]
N2 = [(270, 20), (270, 85), (270, 150)]
LIGA = [(0, 0), (0, 1), (1, 0), (1, 2), (2, 1), (2, 2)]


def esticado(etapa, r1='', r2='', r3=''):
    """O mesmo cubo aberto: P, 3 cantos, 3 cantos, Q."""
    def cor(n):
        return VERMELHO if etapa == n else CINZA
    s = ''.join(traco(30, 85, *n, cor(1), 3) for n in N1)
    s += ''.join(traco(*N1[i], *N2[j], cor(2), 3) for i, j in LIGA)
    s += ''.join(traco(*n, 360, 85, cor(3), 3) for n in N2)
    s += ''.join(bola(*n) for n in N1 + N2 + [(30, 85), (360, 85)])
    return desenho(185, s, rotulo(16, 90, 'P', 20), rotulo(376, 90, 'Q', 20), rotulo(60, 178, r1), rotulo(195, 178, r2),
                   rotulo(330, 178, r3))


q3 = [
    questao('Doze resistores iguais, de 12 Ω cada um, formam as arestas de um cubo (as 12 quinas, onde duas faces se encontram). '
            'Uma bateria é ligada a dois vértices (cantos) opostos, P e Q, as pontas de uma diagonal do cubo (a reta que cruza o '
            'cubo de um canto ao canto mais longe). A resistência equivalente entre P e Q, em ohms, é:',
            ['10', '4', '6', '8', '12']),
    ('o desenho', desenho(190, cubo_r()) + p('cada traço do cubo é um resistor de <b>12 Ω</b> (ohms)<br>'
                                            'a bateria liga os cantos <b>P</b> e <b>Q</b>', 23)),
    ('o que o enunciado dá', p('<b>12</b> resistores de <b>12 Ω</b><br><br>quer: a <b>resistência equivalente</b>, R<sub>eq</sub>:<br>'
                              'um resistor só que, no lugar do cubo,<br>deixa passar a mesma corrente<br>', 23)
     + eq(('R<sub>eq</sub>', 'resistência equivalente'), '=', (fr('V', 'I'), 'tensão sobre corrente'))
     + p('<b>V</b>: tensão de P até Q &nbsp; <b>I</b>: corrente total que entra em P')),
    ('saindo de P', esticado(1, '2 A em cada')
     + p('o mesmo cubo, esticado. <b>I = 6 A</b> é um número inventado, para testar:<br>divide certo por 3 e por 6 (com outro, V ÷ I dá igual)<br>'
         'os 3 caminhos que saem de P são iguais: nenhum é preferido')
     + contas(('cada um dos 3', [('I₁', f'{fr(6, 3)} = 2 A, pois 3 × 2 = 6')]))),
    ('no meio', esticado(2, '2 A', '1 A em cada')
     + p('em cada canto chegam <b>2 A</b> e há <b>2 saídas</b> iguais<br>(são 3 cantos × 2 saídas = 6 arestas)')
     + contas(('cada saída', [('I₂', f'{fr(2, 2)} = 1 A, pois 2 × 1 = 2')]))),
    ('chegando em Q', esticado(3, '2 A', '1 A', '2 A em cada')
     + p('em cada um destes cantos chegam <b>2 fios de 1 A</b><br>e só há 1 saída, para Q: o que chega tem que sair')
     + contas(('cada um dos 3', [('I₃', '1 + 1 = 2 A')]), ('em Q', [('I', '2 + 2 + 2 = 6 A ✓')]))),
    ('um caminho de P até Q', desenho(70, zigue(30, 25, 140, 25), zigue(140, 25, 250, 25), zigue(250, 25, 360, 25), bola(30, 25),
                                      bola(140, 25), bola(250, 25), bola(360, 25), rotulo(20, 55, 'P'), rotulo(370, 55, 'Q'),
                                      rotulo(85, 55, '2 A'), rotulo(195, 55, '1 A'), rotulo(305, 55, '2 A'))
     + p('de P a Q você passa por <b>3 arestas</b>, uma de cada etapa<br>cada uma gasta tensão: <b>V = R × I</b>')
     + contas(('1ª aresta', [('V₁', '12 × 2 = 24 V')]), ('do meio', [('V₂', '12 × 1 = 12 V')]),
              ('última', [('V₃', '12 × 2 = 24 V')]))),
    ('a tensão de P até Q', p('os gastos em fila somam:')
     + eq(('V', 'de P até Q'), '=', ('V₁', '1ª'), '+', ('V₂', 'meio'), '+', ('V₃', 'última'))
     + contas(('com os números', [('V', '24 + 12 + 24'), ('V', '<b>60 V</b>')]))
     + p('qualquer outro caminho de 3 arestas dá os mesmos 60 V')),
    ('a resposta', eq(('R<sub>eq</sub>', 'equivalente'), '=', (fr('V', 'I'), 'letras'), '=', (fr(60, 6), 'números'))
     + eq(('R<sub>eq</sub>', 'equivalente'), '=', ('10 Ω', 'pois 6 × 10 = 60'))
     + p('<b>alternativa A</b>', 26)),
]
B3 = [('O que a questão dá', 3), ('A corrente se divide', 3), ('As tensões', 2), ('A resposta', 1)]


# ================ 4. sonar ================
def lago(r_obl='', r_fundo='', r_card='', r_dif='?', largura=320):
    return desenho(
        190,
        traco(20, 20, 370, 20, AZUL), traco(20, 168, 370, 168, w=5), quadro(70, 6, 40, 14, cor=AMARELO),
        rotulo(140, 14, 'barco', 14), traco(90, 20, 90, 168), traco(90, 20, 250, 118, VERMELHO),
        traco(250, 20, 250, 118, CINZA), traco(90, 118, 250, 118, CINZA), bola(250, 118, 9, AZUL),
        rotulo(296, 116, 'cardume', 15), rotulo(170, 134, '270 m', 15), rotulo(196, 66, r_obl, 16),
        rotulo(52, 100, r_fundo, 16), rotulo(288, 72, r_card, 16), traco(330, 118, 330, 168, VERMELHO),
        rotulo(356, 148, r_dif, 18), rotulo(195, 186, 'fundo', 14), largura=largura)


def termometros():
    def um(x, nome, frio, quente):
        return (quadro(x, 14, 16, 90) + bola(x + 8, 112, 12, VERMELHO) + rotulo(x + 44, 24, quente, 16)
                + rotulo(x + 44, 100, frio, 16) + rotulo(x + 8, 142, nome, 16))
    return desenho(148, um(90, '°C', '0', '100'), um(240, '°F', '32', '212'), rotulo(195, 24, 'água ferve', 14),
                   rotulo(195, 100, 'água congela', 14), largura=330)


q4 = [
    questao_longa('Uma equipe de biólogos estuda um lago profundo e precisa saber a que distância, na vertical, um cardume está do '
                  'fundo, para decidir até onde descer as redes. Do barco, parado na superfície, o sonar emite um pulso de '
                  'ultrassom (som agudo demais para o ouvido humano) em todas as direções e mede o tempo até cada eco. O pulso '
                  'volta de dois pontos. O primeiro eco vem do cardume, que um segundo sonar, que mede para o lado, localiza a '
                  '270 m do barco, na horizontal, e chega 0,6 s depois da emissão. O segundo vem do fundo do lago, exatamente '
                  'abaixo do barco, e chega 0,8 s depois da emissão. A velocidade do som na água depende da temperatura. O '
                  'termômetro do barco, que marca em graus Fahrenheit, indica 68 °F na água do lago, e o manual do sonar traz '
                  'esta tabela, de valores aproximados:'
                  '<table style="border-collapse:collapse;margin:4px auto;line-height:1.15">'
                  + ''.join(f'<tr><td style="border:1.5px solid #555;padding:0 14px">{a}</td>'
                            f'<td style="border:1.5px solid #555;padding:0 14px">{b}</td></tr>'
                            for a, b in [('10 °C:', '1 450 m/s'), ('20 °C:', '1 500 m/s'), ('30 °C:', '1 550 m/s')])
                  + '</table>O cardume, o barco e o fundo estão no mesmo plano vertical. A distância vertical, em metros, entre o '
                    'cardume e o fundo do lago é:', ['150', '330', '360', '240', '960'], 16),
    ('o desenho', lago(largura=430) + p('<b>eco</b>: o som bate e volta<br>o eco do fundo vem de baixo; o do cardume vem <b>inclinado</b><br>'
                             'quer: o pedaço <b>?</b>, do cardume até o fundo', 22)),
    ('o que o enunciado dá', p('eco do cardume: <b>0,6 s</b> (cardume a <b>270 m</b> de lado)<br>eco do fundo: <b>0,8 s</b><br>'
                              'água a <b>68 °F</b><br>a tabela das velocidades, em <b>°C</b><br><br>quer: <b>d</b>', 23)
     + eq(('d', 'cardume até o fundo'), '=', ('ΔS<sub>f</sub>', 'fundura do fundo'), '−', ('h', 'fundura do cardume'))),
    ('de °F para °C', termometros()
     + contas(('do gelo à fervura', [('em °C', '100 − 0 = 100 graus'), ('em °F', '212 − 32 = 180 graus'),
                                     (fr('°F', '°C'), f'{fr(180, 100)} = {fr("180 ÷ 20", "100 ÷ 20")} = {fr(9, 5)}')]))
     + p('cada 9 graus °F valem 5 graus °C, contando a partir do gelo', 19)),
    ('a velocidade do som', contas(('acima do gelo', [('em °F', '68 − 32 = 36')]),
                                   ('em grupos de 9', [('grupos', f'{fr(36, 9)} = 4, pois 9 × 4 = 36')]),
                                   ('cada grupo, 5 °C', [('°C', '4 × 5 = <b>20 °C</b>')]))
     + p('na tabela, a linha de 20 °C:', 23)
     + eq(('v', 'velocidade do som'), '=', ('1 500 m/s', '1 500 m a cada 1 s'))),
    ('o eco vai e volta', desenho(90, quadro(40, 6, 40, 14, cor=AMARELO), traco(20, 78, 370, 78, w=5), seta(52, 24, 52, 74, VERMELHO),
                                  seta(70, 74, 70, 24, AZUL), rotulo(110, 54, 'vai'), rotulo(30, 54, ''), rotulo(150, 54, 'e volta'))
     + p('em 1 s o som anda 1 500 m; em 2 s, 1 500 × 2<br>o <b>Δt</b> (tempo medido) é o da <b>ida e volta</b>')
     + eq(('ΔS<sub>total</sub>', 'caminho do som'), '=', ('v', 'velocidade'), '×', ('Δt', 'tempo'))
     + p('o ponto fica na <b>metade</b> desse caminho,<br>porque a ida e a volta têm o mesmo tamanho')),
    ('o fundo', lago(r_fundo='600 m', largura=290)
     + contas(('ida e volta', [('ΔS<sub>total</sub>', '1 500 × 0,8'), ('ΔS<sub>total</sub>', f'{fr("1 500 × 8", 10)} = {fr("12 000", 10)}'),
                               ('ΔS<sub>total</sub>', '1 200 m, pois 10 × 1 200 = 12 000')]),
              ('só a ida', [('ΔS<sub>f</sub>', f'{fr("1 200", 2)} = <b>600 m</b>, pois 2 × 600 = 1 200')]))),
    ('o caminho até o cardume', lago(r_obl='450 m', r_fundo='600 m', largura=270)
     + contas(('ida e volta', [('ΔS<sub>total</sub>', '1 500 × 0,6'), ('ΔS<sub>total</sub>', f'{fr("1 500 × 6", 10)} = {fr("9 000", 10)}'),
                               ('ΔS<sub>total</sub>', '900 m, pois 10 × 900 = 9 000')]),
              ('só a ida', [('ΔS<sub>c</sub>', f'{fr(900, 2)} = <b>450 m</b>, pois 2 × 450 = 900')]))
     + p('450 m é inclinado: ainda não é a fundura', 17)),
    ('o triângulo, 90 vezes menor', desenho(115, '<path d="M60 10 L60 90 L180 90 Z" fill="none" stroke="#333" stroke-width="2.5"/>',
                                            rotulo(35, 55, 'h'), rotulo(120, 108, '270'), rotulo(142, 42, '450'),
                                            '<path d="M260 30 L260 90 L350 90 Z" fill="none" stroke="#333" stroke-width="2.5"/>',
                                            rotulo(242, 66, 'x'), rotulo(305, 108, '3'), rotulo(320, 52, '5'))
     + p('270 e 450: ÷ 10 dá 27 e 45; os dois ainda dividem por 9<br>10 × 9 = <b>90</b>', 18)
     + contas(('÷ 90 nos lados', [('de lado', f'{fr(270, 90)} = 3, pois 90 × 3 = 270'),
                                  ('inclinado', f'{fr(450, 90)} = 5, pois 90 × 5 = 450')]))
     + p('o formato é o mesmo; <b>x</b> é a fundura h dividida por 90')),
    ('a fundura do cardume', p('triângulo de canto reto (Pitágoras):<br><b>HIP</b> é o lado inclinado, <b>CAT</b> os outros dois;<br>'
                              '<b>²</b> é o número vezes ele mesmo', 20)
     + contas(('Pitágoras', [('HIP²', 'CAT² + CAT²'), ('5²', '3² + x²'), ('25', '9 + x²')]),
              ('− 9 nos dois lados', [('25 − 9', f'{risca(9)} + x² − {risca(9)}'), ('x²', '16'), ('x', '4, pois 4 × 4 = 16')]),
              ('tamanho real', [('h', '4 × 90 = <b>360 m</b>')]))),
    ('a resposta', lago(r_obl='450 m', r_fundo='600 m', r_card='360 m', r_dif='d', largura=290)
     + eq(('d', 'cardume até o fundo'), '=', ('600', 'fundo'), '−', ('360', 'cardume'))
     + eq(('d', 'cardume até o fundo'), '=', ('240 m', 'alternativa D'))),
]
B4 = [('O que a questão dá', 3), ('A temperatura', 2), ('Os ecos', 3), ('O cardume', 2), ('A resposta', 1)]

# ================ 5. sirene ================
FMAX, FMIN, FE = 'f<sub>máx</sub>', 'f<sub>mín</sub>', 'f<sub>e</sub>'


def mesa(extra=''):
    return desenho(170, '<circle cx="100" cy="88" r="62" fill="none" stroke="#999" stroke-width="2.5"/>', bola(100, 88),
                   traco(100, 88, 100, 26), rotulo(124, 62, '1,7 m', 15), bola(100, 26, 9, VERMELHO),
                   seta(110, 26, 172, 26, VERMELHO), bola(100, 150, 9, AZUL), seta(90, 150, 30, 150, AZUL),
                   quadro(340, 76, 24, 24, cor=AMARELO), rotulo(352, 120, 'microfone', 15), rotulo(235, 30, 'vem: 420 Hz', 16),
                   rotulo(190, 156, 'vai: 380 Hz', 16), extra)


def ondas(x0, x1, n, y=40):
    passo = (x1 - x0) / n
    return ''.join(traco(x0 + passo * i, y - 12, x0 + passo * i, y + 12, AZUL) for i in range(n + 1))


q5 = [
    questao_longa('Sobre uma mesa horizontal e lisa, uma pequena sirene de 0,8 kg está presa à ponta de um fio ideal de 1,7 m, cuja '
                  'outra ponta é fixa no centro da mesa. A sirene gira em círculo com velocidade de módulo constante e emite um som '
                  'de frequência fe, que ninguém mediu. Um microfone parado, no plano da mesa e muito mais longe do que o raio do '
                  'círculo, registra, ao longo de várias voltas, uma frequência máxima de 420 Hz e uma mínima de 380 Hz. Não há '
                  'vento e o som se propaga a 340 m/s. A tração no fio, em newtons, é:', ['8', '123', '272', '603', '136'], 20),
    ('a mesa vista de cima', mesa()
     + p('a sirene gira presa ao fio; o microfone está bem longe<br>ela <b>vem</b> para ele: som mais agudo (máximo)<br>'
         'ela <b>vai embora</b>: som mais grave (mínimo)', 22)),
    ('o que o enunciado dá', p(f'massa: <b>m = 0,8 kg</b><br>fio (o raio): <b>r = 1,7 m</b><br><b>{FMAX} = 420 Hz</b> e '
                              f'<b>{FMIN} = 380 Hz</b><br><b>Hz</b> (hertz): ondas por segundo<br>som: <b>340 m/s</b><br>'
                              f'<b>{FE}</b>, a frequência que a sirene solta: não se sabe<br><br>'
                              'quer: a <b>tração T</b>, a força com que o fio puxa,<br>em newtons (<b>N</b>)', 23)),
    ('um caso: sirene chegando', p('imagine 10 ondas por segundo e a sirene a <b>40 m/s</b>')
     + desenho(80, bola(68, 40, 9, VERMELHO), ondas(80, 340, 10), rotulo(60, 74, 'andou 40 m', 15),
               rotulo(330, 74, 'frente: 340 m', 15))
     + p('em 1 s a 1ª onda andou 340 m e a sirene 40 m atrás dela:<br>as 10 ondas ficam espremidas no que sobra')
     + contas(('espaço', [('sobra', '340 − 40 = 300 m')]),
              ('cada onda', [('λ', f'{fr(300, 10)} = 30 m, pois 10 × 30 = 300')]),
              ('no microfone', [(FMAX, f'{fr(340, 30)} ≈ 11,3 Hz, pois 30 × 11,3 = 339')]))
     + p('<b>λ</b> (lâmbda): tamanho de 1 onda; <b>≈</b>: cerca de', 19)),
    ('a mesma conta com letras', p('<b>v</b>: velocidade da sirene &nbsp; <b>λ</b>: tamanho de 1 onda')
     + eq(('λ', 'tamanho da onda'), '=', (fr('340 − v', FE), 'espaço sobre ondas'))
     + contas(('no microfone', [(FMAX, fr(340, 'λ'))]),
              ('dividir: vira a fração', [(FMAX, f'340 × {fr(FE, "340 − v")}'), (FMAX, fr(f'340 × {FE}', '340 − v'))]))),
    ('e indo embora', desenho(80, bola(50, 40, 9, VERMELHO), ondas(66, 340, 7), rotulo(70, 74, 'andou v para trás', 15),
                              rotulo(340, 74, 'frente: 340', 15))
     + p('agora a sirene foge para o lado contrário da onda:<br>as ondas se esticam por <b>340 + v</b> metros')
     + eq((FMIN, 'indo embora'), '=', (fr(f'340 × {FE}', '340 + v'), 'a fórmula'))
     + p('o microfone longe só sente isso por inteiro quando<br>a velocidade aponta para ele ou para o lado oposto')),
    ('o que as duas têm em comum', p('na máxima, × (340 − v) nos dois lados')
     + eq(('420 × (340 − v)', 'lado de cá'), '=',
          (fr(f'340 × {FE} × {risca("(340 − v)")}', risca('340 − v')), 'lado de lá'))
     + contas(('máxima', [('420 × (340 − v)', f'340 × {FE}')]), ('mínima (× (340 + v))', [('380 × (340 + v)', f'340 × {FE}')]))
     + p(f'o lado direito é igual: iguale, e o <b>{FE}</b> some')),
    ('números menores', contas(('as duas iguais', [('420 × (340 − v)', '380 × (340 + v)')]),
            ('÷ 20 nos dois lados', [(f'{fr("420 ÷ 20", 1)} × (340 − v)', f'{fr("380 ÷ 20", 1)} × (340 + v)'),
                                     ('21 × (340 − v)', '19 × (340 + v)')]))
     + p('porque 20 × 21 = 420 e 20 × 19 = 380', 22)
     + contas(('cada um lá dentro', [('21 × 340 − 21v', '19 × 340 + 19v'), ('7 140 − 21v', '6 460 + 19v')]))
     + p('21 × 340 = 6 800 + 340 = 7 140 &nbsp; 19 × 340 = 6 800 − 340 = 6 460', 18)
     + p('<b>21v</b> quer dizer 21 × v', 20)),
    ('achando a velocidade', p('somar 21v apaga o − 21v: o v fica de um lado só', 18)
     + contas(('antes', [('7 140 − 21v', '6 460 + 19v')]),
                                    ('+ 21v nos dois lados', [(f'7 140 {risca("− 21v + 21v")}', '6 460 + 19v + 21v'),
                                                              ('7 140', '6 460 + 40v')]),
                                    ('− 6 460 nos dois lados', [('7 140 − 6 460', f'{risca("6 460")} + 40v − {risca("6 460")}'),
                                                                ('680', '40v')]),
                                    ('÷ 40 nos dois lados', [(fr(680, 40), fr(f'{risca(40)}v', risca(40))),
                                                             ('v', '<b>17 m/s</b>, pois 40 × 17 = 680')]))),
    ('por que o fio puxa', desenho(130, '<path d="M60 120 Q75 20 195 20" fill="none" stroke="#999" stroke-width="2.5"/>',
                                   bola(60, 120, 9, VERMELHO), seta(60, 108, 60, 40, VERMELHO), rotulo(30, 60, 'v'),
                                   bola(195, 20, 9, VERMELHO), seta(207, 20, 275, 20, VERMELHO), rotulo(260, 44, 'v'),
                                   rotulo(250, 100, 'a seta v virou:', 17), rotulo(250, 120, 'o fio puxou para dentro', 17))
     + p('dobrando v: há o dobro de seta para virar,<br>na metade do tempo: 2 × 2 = 4 vezes (<b>v × v</b>)<br>'
         'a 6 m/s, raio 1 m (volta de uns 6 m): vira tudo em 1 s<br>raio 2 m (uns 12 m): o mesmo em 2 s, metade da força (<b>÷ r</b>)<br>'
         'mais massa, mais força', 18)
     + eq(('T', 'tração (N)'), '=', ('m', 'massa'), '×', (fr('v × v', 'r'), 'o quanto vira'))),
    ('a tração', eq(('T', 'tração'), '=', ('0,8', 'kg'), '×', (fr('17 × 17', '1,7'), 'v × v sobre r'))
     + contas(('primeiro', [(fr(17, '1,7'), f'{fr("17 × 10", "1,7 × 10")} = {fr(170, 17)}'),
                            (fr(17, '1,7'), '10, pois 17 × 10 = 170')]),
              ('depois', [('T', '0,8 × 17 × 10'), ('T', '8 × 17, pois 0,8 × 10 = 8'), ('T', '<b>136 N</b>')]))),
    ('a resposta', p('tira-prova com v = 17 m/s:')
     + contas(('chegando', [('420 × 323', '126 000 + 9 660'), ('420 × 323', '135 660')]),
              ('indo', [('380 × 357', '114 000 + 21 660'), ('380 × 357', '135 660 ✓')]))
     + p('323 é 340 − 17 e 357 é 340 + 17<br><br>a tração é <b>136 N</b>: <b>alternativa E</b>', 24)),
]
B5 = [('O que a questão dá', 3), ('Por que o som muda', 3), ('Achar a velocidade', 3), ('A tração', 3)]

AULAS = [
    ('fis-ita-ele-00b', 'Amostra no papel: duas baterias e a água', q1, B1),
    ('fis-ita-ele-00c', 'Amostra no papel: a protoboard', q2, B2),
    ('fis-ita-ele-00d', 'Amostra no papel: o cubo de resistores', q3, B3),
    ('fis-ita-ond-00a', 'Amostra no papel: os dois ecos do lago', q4, B4),
    ('fis-ita-ond-00b', 'Amostra no papel: a sirene que gira', q5, B5),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
