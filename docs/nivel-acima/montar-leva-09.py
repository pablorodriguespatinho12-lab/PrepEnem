# Leva 09 de aulas em blocos: gás de A a C, gelo com resistência, escada de barras, gelo no isopor e pneu.
# Receita: docs/nivel-acima/padrao-aprovado.md. Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-09.py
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
GELO = '#e8f4ff'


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


def sub(letra, indice):
    return f'{letra}<sub>{indice}</sub>'


# ================ 1. gás de A até C ================
def pv(x, y):
    """Ponto do gráfico: volume x em L, pressão y em 10⁵ Pa."""
    return 70 + 80 * x, 150 - 38 * y


def grafico(*extra, fundo=''):
    a, b, c = pv(1, 3), pv(3, 1), pv(3, 3)
    eixos = (seta(70, 150, 360, 150) + seta(70, 150, 70, 10) + rotulo(372, 155, 'V') + rotulo(56, 18, 'p')
             + rotulo(150, 168, '1') + rotulo(310, 168, '3') + rotulo(55, 117, '1') + rotulo(55, 41, '3'))
    guias = (traco(70, a[1], a[0], a[1], CINZA, 1.5) + traco(70, b[1], b[0], b[1], CINZA, 1.5)
             + traco(a[0], a[1], a[0], 150, CINZA, 1.5) + traco(b[0], b[1], b[0], 150, CINZA, 1.5))
    caminho = seta(*a, *b) + seta(*b, *c)
    nomes = rotulo(a[0], a[1] - 9, 'A') + rotulo(b[0] + 15, b[1] + 5, 'B') + rotulo(c[0] + 15, c[1] + 5, 'C')
    return desenho(172, fundo, eixos, guias, caminho, nomes, *extra)


def baixo(figura):
    return figura.replace('max-width:430px', 'max-width:330px')


def fatias():
    ret = quadro(150, 112, 160, 38, cor=AMARELO)
    tri = f'<path d="M150 112 L150 36 L310 112 Z" style="fill:{AZUL}" stroke="#333" stroke-width="2"/>'
    return ret + tri


pA, pB, VA, VB = sub('p', 'A'), sub('p', 'B'), sub('V', 'A'), sub('V', 'B')
UA, UC = sub('U', 'A'), sub('U', 'C')

gas = [
    longa('Um gás ideal monoatômico passa do estado A ao estado C em dois trechos. No primeiro, vai de A a B por uma reta '
          'no diagrama pressão × volume; no segundo, vai de B a C com o volume constante. Em A, a pressão é 3,0 × 10⁵ Pa '
          'e o volume é 1,0 L. Em B, o gás tem a mesma temperatura que tinha em A, e a pressão é um terço da pressão de A. '
          'Em C, a pressão volta a ser igual à de A. A energia interna desse gás vale U = (3/2) · n · R · T. Considere '
          '1 L = 10⁻³ m³. O calor líquido recebido pelo gás de A até C, em joules, é:',
          ['400', '900', '1 500', '1 750', '1 300'], tam=20),
    ('o desenho', grafico()
     + '<b>p</b>: pressão do gás (o empurrão nas paredes)<br><b>V</b>: volume (o espaço do gás)<br>'
       '<b>A, B, C</b>: três momentos do gás<br>de B para C a linha sobe em pé: o volume não muda'),
    ('o que o enunciado dá', f'em A: <b>{pA} = 3 × 10⁵ Pa</b> e <b>{VA} = 1 L</b><br>'
                             '(<b>Pa</b>, pascal: unidade de pressão; 10⁵ é 100 000)<br>'
                             'em B: mesma temperatura <b>T</b> de A; pressão = um terço<br>'
                             'em C: o volume de B e a pressão de A<br><b>monoatômico</b>: gás de átomos soltos<br><br>'
                             'quer: <b>Q</b>, o calor que entrou (menos o que saiu), em <b>J</b> (joule)'),
    ('para onde vai o calor', desenho(110, quadro(140, 20, 90, 70, cor=AZUL), rotulo(185, 60, 'gás'),
                                      seta(40, 55, 138, 55, VERMELHO), rotulo(80, 42, 'Q entra'),
                                      seta(232, 38, 320, 22), rotulo(330, 48, 'empurra: W'),
                                      seta(232, 72, 320, 88), rotulo(332, 108, 'guarda: ΔU'))
     + 'o calor que entra só tem dois destinos'
     + eq(('Q', 'calor'), '=', ('W', 'trabalho de empurrar'), '+', ('ΔU', 'energia guardada'))),
    ('o volume de B', 'no gás ideal: <b>p × V = n × R × T</b><br>(<b>n</b>: quantidade de gás; <b>R</b>: número fixo)<br>'
                      'de A para B, n, R e T não mudam: p × V também não<br>pressão de B: corte o 3 de A em 3 partes iguais e fique com 1'
     + contas(('um terço de A', [(pB, f'{fr(3, 3)} = 1 (× 10⁵ Pa)')]),
              ('mesmo p × V', [(f'{pA} × {VA}', f'{pB} × {VB}'), ('3 × 1', f'1 × {VB}'), (VB, '<b>3 L</b>')]))),
    ('os três pontos', grafico()
     + contas(('A: enunciado', [('p e V', '3 e 1')]), ('B: quadro anterior', [('p e V', '1 e 3')]),
              ('C: V de B, p de A', [('p e V', '3 e 3')]))),
    ('de onde vem o trabalho', desenho(112, quadro(60, 20, 150, 70, cor=AZUL), quadro(210, 20, 14, 70, cor='#999'),
                                       quadro(224, 20, 70, 70, tracejado=True), seta(226, 55, 292, 55),
                                       rotulo(135, 60, 'gás'), rotulo(260, 108, 'anda d'), rotulo(217, 14, 'tampa de área S'))
     + 'força na tampa: F = p × S<br>trabalho é força vezes distância:'
     + contas(('', [('W', 'F × d'), ('W', 'p × S × d'), ('W', 'p × (volume que cresceu)')]))
     + 'no gráfico, isso é a <b>área</b> embaixo da linha'),
    ('a área de A até B', baixo(grafico(rotulo(230, 136, 'retângulo'), rotulo(188, 98, 'triângulo'), fundo=fatias()))
     + contas(('V de 1 a 3', [('base', '3 − 1 = 2')]),
              ('p de 1 a 3', [('altura', '3 − 1 = 2')]),
              ('retângulo: altura 1', [(sub('W', 1), '2 × 1 = 2')]),
              ('meio quadrado', [(sub('W', 2), f'{fr("2 × 2", 2)} = {fr(4, 2)} = 2')]),
              ('as duas', [('W', '2 + 2 = <b>4</b>')]))),
    ('o trabalho em joules', 'de B a C o volume não cresce: trabalho <b>zero</b><br>'
                             'o 4 (área do quadro anterior) está em (10⁵ Pa) × L<br>1 L = 10⁻³ m³, e 10⁻³ é 0,001'
     + contas(('10⁵ × 10⁻³', [('1 de área', '100 000 × 0,001'), ('1 de área', f'{fr("100 000", "1 000")} = '
                                                                    f'{fr("100 000 ÷ 1 000", "1 000 ÷ 1 000")}'),
                             ('1 de área', '100 J')]),
              ('trabalho', [('W', '4 × 100'), ('W', '<b>400 J</b>')]))),
    ('a energia guardada em A', '<b>U</b>: energia interna, a que o gás tem dentro dele<br>'
                                'o enunciado dá U = (3/2) · n · R · T, e n × R × T é p × V'
     + eq(('U', 'energia interna'), '=', (fr(3, 2), 'três meios'), '×', ('p × V', 'pressão e volume'))
     + contas(('× 100: bloco 3', [('p × V', '3 × 1 × 100 = 300'), (UA, fr('3 × 300', 2)),
                              (UA, f'{fr(900, 2)} = <b>450 J</b> (2 × 450 = 900)')]))),
    ('a energia guardada em C', grafico()
     + contas(('× 100: bloco 3', [('p × V', '3 × 3 × 100 = 900'), (UC, fr('3 × 900', 2)),
                              (UC, f'{fr(2700, 2)} = <b>1350 J</b> (2 × 1350 = 2700)')]))),
    ('a resposta', contas(('U: bloco 4', [('ΔU', f'{UC} − {UA}'), ('ΔU', '1350 − 450 = 900 J')]),
                          ('W: bloco 3', [('Q', 'W + ΔU'), ('Q', '400 + 900'), ('Q', '<b>1 300 J</b>')]))
     + '<b>alternativa E</b>'),
]
BLOCOS_GAS = [('O que a questão dá', 3), ('Calor e pontos', 3), ('O trabalho', 3), ('A energia do gás', 2), ('A resposta', 1)]


# ================ 2. gelo com resistência ================
def copo(x, y, gelo, nome, fio=False):
    """Copo de 90 × 90; gelo = quantos cubinhos."""
    p = quadro(x, y + 25, 90, 65, cor=AZUL) + traco(x, y, x, y + 90) + traco(x + 90, y, x + 90, y + 90)
    p += ''.join(quadro(x + 8 + 27 * i, y + 28, 22, cor=GELO) for i in range(gelo))
    if fio:
        p += (f'<path d="M{x + 20} {y} L{x + 20} {y + 75} L{x + 32} {y + 62} L{x + 44} {y + 75} L{x + 56} {y + 62} '
              f'L{x + 70} {y + 75} L{x + 70} {y}" style="fill:none" stroke="{VERMELHO}" stroke-width="3"/>')
    return p + rotulo(x + 45, y + 108, nome, 16)


def calor_muda():
    return eq(('Q', 'calor, em cal'), '=', ('m', 'massa, em g'), '×', ('c', 'calor específico'), '×',
              ('ΔT', 'graus que muda'))


mg, Qs = sub('m', 'd'), sub('Q', 'sobra')
Pu = sub('P', 'útil')

resistencia = [
    longa('Num experimento, 200 g de gelo a −10 °C são colocados dentro de um recipiente isolado, de capacidade térmica '
          'desprezível, que contém 300 g de água a 30 °C. Espera-se o equilíbrio térmico. Em seguida, liga-se dentro do '
          'recipiente uma resistência elétrica de 900 W, da qual 80% da energia elétrica vira calor para o conteúdo (o '
          'resto se perde). A resistência fica ligada até que todo o conteúdo seja água líquida a 20 °C.',
          ['100', '56', '64', '80', '144'],
          [('Calor específico do gelo:', '0,5 cal/(g · °C)'), ('Calor específico da água:', '1,0 cal/(g · °C)'),
           ('Calor latente de fusão do gelo:', '80 cal/g'), ('Conversão:', '1 cal = 4 J')],
          'Quanto tempo, em segundos, a resistência fica ligada?', tam=18),
    ('o desenho', desenho(118, copo(30, 4, 3, '1º: junta'), seta(125, 50, 145, 50), copo(150, 4, 1, '2º: se acertam'),
                          seta(245, 50, 265, 50), copo(270, 4, 0, '3º: aquece', fio=True))
     + '<b>equilíbrio</b>: gelo e água chegam à mesma temperatura<br>'
       '<b>isolado, capacidade desprezível</b>: o pote não rouba calor<br>'
       '<b>resistência</b>: fio que esquenta quando ligado'),
    ('o que o enunciado dá', 'gelo: <b>200 g</b> a <b>−10 °C</b> &nbsp; água: <b>300 g</b> a <b>30 °C</b><br>'
                             'resistência: <b>P = 900 W</b>, e <b>80%</b> vira calor<br>(<b>W</b>, watt: joules por segundo)<br>'
                             'fim: tudo água a <b>20 °C</b><br><br>quer: <b>Δt</b>, os segundos ligada'),
    ('calor que muda a temperatura', '<b>c</b>: calor para 1 g subir 1 grau (a água pede 1 cal)'
     + contas(('1 g, 1 grau', [('Q', '1 cal')]), ('3 g, 1 grau', [('Q', '3 × 1 = 3 cal')]),
              ('3 g, 2 graus', [('Q', '3 × 1 × 2 = 6 cal')]))
     + calor_muda()),
    ('gelo e água até 0 °C', contas(
        ('sobe 10 graus', [(sub('Q', 'gelo'), '200 × 0,5 × 10'), ('0,5', f'{fr(5, 10)} (5 décimos)'), ('0,5 × 10', f'{fr("5 × 10", 10)} = {fr(50, 10)} = 5 (10 × 5 = 50)'),
                             (sub('Q', 'gelo'), '200 × 5 = <b>1000 cal</b>')]),
        ('água de 30 a 0', [(sub('Q', 'água'), '300 × 1 × 30'), (sub('Q', 'água'), '<b>9000 cal</b> (ela entrega)')]),
        ('o que sobra', [(Qs, '9000 − 1000 = <b>8000 cal</b>')]))),
    ('dá para derreter tudo?', 'a 0 °C o gelo ainda precisa de calor para virar água<br>'
                               '<b>L</b>: calor para derreter 1 g, sem mudar a temperatura'
     + contas(('1 g', [('Q', '80 cal')]), ('2 g', [('Q', '2 × 80 = 160 cal')]))
     + eq(('Q', 'calor'), '=', ('m', 'massa que derrete'), '×', ('L', '80 cal por g'))
     + contas(('o gelo todo', [('Q', '200 × 80 = 16 000 cal')]))
     + 'só sobraram 8000: <b>não derrete tudo</b>'),
    ('quanto derreteu', contas(('', [('8000', f'{mg} × 80')]),
                               ('÷ 80: solta o m', [(fr(8000, 80), fr(f'{mg} × {risca(80)}', risca(80))),
                                                        (mg, f'{fr("8000 ÷ 10", "80 ÷ 10")} = {fr(800, 8)}'),
                                                        (mg, '<b>100 g</b> (8 × 100 = 800)')]),
                               ('a 0 °C ficam', [('gelo', '200 − 100 = <b>100 g</b>'), ('água', '300 + 100 = <b>400 g</b>')]))),
    ('o que a resistência faz', desenho(112, copo(60, 4, 2, '100 g de gelo', fio=False), seta(165, 50, 215, 50),
                                        copo(230, 4, 0, '500 g de água', fio=True))
     + contas(('100 g: bloco 3', [(sub('Q', 1), '100 × 80 = 8000 cal')]),
              ('400 já água + 100 do gelo', [('água no fim', '400 + 100 = 500 g')]),
              ('de 0 a 20', [(sub('Q', 2), '500 × 1 × 20 = 10 000 cal')]),
              ('tudo', [('Q', '8000 + 10 000 = <b>18 000 cal</b>')]))),
    ('em joules', 'o watt conta em <b>J</b> (joule), então troque cal por J<br>1 cal vale 4 J'
     + contas(('18 000: quadro anterior', [('E', '18 000 × 4'), ('E', '<b>72 000 J</b>')]))),
    ('a potência que aproveita', '<b>80%</b> quer dizer 80 de cada 100'
     + desenho(52, ''.join(quadro(45 + 30 * i, 6, 30, cor=AMARELO if i < 8 else None) for i in range(10)),
               rotulo(165, 50, 'vira calor'), rotulo(315, 50, 'perde'))
     + contas(('80% de 900', [(Pu, fr('80 × 900', 100)), (Pu, f'{fr("72 000 ÷ 100", "100 ÷ 100")} = <b>720 W</b>')]))
     + 'ou seja, <b>720 J</b> a cada segundo'),
    ('energia e tempo', contas(('1 segundo', [('E', '720 J')]), ('2 segundos', [('E', '2 × 720 = 1440 J')]))
     + eq(('E', 'energia'), '=', (Pu, 'J por segundo'), '×', ('Δt', 'segundos'))
     + eq(('72 000', 'J, do bloco 4'), '=', ('720', 'W, quadro anterior'), '×', ('Δt', 'segundos'))),
    ('a resposta', contas(('÷ 720: solta o Δt', [(fr('72 000', 720), fr(f'{risca(720)} × Δt', risca(720)))]),
                          ('÷ 10: encurta', [('Δt', f'{fr("72 000 ÷ 10", "720 ÷ 10")} = {fr(7200, 72)}')]),
                          ('72 × 100 = 7200', [('Δt', '<b>100 s</b>')]))
     + '<br><b>alternativa A</b>'),
]
BLOCOS_RESISTENCIA = [('O que a questão dá', 3), ('Até 0 °C', 2), ('O gelo derrete', 2), ('O que falta', 2),
                      ('A resistência', 3)]


# ================ 3. escada de barras ================
def barra(x1, y1, x2, y2, cor='#333'):
    return traco(x1, y1, x2, y2, cor, 6)


def escada(rotulos=('', '', ''), destaque=False):
    p = quadro(10, 15, 34, 30, cor='#f5b7a8') + rotulo(27, 62, '100 °C', 15) + quadro(60, 128, 310, 12, cor=AZUL)
    p += rotulo(215, 158, 'frio: 0 °C', 15) + barra(44, 30, 110, 30)
    for i, x in enumerate((110, 190, 270)):
        p += barra(x, 30, x, 128, VERMELHO if destaque and i == 2 else '#333') + barra(x, 30, x + 80, 30)
        p += f'<circle cx="{x}" cy="30" r="6" style="fill:{AMARELO}" stroke="#333" stroke-width="2"/>'
        p += rotulo(x, 18, f'nó {i + 1}', 15) + rotulo(x + 33, 90, rotulos[i], 15)
    return desenho(162, p, rotulo(370, 22, '...', 24))


def resumo_rede(resto='R'):
    return desenho(120, barra(30, 30, 90, 30), quadro(90, 18, 70, 24, cor=AMARELO), rotulo(125, 35, '25'),
                   barra(160, 30, 300, 30), barra(200, 30, 200, 48), quadro(188, 48, 24, 46, cor=AMARELO),
                   rotulo(176, 75, '50'), barra(200, 94, 200, 108), barra(300, 30, 300, 48),
                   quadro(265, 48, 70, 46, cor=AZUL), rotulo(300, 76, resto), barra(300, 94, 300, 108),
                   barra(60, 108, 340, 108), rotulo(358, 76, 'resto'))


Rh, Rv, R1, R2 = sub('R', 'h'), sub('R', 'v'), sub('R', 1), sub('R', 2)
T1, T2, T3, F3 = sub('T', 1), sub('T', 2), sub('T', 3), sub('Φ', 3)

barras = [
    longa('Uma escada de barras, todas do mesmo material (k = 200 W/(m · K)) e todas com seção de 1,0 cm², é montada '
          'assim: uma barra horizontal de 0,50 m liga a fonte quente, mantida a 100 °C, ao 1º nó. Do 1º nó saem duas '
          'barras: uma vertical de 1,0 m, que vai até o reservatório frio, mantido a 0 °C, e outra horizontal de 0,50 m, '
          'que leva ao 2º nó. O 2º nó tem a mesma montagem do 1º (vertical de 1,0 m para o frio e horizontal de 0,50 m '
          'para o 3º nó), e o padrão se repete sem fim. O calor flui só ao longo das barras, em regime estável. Qual é, '
          'em watts, o fluxo de calor que passa pela barra vertical do 3º nó?',
          ['0,5', '0,25', '2,0', '12,5', '2 500'], tam=20),
    ('o desenho', escada(destaque=True)
     + '<b>nó</b>: o ponto onde as barras se encontram<br><b>seção</b>: a área do corte da barra (a grossura)<br>'
       '<b>regime estável</b>: as temperaturas já pararam de mudar<br>em vermelho, a barra que a questão pergunta'),
    ('o que o enunciado dá', 'material: <b>k = 200</b> (quanto ele deixa o calor passar)<br>'
                             'seção: <b>S = 1 cm²</b><br>barra deitada: <b>0,5 m</b> &nbsp; barra em pé: <b>1 m</b><br>'
                             'fonte: <b>100 °C</b> &nbsp; frio: <b>0 °C</b><br><br>'
                             f'quer: <b>{F3}</b> (Φ lê-se "fi"): o fluxo na barra em pé do nó 3<br>'
                             'fluxo é calor por segundo, em <b>W</b> (watt)'),
    ('o que muda o fluxo', 'fluxo: o calor que passa por segundo<br><b>exemplo inventado</b>: por uma barra passam 6 W<br>'
                           'mudando <b>uma</b> coisa de cada vez:'
     + contas(('material 2 vezes melhor (k)', [('fluxo', '6 × 2 = 12 W')]),
              ('2 barras lado a lado (S)', [('fluxo', '6 + 6 = 12 W')]),
              ('2 vezes a diferença (ΔT)', [('fluxo', '6 × 2 = 12 W')]),
              ('2 vezes o comprimento (L)', [('fluxo', f'{fr(6, 2)} = 3 W (2 × 3 = 6)')]))
     + 'k, S e ΔT multiplicam; L divide'),
    ('a resistência de uma barra', desenho(78, barra(50, 15, 140, 15), rotulo(95, 36, 'curta: passa mais'),
                                           barra(200, 15, 380, 15), rotulo(290, 36, 'comprida: passa menos'),
                                           barra(50, 62, 140, 62), traco(50, 62, 140, 62, '#333', 16),
                                           rotulo(250, 67, 'grossa: passa mais'))
     + 'o fluxo cresce com k, S e a diferença ΔT; cai com o comprimento L'
     + eq(('Φ', 'fluxo'), '=', (fr('k × S × ΔT', 'L'), 'lei de Fourier'))
     + eq(('Φ', 'fluxo'), '=', (fr('ΔT', 'R'), 'o mesmo, mais curto'), '&nbsp;', ('R', 'resistência'), '=',
          (fr('L', 'k × S'), 'quanto atrapalha'))),
    ('os números das barras', '1 m² é um quadrado de 100 × 100 cm: 10 000 cm²<br>× 100 em cima e embaixo tira a vírgula'
     + contas(('', [('S', f'{fr(1, "10 000")} m²'),
                    ('k × S', f'{fr(200, "10 000")} = {fr("200 ÷ 100", "10 000 ÷ 100")} = {fr(2, 100)}'), ('k × S', '0,02 (2 centésimos)')]),
              ('deitada', [(Rh, f'{fr("0,5 × 100", "0,02 × 100")} = {fr(50, 2)} = <b>25</b> (2 × 25 = 50)')]),
              ('em pé', [(Rv, f'{fr("1 × 100", "0,02 × 100")} = {fr(100, 2)} = <b>50</b> (2 × 50 = 100)')]))),
    ('uma depois da outra', desenho(54, barra(60, 20, 140, 20), barra(144, 20, 330, 20, CINZA),
                                    rotulo(100, 46, '25'), rotulo(237, 46, '50'))
     + 'as duas barras do bloco 2, em teste: viram uma mais comprida<br>as resistências <b>somam</b>'
     + contas(('em fila', [('R', f'{R1} + {R2}'), ('R', '25 + 50 = 75')]))
     + 'isso se chama ligação em <b>série</b>'),
    ('uma do lado da outra', 'ligação em <b>paralelo</b>: o calor se divide, os fluxos somam'
     + contas(('fluxos', [(fr('ΔT', 'R'), f'{fr("ΔT", R1)} + {fr("ΔT", R2)}')]),
              ('÷ ΔT nos dois lados', [(fr(1, 'R'), f'{fr(1, R1)} + {fr(1, R2)}')]),
              ('mesmo embaixo', [(fr(1, 'R'), fr(f'{R2} + {R1}', f'{R1} × {R2}'))]),
              ('vira os dois lados', [('R', f'<b>{fr(f"{R1} × {R2}", f"{R1} + {R2}")}</b>')]))),
    ('a escada sem fim', 'tire o primeiro degrau: o resto é <b>a mesma escada</b>, com a mesma R'
     + resumo_rede()
     + 'o 50 (em pé) e o resto estão lado a lado; o 25 (deitada) vem antes<br>(os dois números são do bloco 2)'
     + eq(('R', 'escada toda'), '=', ('25', 'deitada'), '+', (fr('50 × R', '50 + R'), '50 ao lado do resto'))),
    ('tirando a fração', contas(('− 25: isola a fração', [('R − 25', fr('50 × R', '50 + R'))]),
                                ('× (50 + R): tira a fração', [('(R − 25) × (50 + R)', '50 × R')]),
                                ('abre: 25 × 50 = 1250', [('50R + R² − 1250 − 25R', '50R')]),
                                ('− 50R: corta o 50R', [(f'{risca("50R")} + R² − 1250 − 25R', risca('50R')),
                                                          ('R² − 25R − 1250', '0')]))),
    ('a fórmula de Bhaskara', 'a equação do quadro anterior, na forma <b>a R² + b R + c = 0</b>:'
     + contas(('', [('1 × R² + (−25) × R + (−1250)', '0')]))
     + 'a = 1, b = −25 (então −b = 25), c = −1250'
     + eq(('R', 'o que falta'), '=', (fr('−b ± <span class="rz"><span>b² − 4ac</span></span>', '2a'), 'Bhaskara'))
     + contas(('dentro da raiz', [('b²', '25 × 25 = 625'), ('b² − 4ac', '625 − 4 × 1 × (−1250) = 625 + 5000 = 5625')]),
              ('75 × 75 = 5625', [('<span class="rz"><span>5625</span></span>', '<b>75</b>')]))
     ),
    ('qual dos dois', 'embaixo: 2a = 2 × 1 = 2'
     + contas(('com +', [('R', f'{fr("25 + 75", 2)} = {fr(100, 2)} = <b>50</b> (2 × 50 = 100)')]),
                             ('com −', [('R', f'{fr("25 − 75", 2)} = {fr("−50", 2)} = −25 (2 × −25 = −50)')]))
     + 'resistência negativa não existe: <b>R = 50</b>'
     + contas(('tira-prova', [('25 + ' + fr('50 × 50', '50 + 50'), f'25 + {fr(2500, 100)}'),
                              (fr('2500 ÷ 100', '100 ÷ 100'), '25'), ('R', '25 + 25 = 50 ✓')]))),
    ('a temperatura do nó 1', contas(('R = 50: bloco 4', [('Φ', f'{fr("100 − 0", 50)} = {fr(100, 50)} = 2 W'), ('50 × 2', '100')]),
                                     ('× R: solta o ΔT', [('Φ × R', f'{fr("ΔT", risca("R"))} × {risca("R")}')]),
                                     ('25: bloco 2', [('ΔT', '2 × 25 = 50 °C')]),
                                     ('nó 1', [(T1, '100 − 50 = <b>50 °C</b>')]))
     + 'o nó 1 ficou com <b>metade</b> da temperatura da fonte'),
    ('os outros nós', 'do nó 1 para a frente é a mesma escada, agora<br>com 50 °C na entrada: de novo metade a cada nó'
     + escada(('50 °C', '25 °C', '12,5 °C'), destaque=True)
     + contas(('metade', [(T2, f'{fr(50, 2)} = 25 (2 × 25 = 50)'),
                          (T3, f'{fr(25, 2)} = {fr("24 + 1", 2)} = 12 + 0,5 = <b>12,5</b>')]))),
    ('a resposta', 'a barra em pé do nó 3 vai de 12,5 °C até 0 °C'
     + contas(('50: bloco 2', [(F3, fr(f'{T3} − 0', Rv)), (F3, fr('12,5', 50))]),
              ('× 2: embaixo vira 100', [(F3, f'{fr("12,5 × 2", "50 × 2")} = {fr(25, 100)}'),
                                         (F3, '<b>0,25 W</b> (25 de 100)')]))
     + '<br><b>alternativa B</b>'),
]
BLOCOS_BARRAS = [('O que a questão dá', 3), ('Cada barra', 3), ('Juntando barras', 3), ('A escada toda', 3),
                 ('As temperaturas', 3)]


# ================ 4. gelo no isopor ================
def cubo_gelo(x, y):
    return quadro(x, y, 34, cor=GELO)


isopor = [
    longa('Num copo de isopor, que não troca calor com o ambiente, há 200 g de água a 30 °C. Coloca-se nele um cubo de '
          'gelo de 50 g a 0 °C e espera-se o equilíbrio. Dados: calor específico da água = 1 cal/(g·°C); calor para '
          'derreter o gelo = 80 cal por grama. A temperatura final da água no copo é de',
          ['8 °C', '24 °C', '10 °C', '0 °C', '15 °C'], tam=23),
    ('o desenho', desenho(135, quadro(90, 40, 100, 80, cor=AZUL), traco(90, 15, 90, 120), traco(190, 15, 190, 120),
                          cubo_gelo(260, 20), seta(255, 40, 195, 60), rotulo(140, 85, '200 g, 30°'),
                          rotulo(300, 70, 'gelo: 50 g, 0°'))
     + '<b>equilíbrio</b>: tudo chega à mesma temperatura<br><b>isopor</b>: o calor só passa entre a água e o gelo<br>'
       'a água esfria; o gelo derrete'),
    ('o que o enunciado dá', 'água: <b>200 g</b> a <b>30 °C</b> &nbsp; gelo: <b>50 g</b> a <b>0 °C</b><br>'
                             '<b>c = 1</b>: 1 g de água muda 1 grau com 1 cal<br>'
                             '<b>L = 80</b>: 1 g de gelo derrete com 80 cal<br>(<b>cal</b>, caloria: medida de calor)<br><br>'
                             'quer: <b>T</b>, a temperatura no fim'),
    ('calor que muda a temperatura', contas(('1 g, 1 grau', [('Q', '1 cal')]), ('3 g, 1 grau', [('Q', '3 × 1 = 3 cal')]),
                                            ('3 g, 2 graus', [('Q', '3 × 1 × 2 = 6 cal')]))
     + calor_muda()),
    ('o que a água tem para dar', 'se a água esfriasse até <b>0 °C</b>'
     + contas(('de 30 até 0', [('ΔT', '30 − 0 = 30')]),
              ('a água', [(sub('Q', 'água'), '200 × 1 × 30'), (sub('Q', 'água'), '<b>6000 cal</b>')]))),
    ('o que o gelo pede', 'derreter não esquenta: o gelo vira água ainda a 0 °C'
     + contas(('1 g', [('Q', '80 cal')]), ('2 g', [('Q', '2 × 80 = 160 cal')]))
     + eq(('Q', 'calor'), '=', ('m', 'massa de gelo'), '×', ('L', '80 cal por g'))
     + contas(('o cubo', [(sub('Q', 'gelo'), '50 × 80 = <b>4000 cal</b>')]))),
    ('sobra calor?', desenho(92, quadro(30, 8, 330, 26, cor=AZUL), rotulo(195, 27, 'a água dá 6000'),
                             quadro(30, 46, 220, 26, cor=GELO), rotulo(140, 65, 'derreter: 4000'),
                             quadro(250, 46, 110, 26, cor=AMARELO), rotulo(305, 65, 'sobra'))
     + contas(('dá − pede', [('Q', '6000 − 4000'), ('Q', '<b>2000 cal</b>')]))
     + 'o gelo derreteu <b>todo</b> e ainda há calor'),
    ('quem esquenta agora', 'faça de conta em etapas: a água desce até 0 °C e entrega 6000<br>'
                           '4000 derretem o gelo; os <b>2000</b> ainda não foram usados<br>'
                           'agora tudo é água a 0 °C, e os 2000 esquentam tudo'
     + desenho(80, quadro(60, 10, 200, 40, cor=AZUL), quadro(260, 10, 50, 40, cor=GELO), rotulo(160, 36, '200 g'),
               rotulo(285, 36, '50 g'), rotulo(185, 74, 'tudo junto, a partir de 0 °C'))
     + contas(('massa', [('m', '200 + 50'), ('m', '<b>250 g</b>')]))),
    ('os 2000 aquecem os 250 g', contas(('de 0 até T', [('ΔT', 'T − 0 = T')]))
     + calor_muda()
     + eq(('2000', 'o que sobrou'), '=', ('250', 'g de água'), '×', ('1', 'c'), '×', ('T', 'graus que sobe'))),
    ('a resposta', contas(('', [('2000', '250 × T')]),
                          ('÷ 250: solta o T', [(fr(2000, 250), fr(f'{risca(250)} × T', risca(250)))]),
                          ('÷ 10: encurta', [('T', f'{fr("2000 ÷ 10", "250 ÷ 10")} = {fr(200, 25)}')]),
                          ('25 × 8 = 200', [('T', '<b>8 °C</b>')]))
     + '<br><b>alternativa A</b>'),
]
BLOCOS_ISOPOR = [('O que a questão dá', 3), ('A água', 2), ('O gelo', 2), ('A temperatura final', 3)]


# ================ 5. pneu ================
def pneu(x, nome, graus):
    return (f'<circle cx="{x}" cy="60" r="48" style="fill:#bbb" stroke="#333" stroke-width="2.5"/>'
            f'<circle cx="{x}" cy="60" r="25" style="fill:#fffdf6" stroke="#333" stroke-width="2.5"/>'
            + rotulo(x, 65, graus, 16) + rotulo(x, 128, nome))


P1, P2, K1, K2 = sub('P', 1), sub('P', 2), sub('T', 1), sub('T', 2)

pneus = [
    longa('Um motorista calibra os pneus num posto de manhã, com o ar dentro deles a 27 °C, deixando a pressão em 30 psi. '
          'Depois de uma longa viagem num dia quente, o ar dentro do pneu chega a 57 °C. Considere que o volume do pneu '
          'não muda e que o ar se comporta como gás ideal. A pressão do pneu ao fim da viagem é de',
          ['63,3 psi', '30 psi', '27,3 psi', '3 psi', '33 psi'], tam=23),
    ('o desenho', desenho(135, pneu(100, 'de manhã', '27 °C'), seta(165, 60, 225, 60), pneu(290, 'depois', '57 °C'))
     + '<b>calibrar</b>: acertar a pressão do pneu<br>mesmo pneu, mesmo ar lá dentro<br>só o ar ficou mais quente'),
    ('o que o enunciado dá', f'antes: <b>{P1} = 30 psi</b> e <b>27 °C</b><br>(<b>psi</b>: unidade de pressão)<br>'
                             'depois: <b>57 °C</b><br>volume do pneu: <b>não muda</b><br><br>'
                             f'quer: <b>{P2}</b>, a pressão no fim'),
    ('por que kelvin', 'pressão: as partículas do ar batendo na parede<br>mais quente, batem mais forte<br>'
                       'o <b>zero kelvin (K)</b> é o frio onde esse bater acabaria<br>ele fica em −273 °C'
     + eq(('T', 'em kelvin'), '=', ('t', 'em °C'), '+', ('273', 'do zero K ao 0 °C'))),
    ('as duas temperaturas', desenho(80, seta(30, 40, 370, 40), traco(50, 30, 50, 50), traco(300, 30, 300, 50),
                                     traco(335, 30, 335, 50), rotulo(50, 70, '0 K'), rotulo(295, 70, '300 K'),
                                     rotulo(345, 20, '330 K'), rotulo(285, 20, '27 °C'))
     + contas(('de manhã', [(K1, '27 + 273'), (K1, '<b>300 K</b>')]),
              ('depois', [(K2, '57 + 273'), (K2, '<b>330 K</b>')]))),
    ('de onde vem a lei do gás', 'p vem das batidas na parede. <b>Exemplo inventado</b>: p = 10'
     + contas(('2 vezes mais ar (n)', [('p', '10 × 2 = 20')]),
              ('2 vezes os kelvin (T)', [('p', '10 × 2 = 20')]),
              ('2 vezes o espaço (V)', [('p', f'{fr(10, 2)} = 5 (2 × 5 = 10)')]))
     + 'n e T multiplicam, V divide; <b>R</b> é o número fixo que acerta as unidades'
     + contas(('', [('p', fr('n × R × T', 'V'))]), ('× V nos dois lados', [('p × V', 'n × R × T')]))),
    ('a regra do pneu', 'gás ideal: <b>p × V = n × R × T</b>'
     + contas(('÷ T e ÷ V nos dois', [(fr('p', 'T'), fr('n × R', 'V'))]))
     + 'n, R e V não mudam: <b>p dividido por T fica igual</b>'
     + eq((fr(P1, K1), 'de manhã'), '=', (fr(P2, K2), 'depois'))
     + 'exemplo: com o dobro de kelvin, o dobro de pressão'),
    ('com os números', eq((fr(30, 300), 'de manhã'), '=', (fr(P2, 330), 'depois'))
     + '30 é do enunciado; 300 e 330 são os kelvin do bloco 2'
     + contas(('× 330: solta o P', [(fr(30, 300) + ' × 330', f'{fr(P2, risca(330))} × {risca(330)}'),
                                        (P2, fr('30 × 330', 300))]))),
    ('a resposta', contas(('÷ 30: encurta', [(P2, f'{fr("30 ÷ 30", "300 ÷ 30")} × 330 = {fr(1, 10)} × 330')]),
                          ('10 × 33 = 330', [(P2, f'{fr(330, 10)} = <b>33 psi</b>')]))
     + contas(('conferindo', [('subida em K', '330 − 300 = 30 (de 300)'), ('subida em psi', '33 − 30 = 3 (de 30)')]))
     + '1 em cada 10 nas duas<br><b>alternativa E</b>'),
]
BLOCOS_PNEUS = [('O que a questão dá', 3), ('Kelvin', 2), ('A lei do gás', 2), ('A pressão', 2)]


AULAS = [
    ('fis-ita-ter-00b', 'Amostra no papel: o gás de A até C', gas, BLOCOS_GAS),
    ('fis-ita-ter-00c', 'Amostra no papel: gelo, água e resistência', resistencia, BLOCOS_RESISTENCIA),
    ('fis-ita-ter-00d', 'Amostra no papel: a escada de barras', barras, BLOCOS_BARRAS),
    ('fis-ter-01', 'Amostra no papel: gelo no copo de isopor', isopor, BLOCOS_ISOPOR),
    ('fis-ter-02', 'Amostra no papel: o pneu que esquenta', pneus, BLOCOS_PNEUS),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
