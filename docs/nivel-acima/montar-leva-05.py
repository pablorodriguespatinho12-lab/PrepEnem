# Leva 05: radar de trecho, esfera e canhão, Ana e Bia, carrinho em degraus e balança no elevador.
# Receita: docs/nivel-acima/padrao-aprovado.md. Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-05.py
from pathlib import Path

_leva2 = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_leva2.split('# ================ 1. cubo')[0])

CINZA = '#999999'
VERMELHO = '#c0392b'


_eq = eq


def eq(*pecas):
    return _eq(*[p if isinstance(p, str) else (f'<span>{p[0]}</span>' if '<sub>' in p[0] else p[0], p[1]) for p in pecas])


def longa(enunciado, alternativas, tam=17):
    letras = ' &nbsp; &nbsp; '.join(f'{l}) {v}' for l, v in zip('ABCDE', alternativas))
    return ('a questão', f'<div style="font-size:{tam}px;line-height:1.35">{enunciado}</div>'
                         f'<div style="font-size:19px;margin-top:10px">{letras}</div>')


def tab(linhas, tam=17):
    celula = 'border:2px solid #333;padding:0 12px'
    corpo = ''.join('<tr>' + ''.join(f'<td style="{celula}">{c}</td>' for c in l) + '</tr>' for l in linhas)
    return f'<table style="margin:8px auto;border-collapse:collapse;font-size:{tam}px;line-height:1.3">{corpo}</table>'


def raiz(x, cortada=False):
    return f'<span class="rz{" corta" if cortada else ""}"><span>{x}</span></span>'


def bola(x, y, cor=AMARELO, r=7):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2"/>'


def tracejada(x1, y1, x2, y2, cor=CINZA):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{cor}" stroke-width="2.5" stroke-dasharray="7 6"/>'


# ================ 1. radar de trecho (resposta B) ================
def estrada(*extra, alto=92):
    portico = ''.join(traco(x, 22, x, 56, w=4) for x in (40, 195, 350))
    return desenho(alto, traco(20, 56, 370, 56, w=4), portico, rotulo(40, 16, 'pórtico 1', 15), rotulo(195, 16, 'pórtico 2', 15),
                   rotulo(350, 16, 'pórtico 3', 15), rotulo(40, 74, 'km 118', 15), rotulo(195, 74, 'km 124', 15),
                   rotulo(350, 74, 'km 130', 15), *extra)


radar = [
    longa('Uma rodovia de 30 km, do km 100 ao km 130, tem fiscalização por radar de trecho. Três pórticos com câmera '
          'registram a hora em que cada carro passa, e o sistema calcula a velocidade média entre o primeiro e o último '
          'pórtico. O limite do trecho é 90 km/h para carros (80 km/h para caminhões). Se a velocidade média do carro '
          'passar disso, há multa, mesmo que nenhuma câmera o tenha visto acima de 90 km/h. A câmera do pórtico do meio só '
          'registra a hora e não multa ninguém. Uma motorista, dirigindo um carro, passou pelos pórticos como mostra a tabela.'
          + tab([('Pórtico', 'Marco', 'Horário'), ('1', 'km 118', '14 h 02 min 20 s'),
                 ('2', 'km 124', '14 h 05 min 20 s'), ('3', 'km 130', 'ainda vai passar')], 15)
          + 'Ao passar pelo pórtico 2, ela percebeu que vinha rápida e decidiu reduzir. Para chegar ao pórtico 3 sem ser '
            'multada, qual é a maior velocidade média, em km/h, que ela pode manter entre o pórtico 2 e o pórtico 3?',
          ['45', '72', '60', '90', '144'], 16),
    ('o desenho', estrada(rotulo(117, 48, 'já andou', 15), rotulo(272, 48, 'falta', 15))
     + 'a multa olha o trecho <b>inteiro</b>: do pórtico 1 ao 3<br>limite do carro: <b>90 km/h</b><br>'
       'quer: a <b>maior</b> velocidade média do 2 ao 3<br><small>o km 100, os 30 km e o caminhão não entram na conta</small>'),
    ('velocidade média', eq(('VM', 'velocidade média'), '=', (fr('ΔS', 'ΔT'), 'distância sobre tempo'))
     + 'se você anda 180 km em 2 horas:'
     + eq(('VM', 'média'), '=', (fr(180, 2), '2 × 90 = 180'), '=', ('90 km/h', '90 km em cada hora'))),
    ('o trecho inteiro', estrada(seta(45, 86, 345, 86), alto=108)
     + contas(('distância', [('ΔS<sub>T</sub>', '130 − 118'), ('ΔS<sub>T</sub>', '<b>12 km</b>')]))
     + 'o <b>T</b> pequeno quer dizer "total"<br>falta o <b>ΔT<sub>T</sub></b>: o tempo que o limite pede nos 12 km'),
    ('deixar o tempo sozinho', '<b>isolar</b> é deixar uma letra sozinha de um lado'
     + contas(('a fórmula', [('VM', fr('ΔS', 'ΔT'))]),
              ('× ΔT nos dois lados', [('VM × ΔT', f'{fr("ΔS", risca("ΔT"))} × {risca("ΔT")}'), ('VM × ΔT', 'ΔS')]),
              ('÷ VM nos dois lados', [(fr(f'{risca("VM")} × ΔT', risca('VM')), fr('ΔS', 'VM')), ('ΔT', f'<b>{fr("ΔS", "VM")}</b>')]))),
    ('o tempo permitido', contas(('em horas', [('ΔT<sub>T</sub>', fr('12 km', '90 km/h'))]),
                                 ('em minutos (1 h = 60 min)', [('ΔT<sub>T</sub>', fr('12 × 60', 90)), ('ΔT<sub>T</sub>', fr(720, 90)),
                                                                ('ΔT<sub>T</sub>', fr('720 ÷ 10', '90 ÷ 10')),
                                                                ('ΔT<sub>T</sub>', f'{fr(72, 9)} = <b>8 min</b>')]))
     + '9 × 8 = 72 &nbsp; (em minutos porque os horários são de minutos)'),
    ('o tempo que já passou', tab([('', 'hora', 'min', 's'), ('pórtico 2', '14', '05', '20'), ('pórtico 1', '14', '02', '20')], 21)
     + contas(('os minutos', [('5 − 2', '3')]), ('os segundos', [('20 − 20', '0')]),
              ('do 1 ao 2', [('ΔT<sub>1</sub>', '<b>3 min</b>')]))
     + 'o <b>1</b> pequeno: o primeiro pedaço'),
    ('o que sobra', estrada(rotulo(117, 48, '3 min', 16), rotulo(272, 48, '? km/h', 16))
     + 'o <b>2</b> pequeno: o segundo pedaço'
     + contas(('tempo que sobra', [('ΔT<sub>2</sub>', '8 − 3'), ('ΔT<sub>2</sub>', '<b>5 min</b>')]),
              ('km que faltam', [('ΔS<sub>2</sub>', '130 − 124'), ('ΔS<sub>2</sub>', '<b>6 km</b>')]))),
    ('6 km em 5 min', 'as alternativas são em km <b>por hora</b>: quantos km em 60 min?'
     + contas(('blocos de 5 min em 60', [('blocos', f'{fr(60, 5)} = 12 (5 × 12 = 60)')]),
              ('cada bloco anda 6 km', [('km em 1 h', '12 × 6'), ('km em 1 h', '72')]),
              ('a média do 2º pedaço', [('VM<sub>2</sub>', '<b>72 km/h</b>')]))),
    ('conferindo', 'a 90 km a cada 60 min, quanto se anda em 8 min?'
     + contas(('no limite', [('ΔS', fr('90 × 8', 60)), ('ΔS', fr(720, 60)), ('ΔS', fr('720 ÷ 10', '60 ÷ 10')),
                             ('ΔS', f'{fr(72, 6)} = <b>12 km</b>')]),
              ('ela', [('ΔS', '6 + 6 = 12 km ✓'), ('ΔT', '3 + 5 = 8 min ✓')]))
     + '6 × 12 = 72'),
    ('a resposta', eq(('VM<sub>2</sub>', 'maior média no fim'), '=', ('72 km/h', 'alternativa B'))
     + 'o que se reparte é o <b>tempo</b>: 8 min ao todo,<br>3 já gastos, 5 para o resto'),
]
BLOCOS_RADAR = [('O que a questão dá', 3), ('O trecho inteiro', 3), ('O que já passou', 2), ('A velocidade que cabe', 3)]


# ================ 2. esfera e canhão (resposta C) ================
# escala: 1 m = 7 px; torre em x = 120, canhão a 8 m (x = 176), chão em y = 150
def cena(*extra, alto=170):
    return desenho(alto, traco(40, 150, 350, 150, w=4), quadro(100, 10, 20, 140), quadro(166, 115, 20, 35, cor=AMARELO), *extra)


def queda_vt(fim, vfim, media):
    return desenho(112, seta(120, 90, 300, 90), seta(120, 90, 120, 6),
                   f'<path d="M120 90 L260 90 L260 20 Z" style="fill:{AMARELO}" stroke="#333" stroke-width="2.5"/>',
                   tracejada(120, 55, 260, 55, VERMELHO), rotulo(98, 24, vfim, 15), rotulo(98, 60, media, 15),
                   rotulo(260, 107, fim, 15), rotulo(330, 106, 'tempo', 15), rotulo(165, 12, 'velocidade', 15),
                   rotulo(150, 69, 'falta', 13), rotulo(242, 50, 'sobra', 13))


esfera = [
    longa('Uma esfera é abandonada do repouso do alto de uma torre de 20 m de altura. No mesmo instante, um canhão situado '
          'sobre uma plataforma a 5 m do solo e a 8 m de distância horizontal da torre dispara um projétil, com um ângulo de '
          'lançamento a ser escolhido. Desprezando a resistência do ar e adotando g = 10 m/s², a menor velocidade de '
          'lançamento, em m/s, para que o projétil atinja a esfera antes de ela tocar o solo ou, no máximo, no instante em '
          'que a toca, é:', ['4', '7,5', '8,5', '11,5', '17'], 20),
    ('o desenho', cena(bola(127, 10), rotulo(76, 80, '20 m'), rotulo(206, 137, '5 m'), tracejada(120, 115, 166, 115),
                       rotulo(144, 168, '8 m'), rotulo(168, 15, 'esfera'), rotulo(218, 106, 'canhão'))
     + 'os dois saem no <b>mesmo instante</b><br>a esfera só cai; o canhão atira para o lado que quiser'),
    ('o que o enunciado dá', '"do repouso": a esfera começa com velocidade <b>0</b><br>'
                             '<b>m/s</b>: metros em cada segundo<br>'
                             '<b>g = 10 m/s²</b>: quem cai ganha <b>10 m/s</b> a cada segundo<br><br>'
                             'quer: a <b>menor</b> velocidade do tiro, <b>V</b>,<br>que ainda acerta a esfera no ar (ou bem no chão)'),
    ('quanto cai em 1 s', 'em 1 s a velocidade vai de 0 a 10: a média é o meio' + queda_vt('1 s', '10', '5')
     + contas(('média', [('VM', f'{fr("0 + 10", 2)} = {fr(10, 2)} = 5 m/s')]),
              ('de VM = ΔS sobre ΔT', [('ΔS', 'VM × ΔT'), ('ΔS', '5 × 1 = <b>5 m</b>')]))
     + '2 × 5 = 10'),
    ('quanto cai em 2 s', queda_vt('2 s', '20', '10')
     + contas(('média', [('VM', f'{fr("0 + 20", 2)} = {fr(20, 2)} = 10 m/s')]),
              ('queda', [('ΔS', '10 × 2'), ('ΔS', '<b>20 m</b>')]))
     + '20 m é a torre: a esfera bate no chão em <b>2 s</b><br>(2 × 10 = 20)'),
    ('o tiro também cai', cena(tracejada(176, 115, 120, 10), bola(148, 62.5, 'none'), bola(148, 97.5),
                               seta(148, 70, 148, 90, VERMELHO), bola(127, 10, 'none'), bola(127, 45),
                               seta(127, 18, 127, 38, VERMELHO), rotulo(180, 86, 'cai 5 m'), rotulo(84, 34, 'cai 5 m'),
                               rotulo(215, 52, 'sem gravidade'))
     + 'sem gravidade, o tiro iria na linha tracejada<br>depois de 1 s, tiro e esfera estão <b>5 m abaixo</b><br>de onde estariam: os dois caem <b>igual</b>'),
    ('apague a queda dos dois', cena(bola(127, 10), seta(176, 115, 131, 17), rotulo(190, 60, 'em linha reta'),
                                     rotulo(200, 15, 'esfera "parada"'))
     + 'como os dois descem o mesmo tanto,<br>para saber se batem, faça de conta que ninguém cai:<br>'
       'mire no <b>ponto de onde a esfera saiu</b>'),
    ('o triângulo da mira', desenho(150, traco(120, 125, 176, 125), traco(120, 125, 120, 15), traco(176, 125, 120, 15, VERMELHO, 4),
                                    rotulo(148, 145, '8 m'), rotulo(96, 74, '15 m'), rotulo(168, 66, 'D'))
     + contas(('em pé', [('altura', '20 − 5'), ('altura', '<b>15 m</b>')]), ('deitado', [('lado', '<b>8 m</b>')]))
     + '<b>D</b>: o caminho em reta do tiro até a esfera'),
    ('Pitágoras', 'canto reto: <b>hipotenusa² = cateto² + cateto²</b><br><b>²</b> quer dizer o número vezes ele mesmo'
     + contas(('o triângulo', [('D²', '8² + 15²'), ('D²', '8 × 8 + 15 × 15'), ('D²', '64 + 225'), ('D²', '<b>289</b>')]))
     + '15 × 15: 15 × 10 = 150, 15 × 5 = 75, 150 + 75 = 225'),
    ('a raiz', f'{raiz("&nbsp;")} (raiz) pergunta: que número vezes ele mesmo dá isso?'
     + contas(('raiz nos dois lados', [(raiz(f'D{"<sup class=corta>2</sup>"}'), raiz(289)), ('D', raiz('17 × 17')),
                                       ('D', '<b>17 m</b>')]))
     + '17 × 17: 17 × 10 = 170, 17 × 7 = 119, 170 + 119 = 289'),
    ('mais tempo, tiro mais lento', 'se você tem mais tempo para andar os 17 m, pode ir mais devagar<br>'
                                    'o maior tempo permitido é o da queda: <b>2 s</b>'
     + eq(('V', 'menor velocidade'), '=', (fr('D', 'ΔT'), 'caminho sobre tempo'))
     + eq(('V', 'menor velocidade'), '=', (fr(17, 2), '17 m em 2 s'))),
    ('a resposta', '17 é 16 + 1 (o 16 divide em 2 sem sobra)' + contas(('a divisão', [('V', fr('16 + 1', 2)), ('V', f'{fr(16, 2)} + {fr(1, 2)}'), ('V', '8 + 0,5'),
                                         ('V', '<b>8,5 m/s</b>')]),
                          ('tira-prova: 8 × 2 e 0,5 × 2', [('D', '8,5 × 2'), ('D', '16 + 1 = 17 m ✓')]))
     + '<b>alternativa C</b>'),
]
BLOCOS_ESFERA = [('O que a questão dá', 3), ('O tempo da queda', 2), ('Os dois caem juntos', 2), ('O caminho em reta', 3),
                 ('A resposta', 2)]


# ================ 3. Ana e Bia (resposta D) ================
def pista(*extra, alto=96):
    return desenho(alto, traco(30, 52, 360, 52, w=4), rotulo(30, 76, 'P'), rotulo(360, 76, 'Q'), *extra)


def grafico_ana(*extra):
    # t: 1 s = 12 px a partir de x = 70; v: 1 m/s = 16 px a partir de y = 96
    pontos = ''.join(bola(70 + 12 * t, 96 - 16 * v, r=4) for t, v in ((0, 0), (4, 2), (8, 4), (12, 5), (16, 5), (20, 5)))
    return desenho(118, seta(70, 96, 340, 96), seta(70, 96, 70, 4), traco(70, 96, 190, 16), traco(190, 16, 310, 16), pontos,
                   ''.join(rotulo(70 + 12 * t, 113, str(t), 14) for t in (0, 4, 8, 12, 16, 20)),
                   rotulo(56, 21, '5', 14), rotulo(360, 101, 't (s)', 14), rotulo(34, 52, 'v (m/s)', 14), *extra)


ana = [
    longa('Em uma pista reta de 1 000 m, Ana parte do repouso do ponto P, em direção ao ponto Q, e acelera de modo constante '
          'até atingir a sua velocidade máxima, que mantém daí em diante. A tabela mostra a velocidade de Ana em alguns '
          'instantes depois da partida.'
          + tab([('t (s)', '0', '4', '8', '12', '16', '20'), ('v (m/s)', '0', '2', '4', '5', '5', '5')], 16)
          + 'Vinte segundos depois da partida de Ana, Bia parte de Q em direção a P, com velocidade constante de 5 m/s. '
            'Considere que as duas seguem pela pista sem parar. A que distância de P, em metros, Ana e Bia se encontram?',
          ['462,5', '500', '525', '537,5', '550']),
    ('o desenho', pista(seta(34, 34, 100, 34), rotulo(66, 22, 'Ana'), seta(356, 34, 290, 34), rotulo(322, 22, 'Bia, aos 20 s'),
                        rotulo(195, 90, '1 000 m'))
     + 'Ana sai de P parada (<b>do repouso</b>)<br>Bia sai de Q <b>20 s depois</b>, sempre a 5 m/s<br><br>'
       'quer: <b>X</b>, a distância de P até o encontro'),
    ('a tabela vira desenho', grafico_ana()
     + '<b>v</b>: velocidade em m/s (metros em cada segundo)<br><b>t</b>: segundos depois que Ana saiu<br>'
       'a linha sobe (acelera) e depois deita (fica em 5)'),
    ('quando chega a 5 m/s', 'em <b>4 s</b> ganha <b>2 m/s</b>. quer o tempo de <b>1 m/s</b>:<br>parta o ganho em 2; o tempo parte junto (sobe por igual)'
     + contas(('÷ 2 nos dois lados', [(fr('4 s', 2), '2 s'), (fr('2 m/s', 2), '1 m/s')]))
     + 'em <b>2 s</b> ganha <b>1 m/s</b>'
     + contas(('5 vezes isso', [('ΔT<sub>1</sub>', '5 × 2'), ('ΔT<sub>1</sub>', '<b>10 s</b>')]))
     + 'antes dos 12 s da tabela (o <b>1</b> pequeno: 1º trecho)'),
    ('a média enquanto acelera', desenho(118, seta(110, 100, 300, 100), seta(110, 100, 110, 8), traco(110, 100, 250, 20),
                                         tracejada(110, 60, 250, 60, VERMELHO), traco(250, 20, 250, 100),
                                         rotulo(84, 25, 'fim: 5', 14), rotulo(78, 103, 'começo: 0', 14), rotulo(80, 65, 'meio: 2,5', 14), rotulo(250, 116, '10 s', 15),
                                         rotulo(230, 54, 'sobra', 15), rotulo(135, 75, 'falta', 14))
     + 'sobe por igual: a sobra acima do meio tapa a falta<br>por isso a média é o meio entre <b>começo</b> e <b>fim</b>'
     + contas(('média', [('VM', fr('0 + 5', 2)), ('VM', f'{fr(4, 2)} + {fr(1, 2)}'), ('VM', '2 + 0,5 = <b>2,5 m/s</b>')]))),
    ('1º trecho de Ana', 'de VM = ΔS sobre ΔT sai ΔS = VM × ΔT'
     + eq(('ΔS<sub>1</sub>', 'Ana acelerando'), '=', ('VM', 'média'), '×', ('ΔT<sub>1</sub>', 'tempo'))
     + eq(('ΔS<sub>1</sub>', 'Ana acelerando'), '=', ('2,5', 'm/s'), '×', ('10', 's'))
     + contas(('em partes', [('ΔS<sub>1</sub>', '2 × 10 + 0,5 × 10'), ('ΔS<sub>1</sub>', '20 + 5 = <b>25 m</b>')]))),
    ('2º trecho de Ana', grafico_ana(tracejada(310, 16, 310, 96, VERMELHO), tracejada(190, 16, 190, 96, VERMELHO))
     + 'de 10 s até Bia sair (20 s), Ana está a 5 m/s'
     + contas(('tempo', [('ΔT<sub>2</sub>', '20 − 10 = 10 s')]),
              ('distância', [('ΔS<sub>2</sub>', '5 × 10'), ('ΔS<sub>2</sub>', '<b>50 m</b>')]))),
    ('quando Bia sai', pista(bola(55, 52), rotulo(62, 30, 'Ana'), bola(360, 52), rotulo(345, 30, 'Bia'),
                             rotulo(208, 38, 'espaço entre as duas'))
     + contas(('Ana já andou', [('ΔS<sub>1</sub> + ΔS<sub>2</sub>', '25 + 50'), ('ΔS<sub>1</sub> + ΔS<sub>2</sub>', '<b>75 m</b>')]),
              ('espaço entre elas', [('E', '1 000 − 75'), ('E', '<b>925 m</b>')]))),
    ('uma contra a outra', pista(seta(34, 34, 90, 34), rotulo(62, 22, '5 m'), seta(356, 34, 300, 34), rotulo(328, 22, '5 m'),
                                 rotulo(195, 90, 'em 1 s'))
     + 'em 1 s o espaço diminui 5 + 5 = <b>10 m</b>'
     + contas(('o espaço some', [('em 1 s', '10 × 1 = 10 m'), ('em 2 s', '10 × 2 = 20 m'),
                                 ('em ΔT<sub>3</sub>', '10 × ΔT<sub>3</sub>')]))
     + '<b>ΔT<sub>3</sub></b>: o tempo da saída de Bia até o encontro'),
    ('o tempo até o encontro', contas(('some tudo', [('10 × ΔT<sub>3</sub>', '925')]),
                                      ('÷ 10 nos dois lados', [(fr(f'{risca(10)} × ΔT<sub>3</sub>', risca(10)), fr(925, 10))]),
                                      ('em partes', [('ΔT<sub>3</sub>', f'{fr(920, 10)} + {fr(5, 10)}'),
                                                     ('ΔT<sub>3</sub>', '92 + 0,5'), ('ΔT<sub>3</sub>', '<b>92,5 s</b>')]))
     + '92 × 10 = 920'),
    ('3º trecho de Ana', 'nesses 92,5 s, Ana segue a 5 m/s'
     + eq(('ΔS<sub>3</sub>', 'até o encontro'), '=', ('5', 'm/s'), '×', ('92,5', 's'))
     + contas(('em partes', [('ΔS<sub>3</sub>', '5 × 92 + 5 × 0,5'), ('ΔS<sub>3</sub>', '460 + 2,5'),
                             ('ΔS<sub>3</sub>', '<b>462,5 m</b>')]))),
    ('somando os 3 trechos', pista(traco(30, 52, 55, 52, VERMELHO, 7), traco(55, 52, 83, 52, w=9), traco(83, 52, 207, 52, AMARELO, 7),
                                   bola(207, 52), rotulo(207, 30, 'encontro'), rotulo(118, 78, 'X: 25, 50 e 462,5'))
     + contas(('Ana, de P', [('X', 'ΔS<sub>1</sub> + ΔS<sub>2</sub> + ΔS<sub>3</sub>'), ('X', '25 + 50 + 462,5'),
                             ('X', '75 + 462,5'), ('X', '<b>537,5 m</b>')]))),
    ('a resposta', 'tira-prova: Bia andou 92,5 s a 5 m/s, os mesmos 462,5 m'
     + contas(('Bia', [('de Q', '5 × 92,5 = 462,5 m')]),
              ('as duas juntas', [('de P + de Q', '537,5 + 462,5'), ('de P + de Q', '1 000 m ✓')]))
     + eq(('X', 'distância de P'), '=', ('537,5 m', 'alternativa D'))),
]
BLOCOS_ANA = [('O que a questão dá', 3), ('Ana acelerando', 3), ('Até Bia sair', 2), ('O encontro', 3), ('A resposta', 2)]


# ================ 4. carrinho em degraus (resposta E) ================
def degraus(vels, x0=110, extra='', alto=118):
    barras = ''.join(quadro(x0 + 46 * i, 96 - 16 * v, 46, 16 * v, cor=AMARELO) + rotulo(x0 + 23 + 46 * i, 92, str(v), 18)
                     for i, v in enumerate(vels))
    return desenho(alto, barras, rotulo(x0 + 23 * len(vels), 114, f'{len(vels)} segundos', 15), extra)


def casos(linhas):
    return tab(linhas, 20)


V1 = 'V<sub>1</sub>'

carro = [
    longa('Um carrinho anda em linha reta durante um número inteiro de segundos. A velocidade dele, em m/s, é sempre um número '
          'inteiro e fica constante dentro de cada segundo; a cada novo segundo ela é exatamente 1 m/s menor que no segundo '
          'anterior. A velocidade inicial é positiva e o carrinho anda sempre para a frente: em nenhum segundo ele para '
          '(velocidade zero) nem inverte o sentido (velocidade negativa). Ele anda por mais de 1 segundo e percorre 120 m no '
          'total. Quantas velocidades iniciais diferentes o carrinho pode ter?', ['4', '5', '8', '20', '3'], 19),
    ('o desenho', 'um exemplo curto: começa a 5 m/s e anda 3 segundos' + degraus([5, 4, 3], 126)
     + '<b>m/s</b>: metros em cada segundo<br>cada segundo anda a sua velocidade'
     + contas(('ao todo', [('ΔS', '5 + 4 + 3'), ('ΔS', '12 m')]))),
    ('o que o enunciado dá', 'distância: <b>ΔS = 120 m</b><br>tempo: <b>ΔT</b> segundos, inteiro e <b>mais de 1</b><br>'
                             'velocidades inteiras, descendo de 1 em 1<br>a última é <b>1 ou mais</b> (não para, não volta)<br><br>'
                             f'quer: <b>quantas</b> velocidades iniciais <b>{V1}</b> servem<br>(o <b>1</b> pequeno: a do 1º segundo)'),
    ('3 segundos: o meio', degraus([5, 4, 3], 126, seta(150, 12, 236, 40, VERMELHO) + rotulo(212, 16, 'passa 1', 15))
     + 'passe 1 do degrau alto para o baixo: fica 4, 4, 4'
     + contas(('ao todo', [('ΔS', '3 × 4'), ('ΔS', '12 m')]))
     + 'a média <b>VM</b> é a velocidade <b>do meio</b>: 4'),
    ('4 segundos: sem meio', degraus([5, 4, 3, 2], 103)
     + 'junte as pontas: 5 + 2 = 7 e 4 + 3 = 7'
     + contas(('média', [('VM', fr(7, 2)), ('VM', f'{fr(6, 2)} + {fr(1, 2)}'), ('VM', '3 + 0,5 = <b>3,5</b>')]))
     + 'tempo par: a média termina em <b>,5</b>'),
    ('a equação', eq(('VM', 'média'), '=', (fr('ΔS', 'ΔT'), 'distância sobre tempo'))
     + contas(('× ΔT nos dois lados', [('VM × ΔT', f'{fr("ΔS", risca("ΔT"))} × {risca("ΔT")}'), ('VM × ΔT', 'ΔS'),
                                       ('VM × ΔT', '<b>120</b>')]))
     + 'dois casos: ΔT ímpar (VM inteira)<br>e ΔT par (VM com ,5)'),
    ('tempo ímpar', 'VM inteira e <b>VM × ΔT = 120</b>: o ΔT divide 120 sem sobra'
     + contas(('quebrando o 120', [('120', '2 × 2 × 2 × 15')]))
     + 'número ímpar não tem 2 dentro:<br>então o ΔT sai de dentro do <b>15</b><br><br>ΔT pode ser <b>1, 3, 5</b> ou <b>15</b><br>'
       '<b>1</b> sai: o enunciado pede mais de 1 segundo'),
    ('do meio até o começo', 'tire o segundo do meio; o resto se parte em <b>2</b> lados iguais:<br>antes e depois'
     + casos([('ΔT', 'em volta do meio', 'antes do meio'), ('3', '3 − 1 = 2', f'{fr(2, 2)} = 1'),
              ('5', '5 − 1 = 4', f'{fr(4, 2)} = 2'), ('15', '15 − 1 = 14', f'{fr(14, 2)} = 7')])
     + '2 × 1 = 2, &nbsp; 2 × 2 = 4, &nbsp; 2 × 7 = 14<br>cada segundo antes do meio vale <b>1 m/s a mais</b>'),
    ('os 3 casos ímpares', casos([('ΔT', f'VM = 120 sobre ΔT', V1, 'última'),
                                  ('3', f'{fr(120, 3)} = 40', '40 + 1 = <b>41</b>', '40 − 1 = 39'),
                                  ('5', f'{fr(120, 5)} = 24', '24 + 2 = <b>26</b>', '24 − 2 = 22'),
                                  ('15', f'{fr(120, 15)} = 8', '8 + 7 = <b>15</b>', '8 − 7 = 1')])
     + '3 × 40 = 120, &nbsp; 5 × 24 = 120, &nbsp; 15 × 8 = 120<br>a última é 1 ou mais nos três: <b>os 3 servem</b>'),
    ('tempo par', 'VM com ,5: o <b>dobro</b> dela é ímpar (2 × 3,5 = 7, 2 × 7,5 = 15)'
     + contas(('× 2 nos dois lados', [('(2 × VM) × ΔT', '2 × 120'), ('(2 × VM) × ΔT', '240')]),
              ('quebrando o 240', [('240', '16 × 15')]))
     + 'ímpar não tem 2 dentro: 2 × VM sai do 15'
     + casos([('2 × VM', '15', '5', '3', '1'), ('ΔT = 240 sobre isso', '16', '48', '80', '240')])
     + '15 × 16 = 240, 5 × 48 = 240, 3 × 80 = 240, 1 × 240 = 240'),
    ('o par mais curto: 16 s', contas(('média', [('VM', fr(15, 2)), ('VM', f'{fr(14, 2)} + {fr(1, 2)}'), ('VM', '7 + 0,5 = 7,5')]),
                                      ('do meio até a ponta', [('degraus', fr('16 − 1', 2)), ('degraus', f'{fr(15, 2)} = 7,5')]),
                                      ('a última', [('última', '7,5 − 7,5'), ('última', '<b>0</b>: parou, não serve')]))
     + 'teste nos 4 s de antes: 3,5 − 1,5 = 2 ✓'),
    ('os pares maiores', 'mais tempo e média menor: a última cai abaixo de zero'
     + casos([('ΔT', 'VM', 'até a ponta', 'última'),
              ('48', f'{fr(5, 2)} = 2,5', f'{fr(47, 2)} = 23,5', '2,5 − 23,5 = −21'),
              ('80', f'{fr(3, 2)} = 1,5', f'{fr(79, 2)} = 39,5', '1,5 − 39,5 = −38'),
              ('240', f'{fr(1, 2)} = 0,5', f'{fr(239, 2)} = 119,5', '0,5 − 119,5 = −119')])
     + '2 × 2,5 = 5, 2 × 1,5 = 3, 2 × 0,5 = 1<br>2 × 23,5 = 47, 2 × 39,5 = 79, 2 × 119,5 = 239<br>'
       '<b>−</b>: o carrinho voltaria. <b>nenhum par serve</b>'),
    ('a resposta', casos([('ΔT', '3 s', '5 s', '15 s'), (V1, '41', '26', '15')])
     + contas(('conferindo', [('ΔS', '41 + 40 + 39 = 120 ✓'), ('ΔS', '26 + 25 + 24 + 23 + 22 = 120 ✓')]))
     + 'são <b>3</b> velocidades iniciais<br><b>alternativa E</b>'),
]
BLOCOS_CARRO = [('O que a questão dá', 3), ('A velocidade do meio', 3), ('Tempo ímpar', 3), ('Tempo par', 3), ('A resposta', 1)]


# ================ 5. balança no elevador (resposta C) ================
def elevador(*extra):
    return desenho(140, quadro(135, 4, 120, 132), quadro(163, 122, 64, 12, cor=AMARELO),
                   f'<circle cx="195" cy="42" r="13" fill="none" stroke="#333" stroke-width="2.5"/>',
                   traco(195, 55, 195, 94), traco(195, 94, 182, 121), traco(195, 94, 208, 121), traco(195, 66, 176, 84),
                   quadro(199, 60, 16, 26, cor=AMARELO), *extra)


def painel():
    return desenho(122, seta(70, 100, 340, 100), seta(70, 100, 70, 6),
                   traco(70, 100, 130, 28), traco(130, 28, 270, 28), traco(270, 28, 310, 100),
                   ''.join(rotulo(70 + 20 * t, 118, str(t), 14) for t in (0, 3, 10, 12)),
                   rotulo(56, 33, '6', 14), rotulo(362, 105, 't (s)', 14), rotulo(34, 62, 'm/s', 14),
                   rotulo(86, 56, '1', 16), rotulo(200, 22, '2', 16), rotulo(304, 56, '3', 16))


def forcas(sobe_, desce, extra=''):
    return desenho(112, quadro(170, 38, 50, 40, cor=AMARELO), seta(195, 38, 195, 38 - sobe_, VERMELHO, 4),
                   seta(195, 78, 195, 78 + desce, w=4), rotulo(238, 22, 'F: balança', 15), rotulo(238, 100, 'P: peso', 15), extra)


F, P_, M, L = 'F', 'P', 'M', 'L'

balanca = [
    longa('Em um prédio comercial, um técnico sobe de elevador até o último andar para consertar um aparelho. Ele pesa 52 kg e '
          'carrega nas costas uma mochila de ferramentas de 8 kg. Para entender o que sente na viagem, coloca uma balança de '
          'banheiro no chão do elevador, sobe nela com a mochila e filma o visor, que mostra a leitura em kg, como se a '
          'gravidade valesse 10 m/s². Ao mesmo tempo, anota a velocidade do elevador, lida no painel em km/h, em quatro '
          'instantes: em 0 s, 0 km/h; em 3 s, 21,6 km/h; em 10 s, 21,6 km/h; em 12 s, 0 km/h. Entre dois instantes seguidos a '
          'velocidade varia de modo uniforme, e o elevador só sobe. Depois, ele compara a maior leitura da balança com a '
          'menor leitura durante a viagem. Qual é a diferença, em kg, entre a maior e a menor leitura mostradas?',
          ['12', '26', '30', '108', '300'], 17),
    ('o desenho', elevador(rotulo(90, 132, 'balança'), rotulo(295, 76, 'mochila: 8 kg'), rotulo(90, 46, 'técnico: 52 kg'))
     + 'os dois estão em cima da balança'
     + contas(('massa total', [('M', '52 + 8'), ('M', '<b>60 kg</b>')]))
     + 'quer: maior leitura menos menor leitura, em kg'),
    ('km/h vira m/s', '1 km em 1 h = 1 000 m em 3 600 s: para ter m/s, divida por <b>3,6</b>'
     + contas(('1 km/h', [('1 km/h', fr('1 000 m', '3 600 s')), ('1 km/h', fr('1 000 ÷ 1 000', '3 600 ÷ 1 000')),
                          ('1 km/h', f'{fr(1, "3,6")} m/s')]),
              ('o painel', [('v', f'{fr("21,6", "3,6")} = {fr("21,6 × 10", "3,6 × 10")}'),
                          ('v', f'{fr(216, 36)} = <b>6 m/s</b> (36 × 6 = 216)')]))),
    ('a viagem em 3 pedaços', painel()
     + '<b>1</b>: de 0 a 3 s, a velocidade sobe de 0 a 6<br><b>2</b>: de 3 a 10 s, fica em 6<br>'
       '<b>3</b>: de 10 a 12 s, cai de 6 a 0<br><br>o elevador sobe o tempo todo'),
    ('pedaço 1: arrancada', '<b>a</b> (aceleração): quanto a velocidade muda em cada segundo'
     + eq(('a', 'aceleração'), '=', (fr('Δv', 'ΔT'), 'velocidade sobre tempo'))
     + eq(('a', 'arrancada'), '=', (fr('6 − 0', '3 − 0'), 'final menos começo'), '=', (fr(6, 3), '3 × 2 = 6'), '=', ('2', 'm/s²'))
     + '<b>m/s²</b>: ganha 2 m/s a cada segundo (0, 2, 4, 6)'),
    ('pedaço 3: freada', 'no pedaço 2 a velocidade não muda: <b>a = 0</b>'
     + contas(('freada', [('Δv', '0 − 6 = −6'), ('ΔT', '12 − 10 = 2'), ('a', fr('−6', 2)), ('a', '<b>−3 m/s²</b>')]))
     + '2 × 3 = 6<br><b>−</b>: a velocidade diminui 3 m/s a cada segundo (6, 3, 0)'),
    ('parado: o que a balança sente', forcas(32, 32)
     + 'a balança mede <b>F</b>, a força com que ela empurra você<br><b>P</b> (peso): a Terra puxando para baixo'
     + contas(('em newtons (N)', [('P', 'M × 10'), ('P', '60 × 10 = <b>600 N</b>')]))
     + 'parado, as duas empatam: F = 600 N'),
    ('de kg no visor', 'parado, F = M × 10. o visor quer mostrar o <b>M</b>: desfaz o × 10'
     + eq(('L', 'leitura em kg'), '=', (fr('F', 10), 'força sobre 10'))
     + eq(('L', 'parado'), '=', (fr(600, 10), '60 × 10 = 600'), '=', ('60 kg', 'a massa'))
     + 'em velocidade constante (pedaço 2) é igual: 60 kg'),
    ('quando há aceleração', forcas(36, 20)
     + 'para ganhar velocidade para cima, F tem de <b>vencer</b> P<br>a força que sobra é massa × aceleração'
     + contas(('a sobra', [('F − P', 'M × a')]),
              ('+ P nos dois lados', [(f'F − {risca("P")} + {risca("P")}', 'M × a + P'), ('F', '<b>P + M × a</b>')]))),
    ('a maior leitura', forcas(36, 20)
     + contas(('arrancada', [('F', '600 + 60 × 2'), ('F', '600 + 120'), ('F', '720 N')]),
              ('visor', [('L<sub>maior</sub>', fr(720, 10)), ('L<sub>maior</sub>', '<b>72 kg</b>')]))
     + '72 × 10 = 720'),
    ('a menor leitura', 'freando, o peso vence: a sobra aponta <b>para baixo</b>'
     + contas(('freada', [('sobra', '60 × 3 = 180 N'), ('F', '600 − 180'), ('F', '420 N')]),
              ('visor', [('L<sub>menor</sub>', fr(420, 10)), ('L<sub>menor</sub>', '<b>42 kg</b>')]))
     + '42 × 10 = 420'),
    ('a resposta', 'o visor passou por 72, 60 e 42 kg'
     + eq(('D', 'diferença'), '=', ('L<sub>maior</sub>', 'arrancada'), '−', ('L<sub>menor</sub>', 'freada'))
     + eq(('D', 'diferença'), '=', ('72 − 42', 'kg'), '=', ('30 kg', 'alternativa C'))),
]
BLOCOS_BALANCA = [('O que a questão dá', 3), ('A viagem', 3), ('A balança', 3), ('Maior e menor', 3)]

AULAS = [
    ('fis-ita-cin-00a', 'Amostra no papel: o radar de trecho', radar, BLOCOS_RADAR),
    ('fis-ita-cin-00b', 'Amostra no papel: a esfera e o canhão', esfera, BLOCOS_ESFERA),
    ('fis-ita-cin-00c', 'Amostra no papel: Ana e Bia na pista', ana, BLOCOS_ANA),
    ('fis-ita-cin-00d', 'Amostra no papel: o carrinho em degraus', carro, BLOCOS_CARRO),
    ('fis-ita-din-00a', 'Amostra no papel: a balança no elevador', balanca, BLOCOS_BALANCA),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
