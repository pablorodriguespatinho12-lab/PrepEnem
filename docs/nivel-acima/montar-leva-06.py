# Leva 6 de aulas em blocos: rampa com atrito, bloco sobre prancha, fio no pino, três lâmpadas e conta do chuveiro.
# Receita: docs/nivel-acima/padrao-aprovado.md. Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-06.py
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

VERMELHO = '#c0392b'
AZUL = '#3b7dd8'
CINZA = '#999999'


def circulo(x, y, r, cor=AMARELO):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2.5"/>'


def forma(pontos, cor=AMARELO):
    d = ' L'.join(f'{x} {y}' for x, y in pontos)
    return f'<path d="M{d} Z" style="fill:{cor}" stroke="#333" stroke-width="2.5"/>'


def raiz(x):
    return f'<span class="rz"><span>{x}</span></span>'


def questao_longa(enunciado, alternativas, tabela=(), pergunta='', tam=17):
    letras = ' &nbsp; '.join(f'{l}) {v}' for l, v in zip('ABCDE', alternativas))
    tab = ''
    if tabela:
        linhas = ''.join(f'<tr><td style="border:1.5px solid #333;padding:0 14px">{a}</td>'
                         f'<td style="border:1.5px solid #333;padding:0 14px">{b}</td></tr>' for a, b in tabela)
        tab = f'<table style="margin:5px auto;border-collapse:collapse;font-size:{tam}px;line-height:1.2">{linhas}</table>'
    fim = f'<div style="font-size:{tam}px;line-height:1.25">{pergunta}</div>' if pergunta else ''
    return ('a questão', f'<div style="font-size:{tam}px;line-height:1.25;text-align:left">{enunciado}</div>{tab}{fim}'
                         f'<div style="font-size:{tam + 2}px;margin-top:8px;line-height:1.3">{letras}</div>')


def media(alto, meio, tempo, desce=False, altura=108):
    """O pedaço acima do meio tampa o buraco de baixo: a média é o meio dos extremos."""
    def x(v):
        return 380 - v if desce else v
    return desenho(altura, forma([(x(90), 85), (x(190), 50), (x(290), 50), (x(290), 85)]),
                   forma([(x(190), 50), (x(290), 50), (x(290), 15)], '#bcd9f5'),
                   forma([(x(90), 85), (x(90), 50), (x(190), 50)], 'none'),
                   seta(x(255), 32, x(125), 62, VERMELHO, 2), traco(90, 85, 290, 85),
                   rotulo(x(66), 56, meio), rotulo(x(310), 20, alto), rotulo(195, 104, tempo),
                   rotulo(x(125), 45, 'buraco'), rotulo(x(318), 40, 'sobra'))


# ================ 1. rampa com atrito ================
BASE, TOPO = (50, 118), (330, 20)


def rampa():
    return forma([BASE, (330, 118), TOPO], 'none')


def no_alto(f):
    return round(50 + 280 * f, 1), round(118 - 98 * f, 1)


def bloco_rampa(f):
    x, y = no_alto(f)
    return forma([(x - 17, y + 6), (x + 17, y - 6), (x + 8, y - 31), (x - 26, y - 19)])


Pr, Pa, Fat = 'P<sub>r</sub>', 'P<sub>a</sub>', 'F<sub>at</sub>'
As, Ad = 'a<sub>s</sub>', 'a<sub>d</sub>'

rampa_aula = [
    questao_longa('Uma rampa fixa sobe 3 m de altura a cada 5 m percorridos ao longo dela. Um bloco de 2 kg é lançado da base '
                  'da rampa, para cima, com velocidade de 12 m/s. O coeficiente de atrito μ entre o bloco e a rampa vale 0,45, '
                  'tanto o estático quanto o cinético. Adote g = 10 m/s². O módulo da velocidade do bloco ao voltar à base da '
                  'rampa, em m/s, é:', ['0', '7,6', '9,5', '6', '12'], tam=20),
    ('o desenho', desenho(145, rampa(), bloco_rampa(0.16), seta(105, 66, 200, 32, VERMELHO), rotulo(135, 36, '12 m/s'),
                          rotulo(358, 74, '3 m'), rotulo(215, 52, '5 m'), rotulo(195, 138, 'base da rampa à esquerda'))
     + 'o bloco sobe perdendo velocidade e <b>para</b><br>depois pode escorregar de volta<br>'
       '<b>atrito</b>: a força da rampa que atrapalha o escorregar'),
    ('o que o enunciado dá', 'massa: <b>m = 2 kg</b><br>velocidade na saída: <b>V<sub>0</sub> = 12 m/s</b><br>'
                             'rampa: <b>3 m</b> de altura em <b>5 m</b> de rampa<br>'
                             '<b>μ = 0,45</b> (lê-se "mi"): o quanto as superfícies agarram<br>'
                             '<b>g = 10 m/s²</b>: cada kg pesa 10 N (<b>N</b>, newton, mede força)<br>'
                             '(<b>m/s²</b>: quanto a velocidade muda a cada segundo)<br>'
                             'quer: <b>V</b>, a velocidade ao voltar à base'),
    ('o lado deitado da rampa', desenho(135, rampa(), rotulo(358, 74, '3'), rotulo(175, 58, '5'), rotulo(195, 135, 'B = ?'), largura=290)
     + 'Pitágoras; o <b>²</b> quer dizer o número vezes ele mesmo'
     + contas(('Pitágoras', [('5²', '3² + B²'), ('25', '9 + B²')]),
              ('− 9 nos dois lados', [('B²', '25 − 9 = 16'), ('B', f'{raiz(16)} = <b>4</b> (4 × 4 = 16)')]))),
    ('o peso se divide em dois', desenho(122, forma([(10, 100), (170, 100), (170, 44)], 'none'), seta(105, 66, 105, 118, '#333', 3),
                                         seta(105, 66, 89, 72, VERMELHO, 3), seta(105, 66, 122, 112, AZUL, 3),
                                         rotulo(90, 118, 'P'), rotulo(76, 66, 'Pr'), rotulo(138, 100, 'Pa'),
                                         forma([(220, 100), (370, 100), (370, 20)]), rotulo(278, 52, 'P: lado 5'),
                                         rotulo(345, 80, 'Pr: 3'), rotulo(295, 116, 'Pa: lado 4'), largura=330)
     + f'o peso <b>P</b> vira <b>{Pr}</b> (puxa) e <b>{Pa}</b> (aperta)<br>as flechas fecham a rampa em outro tamanho'
     + contas(('o peso', [('P', 'm × g = 2 × 10 = 20 N')]),
              ('P são 5 pedaços', [('pedaço', f'{fr("20 ÷ 5", "5 ÷ 5")} = 4 N')]),
              ('3 e 4 pedaços', [(Pr, f'3 × 4 = <b>12 N</b>; {Pa} = 4 × 4 = <b>16 N</b>')]))),
    ('o atrito', desenho(125, rampa(), bloco_rampa(0.55), seta(190, 55, 207, 102, AZUL, 3), rotulo(252, 108, 'aperta 16'), largura=330)
     + '<b>μ = 0,45</b>: o atrito aguenta 45 de cada 100 N que apertam'
     + contas(('atrito', [(Fat, f'μ × {Pa} = 0,45 × 16'),
                          (Fat, f'{fr("45 × 16", 100)} = {fr(720, 100)} = <b>7,2 N</b>')]))
     + '45 × 16 = 450 + 270 = 720'),
    ('subindo: os dois freiam', desenho(125, rampa(), bloco_rampa(0.55), seta(178, 62, 128, 80, VERMELHO, 3),
                                        seta(190, 80, 140, 98, AZUL, 3), rotulo(95, 66, 'puxa 12', 22), rotulo(215, 112, 'atrito 7,2', 22), largura=270)
     + '<b>F = m × a</b>: a força se reparte pelos kg'
     + contas(('força', [('F', '12 + 7,2 = 19,2 N')]),
              ('F = m × a', [('19,2', f'2 × {As}')]),
              ('÷ 2 nos dois lados', [(As, f'{fr("19,2", 2)} = 9 + 0,6 = <b>9,6 m/s²</b>')]))
     + f'<b>{As}</b>: o que perde por segundo (19,2 é 18 + 1,2: metade de cada)'),
    ('quanto anda até parar', 'um caso fácil: sai a <b>6 m/s</b> e perde <b>2</b> a cada segundo (6, 4, 2, 0: 3 s)'
     + media('6', '3', '3 s', desce=True)
     + 'a sobra tampa o buraco: é como andar o tempo todo a <b>3</b>,<br>o meio entre 6 e 0 (soma os dois e reparte em 2)'
     + contas(('no meio', [('V<sub>média</sub>', f'{fr("6 + 0", 2)} = {fr("6 ÷ 2", "2 ÷ 2")} = 3')]),
              ('caminho', [('ΔS', 'V<sub>média</sub> × tempo = 3 × 3 = <b>9 m</b>')]))),
    ('o caso vira fórmula', '<b>ΔS</b>: caminho andado; <b>ΔT</b>: tempo (Δ é variação); <b>a</b>: perda por segundo'
     + contas(('tempo até parar', [('ΔT', fr('V', 'a'))]),
              ('metade de V × tempo', [('ΔS', f'{fr("V", 2)} × {fr("V", "a")}'), ('ΔS', fr('V²', '2 × a'))]),
              ('× 2 × a nos dois lados', [('2 × a × ΔS', f'{fr("V² × " + risca("2 × a"), risca("2 × a"))}'),
                                          ('2 × a × ΔS', '<b>V²</b>')]),
              ('no caso fácil', [('2 × 2 × 9', '36 = 6² ✓')]))),
    ('a distância que sobe', contas(('a fórmula', [('V<sub>0</sub>²', f'2 × {As} × ΔS')]),
                                    ('números', [('12²', '2 × 9,6 × ΔS'), ('144', '19,2 × ΔS')]),
                                    ('÷ 19,2 nos dois lados', [('ΔS', f'{fr(144, "19,2")} = {fr("144 × 10", "19,2 × 10")} = {fr(1440, 192)}'),
                                                               ('ΔS', f'{fr("1440 ÷ 96", "192 ÷ 96")} = {fr(15, 2)} = <b>7,5 m</b>')]))
     + '2 × 9,6 = 18 + 1,2. × 10 em cima e embaixo tira a vírgula<br>96 é metade de 192, e 1440 = 960 + 480 = 15 × 96'),
    ('ele desce?', desenho(125, rampa(), bloco_rampa(0.55), seta(178, 62, 128, 80, VERMELHO, 3),
                           seta(214, 70, 256, 55, AZUL, 3), rotulo(100, 68, 'puxa 12'), rotulo(272, 80, 'atrito 7,2'))
     + f'parado lá em cima: puxa <b>12 N</b>, o atrito segura no máximo <b>7,2 N</b><br>12 é maior que 7,2: <b>desce</b><br><br>'
       'o atrito é sempre <b>contra o movimento</b>:<br>descendo, ele aponta para cima'),
    ('a aceleração na descida', contas(('agora é um menos o outro', [('F', f'{Pr} − {Fat}'), ('F', '12 − 7,2 = 4,8 N')]),
                                       ('F = m × a', [('4,8', f'2 × {Ad}')]),
                                       ('÷ 2 nos dois lados', [(Ad, fr('4,8', 2)), (Ad, '2 + 0,4 = <b>2,4 m/s²</b>')]))
     + '4 ÷ 2 = 2; 8 ÷ 2 = 4, então 0,8 ÷ 2 = 0,4<br><br>ganha só 2,4 por segundo;<br>na subida perdia 9,6'),
    ('a volta', 'sai do repouso e desce os mesmos <b>7,5 m</b>:<br>a mesma fórmula, agora ganhando velocidade'
     + contas(('a fórmula', [('V²', f'2 × {Ad} × ΔS')]),
              ('números', [('V²', '2 × 2,4 × 7,5'), ('V²', '2,4 × 15'), ('V²', '30 + 6'), ('V²', '<b>36</b>')]))
     + '2 × 7,5 = 15; 2 × 15 = 30 e 0,4 × 15 = 6'),
    ('a resposta', contas(('a raiz nos dois lados', [(raiz('V²'), raiz(36)), ('V', '<b>6 m/s</b>')]))
     + 'porque 6 × 6 = 36<br><br>saiu com 12 e voltou com <b>6</b>: o atrito atrapalhou nas duas viagens<br><br><b>alternativa D</b>'),
]
BLOCOS_RAMPA = [('O que a questão dá', 3), ('As forças na rampa', 3), ('A subida', 1), ('Até parar', 3),
                ('A descida', 2), ('A resposta', 2)]


# ================ 2. bloco sobre prancha ================
def prancha(x=70, y=62):
    return quadro(x, y, 230, 22, cor='#d9b38c')


def mesa(y=84):
    return traco(20, y, 375, y, '#333', 4)


def bloquinho(x, y=32):
    return quadro(x, y, 34, 30, cor=AMARELO) + rotulo(x + 17, y + 21, '1', 18)


ab, ap, ar = 'a<sub>b</sub>', 'a<sub>p</sub>', 'a<sub>r</sub>'

prancha_aula = [
    questao_longa('Num laboratório, uma prancha 2 de madeira, com 4 kg e 1,25 m de comprimento, está sobre uma mesa horizontal '
                  'sem atrito. Sobre a extremidade dianteira da prancha repousa um bloco pequeno 1, de borracha, com 1 kg. A '
                  'tabela traz os coeficientes de atrito medidos no laboratório, iguais para o estático e o cinético.',
                  ['0,6', '0,7', '0,85', '1,1', '1,0'],
                  tabela=[('Borracha e madeira', '0,40'), ('Borracha e aço', '0,60'), ('Madeira e aço', '0,20'),
                          ('Madeira e madeira', '0,50')],
                  pergunta='No instante t = 0, uma força horizontal constante de 30 N passa a puxar a prancha para frente, e o '
                           'bloco, que parte do repouso, pode ou não escorregar sobre ela. Adote g = 10 m/s². Quanto tempo, em '
                           'segundos, o bloco leva para cair pela extremidade traseira da prancha?'),
    ('o desenho', desenho(130, mesa(), prancha(), bloquinho(262), seta(302, 73, 372, 73, VERMELHO, 4), rotulo(345, 60, '30 N'),
                          rotulo(185, 78, '2'), seta(70, 100, 300, 100), seta(300, 100, 70, 100), rotulo(185, 118, '1,25 m'),
                          rotulo(70, 55, 'trás'), rotulo(279, 22, 'frente'))
     + 'puxam só a prancha<br>se o bloco ficar para trás, ele anda a prancha toda<br>e cai pela ponta de trás'),
    ('o que o enunciado dá', 'bloco: <b>1 kg</b> &nbsp; prancha: <b>4 kg</b>, com <b>1,25 m</b><br>força na prancha: <b>30 N</b>'
                             ' (N, newton, mede força)<br>borracha e madeira: <b>μ = 0,40</b> (lê-se "mi")<br>'
                             'as outras 3 linhas da tabela não entram<br><b>g = 10 m/s²</b>: cada kg pesa 10 N<br>'
                             '(<b>m/s²</b>: quanto a velocidade muda a cada segundo)<br>'
                             'quer: o tempo <b>T</b> até o bloco cair'),
    ('o máximo que o atrito dá', desenho(100, mesa(), prancha(), bloquinho(178), seta(195, 8, 195, 30, '#333', 3),
                                         rotulo(265, 24, 'aperta 10 N'), seta(212, 56, 262, 56, AZUL, 3), rotulo(292, 52, 'atrito'))
     + 'quem leva o bloco para frente é só o <b>atrito</b><br><b>μ = 0,40</b>: aguenta 40 de cada 100 N que apertam'
     + contas(('quanto aperta', [('P', '1 × 10 = 10 N')]),
              ('o máximo', [('F<sub>at</sub>', 'μ × P = 0,40 × 10'), ('F<sub>at</sub>', fr('40 × 10', 100)),
                            ('F<sub>at</sub>', f'{fr("400 ÷ 100", "100 ÷ 100")} = <b>4 N</b>')]))),
    ('e se andassem juntos?', desenho(95, mesa(), prancha(), bloquinho(262), seta(302, 73, 372, 73, VERMELHO, 4),
                                      rotulo(345, 60, '30 N'), rotulo(185, 78, 'um corpo só de 5 kg'))
     + '<b>a</b>, aceleração: quanto a velocidade cresce a cada segundo<br>os 30 N se repartem pelos kg'
     + contas(('massa', [('m', '1 + 4 = 5 kg')]),
              ('F = m × a', [('30', '5 × a')]),
              ('÷ 5 nos dois lados', [('a', f'{fr("30 ÷ 5", "5 ÷ 5")} = <b>6 m/s²</b>')]))),
    ('o atrito dá conta?', 'para o bloco de 1 kg acelerar 6 junto:'
     + eq(('F', 'força pedida'), '=', ('m × a', 'do bloco'), '=', ('1 × 6', 'kg e m/s²'), '=', ('6 N', 'pede'))
     + eq(('F<sub>at</sub>', 'o máximo'), '=', ('4 N', 'só isso'))
     + 'pede 6 e só tem 4: o bloco <b>escorrega</b><br>escorregando, o atrito é de <b>4 N</b>'),
    ('a aceleração do bloco', desenho(95, mesa(), prancha(), bloquinho(178), seta(212, 47, 275, 47, AZUL, 3), rotulo(310, 44, '4 N'))
     + f'no bloco, só o atrito, para frente. <b>{ab}</b>: aceleração do bloco'
     + contas(('F = m × a', [('4', f'1 × {ab}')]),
              ('', [(ab, '<b>4 m/s²</b>')]))
     + '1 vez um número é o próprio número'),
    ('a aceleração da prancha', desenho(100, mesa(), prancha(), seta(302, 73, 372, 73, VERMELHO, 4), rotulo(345, 60, '30 N'),
                                        seta(190, 52, 130, 52, AZUL, 3), rotulo(110, 40, '4 N para trás'))
     + f'a prancha empurra o bloco para frente com 4; o bloco devolve <b>4 para trás</b>. <b>{ap}</b>: da prancha'
     + contas(('o que sobra', [('F', '30 − 4 = 26 N')]),
              ('F = m × a', [('26', f'4 × {ap}')]),
              ('÷ 4 nos dois lados', [(ap, f'{fr("26 ÷ 2", "4 ÷ 2")} = {fr(13, 2)}'), (ap, '6 + 0,5 = <b>6,5 m/s²</b> (13 é 12 + 1)')]))),
    ('visto de cima da prancha', 'um caso: em 1 s a prancha ganha <b>3</b> m/s e o bloco <b>1</b><br>de cima dela, você vê o bloco ir para trás a <b>3 − 1 = 2</b> m/s'
     + desenho(105, prancha(), bloquinho(178), seta(180, 20, 100, 20, VERMELHO, 3), rotulo(100, 12, 'fica para trás'),
               rotulo(185, 78, 'prancha'))
     + 'aqui a prancha ganha 6,5 e o bloco 4'
     + contas(('a diferença', [(ar, f'{ap} − {ab}'), (ar, '6,5 − 4'), (ar, '<b>2,5 m/s²</b>')]))),
    ('quanto ele precisa andar', desenho(105, prancha(), bloquinho(266), bloquinho(36), seta(262, 20, 80, 20, VERMELHO, 3),
                                         seta(70, 96, 300, 96), seta(300, 96, 70, 96), rotulo(185, 104, 'ΔS'))
     + 'começa na frente e cai atrás:<br>anda a prancha toda, em relação a ela'
     + eq(('ΔS', 'caminho (Δ é variação)'), '=', ('1,25 m', 'o comprimento'))),
    ('o caminho de quem parte parado', 'um caso: parte parado, ganha <b>2 m/s</b> por segundo, por <b>3 s</b> (chega a 2 × 3 = 6)'
     + media('6', '3', '3 s')
     + 'a sobra tampa o buraco: é como andar o tempo todo a <b>3</b>,<br>o meio entre 0 e 6 (soma os dois e reparte em 2)'
     + contas(('no meio', [('V<sub>média</sub>', f'{fr("0 + 6", 2)} = {fr("6 ÷ 2", "2 ÷ 2")} = 3')]),
              ('caminho', [('ΔS', 'V<sub>média</sub> × tempo = 3 × 3 = <b>9 m</b>')]))),
    ('o mesmo com letras', contas(('no fim (ganho × tempo)', [('V', 'a × T')]))
     + eq(('ΔS', 'caminho'), '=', (fr('a × T', 2), 'velocidade média'), '×', ('T', 'tempo'))
     + eq(('ΔS', 'caminho'), '=', (fr('a × T²', 2), 'T² é T × T'))
     + f'no caso fácil: {fr("2 × 3 × 3", 2)} = 9 ✓'),
    ('o tempo', contas((f'a é o {ar} = 2,5 (bloco 4)', [('1,25', fr('2,5 × T²', 2))]),
                       ('× 2 nos dois lados', [('1,25 × 2', f'{fr("2,5 × T²", risca(2))} × {risca(2)}'), ('2,5', '2,5 × T² (1,25 + 1,25)')]),
                       ('÷ 2,5 nos dois lados', [(fr('2,5', '2,5'), f'{fr(risca("2,5") + " × T²", risca("2,5"))}'), ('1', 'T²')]),
                       ('a raiz nos dois lados', [(raiz('T²'), f'{raiz(1)}, então T = <b>1 s</b>')]))),
    ('a resposta', 'o bloco cai depois de <b>1,0 s</b><br><br>conferindo, em 1 s:'
     + contas(('prancha', [('ΔS<sub>p</sub>', f'{fr("6,5 × 1", 2)} = 3 + 0,25 = 3,25 m')]),
              ('bloco', [('ΔS<sub>b</sub>', f'{fr("4 × 1", 2)} = {fr("4 ÷ 2", "2 ÷ 2")} = 2 m')]),
              ('diferença', [('ΔS', '3,25 − 2 = 1,25 m ✓')]))
     + '6 ÷ 2 = 3 e 0,5 ÷ 2 = 0,25<br><b>alternativa E</b>'),
]
BLOCOS_PRANCHA = [('O que a questão dá', 3), ('Andam juntos?', 3), ('Cada um com a sua', 2), ('Visto da prancha', 2),
                  ('De onde vem o caminho', 2), ('A resposta', 2)]


# ================ 3. fio no pino ================
O = (195, 18)
PINO = (195, 114)


def pendulo(*extra, altura=150):
    return desenho(altura, circulo(*O, 4, '#333'), circulo(*PINO, 5, '#333'), traco(O[0], O[1], 75, O[1]),
                   circulo(75, O[1], 11), *extra)


def volta():
    return f'<circle cx="{PINO[0]}" cy="{PINO[1]}" r="24" style="fill:none" stroke="#999" stroke-width="2"/>'


def arco_queda():
    return f'<path d="M75 18 Q75 138 195 138" fill="none" stroke="#999" stroke-width="2"/>'


Fc = 'F<sub>c</sub>'

pino = [
    questao_longa('Uma esfera de 2 kg está presa a um fio ideal de comprimento L, que o problema não informa, e é solta do '
                  'repouso com o fio esticado na horizontal. Um pino fixo está na mesma vertical do ponto de fixação do fio, a '
                  '4/5 de L abaixo dele. Quando o fio fica vertical, encosta no pino, e a esfera passa a girar em torno do '
                  'pino. Despreze as resistências e adote g = 10 m/s². A tração no fio quando a esfera passa pelo ponto mais '
                  'alto dessa nova circunferência, em newtons, é:', ['100', '10', '60', '120', '140'], tam=20),
    ('o desenho', pendulo(arco_queda(), volta(), traco(*O, *PINO), circulo(195, 90, 11, 'none'),
                          rotulo(75, 45, 'solta aqui'), rotulo(222, 14, 'fixação'), rotulo(240, 119, 'pino'),
                          rotulo(150, 86, 'topo'), altura=152)
     + 'a esfera desce, o fio bate no pino<br>e ela passa a girar em volta <b>do pino</b><br>'
       '<b>tração</b>: o quanto o fio puxa a esfera'),
    ('o que o enunciado dá', 'massa: <b>m = 2 kg</b><br>fio: comprimento <b>L</b>, sem número<br>'
                             'pino: <b>4/5 de L</b> abaixo da fixação<br>sai parada, com o fio deitado<br>'
                             '<b>g = 10 m/s²</b>: cada kg pesa 10 N (<b>N</b>, newton, mede força)<br>'
                             '(<b>m/s²</b>: quanto a velocidade muda a cada segundo)<br>'
                             'quer: a tração <b>T</b> no topo da volta pequena<br>para começar, imagine <b>L = 10 m</b>'),
    ('o raio da volta pequena', desenho(140, traco(195, 8, 195, 108, '#333', 3), traco(195, 108, 195, 132, VERMELHO, 5),
                                        circulo(195, 8, 4, '#333'), circulo(195, 108, 5, '#333'), rotulo(155, 64, '8 m até o pino'),
                                        rotulo(250, 126, 'sobra: 2 m'))
     + 'o raio <b>r</b> é o pedaço de fio que passa do pino'
     + contas(('o pino', [('4/5 de 10', f'{fr("4 × 10", 5)} = {fr("40 ÷ 5", "5 ÷ 5")} = 8 m')]),
              ('o que sobra', [('r', '10 − 8 = <b>2 m</b>')]))),
    ('quanto ela desceu até o topo', pendulo(volta(), traco(*PINO, 195, 90, VERMELHO, 4), circulo(195, 90, 11),
                                             seta(300, 18, 300, 90, AZUL, 3), traco(200, 18, 310, 18, CINZA, 1),
                                             traco(210, 90, 310, 90, CINZA, 1), rotulo(345, 58, 'h = ?'),
                                             rotulo(262, 128, 'r = 2'))
     + 'o topo fica <b>2 m acima</b> do pino, e o pino está 8 m abaixo da fixação'
     + contas(('a descida', [('h', '8 − 2 = <b>6 m</b>')]))),
    ('a velocidade de quem cai', 'cair parado por <b>1 s</b> chega a 10 m/s; a média é o meio, <b>5</b>'
     + media('10', '5', '1 s')
     + contas(('média (meio de 0 e 10)', [('V<sub>média</sub>', f'{fr("0 + 10", 2)} = {fr("10 ÷ 2", "2 ÷ 2")} = 5')]),
              ('caiu', [('h', 'V<sub>média</sub> × tempo = 5 × 1 = 5 m')]),
              ('repare', [('V²', '10 × 10 = 100'), ('2 × g × h', '2 × 10 × 5 = 100 ✓')]))
     + '<b>²</b>: o número vezes ele mesmo'),
    ('pelo caminho curvo vale igual', desenho(100, traco(60, 10, 60, 85, AZUL, 4),
                                              '<path d="M150 10 Q150 85 330 85" fill="none" stroke="#3b7dd8" stroke-width="4"/>',
                                              traco(30, 10, 350, 10, CINZA, 1), traco(30, 85, 350, 85, CINZA, 1),
                                              rotulo(90, 52, 'reto'), rotulo(235, 52, 'curvo'))
     + 'o fio puxa <b>de lado</b>: muda a direção, não dá nem tira velocidade<br>quem manda é só o quanto <b>desceu</b>'
     + eq(('V²', 'no topo'), '=', ('2 × g × h', 'h = o que desceu'))
     + contas(('h = 6', [('V²', '2 × 10 × 6 = <b>120</b>')]))),
    ('virar pede força', 'sem força nenhuma, a esfera iria <b>reto</b> e se afastaria do centro'
     + desenho(112, '<path d="M120 30 Q175 30 205 62" fill="none" stroke="#999" stroke-width="2"/>',
               circulo(120, 100, 4, '#333'), traco(120, 100, 120, 30), traco(120, 30, 230, 30, VERMELHO, 3),
               traco(120, 100, 202, 48), traco(202, 48, 230, 30, AZUL, 4), rotulo(95, 70, 'r = 12'),
               rotulo(175, 22, 'reto: 5'), rotulo(242, 50, 'd'), rotulo(150, 110, 'centro'))
     + 'um caso: raio 12, andou reto 5. <b>d</b>: o que o fio puxa de volta'
     + contas(('Pitágoras', [('(12 + d)²', '12² + 5² = 144 + 25 = 169'), ('12 + d', f'{raiz(169)} = 13'),
                             ('d', '13 − 12 = <b>1</b>')]),
              ('repare', [('2 × r × d', '2 × 12 × 1 = 24, quase 5² = 25')]))),
    ('a força da curva', 'passo bem curtinho de tempo <b>t</b>: reto = V × t'
     + contas(('quase vira igual', [('2 × r × d', '(V × t)²')]),
              ('puxado do zero', [('d', fr('a × t²', 2))]),
              ('troca o d e corta', [(f'{risca(2)} × r × {fr("a × " + risca("t²"), risca(2))}', f'V² × {risca("t²")}')]),
              ('÷ r nos dois lados', [('a', fr('V²', 'r'))]),
              ('F = m × a', [(Fc, f'm × {fr("V²", "r")}')]))
     + f'<b>{Fc}</b>: a força para o centro, aqui o <b>pino</b>'),
    ('quem puxa no topo', desenho(125, volta().replace('cy="114" r="24"', 'cy="100" r="60"').replace('cy="114"', 'cy="100"'),
                                  circulo(195, 100, 5, '#333'), circulo(195, 40, 13), seta(185, 52, 185, 92, VERMELHO, 3),
                                  seta(207, 52, 207, 92, AZUL, 3), rotulo(155, 76, 'fio: T'), rotulo(250, 76, 'peso: P'),
                                  rotulo(195, 122, 'pino'))
     + 'no topo, o pino está <b>embaixo</b>:<br>o fio e o peso puxam os dois para ele'
     + eq(('T', 'fio'), '+', ('P', 'peso'), '=', (Fc, 'força da curva'))),
    ('a força da curva em números', contas(('a fórmula', [(Fc, f'm × {fr("V²", "r")}')]),
                                           ('m = 2, V² = 120, r = 2', [(Fc, f'2 × {fr(120, 2)}'),
                                                                       (Fc, f'2 × {fr("120 ÷ 2", "2 ÷ 2")}'),
                                                                       (Fc, '2 × 60 = <b>120 N</b>')]),
                                           ('o peso', [('P', 'm × g = 2 × 10 = <b>20 N</b>')]))),
    ('a tração', eq(('T', 'fio'), '+', ('20', 'P'), '=', ('120', Fc))
     + contas(('− 20 nos dois lados', [(f'T + {risca(20)} − {risca(20)}', '120 − 20'), ('T', '<b>100 N</b>')]))),
    ('e o L que não foi dado?', 'a mesma conta, com <b>L</b> no lugar do 10'
     + contas(('raio', [('r', f'L − {fr("4 × L", 5)} = {fr("1 × L", 5)} = 0,2 × L')]),
              ('descida', [('h', '0,8 × L − 0,2 × L = 0,6 × L')]),
              ('velocidade', [('V²', '2 × 10 × 0,6 × L'), ('V²', '20 × 0,6 × L = 12 × L')]))
     + '10 ÷ 5 = 2, então 1 ÷ 5 = 0,2; 40 ÷ 5 = 8, então 4 ÷ 5 = 0,8<br>20 × 6 = 120, com 1 casa de vírgula: 12'),
    ('o L se corta', contas(('a curva', [(Fc, f'2 × {fr("12 × L", "0,2 × L")}'),
                                        (Fc, f'2 × {fr("12 × " + risca("L"), "0,2 × " + risca("L"))}'),
                                        (Fc, f'2 × {fr("12 × 10", "0,2 × 10")}'),
                                        (Fc, f'2 × {fr("120 ÷ 2", "2 ÷ 2")} = 2 × 60 = 120 N')]),
                            ('o fio', [('T', '120 − 20 = <b>100 N</b>')]))
     + 'qualquer L dá o mesmo<br><b>alternativa A</b>'),
]
BLOCOS_PINO = [('O que a questão dá', 3), ('A volta nova', 2), ('A velocidade no topo', 2), ('A força da curva', 3),
               ('A conta', 2), ('Sem o L', 2)]


# ================ 4. três lâmpadas ================
def lamp(x, y, nome=''):
    return circulo(x, y, 15) + rotulo(x, y + 6, nome, 15)


def bateria(texto='18 V'):
    return (traco(180, 128, 180, 152, '#333', 3) + traco(196, 134, 196, 146, '#333', 6)
            + rotulo(235, 160, texto))


def circuito(a='12', b='12', c='12', texto='18 V'):
    return (traco(40, 60, 70, 60) + traco(70, 25, 70, 95) + traco(70, 25, 170, 25) + traco(70, 95, 170, 95)
            + traco(170, 25, 170, 95) + traco(170, 60, 350, 60) + traco(350, 60, 350, 140) + traco(350, 140, 196, 140)
            + traco(180, 140, 40, 140) + traco(40, 140, 40, 60) + lamp(120, 25, a) + lamp(120, 95, b) + lamp(275, 60, c)
            + bateria(texto))


Rp, Rt, Up = 'R<sub>par</sub>', 'R<sub>total</sub>', 'U<sub>par</sub>'

lampadas = [
    questao('Três lâmpadas iguais, cada uma com resistência de 12 ohms, são ligadas a uma bateria de 18 V assim: duas delas '
            'ficam em paralelo entre si, e esse conjunto fica em série com a terceira lâmpada. Considere que a resistência das '
            'lâmpadas não muda. A potência em cada uma das duas lâmpadas que estão em paralelo é de',
            ['12 W', '27 W', '3 W', '6 W', '9 W']),
    ('o desenho', desenho(165, circuito('1', '2', '3'))
     + '1 e 2 em <b>paralelo</b>: lado a lado, a corrente se reparte<br>'
       '3 em <b>série</b> com elas: uma depois, a mesma corrente passa<br><b>corrente</b>: as cargas andando no fio'),
    ('o que o enunciado dá', 'cada lâmpada: resistência <b>R = 12 Ω</b> (Ω, ohm)<br>(o quanto ela segura a corrente)<br>'
                             'bateria: <b>U = 18 V</b> (V, volt: o empurrão)<br><br>'
                             'quer: a potência <b>P</b> em <b>uma</b> lâmpada do par<br>'
                             '<b>potência</b>, em W (watt): energia gasta a cada segundo'),
    ('empurrão, resistência e corrente', '<b>i</b> é a corrente, medida em <b>A</b> (ampère)<br>'
                                         'resistência 12: cada <b>12 V</b> de empurrão fazem passar <b>1 A</b>'
     + contas(('12 V', [('i', '1 A'), ('12 × 1', '12 ✓')]),
              ('24 V', [('i', '2 A'), ('12 × 2', '24 ✓')]))
     + eq(('U', 'empurrão'), '=', ('R', 'resistência'), '×', ('i', 'corrente'))),
    ('o par vira um só', 'dê <b>12 V</b> ao par: cada caminho deixa passar 1 A'
     + desenho(90, traco(40, 45, 110, 45), traco(110, 15, 110, 75), traco(110, 15, 280, 15), traco(110, 75, 280, 75),
               traco(280, 15, 280, 75), traco(280, 45, 350, 45), lamp(195, 15, '12'), lamp(195, 75, '12'),
               rotulo(70, 36, '2 A'), rotulo(150, 36, '1 A'), rotulo(150, 66, '1 A'), largura=320)
     + contas(('uma peça só: U = R × i', [('12', f'{Rp} × 2')]),
              ('÷ 2 nos dois lados', [(fr(12, 2), fr(f'{Rp} × {risca(2)}', risca(2))),
                                      (Rp, f'{fr("12 ÷ 2", "2 ÷ 2")} = <b>6 Ω</b>')]))
     + '2 ÷ 2 = 1: embaixo some; em cima, 12 ÷ 2 = 6'),
    ('agora em fila', desenho(70, traco(30, 30, 360, 30), lamp(130, 30, '6'), lamp(260, 30, '12'), rotulo(130, 66, 'o par'),
                              rotulo(260, 66, 'a 3ª'))
     + 'em série a corrente enfrenta uma <b>e depois</b> a outra:<br>as resistências se somam'
     + contas(('o circuito todo', [(Rt, f'{Rp} + R'), (Rt, '6 + 12'), (Rt, '<b>18 Ω</b>')]))),
    ('a corrente da bateria', desenho(165, circuito())
     + eq(('U', 'bateria'), '=', (Rt, 'tudo'), '×', ('I', 'corrente da bateria'))
     + contas(('com números', [('18', '18 × I')]),
              ('÷ 18 nos dois lados', [('I', f'{fr("18 ÷ 18", "18 ÷ 18")} = <b>1 A</b>')]))),
    ('quanto passa em cada uma do par', desenho(165, circuito(), rotulo(55, 50, '1 A'), rotulo(185, 22, '?'), rotulo(185, 108, '?'))
     + 'chega <b>1 A</b> e há 2 caminhos <b>iguais</b>: metade em cada'
     + contas(('uma lâmpada do par', [('i', fr(1, 2) + ' A')]))),
    ('quanto empurrão fica no par', 'os 18 V da bateria <b>não</b> vão inteiros para o par'
     + contas(('no par', [(Up, f'{Rp} × I = 6 × 1 = <b>6 V</b>')]),
              ('na 3ª', [('U<sub>3</sub>', 'R × I = 12 × 1 = 12 V')]),
              ('somando', [('U', '6 + 12 = 18 V ✓')]))
     + 'cada lâmpada do par está ligada nas mesmas duas pontas:<br>cada uma sente os <b>6 V</b>'),
    ('de onde vem a potência', 'a corrente é uma fila de cargas; cada uma deixa energia na lâmpada'
     + desenho(70, ''.join(circulo(130 + 45 * k, 30, 12) + rotulo(130 + 45 * k, 62, '6') for k in range(4)), seta(60, 30, 110, 30))
     + 'o empurrão diz quanto <b>cada carga</b> deixa: 6<br>exemplo inventado: passam <b>4</b> por segundo (as do desenho)<br>'
       '6 + 6 + 6 + 6 = 6 × 4 = 24 por segundo'
     + eq(('P', 'potência'), '=', ('U', 'empurrão'), '×', ('i', 'cargas por segundo'))),
    ('a conta', eq(('P', 'uma do par'), '=', (Up, 'empurrão'), '×', ('i', 'corrente'))
     + eq(('P', 'uma do par'), '=', ('6', 'volts'), '×', (fr(1, 2), 'ampère'))
     + eq(('P', 'uma do par'), '=', (fr('6 ÷ 2', '2 ÷ 2'), 'metade de 6'), '=', ('3 W', 'watts'))
     + '÷ 2 em cima e embaixo não muda o valor; embaixo vira 1'),
    ('a resposta', 'cada lâmpada do par gasta <b>3 W</b><br><br>conferindo as três:'
     + contas(('uma do par', [('P', '3 W')]), ('a outra', [('P', '3 W')]),
              ('a 3ª', [('P<sub>3</sub>', '12 V × 1 A = 12 W')]),
              ('juntas', [('soma', '3 + 3 + 12 = 18 W')]),
              ('a bateria', [('U × I', '18 × 1 = 18 W ✓')]))
     + '<b>alternativa C</b>'),
]
BLOCOS_LAMPADAS = [('O que a questão dá', 3), ('O par vira um só', 2), ('O circuito todo', 2), ('Dentro do par', 2),
                   ('A potência', 2), ('A resposta', 1)]


# ================ 5. conta do chuveiro ================
def ducha(x, y, cor=AMARELO):
    gotas = ''.join(traco(x + d, y + 34, x + d, y + 56, AZUL, 2) for d in (12, 30, 48))
    return forma([(x, y + 26), (x + 14, y), (x + 46, y), (x + 60, y + 26)], cor) + gotas


Pq, Ps = 'P<sub>q</sub>', 'P<sub>s</sub>'
Qq, Qs = 'Q<sub>q</sub>', 'Q<sub>s</sub>'

conta_banho = [
    questao_longa('Uma família de quatro pessoas mora numa casa em que o chuveiro elétrico, ligado em 220 V, tem uma chave de '
                  'três posições. O manual não informa a potência: traz só quanto a água esquenta em cada posição, medido com o '
                  'registro na vazão de 3 litros por minuto (tabela abaixo), e avisa que só 80% da potência elétrica vira calor '
                  'na água; o resto se perde na carcaça e nos fios. Todos gostam de tomar banho com a água saindo a 38 °C e, '
                  'para gastar menos, a família usa em cada mês a posição de menor potência que consiga essa temperatura. Na '
                  'estação fria, a água da rua chega ao chuveiro a 24 °C em junho, a 18 °C em julho e a 22 °C em agosto. Em '
                  'cada mês, cada pessoa toma um banho por dia, de 10 minutos, e o mês tem 30 dias. A companhia de energia cobra '
                  'R$ 0,90 por quilowatt-hora (kWh). Considere que 1 litro de água tem massa de 1 quilograma, que o calor '
                  'específico da água é 4 200 J/(kg · °C) e que o chuveiro só gasta energia durante os banhos.',
                  ['R$ 211,68', 'R$ 294,00', 'R$ 264,60', 'R$ 302,40', 'R$ 340,20'],
                  tabela=[('Morno', '8 °C'), ('Quente', '16 °C'), ('Superquente', '24 °C')],
                  pergunta='(aumento da temperatura, com 3 L por minuto) Qual é, em reais, o custo de energia desses três meses '
                           'só com os banhos dessa família?', tam=15),
    ('o desenho', desenho(135, ducha(165, 20), seta(60, 33, 158, 33, AZUL, 3), rotulo(100, 22, 'água fria'),
                          seta(195, 80, 195, 112, VERMELHO, 3), rotulo(262, 104, 'sai a 38 °C'),
                          rotulo(300, 36, '3 posições'))
     + 'quanto mais fria a água da rua,<br>mais o chuveiro tem que esquentar<br>e mais forte é a posição usada'),
    ('o que o enunciado dá', 'água sai a <b>38 °C</b>; da rua: <b>24</b>, <b>18</b> e <b>22 °C</b><br>'
                             'vazão: <b>3 L</b> por minuto<br><b>80%</b> do que o chuveiro puxa vira calor<br>'
                             '4 pessoas, <b>10 min</b> por dia, 30 dias<br><b>R$ 0,90</b> por kWh<br>'
                             'os 220 V não entram na conta<br><br>quer: o custo <b>C</b> dos 3 meses'),
    ('quanto esquentar em cada mês', '<b>ΔT</b>: quantos graus a água precisa subir'
     + contas(('junho', [('ΔT', '38 − 24 = <b>14 °C</b>')]),
              ('julho', [('ΔT', '38 − 18 = <b>20 °C</b>')]),
              ('agosto', [('ΔT', '38 − 22 = <b>16 °C</b>')]))
     + 'a tabela diz quanto cada posição sobe:<br>morno 8, quente 16, superquente 24'),
    ('a posição de cada mês', 'a menor que <b>chega lá</b>'
     + contas(('junho, precisa 14', [('posição', 'quente (sobe 16; morno só 8)')]),
              ('julho, precisa 20', [('posição', 'superquente (quente só 16)')]),
              ('agosto, precisa 16', [('posição', 'quente (16 é igual: serve)')]))
     + 'só falta a potência de <b>duas</b> posições:<br>quente e superquente'),
    ('de onde vem o calor', '<b>4 200 J</b> (J, joule, mede energia): sobe <b>1 kg</b> de água em <b>1 °C</b>'
     + desenho(70, quadro(60, 10, 44, cor=AMARELO), rotulo(82, 66, '1 kg, 1 °C'), quadro(230, 10, 44, cor=AMARELO),
               quadro(274, 10, 44, cor=AMARELO), rotulo(274, 66, '2 kg, 1 °C'))
     + '2 kg pedem 2 vezes; 3 graus pedem 3 vezes'
     + eq(('Q', 'calor'), '=', ('m', 'kg de água'), '×', ('4200', 'por kg e grau'), '×', ('ΔT', 'graus'))),
    ('a água que passa em 1 segundo', '3 L por minuto são <b>3 kg</b> em <b>60 s</b>'
     + contas(('em 1 s', [('m', f'{fr(3, 60)} = {fr("3 ÷ 3", "60 ÷ 3")} = {fr(1, 20)} kg')]),
              ('calor para 1 grau', [('Q', f'{fr(1, 20)} × 4200 = {fr(4200, 20)}'),
                                     ('Q', f'{fr("4200 ÷ 10", "20 ÷ 10")} = {fr(420, 2)}'),
                                     ('Q', f'{fr("420 ÷ 2", "2 ÷ 2")} = <b>210 J</b>')]))
     + '400 ÷ 2 = 200 e 20 ÷ 2 = 10, juntos 210<br>J por segundo é o <b>W</b> (watt), a <b>potência</b>'),
    ('o calor nas duas posições', contas(('quente, 16 graus', [(Qq, '210 × 16'), (Qq, '2100 + 1260'), (Qq, '<b>3360 W</b>')]),
                                         ('superquente, 24', [(Qs, '210 × 24'), (Qs, '4200 + 840'), (Qs, '<b>5040 W</b>')]))
     + '210 × 16 é 210 × 10 mais 210 × 6<br>210 × 24 é 210 × 20 mais 210 × 4<br><br>'
       'esse é o calor que <b>chega na água</b>'),
    ('o que o chuveiro puxa', '80% = ' + f'{fr(80, 100)} = {fr("80 ÷ 20", "100 ÷ 20")} = {fr(4, 5)}'
     + desenho(72, ''.join(quadro(70 + 50 * k, 8, 50, 40, cor=AMARELO if k < 4 else None) for k in range(5)),
               rotulo(170, 68, 'vira calor na água'), rotulo(295, 68, 'perde'))
     + f'<b>P</b>: o que puxa da rede. Q são 4 das 5 partes de P'
     + contas(('4 de 5', [('Q', f'P × {fr(4, 5)}')]),
              ('× 5 e ÷ 4 nos dois lados', [(f'Q × {fr(5, 4)}', f'P × {fr(risca(4), risca(5))} × {fr(risca(5), risca(4))}'),
                                            ('P', f'Q × {fr(5, 4)}')]))),
    ('a potência de cada posição', contas(('quente', [(Pq, f'{fr(3360, 4)} × 5 = {fr("3360 ÷ 4", "4 ÷ 4")} × 5'),
                                                     (Pq, '840 × 5 = 4200 W')]),
                                          ('superquente', [(Ps, f'{fr(5040, 4)} × 5 = {fr("5040 ÷ 4", "4 ÷ 4")} × 5'),
                                                           (Ps, '1260 × 5 = 6300 W')]))
     + '3360 é 3200 + 160: dá 800 + 40 = 840<br>5040 é 5000 + 40: dá 1250 + 10 = 1260<br><br>'
       '1 kW = 1 000 W: <b>4,2 kW</b> e <b>6,3 kW</b>'),
    ('as horas de um mês', contas(('banhos', [('N', '4 pessoas × 30 dias = 120')]),
                                  ('minutos', [('t', '120 × 10 = 1200 min')]),
                                  ('em horas (60 min cada)', [('t', fr(1200, 60)),
                                                              ('t', f'{fr("1200 ÷ 60", "60 ÷ 60")} = <b>20 h</b> (60 × 20 = 1200)')]))
     + '<b>kWh</b>: o gasto de 1 kW ligado por 1 hora<br>2 kW por 3 horas gastam 6 kWh'
     + eq(('E', 'energia, em kWh'), '=', ('P', 'em kW'), '×', ('t', 'horas'))),
    ('a energia dos 3 meses', contas(('junho (quente)', [('E<sub>jun</sub>', '4,2 × 20 = 80 + 4 = 84')]),
                                     ('julho (superquente)', [('E<sub>jul</sub>', '6,3 × 20 = 120 + 6 = 126')]),
                                     ('agosto (quente)', [('E<sub>ago</sub>', '4,2 × 20 = 80 + 4 = 84')]),
                                     ('os três', [('E', '84 + 126 + 84'), ('E', '<b>294 kWh</b>')]))
     + '4 × 20 = 80 e 0,2 × 20 = 4<br>6 × 20 = 120 e 0,3 × 20 = 6'),
    ('o custo', eq(('C', 'reais'), '=', ('294', 'kWh'), '×', ('0,90', 'reais'))
     + contas(('0,90 é 9 sobre 10', [('C', f'{fr("294 × 9", 10)} = {fr(2646, 10)}'), ('C', '<b>R$ 264,60</b>')]))
     + '294 × 9 = 2700 − 54 = 2646<br>÷ 10: a vírgula anda 1 casa'),
    ('a resposta', 'os três meses de banho custam <b>R$ 264,60</b><br><br>'
                   '294 é a energia, em kWh: ainda falta o preço<br><br><b>alternativa C</b>'),
]
BLOCOS_BANHO = [('O que a questão dá', 3), ('A posição de cada mês', 2), ('O calor na água', 3), ('O que puxa da rede', 2),
                ('A energia', 2), ('A resposta', 2)]

AULAS = [
    ('fis-ita-din-00b', 'Amostra no papel: a rampa com atrito', rampa_aula, BLOCOS_RAMPA),
    ('fis-ita-din-00c', 'Amostra no papel: o bloco na prancha', prancha_aula, BLOCOS_PRANCHA),
    ('fis-ita-din-00d', 'Amostra no papel: o fio no pino', pino, BLOCOS_PINO),
    ('fis-ele-02', 'Amostra no papel: as três lâmpadas', lampadas, BLOCOS_LAMPADAS),
    ('fis-ita-ele-00a', 'Amostra no papel: a conta do chuveiro', conta_banho, BLOCOS_BANHO),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
