# Leva 22 de aula em blocos: imposto por faixa (fun-q9), teatro (fun-q10) e histograma (est-q), ENEM 2021.
# Figuras redesenhadas de public/questoes-imagens/<id>-expandida.webp.
# Cada uma ensina com um exemplo de outros números; a conta da questão só aparece no último bloco.
# Uso: python3 docs/nivel-acima/montar-leva-22.py
import json
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

AZUL = '#bcd9f5'
LOTE = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-22.json').read_text())}


def gravar(nome, titulo, aula, blocos):
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, aula, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(aula))


def bola(x, y, cor='#333', r=4):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="1.5"/>'


def tracejado(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#999" stroke-width="1.2" stroke-dasharray="4 4"/>'


def linha(pontos, w=3):
    d = ' L'.join(f'{x} {y}' for x, y in pontos)
    return f'<path d="M{d}" fill="none" stroke="#333" stroke-width="{w}"/>'


def tela(caixa, largura, *partes):
    return svg(caixa, *partes, estilo=f'max-width:{largura}px')


def texto(s, tam=15, extra=''):
    return f'<div style="font-size:{tam}px;line-height:1.3;{extra}">{s}</div>'


def frases(linhas):
    """Duas colunas: o pedaço da frase e o que ele vira na função."""
    corpo = ''.join(f'<tr><td style="text-align:left;padding:3px 12px">{a}</td>'
                    f'<td style="text-align:left;padding:3px 12px;white-space:nowrap"><b>{b}</b></td></tr>' for a, b in linhas)
    return f'<table style="margin:10px auto;border-collapse:collapse">{corpo}</table>'


def grande(t):
    return f'<div style="font-size:30px;margin:14px 0">{t}</div>'


def sem_quebra(aula):
    """Dentro das contas, "1 000" não parte em duas linhas (o 1º quadro é a questão)."""
    def junta(html):
        return re.sub(r'<table class="ct">.*?</table>',
                      lambda m: re.sub(r'(?<=\d) (?=\d{3})|(?<=[−+×]) (?=\d)', '\u00a0', m[0]), html, flags=re.S)
    return [aula[0]] + [(h, junta(c)) for h, c in aula[1:]]


def zeros(cima, baixo=1):
    """Fração com dois zeros riscados em cima e no 100 de baixo."""
    return fr(f'{cima}{risca("00")}', f'{baixo}{risca("00")}')


# ================ 1. imposto por faixa ================
def quadro_imposto(linhas, nomes=('Preço do produto (R)', 'Imposto devido (I)'), tam=15):
    celula = 'border:1.5px solid #555;padding:0 14px'
    corpo = ''.join(f'<tr><td style="{celula}">{a}</td><td style="{celula}">{b}</td></tr>' for a, b in [nomes] + linhas)
    return f'<table style="margin:5px auto;border-collapse:collapse;font-size:{tam}px;line-height:1.3">{corpo}</table>'


def mini_imposto(ox, oy, letra):
    """Os 5 gráficos da prova. x: 0, 5, 10 e 15 mil; y: 0,05 px por real."""
    ax, base = ox + 48, oy + 112
    px = lambda mil: ax + mil * 9.3
    py = lambda reais: base - reais * 0.044
    topo = 2000 if letra in 'AD' else 1000
    partes = [rotulo(ox + 10, oy + 14, f'{letra})', 16), seta(ax - 8, base, ax + 160, base, w=1.2),
              seta(ax, base + 5, ax, oy + 12, w=1.2), rotulo(ax - 10, oy + 14, 'I', 13),
              rotulo(ax + 151, base - 9, 'R', 13), rotulo(ax - 8, base + 15, '0', 12)]
    partes += [rotulo(px(m), base + 17, f'{m} 000', 11) for m in (5, 10, 15)]
    partes += [rotulo(ax - 27, py(v) + 4, t, 12) for v, t in ((500, '500'), (topo, f'{topo // 1000} 000'))]
    partes += [tracejado(ax, py(500), px(5 if letra == 'D' else 10), py(500)),
               tracejado(ax, py(topo), px(10 if letra == 'D' else 15), py(topo)),
               tracejado(px(10), py(500), px(10), base), tracejado(px(15), py(topo), px(15), base)]
    p = lambda mil, reais: (px(mil), round(py(reais), 1))
    if letra == 'D':
        partes += [linha([p(0, 0), p(5, 0)], 2.5), linha([p(5, 500), p(10, 500)], 2.5), linha([p(10, 2000), p(15, 2000)], 2.5)]
        partes += [bola(*p(*q), r=3) for q in ((0, 0), (5, 0), (10, 500), (15, 2000))]
        partes += [bola(*p(*q), cor='#fffdf6', r=3.5) for q in ((5, 500), (10, 2000))]
        return ''.join(partes)
    pontos = {'A': [(0, 0), (5, 0), (10, 500), (15, 2000)], 'B': [(0, 0), (5, 0), (10, 500), (15, 1000)],
              'C': [(0, 0), (10, 500), (15, 1000)], 'E': [(5, 0), (10, 500), (15, 1000)]}[letra]
    partes += [linha([p(*q) for q in pontos], 2.5)] + [bola(*p(*q), r=3) for q in pontos]
    return ''.join(partes)


imposto_q = ('a questão',
             texto('O quadro representa a relação entre o preço de um produto (<i>R</i>) e seu respectivo imposto devido (<i>I</i>).')
             + quadro_imposto([('R ≤ 5 000', 'isento'), ('5 000 &lt; R ≤ 10 000', '10% de (R − 5 000)'),
                               ('10 000 &lt; R ≤ 15 000', '500 + 30% de (R − 10 000)')], tam=14)
             + texto('O gráfico que melhor representa essa relação é', extra='margin-bottom:6px')
             + tela('0 0 636 272', 600, mini_imposto(0, 0, 'A'), mini_imposto(212, 0, 'B'), mini_imposto(424, 0, 'C'),
                    mini_imposto(105, 136, 'D'), mini_imposto(317, 136, 'E')))

EX_TABELA = quadro_imposto([('R ≤ 2 000', 'isento'), ('2 000 &lt; R ≤ 4 000', '40% de (R − 2 000)'),
                            ('4 000 &lt; R ≤ 6 000', '800 + 10% de (R − 4 000)')], tam=20)


def grafico_imposto(pontos):
    """Gráfico do exemplo: pontos (preço, imposto) já calculados."""
    px = lambda r: 62 + r * 0.05
    py = lambda i: 150 - i * 0.12
    p = [(px(r), round(py(i), 1)) for r, i in pontos]
    partes = [seta(50, 150, 385, 150, w=1.5), seta(62, 158, 62, 12, w=1.5), rotulo(82, 18, 'I', 15),
              rotulo(382, 140, 'R', 15), rotulo(52, 168, '0', 13)]
    partes += [rotulo(px(r), 170, f'{r // 1000} 000', 13) for r in (2000, 4000, 6000)]
    for r, i in pontos:
        if i:
            partes += [tracejado(62, py(i), px(r), py(i)), tracejado(px(r), py(i), px(r), 150),
                       rotulo(34, py(i) + 4, f'{i:,}'.replace(',', ' '), 13)]
    return desenho(178, *partes, linha(p), *[bola(*q) for q in p], largura=400)


imposto = [
    imposto_q,
    ('o desenho', desenho(
        120, traco(15, 62, 375, 62, w=3), *[traco(x, 52, x, 72) for x in (15, 135, 255, 375)],
        rotulo(75, 40, 'não paga', 17), rotulo(195, 40, 'uma regra', 17), rotulo(315, 40, 'outra regra', 17),
        rotulo(18, 92, '0', 15), rotulo(135, 92, '5 000', 15), rotulo(255, 92, '10 000', 15), rotulo(358, 92, '15 000', 15),
        rotulo(195, 114, 'preço em reais', 15), largura=480)
     + '<b>R</b>: o preço do produto<br><b>I</b>: o imposto que se paga por ele<br>'
       'o preço está cortado em 3 <b>faixas</b> (pedaços)<br>quer: o desenho de <b>I</b> para cada <b>R</b>'),
    ('o que é I(R)', 'a prova costuma escrever <b>f(x)</b>: uma <b>função</b>, uma máquina<br>entra um número, sai outro'
     + grande('I(R)')
     + 'em f(x), o <b>f</b> é de <b>f</b>unção e o <b>x</b> é o que entra<br>'
       'f vira <b>I</b>, de <b>i</b>mposto<br>x vira <b>R</b>, o preço, a letra que o quadro usa<br>'
       'lê "I de R": o <b>imposto</b> de quem custa R'),
    ('outro imposto, para aprender', 'a conta do seu fica com você. Este é <b>parecido</b>:' + EX_TABELA
     + '<b>≤</b> é "menor ou igual"; <b>&lt;</b> é "menor"<br>'
       '<b>40%</b> é <b>40 de cada 100</b>; <b>isento</b> é não pagar'),
    ('a frase vira função', '<div style="font-size:17px;white-space:nowrap">' + frases([('isento', 'I(R) = 0'),
                                    ('40% de (R − 2 000)', f'I(R) = {fr(40, 100)} × (R − 2 000)'),
                                    ('800 + 10% de (R − 4 000)', f'I(R) = 800 + {fr(10, 100)} × (R − 4 000)')]) + '</div>'
     + '<b>de</b> vira <b>×</b>; o preço R escolhe a regra'),
    ('o que é um ponto', grafico_imposto([(3000, 400)])
     + 'para o lado: o <b>preço</b>. Para cima: o <b>imposto</b><br>'
       'a bolinha diz: preço 3 000 paga <b>400</b><br>vamos ver de onde sai esse 400'),
    ('primeira faixa', 'até 2 000 é isento: o imposto é <b>zero</b>' + grafico_imposto([(0, 0), (2000, 0)])
     + 'zero é no chão: a linha fica <b>deitada</b>'),
    ('antes: cortar dois zeros', 'as contas vão ser divididas por 100<br>teste que você sabe: 200 ÷ 100 = <b>2</b>, pois 2 × 100 = 200'
     + contas(('cortando 00', [('resultado', zeros(2)), ('resultado', '<b>2</b>')]))
     + 'riscar 00 em cima e 00 embaixo é dividir os dois por 100<br>o resultado não muda'),
    ('segunda faixa: preço 3 000', 'o 3 000 está entre 2 000 e 4 000: regra do 40%'
     + contas(('o que passa', [('R − 2 000', '3 000 − 2 000 = 1 000')]),
              ('40% disso', [('I(3 000)', f"{fr(40, 100)} × 1 000"), ('I(3 000)', fr('40 × 1 000', 100)),
                             ('I(3 000)', zeros(400)), ('I(3 000)', '<b>400</b>')]))
     + 'em cima: 40 × 1 000 = 40 000'),
    ('o fim da segunda faixa: 4 000', contas(('o que passa', [('R − 2 000', '4 000 − 2 000 = 2 000')]),
                                              ('40% disso', [('I(4 000)', fr('40 × 2 000', 100)),
                                                             ('I(4 000)', zeros(800)), ('I(4 000)', '<b>800</b>')]))
     + '40 × 2 000 = 80 000<br>de 3 000 para 4 000: 800 − 400 = subiu <b>400</b>'),
    ('terceira faixa: preço 5 000', 'o 800 é o que já se pagava em 4 000'
     + contas(('o que passa', [('R − 4 000', '5 000 − 4 000 = 1 000')]),
              ('800 + 10%', [('I(5 000)', f"800 + {fr('10 × 1 000', 100)}"), ('I(5 000)', f'800 + {zeros(100)}'),
                             ('I(5 000)', '800 + 100 = <b>900</b>')]))
     + 'em cima: 10 × 1 000 = 10 000'),
    ('o fim: preço 6 000', contas(('o que passa', [('R − 4 000', '6 000 − 4 000 = 2 000')]),
                                  ('800 + 10%', [('I(6 000)', f"800 + {fr('10 × 2 000', 100)}"), ('I(6 000)', f'800 + {zeros(200)}'),
                                                 ('I(6 000)', '800 + 200 = <b>1 000</b>')]))
     + '10 × 2 000 = 20 000<br>de 5 000 para 6 000: 1 000 − 900 = sobe só <b>100</b>'),
    ('juntando os pontos', grafico_imposto([(0, 0), (2000, 0), (4000, 800), (6000, 1000)])
     + 'deitada, depois <b>muito em pé</b>, depois <b>pouco em pé</b><br>'
       'porcentagem maior: a linha fica mais em pé<br>sem pulo: em 4 000 as duas regras dão 800'),
    ('agora o seu', quadro_imposto([('R ≤ 5 000', 'isento'), ('5 000 &lt; R ≤ 10 000', '10% de (R − 5 000)'),
                                    ('10 000 &lt; R ≤ 15 000', '500 + 30% de (R − 10 000)')], tam=20)
     + '<b>1.</b> escreva o I(R) das 3 faixas<br><b>2.</b> ache I(5 000), I(10 000) e I(15 000)<br>'
       '<b>3.</b> qual faixa fica mais em pé?<br>marque o gráfico antes de seguir'),
    ('só depois de tentar', contas(
        ('5 000: isento', [('I(5 000)', '<b>0</b>')]),
        ('o que passa', [('R − 5 000', '10 000 − 5 000 = 5 000')]),
        ('10% disso', [('I(10 000)', fr('10 × 5 000', 100)), ('I(10 000)', zeros(500)), ('I(10 000)', '<b>500</b>')]))
     + '10 × 5 000 = 50 000'),
    ('o resto da conta', contas(
        ('o que passa', [('R − 10 000', '15 000 − 10 000 = 5 000')]),
        ('500 = I(10 000)', [('I(15 000)', f"500 + {fr('30 × 5 000', 100)}"), ('I(15 000)', f"500 + {zeros('1 500')}"),
                       ('I(15 000)', '500 + 1 500 = <b>2 000</b>')]))
     + '30 × 5 000 = 150 000<br>chão, sobe até 500, sobe mais forte até 2 000<br>linha sem pulo, não degrau: <b>alternativa A</b>'),
]
gravar('mat-fun-q9', 'Imposto por faixa: o gráfico, no papel', sem_quebra(imposto),
       [('A questão', 2), ('A frase vira função', 3), ('O desenho', 2), ('Segunda faixa', 3), ('Terceira faixa', 2),
        ('O gráfico', 1), ('Sua vez', 1), ('Conferir', 2)])


# ================ 2. teatro ================
def mini_teatro(ox, oy, letra):
    """Os 5 gráficos da prova. x: desconto de 0 a 23; y: arrecadação."""
    ax, base = ox + 45, oy + 106
    px = lambda d: ax + d * 6.5
    py = lambda v: round(base - v * 0.0125, 1)
    partes = [rotulo(ox + 11, oy + 14, f'{letra})', 16), rotulo(ax + 50, oy + 13, 'Arrecadação', 12),
              seta(ax - 5, base, ax + 158, base, w=1.2), seta(ax, base + 4, ax, oy + 6, w=1.2),
              rotulo(px(0), base + 16, '0', 11), rotulo(px(10), base + 16, '10', 11),
              rotulo(px(20), base + 16, '20', 11), rotulo(ax + 75, base + 29, 'Desconto', 12)]
    for v in (2000, 4000, 6000):
        partes += [rotulo(ax - 26, py(v) + 4, f'{v // 1000} 000', 11), traco(ax - 3, py(v), ax + 3, py(v), w=1)]
    arco = lambda d: (20 - d) * (200 + 40 * d)
    sobe = lambda d: 4000 + 82.5 * d
    if letra in 'AB':
        valor = sobe
    elif letra == 'C':
        valor = lambda d: 4000 - 16 * d
    else:
        valor = arco
    if letra in 'ACD':
        partes.append(linha([(px(d), py(valor(d))) for d in range(21)], 2))
    else:
        partes += [bola(px(d), py(valor(d)), '#888', 2.3) for d in range(21)]
    return ''.join(partes)


teatro_q = ('a questão',
            texto('O administrador de um teatro percebeu que, com o ingresso do evento a R$ 20,00, um show conseguia atrair '
                  '200 pessoas e que, a cada R$ 1,00 de redução no preço do ingresso, o número de pessoas aumentava em 40. '
                  'Ele sabe que os donos do teatro só admitem trabalhar com valores inteiros para os ingressos, pela '
                  'dificuldade de disponibilizar troco, e pretende convencê-los a diminuir o preço do ingresso. Assim, '
                  'apresentará um gráfico da arrecadação em função do valor do desconto no preço atual do ingresso.<br>'
                  'O gráfico que mais se assemelha ao que deve ser elaborado pelo administrador é', 15, 'margin-bottom:8px')
            + tela('0 0 630 282', 575, mini_teatro(0, 0, 'A'), mini_teatro(212, 0, 'B'), mini_teatro(424, 0, 'C'),
                   mini_teatro(105, 138, 'D'), mini_teatro(317, 138, 'E')))


def barco(d):
    return (10 - d) * (200 + 10 * d)


def caixa(x, y, w, h, cor):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" style="fill:{cor}" stroke="#333" stroke-width="2.5"/>'


def pontos_barco(ate):
    """Arrecadação do passeio, desconto de 0 até `ate`; o valor fica acima da bolinha."""
    partes = [traco(8, 170, 386, 170, w=2)]
    for d in range(11):
        x = 27 + 34 * d
        partes.append(rotulo(x, 188, d, 13))
        if d <= ate:
            y = round(165 - barco(d) * 0.068, 1)
            partes += [bola(x, y, AMARELO, 5), rotulo(x, y - 10, barco(d), 11)]
    return desenho(210, *partes, rotulo(195, 207, 'desconto em reais', 14), largura=500)


DOIS_JEITOS = desenho(
    140,
    traco(15, 105, 175, 105, w=2), linha([(25, 30), (165, 85)]),
    traco(215, 105, 375, 105, w=2), *[bola(225 + 32 * i, 30 + 13.7 * i, AMARELO, 5) for i in range(5)],
    rotulo(95, 128, 'linha', 17), rotulo(295, 128, 'bolinhas', 17), largura=470)

teatro = [
    teatro_q,
    ('o desenho', desenho(
        125, caixa(15, 12, 165, 55, AZUL), caixa(210, 12, 165, 55, AMARELO),
        rotulo(97, 46, 'preço cai', 18), rotulo(292, 46, 'pessoas sobem', 18),
        seta(97, 76, 97, 112), seta(292, 112, 292, 76), largura=440)
     + '<b>desconto</b>: quantos reais saem do preço<br>'
       '<b>arrecadação</b>: o dinheiro todo que entra<br>(preço de 1 ingresso × número de pessoas)<br>'
       'quer: o desenho da arrecadação para cada desconto'),
    ('o que é A(d)', 'a prova costuma escrever <b>f(x)</b>: uma <b>função</b>, uma máquina<br>entra um número, sai outro'
     + grande('A(d)')
     + 'em f(x), o <b>f</b> é de <b>f</b>unção e o <b>x</b> é o que entra<br>'
       'f vira <b>A</b>, de <b>a</b>rrecadação<br>x vira <b>d</b>, de <b>d</b>esconto<br>'
       'lê "A de d": o <b>dinheiro que entra</b> com desconto d'),
    ('outro caso, para aprender', 'a conta do seu fica com você. Este é <b>parecido</b>: um passeio de barco<br><br>'
     'o passeio custa <b>R$ 10</b> e vão <b>200 pessoas</b><br>'
     'a cada R$ 1 de desconto, vêm <b>10 pessoas a mais</b><br>o preço é sempre um número <b>inteiro</b>'),
    ('a frase vira função', frases([('custa 10, tira o desconto', 'preço: 10 − d'),
                                    ('200, e 10 a mais por real', 'pessoas: 200 + 10d'),
                                    ('dinheiro que entra', 'preço × pessoas'),
                                    ('preço inteiro', 'd = 0, 1, 2...')])
     + grande('A(d) = (10 − d) × (200 + 10d)')
     + '<b>10d</b> é 10 vezes d: com d = 3 são 30 pessoas a mais'),
    ('sem desconto', '<b>A(0)</b>: troque d por <b>0</b>'
     + contas(('d = 0', [('A(0)', '(10 − 0) × (200 + 10 × 0)'), ('A(0)', '10 × 200'), ('A(0)', '<b>2 000 reais</b>')]))),
    ('um real de desconto', 'troque d por <b>1</b>'
     + contas(('d = 1', [('A(1)', '(10 − 1) × (200 + 10 × 1)'), ('A(1)', '9 × 210'), ('A(1)', '1 800 + 90'),
                         ('A(1)', '<b>1 890</b>')]))
     + '9 × 200 = 1 800 e 9 × 10 = 90'),
    ('dois e três de desconto', contas(
        ('d = 2', [('A(2)', '(10 − 2) × (200 + 10 × 2)'), ('A(2)', '8 × 220'), ('A(2)', '1 600 + 160 = <b>1 760</b>')]),
        ('d = 3', [('A(3)', '(10 − 3) × (200 + 10 × 3)'), ('A(3)', '7 × 230'), ('A(3)', '1 400 + 210 = <b>1 610</b>')]))
     + '8 × 220 é 8 × 200 mais 8 × 20<br>7 × 230 é 7 × 200 mais 7 × 30'),
    ('é uma reta?', 'veja quanto cai de um desconto para o outro'
     + contas(('de 0 para 1', [('queda', '2 000 − 1 890 = 110')]),
              ('de 1 para 2', [('queda', '1 890 − 1 760 = 130')]),
              ('de 2 para 3', [('queda', '1 760 − 1 610 = 150')]))
     + '<b>reta</b>: o passo é sempre <b>igual</b><br>aqui o passo muda: o desenho <b>entorta</b> (curva)'),
    ('linha ou bolinhas?', DOIS_JEITOS
     + '<b>linha</b>: vale qualquer número, como 1,50<br><b>bolinhas</b>: só vale 0, 1, 2, 3...<br>'
       'no barco o preço é inteiro: o desconto também'),
    ('os outros descontos', 'a mesma troca, de 4 até 10: preço × pessoas'
     + contas(('A(d)', [(f'A({d})', f'{10 - d} × {200 + 10 * d} = <b>{barco(d)}</b>') for d in range(4, 11)]))
     + 'com d = 10 o preço é 0: entra <b>zero</b>'),
    ('o desenho do barco', pontos_barco(10)
     + 'em cima de cada bolinha: o A(d), em reais<br>bolinhas, numa <b>curva</b>'),
    ('agora o seu', 'preço <b>R$ 20</b>, <b>200</b> pessoas<br>a cada R$ 1 de desconto, <b>40</b> pessoas a mais<br><br>'
     '<b>1.</b> escreva o A(d)<br><b>2.</b> ache A(0), A(1) e A(2)<br><b>3.</b> sobe ou desce? Os passos são iguais?<br>'
     '<b>4.</b> ache A(20)<br><b>5.</b> linha ou bolinhas?<br><br>marque o gráfico antes de seguir'),
    ('só depois de tentar', contas(
        ('função', [('A(d)', '(20 − d) × (200 + 40d)')]),
        ('d = 0', [('A(0)', '20 × 200 = 4 000')]),
        ('d = 1', [('A(1)', '19 × 240'), ('A(1)', '4 800 − 240 = 4 560')]),
        ('d = 2', [('A(2)', '18 × 280'), ('A(2)', '5 600 − 560 = 5 040')]))
     + '19 × 240 é 20 × 240 menos 1 × 240<br>18 × 280 é 20 × 280 menos 2 × 280'),
    ('o resto da conta', contas(
        ('passos', [('sobe', '4 560 − 4 000 = 560'), ('sobe', '5 040 − 4 560 = 480')]),
        ('d = 20', [('A(20)', '(20 − 20) × (200 + 40 × 20)'), ('A(20)', '0 × 1 000 = <b>0</b>')]))
     + 'os passos mudam: é curva<br>sobe, entorta e desce até zero<br>preço inteiro: bolinhas<br><b>alternativa E</b>'),
]
gravar('mat-fun-q10', 'Teatro: o gráfico da arrecadação, no papel', sem_quebra(teatro),
       [('A questão', 2), ('A frase vira função', 3), ('A máquina', 3), ('Que forma é', 2), ('O gráfico do barco', 2),
        ('Sua vez', 1), ('Conferir', 2)])


# ================ 3. histograma ================
def barras(ys, inicio, valores, marcadas=0, numeros=False, largura=400, nomex='', escala=6):
    """Histograma: barras encostadas, preço embaixo, quantidade à esquerda."""
    base = 14 + max(ys) * escala
    partes = []
    for v in ys:
        y = base - v * escala
        partes.append(rotulo(18, y + 5, v, 13))
        if v:
            partes.append(tracejado(36, y, 380, y))
    partes += [seta(36, base, 390, base, w=1.5), seta(36, base, 36, 4, w=1.5)]
    w = 320 / len(valores)
    for i, v in enumerate(valores):
        x = round(48 + w * i, 1)
        partes.append(caixa(x, base - v * escala, round(w, 1), v * escala, AMARELO if i < marcadas else '#c4c4c4'))
        if numeros:
            partes.append(rotulo(x + w / 2, base - 7, v, 16))
    partes += [rotulo(round(48 + w * i, 1), base + 17, inicio + 100 * i, 12) for i in range(len(valores) + 1)]
    if nomex:
        partes.append(rotulo(210, base + 35, nomex, 13))
    return tela(f'0 0 400 {base + (40 if nomex else 22)}', largura, *partes)


VALORES = [5, 10, 5, 15, 20, 15, 15, 10, 5, 5]


def grafico_prova(largura):
    return (texto('<b>Distribuição dos preços</b><br>(para cima: número de imóveis)', 13)
            + barras([0, 5, 10, 15, 20], 300, VALORES, largura=largura, nomex='Preço (em mil reais)'))


apto_q = ('a questão',
          texto('Um casal está planejando comprar um apartamento de dois quartos num bairro de uma cidade e consultou a '
                'página de uma corretora de imóveis, encontrando 105 apartamentos de dois quartos à venda no bairro '
                'desejado. Eles usaram um aplicativo da corretora para gerar a distribuição dos preços do conjunto de '
                'imóveis selecionados.<br>O gráfico ilustra a distribuição de frequências dos preços de venda dos '
                'apartamentos dessa lista (em mil reais), no qual as faixas de preço são dadas por ]300, 400], ]400, 500], '
                ']500, 600], ]600, 700], ]700, 800], ]800, 900], ]900, 1 000], ]1 000, 1 100], ]1 100, 1 200] e '
                ']1 200, 1 300].<br>A mesma corretora anuncia que cerca de 50% dos apartamentos de dois quartos nesse '
                'bairro, publicados em sua página, têm preço de venda inferior a 550 mil reais. No entanto, o casal achou '
                'que essa última informação não era compatível com o gráfico obtido.', 14, 'text-align:left')
          + '<div style="display:flex;gap:14px;align-items:center;margin-top:4px">'
            '<div style="width:320px">' + grafico_prova(300) + '</div>'
          + texto('Com base no gráfico obtido, o menor preço, <i>p</i> (em mil reais), para o qual pelo menos 50% dos '
                  'apartamentos apresenta preço inferior a <i>p</i> é<br><br>A) 600.<br>B) 700.<br>C) 800.<br>D) 900.<br>'
                  'E) 1 000.', 15, 'text-align:left;flex:1')
          + '</div>')

EX = [12, 16, 8, 9, 6]


def loja(marcadas=0):
    return barras([0, 5, 10, 15], 100, EX, marcadas=marcadas, numeros=True, largura=390, nomex='preço em reais',
                  escala=7)


apto = [
    apto_q,
    ('o desenho', desenho(
        170, traco(60, 135, 330, 135, w=2.5), caixa(130, 35, 130, 100, '#c4c4c4'),
        rotulo(195, 92, 'imóveis', 19), seta(105, 135, 105, 35), rotulo(52, 90, 'quantos', 16),
        rotulo(130, 156, '300', 15), rotulo(260, 156, '400', 15), largura=420)
     + 'cada barra junta os imóveis de uma <b>faixa</b> de preço<br>'
       'mais alta = <b>mais imóveis</b> (isso é a <b>frequência</b>)<br>'
       '<b>]300, 400]</b>: acima de 300, até 400<br>quer: o preço <b>p</b> que deixa metade abaixo dele'),
    ('outra loja, para aprender', 'o seu fica com você. Este é <b>parecido</b>: <b>51</b> bicicletas' + loja()
     + 'o número na barra diz quantas bicicletas há ali<br>'
       'quer o <b>menor</b> preço com <b>pelo menos 50%</b> abaixo dele'),
    ('quantas são a metade', '<b>50%</b> é 50 de cada 100: é a <b>metade</b><br>metade é dividir por 2'
     + contas(('51 é 50 + 1', [(fr(50, 2), '25'), (fr(1, 2), '0,5')]),
              ('metade', [('M', '25 + 0,5'), ('M', '<b>25,5</b>')]))
     + 'não existe meia bicicleta: precisa de <b>26</b>'),
    ('juntar pela esquerda', 'os mais baratos ficam à esquerda' + loja(1)
     + 'até 200 reais: <b>12</b> bicicletas<br>12 é menos que 26: ainda não chegou'),
    ('mais uma barra', loja(2) + contas(('até 300', [('soma', '12 + 16'), ('soma', '<b>28</b>')]))
     + '28 passou de 26: <b>chegou</b>'),
    ('qual número é p', loja(2) + 'p é um <b>preço</b>: leia embaixo<br>'
     'é onde <b>termina</b> a última barra pintada: <b>p = 300</b><br>28 é quantidade, não é a resposta'),
    ('por que o menor', contas(('até 200', [('soma', '12 (pouco)')]),
                               ('até 300', [('soma', '28 (serve)')]),
                               ('até 400', [('soma', '28 + 8 = 36 (serve)')]))
     + '300 e 400 servem<br>a pergunta pede o <b>menor</b>: <b>300</b>'),
    ('agora o seu', grafico_prova(380)
     + '<b>1.</b> quanto é metade de 105?<br><b>2.</b> some as barras da esquerda, uma a uma<br>'
       '<b>3.</b> pare quando chegar: que preço está ali?'),
    ('só depois de tentar', contas(
        ('metade de 105', [('M', f'{fr(100, 2)} + {fr(5, 2)} = 50 + 2,5 = 52,5')]),
        ('até 400', [('soma', '5')]), ('até 500', [('soma', '5 + 10 = 15')]), ('até 600', [('soma', '15 + 5 = 20')]),
        ('até 700', [('soma', '20 + 15 = 35')]), ('até 800', [('soma', '35 + 20 = <b>55</b>')]))
     + 'precisa de 53: 55 chegou, em <b>p = 800</b><br><b>alternativa C</b>'),
]
gravar('mat-est-q', 'Preço dos apartamentos: a metade, no papel', apto,
       [('A questão', 2), ('Outra loja', 2), ('Juntar as barras', 2), ('O preço p', 2),
        ('Sua vez', 1), ('Conferir', 1)])
