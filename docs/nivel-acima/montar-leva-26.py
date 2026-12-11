# Leva 26 de aula em blocos: 3 questões de Funções Base (máquina f(x), estacionamento, planta).
# Molde: o foguete (montar-leva-20.py) e a regra 61. Ensina com um exemplo PARECIDO; a conta dele só no bloco "Conferir".
# Uso: python3 docs/nivel-acima/montar-leva-26.py
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

AZUL = '#bcd9f5'


def frases(linhas):
    """Duas colunas: o pedaço da frase e o que ele vira na função."""
    corpo = ''.join(f'<tr><td style="text-align:left;padding:7px 14px">{a}</td>'
                    f'<td style="text-align:left;padding:7px 14px"><b>{b}</b></td></tr>' for a, b in linhas)
    return f'<table style="margin:10px auto;border-collapse:collapse">{corpo}</table>'


def grande(t):
    return f'<div style="font-size:30px;margin:14px 0">{t}</div>'


def caixa(x, y, w, h, cor=AZUL):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" style="fill:{cor}" stroke="#333" stroke-width="2"/>'


def maquina(entra, sai):
    return desenho(150, rotulo(45, 45, 'entra', 16), rotulo(45, 82, entra, 28), seta(80, 74, 128, 74),
                   caixa(135, 35, 120, 80, AMARELO), rotulo(195, 83, 'máquina f', 19),
                   seta(262, 74, 310, 74), rotulo(345, 45, 'sai', 16), rotulo(345, 82, sai, 28), largura=420)


# ================ 1. f(4) ================
funcao = [
    questao('Uma função é dada por f(x) = 3x + 2. Qual é o valor de f(4)?', ['9', '12', '14', '36', '18']),
    ('o desenho', maquina('4', '?') + 'a função é uma <b>máquina</b>: entra um número, sai outro<br>'
     'quer: o número que <b>sai</b> quando entra <b>4</b>'),
    ('o que é f(x)', grande('f(x)')
     + '<b>f</b> é o nome da máquina (f de <b>f</b>unção)<br><b>x</b> é o lugar do número que <b>entra</b><br>'
       'lê "f de x": o que <b>sai</b> quando entra x<br><br>'
       'o parêntese aqui <b>não</b> é vezes: f(x) é um nome só'),
    ('outra máquina, para aprender', 'a conta da sua fica com você. Esta é <b>parecida</b>:<br><br>'
     '"Uma função é dada por f(x) = 5x + 1.<br>Qual é o valor de f(2)?"'),
    ('a frase vira função', frases([('uma função é dada por', 'f(x) = 5x + 1'),
                                    ('f(2)', 'entra o 2: x = 2'),
                                    ('qual é o valor', 'o que sai: f(2)')])
     + '<b>5x</b> é <b>5 vezes x</b> (o sinal × fica escondido)<br>'
       'a máquina faz: vezes 5, depois soma 1'),
    ('troque o x pelo número', contas(('a máquina', [('f(x)', '5x + 1')]),
                                      ('entra 2', [('f(2)', '5 × 2 + 1')]))
     + 'onde estava <b>x</b>, agora está <b>2</b>, nos dois lados<br>'
       'o × volta a aparecer: é 5 vezes 2, não é "52"'),
    ('vezes antes, soma depois', contas(('entra 2', [('f(2)', '5 × 2 + 1'), ('f(2)', '10 + 1'), ('f(2)', '<b>11</b>')]))
     + 'primeiro o <b>×</b>, depois o <b>+</b><br>entrou 2, saiu <b>11</b>'),
    ('a máquina com outros números',
     contas(('entra 1', [('f(1)', '5 × 1 + 1 = 5 + 1 = <b>6</b>')]),
            ('entra 3', [('f(3)', '5 × 3 + 1 = 15 + 1 = <b>16</b>')]))
     + 'a regra é a mesma; só muda o número que entra'),
    ('agora o seu', '<div style="font-size:28px;margin-bottom:18px">f(x) = 3x + 2</div>'
     '<b>1.</b> que número entra?<br><br><b>2.</b> troque o x por ele<br><br><b>3.</b> faça o × e depois o +<br><br>'
     'faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('a máquina', [('f(x)', '3x + 2')]),
                                   ('entra 4', [('f(4)', '3 × 4 + 2'), ('f(4)', '12 + 2'), ('f(4)', '<b>14</b>')]))
     + '<b>alternativa C</b>'),
]
BLOCOS_FUNCAO = [('A questão', 2), ('A frase vira função', 3), ('A máquina', 3), ('Sua vez', 1), ('Conferir', 1)]

# ================ 2. estacionamento ================


def recibo(entrada, hora, horas):
    """A entrada aparece uma vez; cada hora é um bloco."""
    partes = [caixa(10, 40, 90, 60, AMARELO), rotulo(55, 28, 'entrada', 16), rotulo(55, 77, entrada, 22)]
    for i in range(horas):
        x = 130 + 84 * i
        partes += [caixa(x, 40, 70, 60), rotulo(x + 35, 28, f'{i + 1}ª hora', 16), rotulo(x + 35, 77, hora, 22)]
    return desenho(112, *partes, largura=430)


parque = [
    questao('Um estacionamento cobra R$ 7,00 de entrada mais R$ 4,00 por hora. Quanto paga, em reais, quem fica 3 horas?',
            ['19', '33', '25', '14', '12']),
    ('o desenho', recibo(7, 4, 3) + 'a entrada se paga <b>uma vez</b><br>cada <b>hora</b> se paga de novo<br>'
     'quer: o <b>total</b>, tudo junto'),
    ('o que é f(x)', grande('f(x)')
     + 'uma <b>função</b> é uma máquina: entra um número, sai outro<br>'
       '<b>x</b> é o que entra: aqui, as <b>horas</b><br>'
       '<b>f(x)</b> é o que sai: aqui, o <b>total em reais</b><br>'
       'lê "f de x": quanto paga quem fica x horas'),
    ('outro estacionamento, para aprender', 'a conta da sua fica com você. Este é <b>parecido</b>:<br><br>'
     '"Cobra R$ 5,00 de entrada mais R$ 6,00 por hora.<br>Quanto paga quem fica 2 horas?"'),
    ('cada pedaço da frase', frases([('R$ 5,00 de entrada', '+ 5, uma vez só'),
                                     ('R$ 6,00 por hora', '6 para cada hora'),
                                     ('quem fica 2 horas', 'x = 2'),
                                     ('quanto paga', 'f(2)')])),
    ('hora por hora', contas(('1 hora', [('f(1)', '6 × 1 + 5')]),
                             ('2 horas', [('f(2)', '6 × 2 + 5')]),
                             ('3 horas', [('f(3)', '6 × 3 + 5')]),
                             ('x horas', [('f(x)', '6x + 5')]))
     + 'o número de horas muda; o <b>6</b> e o <b>5</b> ficam<br><b>6x</b> é <b>6 vezes x</b>'),
    ('a conta do exemplo', contas(('a função', [('f(x)', '6x + 5')]),
                                  ('x = 2', [('f(2)', '6 × 2 + 5'), ('f(2)', '12 + 5'), ('f(2)', '<b>17 reais</b>')]))
     + 'primeiro o <b>×</b>, depois o <b>+</b>'),
    ('tira-prova no desenho', recibo(5, 6, 2) + contas(('somando', [('total', '5 + 6 + 6'), ('total', '<b>17 reais</b>')]))
     + 'deu o mesmo que o f(2)<br>o 5 não repete: não é (5 + 6) × 2'),
    ('agora o seu', '<b>1.</b> o que se paga uma vez?<br><br><b>2.</b> o que se paga a cada hora?<br><br>'
     '<b>3.</b> escreva o f(x)<br><br><b>4.</b> troque o x pelas horas<br><br>faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('a função', [('f(x)', '4x + 7')]),
                                   ('x = 3', [('f(3)', '4 × 3 + 7'), ('f(3)', '12 + 7'), ('f(3)', '<b>19 reais</b>')]))
     + '4 por hora, 7 de entrada, 3 horas<br><b>alternativa A</b>'),
]
BLOCOS_PARQUE = [('A questão', 2), ('A frase vira função', 3), ('A função', 1), ('A conta', 2), ('Sua vez', 1),
                 ('Conferir', 1)]

# ================ 3. planta ================


def vaso(x, altura_px, dia, medida):
    """Planta com a medida do lado esquerdo dela, longe da vizinha."""
    topo = 170 - altura_px
    return (traco(x, 170, x, topo, '#4a8a4a', 5)
            + f'<circle cx="{x}" cy="{topo - 10}" r="10" style="fill:#b9dfb0" stroke="#333" stroke-width="2"/>'
            + caixa(x - 22, 170, 44, 22, AMARELO)
            + rotulo(x - 45, round(170 - altura_px / 2), medida, 18) + rotulo(x, 212, f'dia {dia}', 17))


def plantas(d1, m1, h1, d2, m2, h2):
    return desenho(222, vaso(110, h1, d1, m1), vaso(280, h2, d2, m2), largura=400)


def dias(primeiro, ultimo, ini, fim, salto):
    """Um quadradinho por dia e um salto entre dois dias seguidos."""
    n = ultimo - primeiro
    passo = 320 / n
    partes = []
    for i in range(n + 1):
        x = round(35 + passo * i)
        partes += [caixa(x - 17, 50, 34, 34), rotulo(x, 73, primeiro + i, 18)]
        if i < n:
            meio = round(x + passo / 2)
            partes += [f'<path d="M{x} 46 Q{meio} 10 {round(x + passo)} 46" fill="none" stroke="#333" stroke-width="2"/>',
                       rotulo(meio, 18, salto, 18)]
    partes += [rotulo(35, 106, ini, 17), rotulo(355, 106, fim, 17)]
    return desenho(116, *partes, largura=430)


planta = [
    questao('Uma planta cresce sempre no mesmo ritmo. No dia 2 ela media 14 cm, e no dia 6 media 26 cm. '
            'Quantos centímetros ela cresce por dia?', ['12', '7', '4', '3', '2']),
    ('o desenho', plantas(2, '14 cm', 60, 6, '26 cm', 120)
     + 'a mesma planta em dois dias<br>quer: quanto ela cresce em <b>1 dia</b>'),
    ('o que é f(x)', grande('f(x)')
     + 'uma <b>função</b> é uma máquina: entra um número, sai outro<br>'
       '<b>x</b> é o que entra: aqui, o <b>dia</b><br>'
       '<b>f(x)</b> é o que sai: aqui, a <b>altura em cm</b><br>'
       'lê "f de x": a altura no dia x'),
    ('outra planta, para aprender', 'a conta da sua fica com você. Esta é <b>parecida</b>:<br><br>'
     '"Uma planta cresce sempre no mesmo ritmo. No dia 3 media 22 cm, e no dia 8 media 52 cm.<br>'
     'Quanto cresce por dia?"'),
    ('cada pedaço da frase', frases([('no dia 3 media 22 cm', 'f(3) = 22'),
                                     ('no dia 8 media 52 cm', 'f(8) = 52'),
                                     ('sempre no mesmo ritmo', 'todo dia soma o mesmo: a'),
                                     ('quanto cresce por dia', 'quanto vale a')])),
    ('a função', 'exemplo: 10, 12, 14 cm<br><b>a</b> = 2, o que cresce por dia; <b>b</b> = 10, o começo (dia 0)'
     + contas(('dia 0', [('f(0)', 'b')]),
              ('dia 1', [('f(1)', 'b + a')]),
              ('dia 2', [('f(2)', 'b + a + a = b + 2a')]),
              ('dia x', [('f(x)', 'ax + b')]))
     + '<b>2a</b> é 2 vezes a; <b>ax</b> é a vezes x; a pergunta quer só o <b>a</b>'),
    ('quantos dias passaram', dias(3, 8, '22 cm', '52 cm', 'a')
     + 'do dia 3 ao dia 8, cada pulo é 1 dia e soma <b>a</b>'
     + contas(('dias', [('pulos', '8 − 3'), ('pulos', '<b>5</b>')]))),
    ('quanto ela cresceu', plantas(3, '22 cm', 55, 8, '52 cm', 125)
     + contas(('cresceu', [('total', '52 − 22'), ('total', '<b>30 cm</b>')]))),
    ('quanto em um dia', '5 pulos iguais somam 30 cm: <b>5a = 30</b><br>÷ 5 nos dois lados, para sobrar um a só'
     + contas(('÷ 5 nos dois', [(fr(f'{risca(5)} × a', risca(5)), fr(30, 5)), ('a', '<b>6 cm por dia</b>')]))
     + 'tira-prova: 6 + 6 + 6 + 6 + 6 = 30'),
    ('agora o seu', '<b>1.</b> escreva os dois f( ) do enunciado<br><br><b>2.</b> quantos dias passaram?<br><br>'
     '<b>3.</b> quanto ela cresceu nesses dias?<br><br><b>4.</b> divida entre os dias<br><br>'
     'faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('função', [('f(x)', 'ax + b')]),
                                   ('enunciado', [('f(2)', '14'), ('f(6)', '26')]),
                                   ('dias', [('pulos', '6 − 2 = 4')]),
                                   ('cresceu', [('total', '26 − 14 = 12')]),
                                   ('4 pulos de a', [('4a', '12')]),
                                   ('÷ 4 nos dois', [(fr(f'{risca(4)} × a', risca(4)), fr(12, 4)), ('a', '<b>3 cm</b>')]))
     + '<b>alternativa D</b>'),
]
BLOCOS_PLANTA = [('A questão', 2), ('A frase vira função', 3), ('A função', 1), ('De um dia ao outro', 3),
                 ('Sua vez', 1), ('Conferir', 1)]

AULAS = [
    ('mat-fun-b01', 'f(4): a função como máquina', funcao, BLOCOS_FUNCAO),
    ('mat-fun-b02', 'Estacionamento: a frase vira f(x)', parque, BLOCOS_PARQUE),
    ('mat-fun-b03', 'A planta: quanto cresce por dia', planta, BLOCOS_PLANTA),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
