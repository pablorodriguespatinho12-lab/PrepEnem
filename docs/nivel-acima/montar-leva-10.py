# Leva 10 de aulas em blocos: projetor de duas lentes, lente no líquido, fibra óptica, corredor de espelhos e fichas no ladrilho.
# Receita: docs/nivel-acima/padrao-aprovado.md. Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-10.py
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
VERDE = '#bfe3b4'
ROSA = '#f4c2c2'


def circulo(x, y, r, cor=AMARELO):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2.5"/>'


def curva(d, cor='#333', w=2.5, fundo='none'):
    return f'<path d="{d}" style="fill:{fundo}" stroke="{cor}" stroke-width="{w}"/>'


def longa(texto, alternativas, tabela=(), depois='', tam=17):
    """1º quadro de enunciado comprido: letra menor, tabela desenhada como tabela."""
    letras = ' &nbsp; &nbsp; '.join(f'{l}) {v}' for l, v in zip('ABCDE', alternativas))
    corpo = f'<div style="font-size:{tam}px;line-height:1.3;text-align:left">{texto}</div>'
    if tabela:
        celula = 'border:1.5px solid #333;padding:0 12px;text-align:left'
        linhas = ''.join('<tr>' + ''.join(f'<td style="{celula}">{c}</td>' for c in linha) + '</tr>' for linha in tabela)
        corpo += f'<table style="margin:5px auto;border-collapse:collapse;font-size:{tam}px;line-height:1.25">{linhas}</table>'
    if depois:
        corpo += f'<div style="font-size:{tam}px;line-height:1.3;text-align:left">{depois}</div>'
    return ('a questão', corpo + f'<div style="font-size:{tam + 1}px;line-height:1.35;margin-top:8px">{letras}</div>')


def lente(x, y, meia=40, w=9):
    return curva(f'M{x} {y - meia} Q{x + w * 2} {y} {x} {y + meia} Q{x - w * 2} {y} {x} {y - meia} Z', fundo=AZUL)


def em_pe(x, y, h, cor='#333'):
    """Objeto ou imagem: seta em pé (h negativo aponta para baixo)."""
    return seta(x, y, x, y - h, cor, 3)


# ================ 1. projetor de duas lentes ================
q1, p2, q2, h1, g2, Df, D0 = ('q<sub>1</sub>', 'p<sub>2</sub>', 'q<sub>2</sub>', 'h<sub>1</sub>', 'g<sub>2</sub>',
                              'D<sub>f</sub>', 'D<sub>0</sub>')

PROJETOR = desenho(135, traco(10, 70, 380, 70, CINZA, 1.5), em_pe(40, 70, 14), lente(105, 70), lente(245, 70),
                   traco(355, 15, 355, 125, '#333', 5), seta(262, 20, 312, 20, VERMELHO),
                   rotulo(40, 96, 'slide'), rotulo(105, 130, 'lente 1'), rotulo(245, 130, 'lente 2'),
                   rotulo(352, 12, 'parede'), rotulo(288, 42, 'anda', 15))

# caso para a fórmula: f = 10, p = 30, q = 15 (1 cm = 7 px), objeto com 56 px
RAIOS = desenho(150, traco(5, 70, 385, 70, CINZA, 1.5), lente(240, 70, 62),
                em_pe(30, 70, 50), em_pe(345, 70, -25, VERMELHO),
                traco(30, 20, 240, 20), traco(240, 20, 345, 95), traco(30, 20, 345, 95),
                circulo(310, 70, 4, '#333'), rotulo(310, 60, 'F'), rotulo(30, 90, 'objeto'),
                rotulo(352, 116, 'imagem'), rotulo(135, 144, 'p = 30'), rotulo(293, 144, 'q = 15'))

projetor = [
    longa('Na feira de ciências, o professor de Física monta sobre um trilho um projetor de dois estágios. Um slide com '
          '3,6 cm no lado maior, iluminado por uma lâmpada de 150 W e tirado de um carrossel de 24 slides, fica a 6,0 cm '
          'de uma lente convergente de foco 5,0 cm. A 37,5 cm dessa primeira lente há uma segunda lente convergente, de '
          'foco 10,0 cm, e uma parede móvel que ele desloca para acompanhar a imagem final. Para ampliar a imagem, o '
          'professor começa a afastar a segunda lente da primeira, em linha reta pelo trilho, a 0,50 cm/s, mantendo '
          'parados o slide e a primeira lente. Ele quer ver na parede uma imagem nítida do lado maior do slide com 72 cm '
          'de altura.<br>Quantos segundos depois de começar o afastamento isso acontece?',
          ['0 s', '10 s', '6 s', '85 s', '100 s']),
    ('o desenho', PROJETOR + '<b>lente convergente</b>: junta a luz<br>a lente 1 faz uma <b>imagem</b> do slide;<br>'
                             'a lente 2 faz uma imagem <b>dessa imagem</b>, na parede'),
    ('o que o enunciado dá', 'slide: <b>3,6 cm</b>, a <b>6 cm</b> da lente 1<br>foco da lente 1: <b>5 cm</b> · da lente 2: <b>10 cm</b><br>'
                             f'entre as lentes no começo: <b>{D0} = 37,5 cm</b><br>a lente 2 anda <b>0,50 cm/s</b> (a cada segundo)<br>'
                             'imagem final: <b>72 cm</b><br>quer: o tempo <b>ΔT</b> · lâmpada e 24 slides sobram'),
    ('o que a lente faz', RAIOS + '<b>f</b>: distância da lente até o foco <b>F</b><br>raio <b>deitado</b> sai passando pelo foco <b>F</b><br>raio pelo <b>meio</b> da lente segue reto<br>'
                                  'no cruzamento, a imagem · exemplo: <b>f = 10</b>, <b>p = 30</b><br>'
                                  '<b>p</b>: objeto até a lente · <b>q</b>: imagem (deu 15)'),
    ('quantas vezes aumenta', 'no desenho, o raio do meio faz 2 triângulos<br>de mesmo formato, um de cada lado da lente:'
     + eq(('g', 'aumento'), '=', (fr('altura da imagem', 'altura do objeto'), 'quantas vezes'), '=', (fr('q', 'p'), 'distâncias'))
     + contas(('no exemplo (15 e 30)', [('g', f'{fr(15, 30)} = {fr("15 ÷ 15", "30 ÷ 15")} = {fr(1, 2)}')]))
     + '÷ 15 para simplificar: a imagem tem metade da altura'),
    ('a fórmula da lente', 'o raio pelo foco faz outros 2 triângulos, de lados <b>f</b> e <b>q − f</b>'
     + contas(('o mesmo aumento g', [(fr('q', 'p'), fr('q − f', 'f')), (fr('q', 'p'), f'{fr("q", "f")} − {fr("f", "f")} = {fr("q", "f")} − 1')]),
              ('÷ q: tirar q de cima', [(fr(1, 'p'), f'{fr(1, "f")} − {fr(1, "q")}')]),
              (f'+ {fr(1, "q")}: juntar p e q', [(fr(1, 'f'), f'{fr(1, "p")} + {fr(1, "q")}')]))),
    ('onde fica a imagem 1', f'a fórmula com <b>f = 5</b> e <b>p = 6</b> (lente 1)'
     + contas(('', [(fr(1, 5), f'{fr(1, 6)} + {fr(1, q1)}')]),
              (f'− {fr(1, 6)}: isolar {q1}', [(fr(1, q1), f'{fr(1, 5)} − {fr(1, 6)}')]),
              ('× 6 e × 5: 30 embaixo', [(fr(1, q1), f'{fr("1 × 6", "5 × 6")} − {fr("1 × 5", "6 × 5")} = {fr(6, 30)} − {fr(5, 30)}'),
                                      (fr(1, q1), f'{fr("6 − 5", 30)} = {fr(1, 30)}, então {q1} = <b>30 cm</b>')]))
     + f'<div style="font-size:17px">prova: {fr("6 ÷ 6", "30 ÷ 6")} volta a ser {fr(1, 5)}</div>'),
    ('o tamanho da imagem 1', f'<b>{q1} = 30</b> (quadro anterior), <b>p = 6</b>, slide <b>3,6 cm</b>'
     + contas(('aumento 1', [('g<sub>1</sub>', f'{fr(30, 6)}'), ('6 × 5', '30'),
                                                   ('g<sub>1</sub>', f'{fr("30 ÷ 6", "6 ÷ 6")} = 5')]),
                                     ('altura', [(h1, '5 × 3,6'), ('5 × 3 e 5 × 0,6', '15 e 3'), (h1, '15 + 3'), (h1, '<b>18 cm</b>')]))
     + 'essa imagem é o <b>objeto</b> da lente 2'),
    ('quanto a lente 2 aumenta', f'recebe <b>18 cm</b> (quadro anterior), entrega <b>72 cm</b><br><b>{q2}</b>: imagem final até a lente 2 · <b>{p2}</b>: objeto dela'
     + contas(('', [(g2, fr(72, 18)), ('18 × 4', '72'), (g2, f'{fr("72 ÷ 18", "18 ÷ 18")} = <b>4</b>')]),
              (f'g é q sobre p; × {p2} isola {q2}', [(fr(q2, p2), '4'), (q2, f'4 × {p2}')]))
     ),
    ('onde está o objeto da lente 2', contas((f'foco 10; {q2} do quadro antes', [(fr(1, 10), f'{fr(1, p2)} + {fr(1, "4 × " + p2)}')]),
                                             ('× 4: igualar embaixo', [(fr(1, p2), fr(4, '4 × ' + p2))]),
                                             ('soma', [(fr(1, 10), f'{fr("4 + 1", "4 × " + p2)} = {fr(5, "4 × " + p2)}')]),
                                             ('multiplica em X', [(f'4 × {p2}', '5 × 10 = 50')]),
                                             (f'÷ 4: isolar {p2}', [(p2, f'{fr(50, 4)}'), ('4 × 12,5', '50'), (p2, '<b>12,5 cm</b>')]))),
    ('a distância final', desenho(100, traco(10, 50, 380, 50, CINZA, 1.5), lente(50, 50, 32), em_pe(265, 50, -30, VERMELHO),
                                  lente(345, 50, 32), rotulo(157, 36, '30 cm'), rotulo(303, 36, '12,5'),
                                  rotulo(50, 98, 'lente 1'), rotulo(255, 98, 'imagem 1'), rotulo(345, 98, 'lente 2'))
     + contas((f'{q1} e {p2} já achados', [(Df, f'{q1} + {p2}'), (Df, '30 + 12,5'), (Df, '<b>42,5 cm</b>')]))
     + f'12,5 é maior que o foco 10: a imagem<br>sai <b>real</b>, aparece na parede'),
    ('o tempo', contas(('o quanto andou', [('ΔS', f'{Df} − {D0}'), ('ΔS', '42,5 − 37,5 = <b>5 cm</b>')]),
                       ('velocidade', [('V', fr('ΔS', 'ΔT'))]),
                       ('× ΔT e ÷ V: isolar ΔT', [('V × ΔT', f'{fr("ΔS", risca("ΔT"))} × {risca("ΔT")}'),
                                       ('ΔT', fr('ΔS', 'V'))]),
                       ('V = 0,5; × 10 tira a vírgula', [('ΔT', f'{fr(5, "0,5")} = {fr("5 × 10", "0,5 × 10")} = {fr(50, 5)}'),
                             ('5 × 10', '50, então ΔT = <b>10 s</b>')]))),
    ('a resposta', eq(('ΔT', 'tempo'), '=', ('10 s', 'alternativa B'))
     + f'no começo, {p2} é {D0} − {q1}:<br>37,5 − 30 = 7,5 cm, menor que o foco 10, a imagem é <b>virtual</b><br>'
       '(não aparece na parede), por isso 0 s não serve<br><br><b>alternativa B</b>'),
]
BLOCOS_PROJETOR = [('O que a questão dá', 3), ('De onde vem a fórmula', 3), ('A lente 1', 2), ('A lente 2', 2),
                   ('O tempo', 3)]

# ================ 2. lente no líquido ================
nv, nl = 'n<sub>v</sub>', 'n<sub>l</sub>'


def onda(x, y, n, larg, alt=12):
    d = f'M{x} {y}'
    for k in range(n):
        a = x + k * larg
        d += (f' Q{a + larg / 4} {y - 2 * alt} {a + larg / 2} {y}'
              f' Q{a + 3 * larg / 4} {y + 2 * alt} {a + larg} {y}')
    return curva(d)


def desvio(x, saida, nome):
    return (lente(x, 60, 46, 11) + traco(x - 80, 35, x, 35, VERMELHO) + seta(x, 35, x + 75, saida, VERMELHO)
            + rotulo(x, 128, nome))


liquido = [
    longa('Uma lente biconvexa de vidro tem faces com raios de curvatura de 10 cm e 30 cm. A luz de comprimento de onda '
          '600 nm no vácuo passa a ter 400 nm dentro desse vidro. A lente é totalmente mergulhada num líquido onde a luz '
          'se propaga a 1,875 × 10⁸ m/s, sendo 3,0 × 10⁸ m/s a velocidade da luz no vácuo. Um objeto real de 8,0 cm de '
          'altura é colocado sobre o eixo da lente, a 40 cm dela, também dentro do líquido. Assinale a alternativa que '
          'descreve corretamente a lente e a imagem formada.',
          ['Convergente; imagem real, a 24 cm da lente, com 4,8 cm de altura<br>',
           'Divergente; imagem virtual, a 26 cm da lente, com 5,2 cm de altura<br>',
           'Divergente; imagem virtual, a 30 cm da lente, com 6,0 cm de altura<br>',
           'Divergente; imagem virtual, a 60 cm da lente, com 12 cm de altura<br>',
           'Convergente; imagem virtual, a 62 cm da lente, com 12,4 cm de altura']),
    ('o desenho', desenho(140, quadro(10, 5, 370, 130, cor='#e3f0fb'), traco(20, 75, 370, 75, CINZA, 1.5),
                          em_pe(60, 75, 40), lente(235, 75, 52, 12), rotulo(60, 95, 'objeto'), rotulo(185, 30, 'face: R 10'),
                          rotulo(295, 30, 'face: R 30'), rotulo(330, 125, 'líquido'))
     + '<b>biconvexa</b>: as 2 faces estufadas<br><b>R</b>: raio da bola de onde a face foi cortada'),
    ('o que o enunciado dá', 'R: <b>10 cm</b> e <b>30 cm</b><br>onda: <b>600 nm</b> no vácuo, <b>400 nm</b> no vidro<br>'
                             'luz no líquido: <b>1,875 × 10⁸ m/s</b><br>luz no vácuo: <b>3 × 10⁸ m/s</b><br>'
                             'objeto: <b>8 cm</b> de altura, a <b>40 cm</b><br>quer: tipo da lente, onde e de que altura é a imagem'),
    ('o que é índice', '<b>n</b> (índice): quantas vezes a luz fica mais lenta que no vácuo'
     + desenho(105, onda(40, 26, 3, 100), onda(40, 82, 3, 66), rotulo(367, 30, 'vácuo'), rotulo(300, 86, 'vidro'))
     + 'no vidro a luz anda menos a cada vai e vem:<br>a onda <b>encurta</b> na mesma proporção'
     + eq(('n', 'índice'), '=', (fr('velocidade no vácuo', 'velocidade no meio'), 'ou'), '=',
          (fr('onda no vácuo', 'onda no meio'), 'mesma razão'))),
    ('o índice do vidro', f'<b>{nv}</b>: índice do vidro, pelas ondas <b>600</b> e <b>400</b> do enunciado'
     + contas(('÷ 200: simplificar', [(nv, fr(600, 400)), ('200 × 3 e 200 × 2', '600 e 400'),
                                     (nv, f'{fr("600 ÷ 200", "400 ÷ 200")} = {fr(3, 2)}')]),
              ('× 5: virar décimos', [(nv, f'{fr("3 × 5", "2 × 5")} = {fr(15, 10)} = <b>1,5</b>')]))),
    ('o índice do líquido', f'<b>{nl}</b>: pelas velocidades <b>3 × 10⁸</b> e <b>1,875 × 10⁸</b> (o 10⁸ corta)'
     + contas(('× 1000: tirar vírgula', [(nl, fr('3', '1,875')), (nl, f'{fr("3 × 1000", "1,875 × 1000")} = {fr(3000, 1875)}')]),
              ('÷ 375: simplificar', [('375 × 8 e 375 × 5', '3000 e 1875'), (nl, f'{fr("3000 ÷ 375", "1875 ÷ 375")} = {fr(8, 5)}')]),
              ('× 2: virar décimos', [(nl, f'{fr("8 × 2", "5 × 2")} = {fr(16, 10)} = <b>1,6</b>')]))
     + 'o líquido freia mais que o vidro'),
    ('para que lado a lente vira', desenho(135, desvio(95, 75, 'no ar: junta'), desvio(290, 8, 'neste líquido: abre'))
     + '<b>N</b>: o índice da lente comparado com o de fora'
     + eq(('N', 'razão'), '=', (fr(nv, nl), 'vidro sobre líquido'))
     + 'N igual a 1: luz não desvia · por isso se usa <b>N − 1</b>'),
    ('a fórmula do foco', desenho(80, curva('M40 70 Q80 -5 120 70'), curva('M200 70 Q285 35 370 70'),
                                  rotulo(80, 70, 'R pequeno'), rotulo(285, 74, 'R grande'))
     + 'face com R pequeno é mais curva e desvia mais: <b>R embaixo</b><br>as 2 faces desviam: <b>soma</b>'
     + eq((fr(1, 'f'), 'força da lente'), '=', ('(N − 1)', 'o material'), '×',
          (f'({fr(1, "R<sub>1</sub>")} + {fr(1, "R<sub>2</sub>")})', 'as 2 curvas'))
     + '<b>f</b>: distância do foco'),
    ('o foco no líquido', contas((f'{nv} e {nl} do bloco 2', [('N', f'{fr("1,5", "1,6")} = {fr("1,5 × 10", "1,6 × 10")} = {fr(15, 16)}'),
                                                       ('N − 1', f'{fr(15, 16)} − {fr(16, 16)} = −{fr(1, 16)} (1 é {fr(16, 16)})')]),
                                ('C: as curvas, R 10 e 30', [('C', f'{fr(1, 10)} + {fr(1, 30)} = {fr(3, 30)} + {fr(1, 30)} = {fr(4, 30)}'),
                                                        ('C', f'{fr("4 ÷ 2", "30 ÷ 2")} = {fr(2, 15)}')]),
                                ('(N − 1) × C', [(fr(1, 'f'), f'−{fr("1 × 2", "16 × 15")} = −{fr(2, 240)}'),
                                                 (fr(1, 'f'), f'−{fr("2 ÷ 2", "240 ÷ 2")} = −{fr(1, 120)}')]))
     + '<b>f = −120 cm</b>: menos quer dizer <b>divergente</b>'),
    ('a lente que abre a luz', desenho(125, traco(10, 90, 380, 90, CINZA, 1.5), lente(300, 90, 40, 4),
                                       em_pe(40, 90, 64), em_pe(235, 90, 16, VERMELHO),
                                       traco(40, 26, 300, 26), seta(300, 26, 375, 8), traco(40, 26, 300, 90),
                                       traco(300, 26, 40, 90, CINZA, 1.5), rotulo(40, 110, 'objeto'),
                                       rotulo(235, 112, 'imagem'))
     + 'a fórmula conta q positivo do outro lado da lente;<br>aqui a imagem fica do lado do objeto (<b>virtual</b>): q com menos<br><b>p</b>: objeto até a lente · <b>q</b>: imagem até a lente'
     + eq((fr(1, 'f'), 'lente'), '=', (fr(1, 'p'), 'objeto'), '+', (fr(1, 'q'), 'imagem'))),
    ('onde fica a imagem', contas(('f = −120 e p = 40', [(f'−{fr(1, 120)}', f'{fr(1, 40)} + {fr(1, "q")}')]),
                                  (f'− {fr(1, 40)}: isolar q', [(fr(1, 'q'), f'−{fr(1, 120)} − {fr(1, 40)}')]),
                                  ('× 3: ter 120 embaixo', [(fr(1, 40), fr(3, 120))]),
                                  ('', [(fr(1, 'q'), f'−{fr(1, 120)} − {fr(3, 120)} = −{fr(4, 120)}'),
                                        (fr(1, 'q'), f'−{fr("4 ÷ 4", "120 ÷ 4")} = −{fr(1, 30)}'),
                                        ('q', '<b>−30 cm</b>')]))
     + 'imagem <b>virtual</b>, a 30 cm da lente'),
    ('a altura da imagem', 'triângulos pelo meio da lente: <b>aumento g</b><br>q = 30 (sem o menos) sobre p = 40; objeto de 8 cm'
     + contas(('÷ 10: simplificar', [('g', f'{fr(30, 40)} = {fr("30 ÷ 10", "40 ÷ 10")} = {fr(3, 4)}')]),
              ('altura nova', [('h', f'{fr(3, 4)} × 8 = {fr("3 × 8", 4)} = {fr(24, 4)}'), ('4 × 6', '24'),
                               ('h', '<b>6 cm</b>')]))),
    ('a resposta', 'lente <b>divergente</b> (f com menos)<br>imagem <b>virtual</b>, a <b>30 cm</b><br>com <b>6 cm</b> de altura<br><br>'
                   '<b>alternativa C</b>'),
]
BLOCOS_LIQUIDO = [('O que a questão dá', 3), ('Os índices', 3), ('O foco', 3), ('A imagem', 3), ('A resposta', 1)]

# ================ 3. fibra óptica ================
nr, nn, sl, vn = 'n<sub>r</sub>', 'n<sub>n</sub>', 'sen θ<sub>L</sub>', 'v<sub>n</sub>'
Lc, tax, tle = 'L<sub>c</sub>', 't<sub>ax</sub>', 't<sub>le</sub>'

FIBRA = desenho(130, quadro(15, 10, 360, 22, cor=ROSA), quadro(15, 32, 360, 66, cor='#e3f0fb'),
                quadro(15, 98, 360, 22, cor=ROSA), seta(15, 65, 375, 65, '#333'),
                curva('M15 65 L63 32 L159 98 L255 32 L351 98 L375 82', VERMELHO),
                rotulo(195, 26, 'revestimento'), rotulo(195, 115, 'revestimento'), rotulo(330, 54, 'reto (axial)', 15),
                rotulo(205, 90, 'núcleo', 15))


def batida(x, ang, nome, volta=False):
    """Raio no núcleo (embaixo) batendo na parede; ang medido da normal."""
    a = math.radians(ang)
    s = traco(x - 55, 55, x + 55, 55) + traco(x, 8, x, 108, CINZA, 1.5)
    s += seta(round(x - 52 * math.sin(a), 1), round(55 + 52 * math.cos(a), 1), x, 55, VERMELHO)
    if volta:
        s += seta(x, 55, round(x + 52 * math.sin(a), 1), round(55 + 52 * math.cos(a), 1), VERMELHO)
    else:
        fora = {35: 55, 60: 90}[ang]
        b = math.radians(fora)
        s += seta(x, 55, round(x + 52 * math.sin(b), 1), round(55 - 52 * math.cos(b), 1), VERMELHO)
    return s + rotulo(x, 128, nome, 15)


fibra = [
    longa('Uma fibra óptica reta de 3,0 km tem núcleo de vidro com índice de refração 1,50, envolvido por um revestimento '
          '(uma camada de fora, de outro material). A luz é guiada por reflexões totais na parede entre o núcleo e o '
          'revestimento. O engenheiro dispõe de revestimentos de quatro índices de refração, e escolhe o de maior índice '
          'que ainda permite guiar a luz. Raios que entram com ângulos diferentes fazem caminhos diferentes, e o pulso se '
          'alarga: o atraso é a diferença entre o tempo do raio mais lento (o que reflete rente ao limite da reflexão '
          'total) e o do raio que anda ao longo do eixo da fibra. A velocidade da luz no vácuo é 3,0 × 10⁸ m/s '
          '(1 µs = 10⁻⁶ s).',
          ['0', '1,67 µs', '3,75 µs', '0,52 µs', '15,5 µs'],
          tabela=[('Índices dos revestimentos:', '1,20', '1,35', '1,45', '1,50')],
          depois='Com o revestimento escolhido, o atraso entre o raio mais lento e o raio axial, ao fim dos 3,0 km, vale:'),
    ('o desenho', FIBRA + '<b>núcleo</b>: o miolo · a luz bate na parede e volta<br>o raio em zigue-zague anda <b>mais caminho</b><br>'
                          'e chega depois do raio reto'),
    ('o que o enunciado dá', 'fibra: <b>3 km</b>, que são 3 × 1000, ou <b>3000 m</b><br>'
                             f'índice do núcleo: <b>{nn} = 1,50</b><br>revestimento: índice <b>{nr}</b><br>'
                             'luz no vácuo: <b>3 × 10⁸ m/s</b><br><br>quer: <b>atr</b>, o atraso entre os dois raios, em <b>µs</b><br>'
                             '(µs: 1 milionésimo de segundo)'),
    ('quando a luz não sai', desenho(135, batida(65, 35, 'sai entortando'), batida(195, 60, 'limite: sai rente'),
                                     batida(325, 70, 'volta toda', volta=True))
     + '<b>θ</b> (téta): abertura do raio até a <b>normal</b><br>(linha em pé na parede) · <b>θ<sub>L</sub></b>: a do limite<br>'
       'passou do limite: <b>reflexão total</b><br>só acontece se o lado de fora tem índice <b>menor</b>'),
    ('o que é seno', desenho(105, curva('M110 90 L290 90 L290 12 Z'), rotulo(200, 105, 'lado vizinho'),
                             rotulo(342, 55, 'lado oposto'), rotulo(175, 42, 'hipotenusa'), rotulo(150, 85, 'θ'))
     + eq(('sen θ', 'seno da abertura'), '=', (fr('lado oposto', 'hipotenusa'), 'do triângulo'))
     + 'lei de Snell (a da refração): índice × seno<br>é igual dos dois lados da parede'),
    ('o revestimento', 'no limite, o raio sai rente: abertura de 90°, e sen 90° vale 1'
     + contas(('Snell', [(f'{nn} × {sl}', f'{nr} × 1')]),
              (f'÷ {nn} nos dois', [(sl, fr(nr, nn))]))
     + 'abertura menor que 90° tem seno menor que 1:<br>precisa <b>' + nr + ' menor que 1,50</b><br>'
       f'o enunciado oferece 1,20 · 1,35 · 1,45 · 1,50<br>o maior que serve: <b>{nr} = 1,45</b>'),
    ('o seno do limite', f'<b>{nr} = 1,45</b> (quadro anterior) · <b>{nn} = 1,50</b> (núcleo)'
     + contas(('× 100: tirar vírgula', [(sl, fr('1,45', '1,50')), (sl, f'{fr("1,45 × 100", "1,50 × 100")} = {fr(145, 150)}')]),
              ('÷ 5: simplificar', [('5 × 29 e 5 × 30', '145 e 150'), (sl, f'{fr("145 ÷ 5", "150 ÷ 5")} = <b>{fr(29, 30)}</b>')]))
     + 'o de 1,50 daria seno 1: só o raio reto passaria'),
    ('o caminho do raio lento', desenho(90, curva('M60 20 L340 20 L340 85 Z'), traco(60, 5, 60, 60, CINZA, 1.5),
                                        rotulo(76, 52, 'θ'), rotulo(200, 15, 'avança no eixo: 29'),
                                        rotulo(180, 78, 'caminho: 30'))
     + f'29 e 30: do quadro antes · <b>avanço</b>: os 3000 m · <b>{Lc}</b>: caminho'
     + contas(('', [(sl, f'{fr("avanço", Lc)} = {fr(29, 30)}')]),
              ('multiplica em X', [(f'29 × {Lc}', '30 × 3000')]),
              (f'÷ 29: isolar {Lc}', [(Lc, f'3000 × {fr(30, 29)}')]))
     ),
    ('a velocidade no núcleo', f'índice <b>n</b>: quantas vezes a luz fica mais lenta que no vácuo<br><b>{vn}</b>: velocidade no núcleo'
     + contas(('× 10 tira a vírgula', [(vn, fr('3 × 10⁸', '1,5')), (fr(3, '1,5'), f'{fr("3 × 10", "1,5 × 10")} = {fr(30, 15)} = 2'),
                    (vn, '<b>2 × 10⁸ m/s</b>')]))),
    ('o tempo do raio reto', contas(('velocidade', [('V', fr('ΔS', 'ΔT'))]),
                                    ('× ΔT e ÷ V: isolar ΔT', [('V × ΔT', f'{fr("ΔS", risca("ΔT"))} × {risca("ΔT")}'),
                                                    ('ΔT', fr('ΔS', 'V'))]),
                                    (f'3000 m e {vn}', [(tax, fr('3000', '2 × 10⁸')), (fr(3000, 2), '1500, pois 2 × 1500 é 3000'),
                                                   (tax, f'{fr(1500, "10⁸")} = {fr("15 × 100", "10⁶ × 100")} = {fr(15, "10⁶")}'),
                                                   (tax, '<b>15 µs</b>')]))),
    ('o tempo do raio lento', f'mesma velocidade, caminho {fr(30, 29)} do reto:<br>o tempo cresce na mesma proporção'
     + contas(('', [(tle, fr(Lc, vn)), (tle, f'{fr(3000, vn)} × {fr(30, 29)}'), (tle, f'{tax} × {fr(30, 29)}'),
                    (tle, f'15 × {fr(30, 29)} = <b>{fr(450, 29)} µs</b>')]))),
    ('o atraso', contas(('', [('atr', f'{tle} − {tax}'), ('atr', f'{fr(450, 29)} − 15')]),
                        ('15 em partes de 29', [('15 × 29', '450 − 15 = 435'), ('atr', f'{fr(450, 29)} − {fr(435, 29)}'),
                                                ('atr', f'{fr("450 − 435", 29)} = {fr(15, 29)}')]),
                        ('≈ é "perto de"', [('29 × 0,5', '14,5; sobra 15 − 14,5 = 0,5'), ('falta 0,5; tento 0,017', '29 × 0,017 = 0,493'),
                                       ('atr', '0,5 + 0,017 ≈ <b>0,52 µs</b>')]))),
    ('a resposta', eq(('atr', 'atraso'), '=', (f'{fr(15, 29)} µs', 'a conta'), '≈', ('0,52 µs', 'alternativa D'))
     + '<br><b>alternativa D</b>'),
]
BLOCOS_FIBRA = [('O que a questão dá', 3), ('A reflexão total', 3), ('O caminho', 2), ('Os tempos', 3), ('O atraso', 2)]


# ================ 4. corredor de espelhos ================
def corredor(*extra, altura=140):
    return desenho(altura, traco(40, 30, 340, 30, '#333', 6), traco(40, 105, 340, 105, '#333', 6),
                   traco(40, 30, 40, 105, CINZA, 2), traco(340, 30, 340, 105, CINZA, 2),
                   circulo(40, 80, 6, VERMELHO), circulo(340, 55, 6), *extra)


def yd(y):
    return 105 - 6 * y


def linhas_espelho(x1=40, x2=300):
    return ''.join(traco(x1, yd(y), x2, yd(y), CINZA, 1) for y in (-12, -9, -6, -3, 0, 3, 6, 9, 12, 15))


DESDOBRADO = desenho(
    200, linhas_espelho(),
    ''.join(traco(40, yd(1), 300, yd(y), VERMELHO, 1.5) for y in (-10, -8, -4, -2, 2, 4, 8, 10)),
    ''.join(circulo(300, yd(y), 4) for y in (-10, -8, -4, -2, 2, 4, 8, 10)),
    ''.join(circulo(300, yd(y), 4, 'none') for y in (-14, 14, 16)),
    ''.join(rotulo(324, yd(y) + 4, str(y).replace('-', '−'), 12) for y in (-14, -10, -4, 2, 8, 14)),
    ''.join(rotulo(354, yd(y) + 4, str(y).replace('-', '−'), 12) for y in (-8, -2, 4, 10, 16)),
    circulo(40, yd(1), 5, VERMELHO), rotulo(20, yd(1) + 5, '1', 14))

corredor_aula = [
    longa('Um corredor retangular tem 12 m de comprimento e 3 m de largura. As duas paredes compridas são espelhos planos '
          'perfeitos; as duas paredes das pontas absorvem a luz. Um laser está numa das pontas, a 1 m de um dos espelhos, '
          'e um sensor está na outra ponta, a 2 m desse mesmo espelho. O laser pode ser apontado em qualquer direção do '
          'plano do corredor, mas o motor só deixa o feixe inclinar até 45° para cada lado do eixo comprido. Quantas '
          'direções diferentes de disparo levam o feixe até o sensor?', ['4', '5', '7', '16', '8'], tam=19),
    ('o desenho', corredor(traco(40, 80, 160, 105, VERMELHO), seta(160, 105, 340, 55, VERMELHO), rotulo(190, 22, 'espelho'),
                           rotulo(190, 128, 'espelho'), rotulo(40, 128, 'laser'), rotulo(345, 128, 'sensor'))
     + 'visto de cima: o raio pode ir reto<br>ou bater nos espelhos antes de chegar'),
    ('o que o enunciado dá', 'corredor: <b>12 m</b> de comprimento, <b>3 m</b> de largura<br>laser: a <b>1 m</b> do espelho de baixo<br>'
                             'sensor: a <b>2 m</b> do mesmo espelho<br>inclinação: até <b>45°</b> para cada lado<br><br>'
                             'quer: <b>n</b>, quantas direções acertam o sensor<br>'
                             'chame <b>y</b> a altura no desenho: espelho de baixo é y = 0'),
    ('o truque do espelho', desenho(165, traco(40, 90, 340, 90, '#333', 6), circulo(70, 55, 6, VERMELHO), circulo(310, 30, 6),
                                    circulo(310, 150, 6, 'none'), traco(70, 55, 163, 90, VERMELHO),
                                    seta(163, 90, 310, 30, VERMELHO), traco(163, 90, 310, 150, CINZA),
                                    rotulo(310, 18, 'sensor'), rotulo(355, 155, 'imagem'), rotulo(70, 42, 'laser'),
                                    rotulo(60, 112, 'espelho'))
     + 'o raio bate e sai com a mesma abertura<br>é como se seguisse <b>reto</b> até a <b>imagem</b><br>'
       'do sensor, do outro lado, à mesma distância<br>sensor em y = 2, imagem em y = −2'),
    ('o outro espelho também', desenho(158, traco(60, 45, 250, 45, '#333', 5), traco(60, 105, 250, 105, '#333', 5),
                                       circulo(150, 65, 6), circulo(150, 25, 6, 'none'), circulo(150, 145, 5, 'none'),
                                       rotulo(305, 50, 'cima: y = 3'), rotulo(305, 110, 'baixo: y = 0'),
                                       rotulo(185, 70, 'y = 2'), rotulo(185, 30, 'y = 4'), rotulo(190, 140, 'y = −2'))
     + 'a imagem fica à mesma distância, do outro lado'
     + contas(('sensor no de cima', [('distância', '3 − 2 = 1'), ('imagem', '3 + 1 = 4')]),
              ('o −2 no de cima', [('distância', '3 + 2 = 5'), ('imagem', '3 + 5 = 8')]))),
    ('as imagens se repetem', 'imagem refletida de novo vira outra imagem<br>(isso é <b>desdobrar</b> o corredor)<br>'
                              'ida e volta: atravessa a largura 2 vezes'
     + contas(('o salto', [('8 − 2', '6'), ('4 − (−2)', '4 + 2 = 6'), ('salto', '2 × 3 = <b>6 m</b> (2 larguras)')]),
              ('família do 2', [('y', '... −4, 2, 8 ...')]),
              ('família do −2', [('y', '... −8, −2, 4 ...')]))),
    ('o que é 45°', desenho(105, quadro(150, 8, 80, 80), seta(150, 88, 230, 8, VERMELHO), rotulo(190, 103, '1 m para a frente'),
                            rotulo(295, 52, '1 m para o lado'))
     + 'a 45° o raio é a diagonal de um quadrado:<br>cada 1 m para a frente, 1 m para o lado<br>em 2 m, 2 m<br>'
       'em <b>12 m</b> de corredor, no máximo <b>12 m</b> de lado'),
    ('até onde vai', 'o laser sai de y = 1'
     + contas(('para cima', [('y<sub>máx</sub>', '1 + 12'), ('y<sub>máx</sub>', '<b>13</b>')]),
              ('para baixo', [('y<sub>mín</sub>', '1 − 12'), ('y<sub>mín</sub>', '<b>−11</b>')]))
     + 'só vale imagem de <b>−11</b> até <b>13</b>'),
    ('contar a família do 2', contas(('subindo de 6', [('y', '2'), ('y', '2 + 6 = 8'), ('y', '8 + 6 = 14 (passa de 13)')]),
                                     ('descendo de 6', [('y', '2 − 6 = −4'), ('y', '−4 − 6 = −10'),
                                                        ('y', '−10 − 6 = −16 (passa)')]))
     + 'valem 2, 8, −4, −10: <b>4 imagens</b>'),
    ('contar a família do −2', contas(('subindo de 6', [('y', '−2'), ('y', '−2 + 6 = 4'), ('y', '4 + 6 = 10'),
                                                       ('y', '10 + 6 = 16 (passa)')]),
                                      ('descendo de 6', [('y', '−2 − 6 = −8'), ('y', '−8 − 6 = −14 (passa)')]))
     + 'valem −2, 4, 10, −8: <b>4 imagens</b>'),
    ('uma reta para cada imagem', DESDOBRADO + '<div style="font-size:19px;line-height:1.3">1: altura do laser · cada reta é uma direção<br>'
       '−14, 14, 16: as que passaram de −11 ou 13</div>'
     + eq(('n', 'direções'), '=', ('4 + 4', 'as 2 famílias'), '=', ('8', 'direções'))),
    ('a resposta', eq(('n', 'direções'), '=', ('8', 'alternativa E'))
     + 'entram o raio direto (y = 2) e os que batem<br>nos espelhos antes de chegar<br><br><b>alternativa E</b>'),
]
BLOCOS_CORREDOR = [('O que a questão dá', 3), ('Desdobrar o corredor', 3), ('O limite', 2), ('Contar', 3), ('A resposta', 1)]


# ================ 5. fichas no ladrilho ================
def nove(x, y, k=14):
    """Ladrilho de 10 cm com as faixas de 3 cm: verde 0, amarelo 1, rosa 2 rejuntes."""
    cortes = [0, 3, 7, 10]
    s = ''
    for i in range(3):
        for j in range(3):
            cor = [VERDE, AMARELO, ROSA][(i != 1) + (j != 1)]
            s += quadro(x + k * cortes[i], y + k * cortes[j], k * (cortes[i + 1] - cortes[i]),
                        k * (cortes[j + 1] - cortes[j]), cor=cor)
    return s


MAPA = desenho(172, nove(125, 4), rotulo(146, 166, '3'), rotulo(195, 166, '4'), rotulo(244, 166, '3'),
               rotulo(195, 80, 'toca 0'), rotulo(195, 30, 'toca 1'), rotulo(146, 30, '2'),
               rotulo(244, 30, '2'), rotulo(146, 130, '2'), rotulo(244, 130, '2'))

P0, P1, P2, PQ = 'P<sub>0</sub>', 'P<sub>1</sub>', 'P<sub>2</sub>', 'P'

fichas = [
    longa('Numa festa junina de bairro, o piso da quadra é coberto de ladrilhos quadrados de 1 dm de lado, separados por '
          'rejuntes finos. Na brincadeira da calçada, o participante lança duas fichas circulares, uma de cada vez, cada '
          'uma com 6 cm de diâmetro, e os pontos de cada ficha dependem de quantos rejuntes do ladrilho ela toca, como '
          'mostra a tabela. A organização garante que cada ficha cai com o centro dentro de um ladrilho, em qualquer ponto '
          'com a mesma chance, que o lançamento de uma ficha não influencia o da outra e que só os 4 rejuntes do ladrilho '
          'importam (os dos ladrilhos vizinhos ficam longe demais). O prêmio do dia é uma cesta que custa R$ 80 e cada par '
          'de fichas custa R$ 2, mas esses valores não entram na conta.',
          ['144/625', '2/3', '1/3', '12/25', '4/5'],
          tabela=[('Rejuntes tocados', 'Pontos da ficha'), ('0', '4'), ('1', '2'), ('2', '0')],
          depois='Sabendo que o total dos pontos das duas fichas foi exatamente 4, a probabilidade de que cada uma delas '
                 'tenha tocado exatamente 1 rejunte é:', tam=16),
    ('o desenho', desenho(170, quadro(125, 8, 140), circulo(195, 126, 42), circulo(195, 126, 3, '#333'),
                          seta(195, 126, 237, 126), rotulo(216, 118, '3 cm', 15), rotulo(320, 152, 'rejunte de baixo', 14),
                          rotulo(195, 30, 'ladrilho'), rotulo(300, 80, '10 cm'))
     + '<b>1 dm</b> são 10 cm · <b>rejunte</b>: a linha em volta<br>raio da ficha: metade do diâmetro'
     + contas(('', [('raio', f'{fr(6, 2)} = <b>3 cm</b>'), ('2 × 3', '6')]))),
    ('o que o enunciado dá', 'cada ficha: toca 0 rejuntes, <b>4 pontos</b><br>toca 1, <b>2 pontos</b> · toca 2, <b>0 ponto</b><br>'
                             'uma ficha não muda a outra<br>cesta e preço sobram<br><br>já se sabe: as 2 fichas somaram <b>4</b><br>'
                             'quer: <b>P</b>, a chance de cada uma ter tocado 1'),
    ('onde o centro cai', 'a ficha toca um lado se o centro está a <b>3 cm ou menos</b> dele' + MAPA
     + 'faixa do meio' + contas(('', [('meio', '10 − 3 − 3 = <b>4 cm</b>')]))),
    ('as áreas', 'área: quantos quadradinhos de 1 cm cabem'
     + contas(('o ladrilho', [('A', '10 × 10 = 100')]),
              ('toca 0 (verde)', [('A<sub>0</sub>', '4 × 4 = <b>16</b>')]),
              ('toca 2 (4 cantos rosa)', [('A<sub>2</sub>', '4 × (3 × 3) = 4 × 9 = <b>36</b>')]),
              ('toca 1 (4 faixas)', [('A<sub>1</sub>', '4 × (3 × 4) = 4 × 12 = <b>48</b>')]),
              ('conferindo', [('A', '16 + 36 + 48 = 100')]))),
    ('as chances', f'todo ponto vale igual: chance é a parte da área<br><b>{P0}</b>, <b>{P1}</b>, <b>{P2}</b>: chance de tocar 0, 1, 2 rejuntes<br>áreas do quadro antes, sobre 100; ÷ 4 simplifica'
     + contas(('', [(P0, f'{fr(16, 100)} = {fr("16 ÷ 4", "100 ÷ 4")} = {fr(4, 25)}'),
                    (P1, f'{fr(48, 100)} = {fr("48 ÷ 4", "100 ÷ 4")} = {fr(12, 25)}'),
                    (P2, f'{fr(36, 100)} = {fr("36 ÷ 4", "100 ÷ 4")} = {fr(9, 25)}')]))),
    ('como somar 4', desenho(150, *[quadro(x, y, 52, 40, cor=c) + rotulo(x + 26, y + 26, t)
                                    for y, a, b in ((8, ('2', AMARELO), ('2', AMARELO)), (58, ('4', VERDE), ('0', ROSA)),
                                                    (108, ('0', ROSA), ('4', VERDE)))
                                    for x, (t, c) in ((110, a), (200, b))],
                             rotulo(60, 33, 'jeito 1'), rotulo(60, 83, 'jeito 2'), rotulo(60, 133, 'jeito 3'),
                             rotulo(181, 33, '+'), rotulo(181, 83, '+'), rotulo(181, 133, '+'))
     + 'pontos da 1ª ficha + pontos da 2ª<br>jeito 1: as duas tocam 1 rejunte<br>jeitos 2 e 3: uma toca 0 e a outra toca 2'),
    ('duas fichas juntas', 'chances em 25: imagine 25 × 25, <b>625</b> partidas<br>(cada 25 da 1ª com cada 25 da 2ª)<br>1ª ficha toca 1 em 12 de cada 25: <b>12 grupos de 25</b><br>'
                           'em cada grupo, a 2ª toca 1 em <b>12</b>'
     + contas(('', [('partidas', '12 × 12 = 144 em 625')]))
     + 'por isso as chances se <b>multiplicam</b>'
     + eq(('jeito 1', 'as duas tocam 1'), '=', (f'{fr(12, 25)} × {fr(12, 25)}', f'{P1} × {P1}'), '=', (fr(144, 625), 'chance'))),
    ('os outros jeitos', f'<b>{P0}</b> é {fr(4, 25)} e <b>{P2}</b> é {fr(9, 25)} (bloco 2)' + contas(('jeito 2', [('J<sub>2</sub>', f'{fr(4, 25)} × {fr(9, 25)} = {fr(36, 625)}')]),
                                ('jeito 3 (ordem trocada)', [('J<sub>3</sub>', f'{fr(9, 25)} × {fr(4, 25)} = {fr(36, 625)}')]),
                                ('os dois', [('J', f'{fr(36, 625)} + {fr(36, 625)} = <b>{fr(72, 625)}</b>')]))
     + 'em 625 partidas: <b>144</b> do jeito 1<br>e <b>72</b> dos jeitos 2 e 3'),
    ('sabendo que somou 4', desenho(80, quadro(25, 12, 227, 36, cor=AMARELO), quadro(252, 12, 113, 36, cor=VERDE),
                                    rotulo(138, 36, '144'), rotulo(308, 36, '72'), rotulo(195, 72, 'só as que somaram 4'))
     + '144 e 72: bloco 3 · as outras partidas saem'
     + contas(('T: total que somou 4', [('T', '144 + 72 = <b>216</b>')]),
              ('a chance', [(PQ, fr('as duas tocam 1', 'somaram 4')), (PQ, fr(144, 216))]))),
    ('a resposta', '÷ 72 para simplificar a fração' + contas(('', [('2 × 72', '144'), ('3 × 72', '216'),
                                (PQ, f'{fr(144, 216)} = {fr("144 ÷ 72", "216 ÷ 72")} = <b>{fr(2, 3)}</b>')]))
     + '<br><b>alternativa B</b>'),
]
BLOCOS_FICHAS = [('O que a questão dá', 3), ('Uma ficha', 3), ('Duas fichas', 3), ('A condição', 2)]

AULAS = [
    ('fis-ita-opt-00a', 'Amostra no papel: o projetor de duas lentes', projetor, BLOCOS_PROJETOR),
    ('fis-ita-opt-00b', 'Amostra no papel: a lente no líquido', liquido, BLOCOS_LIQUIDO),
    ('fis-ita-opt-00c', 'Amostra no papel: a fibra óptica', fibra, BLOCOS_FIBRA),
    ('fis-ita-opt-00d', 'Amostra no papel: o corredor de espelhos', corredor_aula, BLOCOS_CORREDOR),
    ('mat-ita-com-00a', 'Amostra no papel: as fichas no ladrilho', fichas, BLOCOS_FICHAS),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
