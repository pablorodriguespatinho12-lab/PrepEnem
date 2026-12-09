# Leva 08 de aulas em blocos: tubo com água, corda com dois sons, violão no traste, eco do trem e banho a gás.
# Receita: docs/nivel-acima/padrao-aprovado.md. Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-08.py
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


VERMELHO = '#c0392b'
CINZA = '#999999'
AZUL = '#bcd9f5'


def circulo(x, y, r, cor=AMARELO):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2.5"/>'


def curva(d, cor='#333', w=2.5):
    return f'<path d="{d}" style="fill:none" stroke="{cor}" stroke-width="{w}"/>'


def cota(x1, y, x2, nome, cor='#333'):
    """Medida deitada: seta de ponta dupla com o nome em cima."""
    meio = (x1 + x2) / 2
    return seta(meio, y, x1, y, cor, 2) + seta(meio, y, x2, y, cor, 2) + rotulo(meio, y - 6, nome, 16)


def ondas(x, y, n, largura, alt=16):
    """n ondas inteiras, cada uma com a largura dada."""
    d = f'M{x} {y}'
    for k in range(n):
        a = x + k * largura
        d += (f' Q{a + largura / 4} {y - 2 * alt} {a + largura / 2} {y}'
              f' Q{a + 3 * largura / 4} {y + 2 * alt} {a + largura} {y}')
    return curva(d)


def barrigas(x, y, n, comp, alt=17):
    """Corda presa nas duas pontas, com n barrigas."""
    w = comp / n
    partes = ''
    for k in range(n):
        a = x + k * w
        partes += curva(f'M{a} {y} Q{a + w / 2} {y - 2 * alt} {a + w} {y}')
        partes += curva(f'M{a} {y} Q{a + w / 2} {y + 2 * alt} {a + w} {y}')
    return partes + circulo(x, y, 4, '#333') + circulo(x + comp, y, 4, '#333')


def longa(texto, alternativas, tabela=(), depois='', tam=17):
    """1º quadro de enunciado comprido: letra menor, tabela desenhada como tabela."""
    letras = ' &nbsp; &nbsp; '.join(f'{l}) {v}' for l, v in zip('ABCDE', alternativas))
    corpo = f'<div style="font-size:{tam}px;line-height:1.3;text-align:left">{texto}</div>'
    if tabela:
        celula = 'border:1.5px solid #333;padding:0 12px;text-align:left'
        linhas = ''.join(f'<tr><td style="{celula}">{a}</td><td style="{celula}">{b}</td></tr>' for a, b in tabela)
        corpo += f'<table style="margin:6px auto;border-collapse:collapse;font-size:{tam}px;line-height:1.3">{linhas}</table>'
    if depois:
        corpo += f'<div style="font-size:{tam}px;line-height:1.3;text-align:left">{depois}</div>'
    return ('a questão', corpo + f'<div style="font-size:19px;margin-top:8px">{letras}</div>')


def onda_por_segundo():
    return (desenho(66, ondas(60, 30, 3, 90), cota(60, 62, 150, '2 m'), rotulo(356, 34, '1 s'))
            + 'exemplo: em 1 segundo saem <b>3</b> ondas de <b>2 m</b> cada')


# ================ 1. tubo com água ================
def tubo(x, y, ar, alto=118, larg=44):
    """Tubo aberto em cima, com água embaixo da coluna de ar."""
    return (quadro(x, y + ar, larg, alto - ar, cor=AZUL) + traco(x, y, x, y + alto)
            + traco(x + larg, y, x + larg, y + alto) + traco(x, y + alto, x + larg, y + alto))


def diapasao(x, y):
    return curva(f'M{x - 9} {y - 26} L{x - 9} {y - 8} Q{x} {y + 2} {x + 9} {y - 8} L{x + 9} {y - 26}') + traco(x, y - 3, x, y + 7)


def medida_em_pe(x, y1, y2, nome):
    meio = (y1 + y2) / 2
    return seta(x, meio, x, y1, w=2) + seta(x, meio, x, y2, w=2) + rotulo(x + 34, meio + 5, nome, 16)


def envelope():
    """O vai e vem do ar: largo em cima (fora da boca), fechado em λ/4 e em 3λ/4."""
    pontos_a, pontos_b = [], []
    for k in range(0, 31):
        y = 14 + 150 * k / 30
        meia = 24 * abs(math.cos(math.pi * (y - 14) / 100))
        pontos_a.append(f'{round(150 - meia, 1)} {round(y, 1)}')
        pontos_b.append(f'{round(150 + meia, 1)} {round(y, 1)}')
    return curva('M' + ' L'.join(pontos_a), VERMELHO) + curva('M' + ' L'.join(pontos_b), VERMELHO)


L1, L2 = 'L<sub>1</sub>', 'L<sub>2</sub>'
MEIA = fr('λ', 2)

tubo_aula = [
    longa('Num laboratório, um tubo de vidro vertical, aberto no alto, está ligado por uma mangueira a um reservatório de '
          'água, de modo que o nível da água dentro do tubo pode ser subido ou descido. A coluna de ar entre a boca do tubo '
          'e a água funciona como um tubo sonoro fechado embaixo. Um diapasão de 500 Hz vibra sobre a boca. Baixando devagar '
          'o nível, o som reforça em duas posições seguidas, sem outra entre elas. A tabela dá o comprimento da coluna de '
          'ar, medido da boca até a água:', ['15', '−18', '−7', '4', '9'],
          [('1ª ressonância', '16,0 cm'), ('2ª ressonância', '50,0 cm')],
          'O ponto onde o ar vibra mais fica um pouco fora da boca do tubo, por uma folga que ninguém mediu. O som se '
          'propaga no ar com velocidade vel = 331 + 0,6 · tem, em m/s, sendo tem a temperatura do ar em °C. A temperatura '
          'do ar no tubo, em °C, é:', tam=16),
    ('o desenho', desenho(172, diapasao(122, 28), tubo(100, 36, 36), medida_em_pe(156, 36, 72, '16 cm'),
                          diapasao(262, 28), tubo(240, 36, 112), medida_em_pe(296, 36, 148, '50 cm'),
                          rotulo(122, 171, '1ª vez'), rotulo(262, 171, '2ª vez'))
     + '<b>diapasão</b>: peça de metal que toca sempre a mesma nota<br><b>ressonância</b>: o som sai bem mais forte<br>'
       'em azul, a água; em cima dela, a coluna de ar'),
    ('o que o enunciado dá', 'diapasão: <b>f = 500 Hz</b> (500 vibrações por segundo)<br>'
                             f'colunas de ar: <b>{L1} = 16 cm</b> e <b>{L2} = 50 cm</b><br>'
                             'velocidade do som: <b>v = 331 + 0,6 × T</b><br>(o enunciado escreve vel, tem e ·, que é vezes)<br><br>'
                             'quer: <b>T</b>, a temperatura do ar, em <b>°C</b> (graus)'),
    ('o que é o comprimento de onda', desenho(90, ondas(75, 45, 2, 120, 22), cota(75, 86, 195, 'λ'),
                                              cota(195, 16, 255, 'meia'))
     + '<b>λ</b> (lê-se "lambda"): o tamanho de 1 onda inteira<br>meia onda é a metade dela: ' + MEIA),
    ('onde o som reforça', desenho(180, envelope(), traco(120, 24, 120, 176), traco(180, 24, 180, 176),
                                   traco(120, 64, 180, 64, '#3b7dd8', 4), traco(120, 164, 180, 164, '#3b7dd8', 4),
                                   rotulo(228, 19, 'vibra mais'), rotulo(250, 69, 'água na 1ª vez'),
                                   rotulo(250, 169, 'água na 2ª vez'), medida_em_pe(60, 64, 164, 'meia'), medida_em_pe(60, 14, 64, '1 quarto'))
     + 'na água o ar fica <b>parado</b>; o desenho vermelho mostra o vai e vem<br>'
       'ele só para de <b>meia em meia onda</b>: é aí que a água precisa estar'),
    ('a folga, num exemplo', 'exemplo inventado: λ = 40 cm e folga de 2 cm<br>'
                             'a água para o ar a 1 quarto e a 3 quartos de onda do ponto que vibra mais'
     + contas(('1 quarto', [(fr('λ', 4), f'{fr("40 ÷ 4", "4 ÷ 4")} = 10')]),
              ('coluna medida', [(L1, '10 − 2 = 8'), (L2, '3 × 10 − 2 = 28')]),
              ('a diferença', [(f'{L2} − {L1}', '28 − 8 = <b>20</b>')]))
     + '20 é a metade de 40: a folga sumiu'),
    ('a folga some', '<b>e</b> é a folga, que ninguém mediu'
     + contas(('o que vale', [(f'{L2} + e', '3 quartos de λ'), (f'{L1} + e', '1 quarto de λ')]),
              ('uma menos a outra', [(f'{L2} + {risca("e")} − {L1} − {risca("e")}', '2 quartos de λ')]),
              ('', [(f'{L2} − {L1}', f'<b>{MEIA}</b>')]))),
    ('o comprimento de onda', eq((f'{L2} − {L1}', 'diferença'), '=', (MEIA, 'meia onda'))
     + contas(('com números', [('50 − 16', MEIA), ('34', MEIA)]),
              ('× 2 nos dois lados', [('34 × 2', f'{fr("λ", risca(2))} × {risca(2)}'), ('λ', '<b>68 cm</b>')]))),
    ('de onde vem a velocidade', onda_por_segundo()
     + contas(('em 1 segundo', [('caminho', '3 × 2 = 6 m'), ('v', '6 m/s')]))
     + eq(('v', 'velocidade'), '=', ('λ', 'tamanho da onda'), '×', ('f', 'ondas por segundo'))),
    ('o λ em metros', 'a fórmula da temperatura usa <b>m/s</b>, então o λ vai para metros<br>1 m tem 100 cm'
     + contas(('em metros', [('λ', fr(68, 100)), ('λ', '<b>0,68 m</b>')]))
     + 'dividir por 100: a vírgula anda 2 casas (68 vira 0,68)'),
    ('a velocidade do som', eq(('v', 'velocidade'), '=', ('0,68', 'λ'), '×', ('500', 'f'))
     + contas(('0,68 é 68 de 100', [('v', fr('68 × 500', 100))]),
              ('68 × 500', [('68 × 5', '300 + 40 = 340'), ('68 × 500', '34 000')]),
              ('', [('v', f'{fr("34 000 ÷ 100", "100 ÷ 100")} = <b>340 m/s</b>')]))),
    ('a fórmula da temperatura', eq(('v', 'velocidade'), '=', ('331', 'o som a 0 °C'), '+', ('0,6 × T', 'o que o calor soma'))
     + 'exemplo: com T = 10 graus'
     + contas(('exemplo', [('0,6 × 10', '6'), ('v', '331 + 6 = 337 m/s')]))
     + 'cada grau soma 0,6 m/s'),
    ('pôr a velocidade achada', contas(('troca o v', [('340', '331 + 0,6 × T')]),
                                       ('− 331 nos dois lados', [('340 − 331', f'{risca(331)} + 0,6 × T − {risca(331)}'),
                                                                 ('9', '0,6 × T')]))
     + 'o calor somou <b>9 m/s</b>'),
    ('deixando o T sozinho', contas(('', [('9', '0,6 × T')]),
                                    ('÷ 0,6 nos dois lados', [(fr(9, '0,6'), f'{fr(risca("0,6") + " × T", risca("0,6"))}')]),
                                    ('× 10 tira a vírgula', [('0,6 × 10', '6'), ('T', f'{fr("9 × 10", "0,6 × 10")} = {fr(90, 6)}')]),
                                    ('6 vezes quanto dá 90?', [('6 × 15', '60 + 30 = 90')]),
                                    ('', [('T', f'{fr("90 ÷ 6", "6 ÷ 6")} = <b>15 °C</b>')]))),
    ('a resposta', 'conferindo com T = 15'
     + contas(('o que o calor soma', [('0,6 × 15', f'{fr("6 × 15", 10)} = {fr(90, 10)}'),
                                      ('0,6 × 15', f'{fr("90 ÷ 10", "10 ÷ 10")} = 9')]),
              ('velocidade', [('v', '331 + 9 = 340 m/s ✓')]))
     + 'a temperatura é <b>15 °C</b><br><b>alternativa A</b>'),
]
BLOCOS_TUBO = [('O que a questão dá', 3), ('A onda no tubo', 3), ('A folga some', 2), ('A velocidade', 3),
               ('A temperatura', 3), ('A resposta', 1)]


# ================ 2. corda com dois sons ================
F1 = 'f<sub>1</sub>'


def pedacos(y, n, cor, nome):
    return ''.join(quadro(20 + 22 * i, y, 22, 24, cor=cor) for i in range(n)) + rotulo(345, y + 18, nome, 17)


def tabela_k():
    celula = 'border:1.5px solid #333;padding:4px 6px;font-size:21px'
    ks = ''.join(f'<td style="{celula}"><b>{k}</b></td>' for k in range(1, 8))
    contas_ = ''.join(f'<td style="{celula}">{fr(140, k)}</td>' for k in range(1, 8))
    valores = ''.join(f'<td style="{celula}">{v}</td>' for v in ('140', '70', '≈ 46,7', '35', '28', '≈ 23,3', '20'))
    porque = ''.join(f'<td style="{celula};font-size:16px">{v}</td>' for v in
                     ('1 × 140', '2 × 70', '3 × 46<br>sobram 2', '4 × 35', '5 × 28', '6 × 23<br>sobram 2', '7 × 20'))
    linha_ = lambda nome, c: f'<tr><td style="{celula};font-size:17px">{nome}</td>{c}</tr>'
    return ('<table style="margin:10px auto;border-collapse:collapse">'
            + linha_('k', ks) + linha_(F1, contas_) + linha_(F1 + ' dá', valores) + linha_('porque', porque) + '</table>')


corda = [
    longa('Uma corda de violão de 0,9 m, presa nas duas pontas, vibra num modo estacionário de 420 Hz e, com a mesma '
          'tensão, num modo de 700 Hz. Não se sabe quais são esses modos, nem se há outros entre eles. A frequência '
          'fundamental dessa corda é audível, isto é, de pelo menos 20 Hz, e não precisa ser um número inteiro de hertz. '
          'A tensão da corda, e portanto a velocidade das ondas nela, é desconhecida. Quantos valores diferentes essa '
          'velocidade pode ter?', ['1', '7', '5', '12', '140'], tam=20),
    ('o desenho', desenho(150, barrigas(50, 25, 1, 270), barrigas(50, 75, 2, 270), barrigas(50, 125, 3, 270),
                          rotulo(358, 30, 'modo 1'), rotulo(358, 80, 'modo 2'), rotulo(358, 130, 'modo 3'))
     + 'a mesma corda pode tremer com 1, 2, 3... <b>barrigas</b><br>cada jeito é um <b>modo</b>, com o seu som<br>'
       'o modo de 1 barriga é a <b>fundamental</b>'),
    ('o que o enunciado dá', 'corda: <b>L = 0,9 m</b><br>dois modos: <b>420 Hz</b> e <b>700 Hz</b><br>'
                             '(<b>Hz</b>: vibrações por segundo)<br>'
                             f'fundamental <b>{F1} ≥ 20 Hz</b> (≥ é "maior ou igual")<br>'
                             f'{F1} pode ter vírgula<br><br>quer: quantos valores a velocidade <b>v</b> pode ter'),
    ('de onde vem a velocidade', onda_por_segundo()
     + contas(('em 1 segundo', [('caminho', '3 × 2 = 6 m'), ('v', '6 m/s')]))
     + eq(('v', 'velocidade'), '=', ('λ', 'tamanho da onda'), '×', ('f', 'frequência'))
     + '<b>λ</b> se lê "lambda"'),
    ('o tamanho da onda na corda', desenho(100, barrigas(60, 35, 1, 270, 22), cota(60, 88, 330, '0,9 m'))
     + '1 barriga é <b>meia onda</b>: a onda inteira é o dobro'
     + contas(('modo 1', [('λ', '2 × 0,9 = 1,8 m'), ('v', f'1,8 × {F1}')]))
     + f'exemplo inventado: se {F1} fosse 100 Hz'
     + contas(('exemplo', [('v', '1,8 × 100 = 180 m/s')]))),
    ('o modo de 2 barrigas', desenho(66, barrigas(60, 33, 2, 270, 22))
     + 'agora 2 barrigas formam 1 onda: λ = 0,9 m<br>a corda é a mesma, a velocidade continua 180'
     + contas(('quantas vibrações?', [('0,9 × 200', f'{fr("9 × 200", 10)} = {fr(1800, 10)}'),
                                      ('0,9 × 200', f'{fr("1800 ÷ 10", "10 ÷ 10")} = 180 ✓')]))
     + '200 é <b>2 vezes</b> 100: onda com metade do tamanho,<br>o dobro de ondas para andar os mesmos 180 m<br>'
       f'modo de n barrigas: <b>n × {F1}</b>'),
    ('os dois sons em letras', '<b>m</b> e <b>n</b>: as barrigas de cada modo, que ninguém contou'
     + eq(('420', 'um som'), '=', ('m', 'barrigas'), '×', (F1, 'fundamental'))
     + eq(('700', 'outro som'), '=', ('n', 'barrigas'), '×', (F1, 'fundamental'))
     + f'os dois sons são feitos de <b>pedaços inteiros</b> de {F1}<br>(inteiro: 1, 2, 3... pedaços, sem quebrar)'),
    ('um som menos o outro', f'exemplo com {F1} = 100: 700 = 7 × 100 e 400 = 4 × 100<br>7 pedaços menos 4 pedaços sobram 3'
     + desenho(98, pedacos(4, 7, AMARELO, '700'), pedacos(36, 4, 'none', '400'),
               ''.join(quadro(108 + 22 * i, 68, 22, 24, cor=AZUL) for i in range(3)), rotulo(345, 86, '300', 17))
     + 'com os sons da questão'
     + contas(('sobra', [('700 − 420', '<b>280</b>')]))
     + f'então 280 também é feito de pedaços inteiros de {F1}'),
    ('tirando de novo', 'o mesmo vale para 420 menos 280'
     + desenho(70, quadro(30, 8, 330, 24), rotulo(195, 26, '420'), quadro(30, 40, 220, 24, cor=AMARELO),
               rotulo(140, 58, '280'), quadro(250, 40, 110, 24, cor=AZUL), rotulo(305, 58, '140'))
     + contas(('sobra', [('420 − 280', '<b>140</b>')]))
     + f'140 é feito de <b>k</b> pedaços de {F1} (k = 1, 2, 3...)'
     + eq(('140', 'o que sobrou'), '=', ('k', 'quantos pedaços'), '×', (F1, 'fundamental'))),
    ('a fundamental', contas(('', [('140', f'k × {F1}')]),
                             ('÷ k nos dois lados', [(fr(140, 'k'), fr(f'{risca("k")} × {F1}', risca('k'))),
                                                     (F1, f'<b>{fr(140, "k")}</b>')]))
     + 'todo k serve para os dois sons? 420 tem 3 vezes o 140 e 700 tem 5 vezes'
     + contas(('conferindo', [('420', f'3 × 140 = 3 × k × {F1}'), ('700', f'5 × 140 = 5 × k × {F1}')]))
     + '3 × k e 5 × k são inteiros: serve'),
    ('o limite de 20 Hz', eq((fr(140, 'k'), F1), '≥', ('20', 'o mínimo'))
     + contas(('× k nos dois lados', [(f'{fr(140, risca("k"))} × {risca("k")}', '≥ 20 × k'), ('140', '≥ 20 × k')]),
              ('÷ 20 nos dois lados', [(fr(140, 20), f'≥ {fr(risca(20) + " × k", risca(20))}'),
                                       (fr('140 ÷ 20', '20 ÷ 20'), '≥ k'), ('7', '≥ k')]))
     .replace('<td>=</td>', '<td></td>')
     + 'k vai no máximo até <b>7</b>'),
    ('a lista', tabela_k()
     + f'sobram 2 de 3: {fr(2, 3)} ≈ 0,7 &nbsp; sobram 2 de 6: {fr(2, 6)} ≈ 0,3 &nbsp; (≈: mais ou menos)'
     + f'<br>k = 8: 8 × 17 = 136, sobram 4 (meio 8)<br>{F1} = {fr(140, 8)} = 17,5: menor que 20, fora'),
    ('uma velocidade para cada', eq(('v', 'velocidade'), '=', ('1,8', 'λ do modo 1'), '×', (F1, 'fundamental'))
     + contas(('k = 1', [('18 × 140', '1800 + 720 = 2520'), ('v', f'1,8 × 140 = {fr("18 × 140", 10)}'), ('v', f'{fr("2520 ÷ 10", "10 ÷ 10")} = 252 m/s')]),
              ('k = 7', [('v', f'1,8 × 20 = {fr("18 × 20", 10)}'), ('v', f'{fr("360 ÷ 10", "10 ÷ 10")} = 36 m/s')]))),
    ('a resposta', f'7 valores de k, 7 valores de {F1}, <b>7 velocidades</b><br>({F1} diferente dá v diferente)<br><br>'
                   '700 − 420 = 280 só seria a fundamental se os modos fossem vizinhos,<br>e o enunciado não diz isso<br>'
                   '(280 nem cabe um número inteiro de vezes em 420)<br><br><b>alternativa B</b>'),
]
BLOCOS_CORDA = [('O que a questão dá', 3), ('Os modos da corda', 3), ('Os dois sons', 3), ('Quais fundamentais', 3),
                ('A resposta', 2)]


# ================ 3. violão no traste ================
def violao(y, dedo=None):
    partes = traco(40, y, 350, y, CINZA, 2) + quadro(34, y - 14, 8, 28, cor='#333') + quadro(348, y - 14, 8, 28, cor='#333')
    ini = dedo or 40
    meio = (ini + 350) / 2
    partes += curva(f'M{ini} {y} Q{meio} {y - 34} 350 {y}') + curva(f'M{ini} {y} Q{meio} {y + 34} 350 {y}')
    if dedo:
        partes += traco(dedo, y - 4, dedo, y + 16, '#333', 4) + circulo(dedo, y - 12, 9)
    return partes


V2 = 'L<sub>2</sub>'

violao_aula = [
    longa('Uma corda de violão tem 65 cm de comprimento entre os dois apoios e, solta, vibra a 220 Hz. Ao apertar a corda '
          'contra um traste, o violonista encurta a parte que vibra, e a nota sobe para 330 Hz. A tensão da corda não muda, '
          'então a velocidade da onda nela continua a mesma. O comprimento da parte da corda que vibra com o dedo no traste '
          'é de', ['97,5 cm', '21,7 cm', '43,3 cm', '32,5 cm', '65 cm'], tam=21),
    ('o desenho', desenho(160, violao(35), rotulo(195, 72, 'solta: 65 cm, 220 Hz'), violao(112, 143),
                          rotulo(143, 142, 'dedo no traste'), cota(143, 155, 350, ''), rotulo(300, 150, '?'))
     + '<b>traste</b>: filete de metal no braço do violão<br>com o dedo ali, só um pedaço da corda treme'),
    ('o que o enunciado dá', 'corda solta: <b>L<sub>1</sub> = 65 cm</b> e <b>f<sub>1</sub> = 220 Hz</b><br>'
                             'com o dedo: <b>f<sub>2</sub> = 330 Hz</b><br>(<b>Hz</b>: vibrações por segundo)<br>'
                             'a velocidade <b>v</b> da onda é a mesma nos dois casos<br><br>'
                             f'quer: <b>{V2}</b>, o pedaço que vibra com o dedo'),
    ('de onde vem a velocidade', onda_por_segundo()
     + contas(('em 1 segundo', [('caminho', '3 × 2 = 6 m'), ('v', '6 m/s')]))
     + eq(('v', 'velocidade'), '=', ('λ', 'tamanho da onda'), '×', ('f', 'frequência'))
     + '<b>λ</b> se lê "lambda"'),
    ('o tamanho da onda na corda', desenho(92, barrigas(60, 30, 1, 135, 16), curva('M195 30 Q262 -2 330 30', CINZA),
                                           curva('M195 30 Q262 62 330 30', CINZA), cota(60, 68, 195, 'corda: L'),
                                           cota(60, 90, 330, ''), rotulo(262, 82, 'onda inteira: λ'))
     + 'a corda mostra <b>meia onda</b>; falta a outra metade, igual<br>solta: 65 + 65 = 130 cm, o dobro'
     + eq(('λ', 'onda inteira'), '=', ('2 × L', 'duas metades'))
     + eq(('v', 'velocidade'), '=', ('2 × L', 'λ'), '×', ('f', 'frequência'))),
    ('a velocidade na corda solta', eq(('v', 'velocidade'), '=', (f'2 × L<sub>1</sub>', 'onda'), '×', ('f<sub>1</sub>', 'frequência'))
     + contas(('com números', [('v', '2 × 65 × 220'), ('v', '130 × 220')]),
              ('130 × 220', [('130 × 200', '26 000'), ('130 × 20', '2 600'), ('v', '26 000 + 2 600'), ('v', '<b>28 600 cm/s</b>')]))
     + 'fica em cm porque a resposta é em cm'),
    ('a mesma velocidade com o dedo', eq(('v', 'a mesma'), '=', (f'2 × {V2}', 'onda nova'), '×', ('f<sub>2</sub>', 'nota nova'))
     + contas(('com números', [('28 600', f'2 × {V2} × 330'), ('28 600', f'660 × {V2}')]))
     + f'2 × 330 = 660; só falta o <b>{V2}</b>'),
    (f'deixando o {V2} sozinho', contas(('', [('28 600', f'660 × {V2}')]),
                                        ('÷ 660 nos dois lados', [(fr('28 600', 660), fr(f'{risca(660)} × {V2}', risca(660))),
                                                                  (V2, f'<b>{fr("28 600", 660)}</b>')]))),
    ('fazendo a divisão', 'os dois números têm o <b>220</b> dentro'
     + contas(('porque', [('220 × 130', '28 600'), ('220 × 3', '660')]),
              ('', [(V2, f'{fr("28 600 ÷ 220", "660 ÷ 220")} = {fr(130, 3)}')]),
              ('130 por 3', [('3 × 43', '129, sobra 1'), ('3 × 0,3', '0,9, quase 1'), (fr(1, 3), '≈ 0,3'), (V2, '≈ <b>43,3 cm</b>')]))
     + '≈ é "mais ou menos"'),
    ('a resposta', 'nota mais aguda, pedaço <b>menor</b>: 43,3 é menor que 65 ✓<br>'
                   '97,5 cm seria maior que a corda inteira<br><br>'
                   '21,7 é o pedaço que fica parado'
     + contas(('parado', [('65 − 43,3', '21,7 cm')]))
     + f'o que vibra é <b>{V2} ≈ 43,3 cm</b><br><b>alternativa C</b>'),
]
BLOCOS_VIOLAO = [('O que a questão dá', 3), ('De onde vem a fórmula', 2), ('Solta e apertada', 2),
                 ('Achar o pedaço', 2), ('A resposta', 1)]


# ================ 4. eco do trem ================
def trem(x, y, cor=AMARELO):
    return quadro(x, y, 46, 22, cor=cor) + circulo(x + 11, y + 26, 5, '#333') + circulo(x + 35, y + 26, 5, '#333')


def paredao(x=345, y=4, alto=110):
    return quadro(x, y, 22, alto, cor=CINZA)


SS, ST, DT = 'ΔS<sub>s</sub>', 'ΔS<sub>t</sub>', 'ΔT'

eco = [
    longa('Um trem anda em linha reta a 20 m/s na direção de um paredão de rocha. Num certo instante, o maquinista toca o '
          'apito e, 2 s depois, ouve o eco vindo do paredão. O som anda 340 m/s no ar. No instante em que apitou, o trem '
          'estava a que distância do paredão?', ['340 m', '680 m', '320 m', '720 m', '360 m'], tam=21),
    ('o desenho', desenho(150, paredao(alto=140), trem(30, 40), trem(100, 98, 'none'), seta(78, 20, 343, 20, VERMELHO),
                          rotulo(200, 14, 'o som vai'), seta(343, 66, 150, 105, VERMELHO), rotulo(240, 72, 'o eco volta'),
                          rotulo(53, 84, 'apitou aqui'), rotulo(123, 142, 'ouviu aqui'))
     + '<b>eco</b>: o som bate no paredão e volta<br>enquanto o som vai e volta, o trem chega mais perto'),
    ('o que o enunciado dá', 'trem: <b>20 m/s</b> (20 metros em cada segundo)<br>som: <b>340 m/s</b><br>'
                             'do apito até ouvir o eco: <b>ΔT = 2 s</b><br><br>'
                             'quer: <b>D</b>, a distância até o paredão <b>na hora do apito</b>'),
    ('quanto se anda', '<b>VM</b>: velocidade; <b>ΔS</b>: caminho andado; <b>ΔT</b>: tempo que passou'
     + eq(('VM', 'velocidade'), '=', (fr('ΔS', DT), 'caminho sobre tempo'))
     + contas((f'× {DT} nos dois lados', [(f'VM × {DT}', f'{fr("ΔS", risca(DT))} × {risca(DT)}'), ('ΔS', f'<b>VM × {DT}</b>')]))
     + 'é como andar 20 m em cada um dos 2 segundos'),
    ('o trem e o som em 2 s', '<b>t</b> pequeno é do trem, <b>s</b> pequeno é do som'
     + contas(('trem', [(ST, '20 × 2'), (ST, '<b>40 m</b>')]),
              ('som', [(SS, '340 × 2'), (SS, '<b>680 m</b>')]))),
    ('o caminho do som', 'exemplo inventado: paredão a 500 m (o 40 m do trem é o da questão)'
     + desenho(118, paredao(alto=100), trem(20, 6, 'none'), trem(66, 62, 'none'), seta(43, 46, 343, 46, VERMELHO),
               rotulo(220, 40, 'vai: 500'), seta(343, 100, 89, 100, VERMELHO), rotulo(220, 94, 'volta: 500 − 40 = 460'))
     + 'o som volta menos, porque o trem veio ao encontro dele'
     + contas(('em letras', [('vai', 'D'), ('volta', f'D − {ST}'), (SS, f'D + D − {ST}')]))),
    ('somando o trem', contas(('som', [(SS, f'D + D − {ST}')]),
                              (f'+ {ST} nos dois lados', [(f'{SS} + {ST}', f'D + D − {risca(ST)} + {risca(ST)}'),
                                                          (f'{SS} + {ST}', '<b>2 × D</b>')]))
     + desenho(86, quadro(30, 6, 297, 24, cor=AMARELO), rotulo(178, 24, 'som'), quadro(327, 6, 36, 24, cor=AZUL),
               rotulo(345, 24, 'trem'), quadro(30, 46, 166, 24), rotulo(113, 64, 'D'), quadro(196, 46, 167, 24),
               rotulo(280, 64, 'D'))
     + 'o que falta no som é o que o trem andou'),
    ('achando o D', eq((f'{SS} + {ST}', 'som e trem'), '=', ('2 × D', 'duas distâncias'))
     + contas(('com números', [('680 + 40', '2 × D'), ('720', '2 × D')]),
              ('÷ 2 nos dois lados', [(fr(720, 2), fr(f'{risca(2)} × D', risca(2))),
                                      ('D', f'{fr("720 ÷ 2", "2 ÷ 2")} = <b>360 m</b>')]))
     + 'porque 2 × 360 = 720'),
    ('a resposta', 'conferindo com D = 360'
     + contas(('o som', [('vai', '360 m'), ('volta', '360 − 40 = 320 m'), (SS, '360 + 320 = 680 m ✓')]))
     + 'com o trem parado, ida e volta seriam iguais:'
     + contas(('parado', [('D', f'{fr(680, 2)} = {fr("680 ÷ 2", "2 ÷ 2")} = 340 m')]))
     + 'na hora do apito: <b>360 m</b><br><b>alternativa E</b>'),
]
BLOCOS_ECO = [('O que a questão dá', 3), ('Quanto cada um anda', 2), ('Juntar os caminhos', 3), ('A resposta', 1)]


# ================ 5. banho a gás ================
MQ, MF, QU, EG, MG = 'm<sub>q</sub>', 'm<sub>f</sub>', 'Q', 'E', 'm<sub>g</sub>'


def banheira(y=60):
    return curva(f'M120 {y} L135 {y + 50} L255 {y + 50} L270 {y}', '#333', 4)


banho = [
    longa('Uma família com crianças pequenas dá dois banhos por dia numa banheira de 50 L, sempre com a água a 40 °C. A '
          'água da rua chega a 20 °C. Um aquecedor a gás, ligado à torneira de água quente, esquenta a água que passa por '
          'ele de 20 °C até 70 °C; depois a família completa a banheira com água fria da torneira, a 20 °C, até acertar os '
          '40 °C do banho. O fabricante informa que 20% da energia do gás se perde pela chaminé; o restante vai para a '
          'água. O gás vem em botijão, e o rótulo e a nota fiscal trazem os dados da tabela abaixo. Considere que 1 L de '
          'água tem massa de 1 kg, que não há troca de calor com a banheira nem com o ar e que o mês tem 30 dias.',
          ['R$ 1,00', 'R$ 38,40', 'R$ 48,00', 'R$ 60,00', 'R$ 150,00'],
          [('Calor específico da água', '4,2 kJ/(kg · °C)'), ('Poder calorífico do gás', '42 MJ/kg'),
           ('Botijão', '13 kg de gás por R$ 104,00')],
          'Qual é, em reais, o custo mensal de gás só com esses banhos?', tam=16),
    ('o desenho', desenho(140, quadro(20, 20, 80, 46, cor=AMARELO), rotulo(60, 48, 'aquecedor'),
                          seta(102, 43, 150, 66, VERMELHO), rotulo(150, 36, 'quente: 70 °C'),
                          seta(345, 30, 245, 66, '#3b7dd8'), rotulo(325, 18, 'fria: 20 °C'),
                          banheira(72), rotulo(195, 104, '50 L a 40 °C'), rotulo(60, 84, 'queima gás'))
     + 'a água quente passa pelo aquecedor<br>a fria vem direto da torneira<br>'
       'o gás só é gasto na parte <b>quente</b>'),
    ('o que o enunciado dá', 'banheira: <b>50 L = 50 kg</b>, 2 banhos por dia, 30 dias<br>'
                             'rua <b>20 °C</b>, aquecedor <b>70 °C</b>, banho <b>40 °C</b><br>'
                             'perde <b>20%</b> do gás (20 de cada 100)<br>'
                             'água: <b>c = 4,2</b> kJ para 1 kg subir 1 grau<br>'
                             'gás: <b>42 MJ</b> em cada 1 kg (kJ e MJ medem energia)<br>'
                             'botijão: <b>13 kg por R$ 104</b><br><br>quer: o <b>custo do gás no mês</b>'),
    ('de onde vem o calor', '1 kg de água, para subir 1 grau, pede 4,2 kJ'
     + desenho(52, quadro(90, 8, 70, 36, cor=AMARELO), rotulo(125, 31, '1 kg'), quadro(165, 8, 70, 36, cor=AMARELO),
               rotulo(200, 31, '1 kg'), rotulo(300, 31, 'sobem 3 graus'))
     + contas(('2 kg, 1 grau', [('Q', '4,2 + 4,2 = 8,4 kJ')]),
              ('2 kg, 3 graus', [('Q', '8,4 + 8,4 + 8,4 = 25,2 kJ')]))
     + eq(('Q', 'calor'), '=', ('m', 'kg de água'), '×', ('c', '4,2'), '×', ('ΔT', 'graus que mudou'))),
    ('na banheira', f'<b>{MQ}</b>: kg de água quente; <b>{MF}</b>: kg de água fria<br>'
                    'exemplo: com 10 kg de quente, a fria seria 50 − 10 = 40 kg'
     + contas(('fria', [(MF, f'50 − {MQ}')]),
              ('graus', [('ΔT da quente', '70 − 40 = 30'), ('ΔT da fria', '40 − 20 = 20')]))
     + 'o calor que a quente solta é o que a fria recebe'
     + eq((f'{MQ} × c × 30', 'a quente solta'), '=', (f'(50 − {MQ}) × c × 20', 'a fria recebe'))),
    ('cortando o c', contas(('', [(f'{MQ} × c × 30', f'(50 − {MQ}) × c × 20')]),
                            ('÷ c nos dois lados', [(f'{MQ} × {risca("c")} × 30', f'(50 − {MQ}) × {risca("c")} × 20'),
                                                    (f'30 × {MQ}', f'20 × (50 − {MQ})')]),
                            ('20 vezes cada um', [(f'30 × {MQ}', f'20 × 50 − 20 × {MQ}'),
                                                  (f'30 × {MQ}', f'1 000 − 20 × {MQ}')]))),
    ('os quilos de água quente', contas((f'+ 20 × {MQ} nos dois lados',
                                         [(f'30 × {MQ} + 20 × {MQ}', f'1 000 {risca(f"− 20 × {MQ}")} {risca(f"+ 20 × {MQ}")}'),
                                          (f'50 × {MQ}', '1 000')]),
                                        ('÷ 50 nos dois lados', [(fr(f'{risca(50)} × {MQ}', risca(50)), fr('1 000', 50)),
                                                                 (MQ, f'{fr("1 000 ÷ 50", "50 ÷ 50")} = <b>20 kg</b>')]))
     + f'somar 20 × {MQ} junta todo {MQ} num lado só<br>'
     + 'conferindo: 30 × 20 = 600 e 20 × (50 − 20) = 20 × 30 = 600 ✓'),
    ('o calor de um banho', 'só esses <b>20 kg</b> passam pelo aquecedor, de 20 °C a 70 °C'
     + eq(('Q', 'calor na água'), '=', ('20', 'kg'), '×', ('4,2', 'c'), '×', ('70 − 20', 'graus'))
     + contas(('20 × 4,2', [('20 × 4', '80'), ('20 × 0,2', '4'), ('20 × 4,2', '80 + 4 = 84')]),
              ('graus', [('70 − 20', '50')]),
              ('', [('84 × 5', '400 + 20 = 420'), ('84 × 50', '420 × 10'), ('Q', '<b>4 200 kJ</b>')]))),
    ('de kJ para MJ', 'o gás está em <b>MJ</b>, então o calor também vai para MJ<br>1 MJ são 1 000 kJ'
     + contas(('em MJ', [('Q', fr('4 200', '1 000')),
                         ('Q', f'{fr("4 200 ÷ 100", "1 000 ÷ 100")} = {fr(42, 10)}'),
                         ('Q', '<b>4,2 MJ</b>')]))
     + '42 dividido por 10: a vírgula anda 1 casa'),
    ('a chaminé', desenho(70, ''.join(quadro(45 + 30 * i, 8, 30, cor=AMARELO if i < 8 else None) for i in range(10)),
                          rotulo(165, 60, '8 vão para a água'), rotulo(315, 60, '2 se perdem'))
     + f'<b>{EG}</b>: toda a energia do gás queimado<br>chega à água 100% − 20% = 80%'
     + contas(('80 de cada 100', [('80%', f'{fr(80, 100)} = {fr("80 ÷ 10", "100 ÷ 10")} = {fr(8, 10)}'), ('80%', '0,8')]))
     + eq(('Q', 'chega à água'), '=', ('0,8', 'a parte boa'), '×', (EG, 'energia do gás'))),
    ('a energia do gás', contas(('com número', [('4,2', f'0,8 × {EG}')]),
                                ('÷ 0,8 nos dois lados', [(fr('4,2', '0,8'), fr(f'{risca("0,8")} × {EG}', risca('0,8')))]),
                                ('× 10 em cima e embaixo', [(EG, f'{fr("4,2 × 10", "0,8 × 10")} = {fr(42, 8)}')]),
                                ('42 por 8', [('8 × 5', '40, sobram 2'),
                                              (fr(2, 8), f'{fr("2 ÷ 2", "8 ÷ 2")} = {fr(1, 4)} = 0,25'),
                                              (EG, '5 + 0,25 = <b>5,25 MJ</b>')]))),
    ('o gás de um banho', f'1 kg de gás dá 42 MJ; <b>{MG}</b>: kg de gás de um banho'
     + contas(('', [(f'42 × {MG}', '5,25')]),
              ('÷ 42 nos dois lados', [(MG, fr('5,25', 42))]),
              ('× 100 em cima e embaixo', [(MG, fr(525, '4 200'))]),
              ('porque', [('525 × 8', '4 000 + 200 = 4 200')]),
              ('', [(MG, f'{fr("525 ÷ 525", "4 200 ÷ 525")} = <b>{fr(1, 8)} kg</b>')]))),
    ('o preço de um banho', contas(('1 kg de gás', [('preço', fr(104, 13)), ('13 × 8', '80 + 24 = 104'),
                                                   ('preço', f'{fr("104 ÷ 13", "13 ÷ 13")} = R$ 8')]),
                                   (f'um banho: {fr(1, 8)} kg', [('banho', f'{fr(1, 8)} × 8 = {fr(8, 8)}'),
                                                                 ('banho', f'{fr("8 ÷ 8", "8 ÷ 8")} = <b>R$ 1</b>')]))),
    ('a resposta', '2 banhos por dia, 30 dias'
     + contas(('no mês', [('banhos', '2 × 30 = 60'), ('custo', '60 × R$ 1 = <b>R$ 60,00</b>')]))
     + 'R$ 1 é o preço de um banho só<br>R$ 150 sairia de passar os 50 L inteiros pelo aquecedor<br><br>'
       '<b>alternativa D</b>'),
]
BLOCOS_BANHO = [('O que a questão dá', 3), ('O calor da água', 2), ('Os litros quentes', 2),
                ('O calor do banho', 2), ('O gás do banho', 3), ('O custo', 2)]

AULAS = [
    ('fis-ita-ond-00c', 'Amostra no papel: o tubo com água', tubo_aula, BLOCOS_TUBO),
    ('fis-ita-ond-00d', 'Amostra no papel: a corda e os dois sons', corda, BLOCOS_CORDA),
    ('fis-ond-02', 'Amostra no papel: o violão no traste', violao_aula, BLOCOS_VIOLAO),
    ('fis-ond-03', 'Amostra no papel: o eco do trem', eco, BLOCOS_ECO),
    ('fis-ita-ter-00a', 'Amostra no papel: o banho a gás', banho, BLOCOS_BANHO),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
