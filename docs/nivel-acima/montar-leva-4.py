# Leva 4 de aulas em blocos: chuveiro, projetor, velocidade, figurinhas e silêncio (questões que já existem).
# Receita: docs/nivel-acima/padrao-aprovado.md. Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-4.py
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

VERMELHO = '#c0392b'
CINZA = '#999999'


def circulo(x, y, r, cor=AMARELO):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2.5"/>'


def forma(pontos, cor=AMARELO):
    d = ' L'.join(f'{x} {y}' for x, y in pontos)
    return f'<path d="M{d} Z" style="fill:{cor}" stroke="#333" stroke-width="2.5"/>'


# ================ 1. chuveiro ================
def tomada(x, y, volts, cor='none'):
    return (quadro(x, y, 70, 46, cor=cor) + circulo(x + 22, y + 23, 5, '#333') + circulo(x + 48, y + 23, 5, '#333')
            + rotulo(x + 35, y + 66, volts, 18))


def ducha(x, y):
    gotas = ''.join(traco(x + d, y + 34, x + d, y + 56, '#3b7dd8', 2) for d in (12, 30, 48))
    return forma([(x, y + 26), (x + 14, y), (x + 46, y), (x + 60, y + 26)]) + gotas


def cargas(n):
    return ''.join(circulo(150 + 45 * k, 30, 12) + rotulo(150 + 45 * k, 62, '3', 17) for k in range(n))


U1, U2, I1, I2, P1, P2 = ('U<sub>1</sub>', 'U<sub>2</sub>', 'i<sub>1</sub>', 'i<sub>2</sub>',
                          'P<sub>1</sub>', 'P<sub>2</sub>')

chuveiro = [
    questao('Um chuveiro elétrico tem na etiqueta: 220 V e 4 400 W. Numa casa nova, ele é ligado por engano numa '
            'tomada de 110 V. Considere que a resistência do chuveiro não muda. A potência do chuveiro ligado em 110 V é de',
            ['1 100 W', '2 200 W', '4 400 W', '8 800 W', '550 W']),
    ('o desenho', desenho(130, tomada(40, 8, '220 V (certa)'), ducha(165, 20), tomada(280, 8, '110 V (engano)', AMARELO),
                          seta(112, 31, 160, 31), seta(278, 31, 230, 31), rotulo(195, 100, 'o mesmo chuveiro'))
     + '<b>V</b> (volt): o empurrão que a tomada dá<br><b>W</b> (watt): energia gasta a cada segundo, a <b>potência</b>'),
    ('o que o enunciado dá', f'tomada certa: <b>{U1} = 220 V</b> e <b>{P1} = 4 400 W</b><br>'
                             f'tomada errada: <b>{U2} = 110 V</b><br>a resistência <b>R</b> do chuveiro é a mesma nas duas<br><br>'
                             f'quer: <b>{P2}</b>, a potência na tomada errada<br>(o 1 marca a certa, o 2 marca a errada)'),
    ('de onde vem a potência', 'a corrente é uma fila de cargas; cada uma deixa energia no chuveiro'
     + desenho(70, cargas(3), seta(80, 30, 130, 30))
     + 'o empurrão diz quanto <b>cada carga</b> deixa: aqui, 3<br>passam <b>3</b> cargas por segundo: 3 × 3 = 9 por segundo'
     + eq(('P', 'potência'), '=', ('U', 'empurrão'), '×', ('i', 'cargas por segundo'))
     + '<b>i</b> é a corrente, medida em <b>A</b> (ampère)'),
    ('de onde vem a corrente', '<b>resistência R</b>: o quanto o chuveiro segura a corrente, em <b>Ω</b> (ohm)'
     + desenho(62, quadro(90, 8, 210, 26), quadro(165, 8, 60, 26, cor=AMARELO), seta(40, 21, 88, 21),
               seta(302, 21, 350, 21), rotulo(195, 56, 'R segura a passagem'))
     + 'exemplo inventado: R = 10, cada 10 de empurrão faz passar 1'
     + contas(('empurrão 20', [('i', f'{fr("20 ÷ 10", "10 ÷ 10")} = 2')]),
              ('empurrão 40', [('i', f'{fr("40 ÷ 10", "10 ÷ 10")} = 4')]))
     + eq(('U', 'empurrão'), '=', ('R', 'resistência'), '×', ('i', 'corrente'))),
    ('a corrente na tomada certa', eq((P1, 'potência'), '=', (U1, 'empurrão'), '×', (I1, 'corrente'))
     + contas(('com números', [('4400', f'220 × {I1}')]),
              ('÷ 220 nos dois lados', [(fr(4400, 220), fr(f'{risca(220)} × {I1}', risca(220)))]),
              ('', [(I1, f'{fr("4400 ÷ 220", "220 ÷ 220")} = <b>20 A</b>')]),
              ('porque', [('220 × 20', '2200 + 2200 = 4400 ✓')]))),
    ('a resistência do chuveiro', eq((U1, 'empurrão'), '=', ('R', 'resistência'), '×', (I1, 'corrente'))
     + contas(('com números', [('220', 'R × 20')]),
              ('÷ 20 nos dois lados', [(fr(220, 20), fr(f'R × {risca(20)}', risca(20)))]),
              ('', [('R', f'{fr("220 ÷ 20", "20 ÷ 20")} = <b>11 Ω</b>')]))
     + 'esse 11 vale nas duas tomadas'),
    ('a corrente na tomada errada', desenho(88, tomada(100, 4, '110 V'), ducha(240, 8), seta(174, 27, 236, 27),
                                            rotulo(270, 84, 'R = 11 Ω'))
     + eq((U2, 'empurrão'), '=', ('R', 'resistência'), '×', (I2, 'corrente nova'))
     + contas(('com números', [('110', f'11 × {I2}')]),
              ('÷ 11 nos dois lados', [(I2, f'{fr("110 ÷ 11", "11 ÷ 11")} = <b>10 A</b>')]))),
    ('a potência na tomada errada', eq((P2, 'potência nova'), '=', (U2, 'empurrão'), '×', (I2, 'corrente'))
     + eq((P2, 'potência nova'), '=', ('110', 'volts'), '×', ('10', 'ampères'))
     + eq((P2, 'potência nova'), '=', ('1 100 W', 'watts'))),
    ('a resposta', 'por que não é a metade? caíram <b>duas</b> coisas pela metade:<br>o empurrão (220 para 110) '
                   'e a corrente (20 para 10)'
     + desenho(100, quadro(150, 6, 45, cor=AMARELO), quadro(195, 6, 45), quadro(150, 51, 45), quadro(195, 51, 45))
     + 'metade da metade é <b>1 de 4 pedaços</b>'
     + contas(('conferindo', [(P2, f'{fr(4400, 4)}'), (P2, f'{fr("4400 ÷ 4", "4 ÷ 4")} = 1 100 W ✓')]))
     + '<b>alternativa A</b>'),
]
BLOCOS_CHUVEIRO = [('O que a questão dá', 3), ('De onde vêm as fórmulas', 2), ('A tomada certa', 2),
                   ('A tomada errada', 2), ('A resposta', 1)]


# ================ 2. projetor ================
EIXO = 70


def lente(x=130):
    return (f'<path d="M{x} 12 Q{x + 18} {EIXO} {x} 128 Q{x - 18} {EIXO} {x} 12 Z" '
            f'style="fill:none" stroke="#333" stroke-width="2.5"/>')


def banco():
    return traco(20, EIXO, 375, EIXO, CINZA, 1.5) + lente()


def foco():
    return circulo(175, EIXO, 4, '#333') + rotulo(178, EIXO - 9, 'F')


def parede():
    return traco(360, 8, 360, 148, '#333', 5)


def slide():
    return seta(74, EIXO, 74, 54, VERMELHO, 3)


def raio():
    return traco(74, 54, 130, 54) + traco(130, 54, 360, 135.8) + seta(360, EIXO, 360, 135.8, VERMELHO, 3)


def triangulos():
    return (forma([(130, 54), (130, EIXO), (175, EIXO)]) + forma([(175, EIXO), (360, EIXO), (360, 135.8)], '#bcd9f5'))


projetor = [
    questao('Um projetor antigo de slides usa uma lente convergente de distância focal 10 cm. A imagem nítida de um '
            'slide aparece numa parede a 4 m da lente. A figura no slide tem 2 cm de altura. A altura dessa figura '
            'projetada na parede é de', ['80 cm', '40 cm', '2 cm', '78 cm', '39 cm']),
    ('o desenho', desenho(165, banco(), slide(), parede(), seta(360, EIXO, 360, 135.8, VERMELHO, 3),
                          rotulo(70, 44, 'slide'), rotulo(130, 145, 'lente'), rotulo(335, 160, 'parede'))
     + '<b>lente convergente</b>: junta a luz que passa por ela<br>a figura chega na parede maior e de cabeça para baixo'
       '<br>(desenho fora de escala)'),
    ('o que o enunciado dá', 'distância focal: <b>f = 10 cm</b><br>altura no slide: <b>o = 2 cm</b> (o de objeto)<br>'
                             'da lente à parede: <b>4 m</b><br>os outros dados estão em cm, e 1 m tem 100 cm'
     + contas(('em cm', [('4 m', '4 × 100 cm'), ('4 m', '<b>400 cm</b>')]))
     + 'quer: a altura na parede, <b>i</b> (i de imagem)'),
    ('o que é o foco', desenho(140, banco(), foco(), traco(30, 40, 130, 40), traco(130, 40, 220, 100),
                               traco(30, 100, 130, 100), traco(130, 100, 220, 40), seta(40, 40, 80, 40),
                               seta(40, 100, 80, 100), seta(130, 135, 175, 135), seta(175, 135, 130, 135),
                               rotulo(205, 139, '10 cm'))
     + 'raio que chega <b>deitado</b> (paralelo à linha do meio) sai da lente passando pelo ponto <b>F</b>, o foco<br>'
       '<b>distância focal f</b>: da lente até F'),
    ('o raio que sai do topo do slide', desenho(152, banco(), foco(), slide(), parede(), raio(), rotulo(66, 44, 'o'),
                                                rotulo(375, 108, 'i'))
     + 'o pé da figura fica na linha do meio<br>ele sai do topo, vai deitado, dobra na lente e passa em F<br>a imagem é <b>nítida</b>: toda a luz do topo '
       'cai no mesmo ponto da parede<br>então onde esse raio bate é a ponta da figura projetada'),
    ('dois triângulos', desenho(155, triangulos(), banco(), foco(), parede(), raio(), rotulo(116, 66, 'o'),
                                rotulo(375, 108, 'i'), rotulo(152, 88, 'f'), rotulo(267, 62, 'o resto'))
     + 'a mesma reta atravessa F: os dois triângulos têm o <b>mesmo formato</b>, um pequeno e um grande<br><br>'
       'o deitado do pequeno é <b>f</b>, o em pé é <b>o</b><br>o em pé do grande é <b>i</b>'),
    ('mesmo formato, em números', 'no pequeno: deitado <b>10</b>, em pé <b>2</b>'
     + contas(('2 vezes mais comprido', [('deitado', '2 × 10 = 20'), ('em pé', '2 × 2 = 4')]),
              ('3 vezes mais comprido', [('deitado', '3 × 10 = 30'), ('em pé', '3 × 2 = 6')]))
     + 'quantas vezes o deitado cresce, tantas vezes o em pé cresce<br>falta saber o deitado do triângulo grande'),
    ('quantas vezes é maior', desenho(70, traco(20, 30, 65, 30, '#333', 7), traco(65, 30, 370, 30, '#3b7dd8', 7),
                                      rotulo(42, 18, '10'), rotulo(218, 18, 'o resto'), rotulo(195, 60, '400 cm da lente à parede'))
     + 'o deitado grande é o que sobra depois de F'
     + contas(('o resto', [('grande', '400 − 10'), ('grande', '<b>390 cm</b>')]),
              ('quantas vezes o 10', [('N', fr(390, 10)), ('N', f'{fr("390 ÷ 10", "10 ÷ 10")} = <b>39</b>')]))),
    ('a altura na parede', 'em pé também cresce 39 vezes: i é 39 vezes o'
     + eq((fr('i', 'o'), 'vezes em pé'), '=', (fr('400 − f', 'f'), 'vezes deitado'))
     + contas(('o = 2 e f = 10', [(fr('i', 2), fr('400 − 10', 10)),
                                  (fr('i', 2), f'{fr("390 ÷ 10", "10 ÷ 10")} = 39')]),
              ('× 2 nos dois lados', [(f'{fr("i", risca(2))} × {risca(2)}', '39 × 2'), ('i', '<b>78 cm</b>')]))),
    ('a resposta', 'a figura projetada tem <b>78 cm</b><br><br>'
                   '39 é quantas vezes ela cresce, não é a altura<br>80 sairia de usar os 400 inteiros, sem tirar o 10 '
                   'que vai da lente até F<br><br><b>alternativa D</b>'),
]
BLOCOS_PROJETOR = [('O que a questão dá', 3), ('O caminho da luz', 2), ('Os triângulos', 3), ('A resposta', 2)]


# ================ 3. velocidade ================
def px(t):
    return 50 + 7.5 * t


def py(v):
    return 115 - 4.5 * v


TREM = [(px(0), py(0)), (px(10), py(20)), (px(30), py(20)), (px(40), py(0))]


def eixos():
    return (seta(px(0), py(0), 375, py(0)) + seta(px(0), py(0), px(0), 8) + rotulo(24, 14, 'V (m/s)')
            + rotulo(372, 105, 't (s)') + rotulo(32, py(20) + 5, '20') + rotulo(36, 130, '0')
            + ''.join(rotulo(px(t), 134, str(t)) for t in (10, 30, 40)))


def linha_trem():
    return ''.join(traco(*a, *b, '#333', 3) for a, b in zip(TREM, TREM[1:]))


def pinta(*indices):
    pedacos = [
        [(px(0), py(0)), (px(10), py(20)), (px(10), py(0))],
        [(px(10), py(0)), (px(10), py(20)), (px(30), py(20)), (px(30), py(0))],
        [(px(30), py(0)), (px(30), py(20)), (px(40), py(0))],
    ]
    return ''.join(forma(pedacos[i]) for i in indices)


def grafico(*pintados, extra=''):
    return desenho(140, pinta(*pintados), eixos(), linha_trem(), extra)


S1, S2, S3 = 'ΔS<sub>1</sub>', 'ΔS<sub>2</sub>', 'ΔS<sub>3</sub>'

velocidade = [
    questao('O gráfico da velocidade de um trem em função do tempo tem três trechos retos: a velocidade sobe de 0 a '
            '20 m/s em 10 s; depois fica em 20 m/s durante 20 s; e por fim cai de 20 m/s a 0 em 10 s, quando o trem '
            'para. Qual é a distância percorrida pelo trem?', ['200 m', '400 m', '600 m', '800 m', '1 200 m']),
    ('o desenho', grafico(extra=rotulo(px(3), 55, 'sobe') + rotulo(px(20), 16, 'fica igual') + rotulo(px(38), 55, 'cai'))
     + 'de lado, o tempo <b>t</b>, em segundos (s)<br>para cima, a velocidade <b>V</b><br>'
       '<b>20 m/s</b>: anda 20 metros em cada segundo'),
    ('o que o enunciado dá', contas(('1º trecho', [('V', 'de 0 a 20 m/s'), ('ΔT', '10 s')]),
                                    ('2º trecho', [('V', '20 m/s, parado nesse valor'), ('ΔT', '20 s')]),
                                    ('3º trecho', [('V', 'de 20 m/s a 0'), ('ΔT', '10 s')]))
     + '<b>ΔT</b>: quanto tempo durou<br>quer: <b>ΔS</b>, a distância andada ao todo'),
    ('um segundo de cada vez', 'a 20 m/s, cada segundo vale 20 metros'
     + desenho(105, *[quadro(135 + 42 * k, 8, 42, 70, cor=AMARELO) + rotulo(156 + 42 * k, 48, '20 m') for k in range(3)],
               rotulo(198, 98, '1 s, 1 s, 1 s'))
     + contas(('1 segundo', [('ΔS', '20 × 1 = 20 m')]), ('2 segundos', [('ΔS', '20 × 2 = 40 m')]),
              ('3 segundos', [('ΔS', '20 × 3 = 60 m')]))),
    ('a distância é a área', desenho(110, quadro(110, 10, 180, 70, cor=AMARELO), rotulo(88, 50, 'V'),
                                     rotulo(200, 100, 'ΔT'), rotulo(200, 50, 'área = ΔS'))
     + eq(('ΔS', 'distância'), '=', ('V', 'altura'), '×', ('ΔT', 'largura'))
     + 'altura × largura é a <b>área</b> do retângulo:<br>no gráfico, a distância é o espaço embaixo da linha'),
    ('e quando a velocidade muda?', 'corte a subida em fatias finas: cada fatia é um retângulo'
     + desenho(110, *[quadro(95 + 25 * k, 95 - 10.5 * (k + 0.5), 25, 10.5 * (k + 0.5), cor=AMARELO) for k in range(8)],
               traco(95, 95, 295, 11, '#333', 3))
     + 'sobe 20 m/s em 10 s: 2 m/s por segundo<br>fatia de 4 s a 5 s: V vai de 4 × 2 = 8 a 5 × 2 = 10, perto de 9'
     + contas(('essa fatia', [('distância', '9 × 1 = 9 m')]))
     + 'somando todas: a área embaixo da linha'),
    ('o trecho do meio', grafico(1, extra=rotulo(px(20), 75, 'retângulo'))
     + eq((S2, 'distância do meio'), '=', ('V', 'altura'), '×', ('ΔT', 'largura'))
     + eq((S2, 'distância do meio'), '=', ('20 × 20', 'm/s e s'), '=', ('400 m', 'metros'))),
    ('a subida', desenho(105, quadro(150, 8, 90, 80), forma([(150, 88), (240, 8), (240, 88)]), rotulo(195, 103, '10 s'),
                         rotulo(128, 52, '20'))
     + 'o triângulo é <b>metade</b> do retângulo'
     + contas(('subida', [(S1, fr('10 × 20', 2)), (S1, fr(200, 2)), (S1, f'{fr("200 ÷ 2", "2 ÷ 2")} = <b>100 m</b>')]))),
    ('a descida', grafico(2)
     + 'mesmo triângulo virado: 10 s de largura, 20 de altura'
     + contas(('descida', [(S3, fr('10 × 20', 2)), (S3, fr(200, 2)), (S3, f'{fr("200 ÷ 2", "2 ÷ 2")} = <b>100 m</b>')]))),
    ('a resposta', grafico(0, 1, 2, extra=rotulo(px(7), 100, '100') + rotulo(px(20), 75, '400') + rotulo(px(33), 100, '100'))
     + eq(('ΔS', 'ao todo'), '=', (S1, 'subida'), '+', (S2, 'meio'), '+', (S3, 'descida'))
     + eq(('ΔS', 'ao todo'), '=', ('100 + 400 + 100', 'metros'), '=', ('600 m', 'alternativa C'))),
]
BLOCOS_VELOCIDADE = [('O que a questão dá', 3), ('Distância no gráfico', 3), ('Cada trecho', 3), ('A resposta', 1)]


# ================ 4. figurinhas ================
def barra(y, nome, partes, larg, pinta_ultima=False, x=80):
    out = rotulo(45, y + 21, nome, 18)
    for k in range(partes):
        cor = AMARELO if pinta_ultima and k == partes - 1 else None
        out += quadro(x + larg * k, y, larg, 30, cor=cor)
    return out


def grupos(y, nome, n, larg, valor, cor=None):
    return (rotulo(40, y + 21, nome, 18)
            + ''.join(quadro(72 + larg * k, y, larg, 30, cor=cor) + rotulo(72 + larg * k + larg / 2, y + 21, str(valor))
                      for k in range(n)))


figurinhas = [
    questao('Ana, Bia e Caio guardam figurinhas, cada um com uma quantidade inteira. Ana tem 20% a mais do que Bia, e '
            'Bia tem 25% a menos do que Caio. Juntos, eles têm mais de 100 e menos de 400 figurinhas. Quantos valores '
            'diferentes o total de figurinhas pode ter?', ['5', '6', '7', '8', '19']),
    ('o que o enunciado dá', 'Ana: <b>20% a mais</b> que Bia<br>Bia: <b>25% a menos</b> que Caio<br>'
                             'total <b>T</b>: mais de 100 e menos de 400<br>quantidade <b>inteira</b>: não existe meia figurinha<br><br>'
                             '<b>%</b> (por cento): quantos de cada 100<br><br>quer: <b>quantos totais</b> diferentes servem'),
    ('Bia e Caio', contas(('25% a menos', [('25%', fr(25, 100)), ('25%', f'{fr("25 ÷ 25", "100 ÷ 25")} = {fr(1, 4)}')]))
     + 'corte o Caio em <b>4</b> grupos iguais e tire <b>1</b>: sobra a Bia'
     + desenho(80, barra(4, 'Caio', 4, 56, True), barra(44, 'Bia', 3, 56))
     + 'Bia tem <b>3</b> desses grupos<br>o grupo que falta é Caio − Bia: um número inteiro'),
    ('Ana e Bia', contas(('20% a mais', [('20%', fr(20, 100)), ('20%', f'{fr("20 ÷ 20", "100 ÷ 20")} = {fr(1, 5)}')]))
     + 'corte a Bia em <b>5</b> grupos iguais; a Ana tem esses 5 e mais <b>1</b>'
     + desenho(80, barra(4, 'Bia', 5, 45), barra(44, 'Ana', 6, 45, True))
     + contas(('se a Bia tivesse 100', [('1 grupo', f'{fr(100, 5)} = 20')]))
     + '1 grupo a mais é 20 a mais de cada 100<br>esse grupo é Ana − Bia: também inteiro'),
    ('quantas a Bia pode ter', 'a Bia precisa se dividir em <b>3</b> grupos iguais<br>e também em <b>5</b> grupos iguais, '
                               'sem cortar figurinha'
     + contas(('de 3 em 3', [('B', '3, 6, 9, 12, <b>15</b>, ... 30')]), ('de 5 em 5', [('B', '5, 10, <b>15</b>, ... 30')]))
     + 'o primeiro que está nas duas listas é <b>15</b><br>depois vêm 30, 45, 60: de 15 em 15'),
    ('com a Bia em 15', desenho(125, grupos(4, 'Caio', 4, 60, 5), grupos(46, 'Bia', 3, 60, 5), grupos(88, 'Ana', 6, 50, 3))
     + contas(('Bia: 15 em 3 grupos', [('grupo', f'{fr(15, 3)} = 5')]),
              ('Caio: 4 desses grupos', [('C', '4 × 5 = <b>20</b>')]),
              ('Bia: 15 em 5 grupos', [('grupo', f'{fr(15, 5)} = 3')]),
              ('Ana: 6 desses grupos', [('A', '6 × 3 = <b>18</b>')]))),
    ('o primeiro total', contas(('juntos', [('T', 'A + B + C'), ('T', '18 + 15 + 20'), ('T', '<b>53</b>')]))
     + '53 não passa de 100: este não serve'),
    ('a Bia dobra, triplica', 'Bia de 15 para 30: cada grupo dobra'
     + contas(('tudo dobra', [('A', '2 × 18 = 36'), ('B', '2 × 15 = 30'), ('C', '2 × 20 = 40')]), ('Bia 15', [('T', '18 + 15 + 20 = 53 = 53 × 1')]), ('Bia 30', [('T', '36 + 30 + 40 = 106 = 53 × 2')]))
     + eq(('T', 'total'), '=', ('53', 'um conjunto'), '×', ('N', 'quantos conjuntos'))
     + 'N é 1, 2, 3, 4... (inteiro)'),
    ('dentro dos limites', 'o total tem que passar de 100 e ficar abaixo de 400'
     + contas(('N = 1', [('T', '53 × 1 = 53 ✗')]), ('N = 2', [('T', '53 × 2 = 106 ✓')]),
              ('N = 7', [('T', '53 × 7 = 371 ✓')]), ('N = 8', [('T', '53 × 8 = 424 ✗')]))
     + 'o total só cresce: de N = 2 até N = 7, todos servem'),
    ('a resposta', contas(('N = 2, 3, 4', [('T', '106, 159, 212')]), ('N = 5, 6, 7', [('T', '265, 318, 371')]))
     + 'são 3 numa linha e 3 na outra'
     + contas(('quantos', [('valores', '3 + 3'), ('valores', '<b>6</b>')]))
     + '<b>alternativa B</b>'),
]
BLOCOS_FIGURINHAS = [('O que a questão dá', 2), ('As porcentagens', 2), ('Sem cortar figurinha', 2),
                     ('Os totais', 3), ('A resposta', 1)]


# ================ 5. silêncio ================
def onda(x, y, meia, amp, n, cor='#333', inverte=False):
    """n meias ondas a partir de x; começa subindo (crista), ou descendo se inverte."""
    d = f'M{x} {y}'
    for k in range(n):
        sobe = (k % 2 == 0) != inverte
        d += f' Q{x + meia * (k + 0.5)} {y - 2 * amp if sobe else y + 2 * amp} {x + meia * (k + 1)} {y}'
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="2.5"/>'


def falante(x, y):
    return quadro(x, y, 16, 22, cor=AMARELO) + forma([(x + 16, y + 4), (x + 34, y - 8), (x + 34, y + 30), (x + 16, y + 18)])


def cena_som():
    return (falante(40, 14) + falante(40, 90) + circulo(320, 52, 13) + rotulo(320, 84, 'ouvinte')
            + seta(80, 25, 305, 48) + seta(80, 101, 305, 60) + rotulo(195, 24, 'd₁')
            + rotulo(195, 104, 'd₂'))


def seta_dupla(x1, x2, y, nome):
    return seta(x1, y, x2, y, VERMELHO) + seta(x2, y, x1, y, VERMELHO) + rotulo((x1 + x2) / 2, y + 19, nome)


LB = 'λ'

silencio = [
    questao('Dois alto-falantes iguais emitem a mesma nota de 340 Hz, em fase (as ondas saem sempre iguais, no mesmo '
            'instante). A velocidade do som é 340 m/s. Qual é a menor diferença entre as distâncias de um ouvinte aos '
            'dois alto-falantes para que ele ouça silêncio?', ['0,25 m', '0,5 m', '1 m', '2 m', '340 m']),
    ('o desenho', desenho(122, cena_som())
     + '<b>d<sub>1</sub></b> e <b>d<sub>2</sub></b>: o caminho de cada falante até o ouvido<br>'
       'o som é <b>onda</b>: o ar aperta e afrouxa, sem parar<br>no desenho, em cima é aperto e embaixo é folga'
     + desenho(60, onda(75, 30, 30, 18, 8))),
    ('o que o enunciado dá', 'nota: <b>f = 340 Hz</b><br><b>Hz</b> (hertz): quantas ondas saem em 1 segundo<br>'
                             'velocidade do som: <b>V = 340 m/s</b> (metros por segundo)<br><b>em fase</b>: as duas saem iguais, juntas<br><br>'
                             'quer: a menor <b>Δd = d<sub>2</sub> − d<sub>1</sub></b><br>(<b>Δd</b>, lê-se "delta d": um caminho menos o outro)'),
    ('o tamanho de uma onda', desenho(105, onda(75, 38, 60, 22, 4), seta_dupla(75, 195, 82, '1 onda'),
                                      rotulo(105, 12, 'crista'), rotulo(165, 74, 'vale'))
     + '<b>crista</b>: o alto &nbsp; <b>vale</b>: o fundo<br><b>λ</b> (lê-se "lambda"): o comprimento de 1 onda inteira,<br>'
       'com uma crista e um vale'),
    ('de onde vem a velocidade', 'se cada onda mede <b>2 m</b> e saem <b>3</b> em 1 segundo'
     + desenho(95, onda(75, 32, 40, 18, 6), seta_dupla(75, 155, 60, '2 m'), seta_dupla(155, 235, 60, '2 m'),
               seta_dupla(235, 315, 60, '2 m'))
     + 'em 1 segundo o som andou 3 × 2 = 6 m: 6 m/s'
     + eq(('V', 'velocidade'), '=', (LB, 'tamanho da onda'), '×', ('f', 'ondas por segundo'))),
    ('o tamanho desta onda', eq(('V', 'velocidade'), '=', (LB, 'tamanho'), '×', ('f', 'ondas por segundo'))
     + contas(('com números', [('340 m/s', f'{LB} × 340 ondas por segundo')]),
              ('÷ 340 nos dois lados', [(fr(340, 340), fr(f'{LB} × {risca(340)}', risca(340)))]),
              ('', [(LB, f'{fr("340 ÷ 340", "340 ÷ 340")} = <b>1 m</b>')]))),
    ('quando soa forte e quando some', 'no ouvido, as duas ondas se somam'
     + desenho(150, onda(30, 20, 35, 14, 4), onda(30, 62, 35, 14, 4), onda(30, 118, 35, 28, 4, VERMELHO),
               onda(220, 20, 35, 14, 4), onda(220, 62, 35, 14, 4, inverte=True), traco(220, 118, 360, 118, VERMELHO, 3))
     + 'à esquerda: crista com crista, som <b>forte</b><br>à direita: crista com vale, um empurra e o outro puxa:<br>'
       'dá zero, <b>silêncio</b>'),
    ('meia onda a mais', 'a onda 2 anda mais e chega atrasada. Meia onda a mais:'
     + desenho(140, onda(75, 30, 50, 18, 4), onda(125, 90, 50, 18, 3), traco(75, 90, 125, 90, VERMELHO, 5),
               rotulo(40, 35, 'onda 1'), rotulo(40, 95, 'onda 2'), seta_dupla(75, 125, 118, 'meia onda'),
               traco(150, 30, 150, 90, CINZA, 1.5), traco(200, 30, 200, 90, CINZA, 1.5))
     + 'onde a onda 1 está no vale, a 2 está na crista<br>crista com vale o tempo todo: <b>silêncio</b>'),
    ('a menor diferença', contas(('Δd = 0', [('chegam', 'crista com crista: forte')]),
                                 ('Δd = 0,25 m (um quarto)', [('chegam', 'crista com altura zero: sobra som')]),
                                 ('Δd = meia onda', [('chegam', 'crista com vale: <b>silêncio</b>')]),
                                 ('Δd = 1 onda', [('chegam', 'crista com crista: forte')]))
     + eq(('Δd', 'menor diferença'), '=', (fr(LB, 2), 'metade da onda'))
     + 'com um quarto, somar zero não apaga a crista'),
    ('a resposta', 'a onda mede 1 m, que são 100 cm'
     + contas(('metade', [('Δd', fr('100 cm', 2)), ('Δd', '<b>50 cm</b>')]))
     + 'e 50 cm é meio metro'
     + eq(('Δd', 'menor diferença'), '=', ('0,5 m', 'alternativa B'))),
]
BLOCOS_SILENCIO = [('O que a questão dá', 3), ('A onda do som', 3), ('Somar duas ondas', 2), ('A resposta', 2)]

AULAS = [
    ('chuveiro', 'Amostra no papel: o chuveiro na tomada errada', chuveiro, BLOCOS_CHUVEIRO),
    ('projetor', 'Amostra no papel: o projetor de slides', projetor, BLOCOS_PROJETOR),
    ('velocidade', 'Amostra no papel: o gráfico do trem', velocidade, BLOCOS_VELOCIDADE),
    ('figurinhas', 'Amostra no papel: as figurinhas', figurinhas, BLOCOS_FIGURINHAS),
    ('silencio', 'Amostra no papel: os dois alto-falantes', silencio, BLOCOS_SILENCIO),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
