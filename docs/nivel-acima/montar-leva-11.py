# Leva 11 de aulas em blocos: folha de pagamento, campanha, potências de fi, lucro na venda e bônus por faltas.
# Receita: docs/nivel-acima/padrao-aprovado.md. Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-11.py
import json
from pathlib import Path

# só as funções de montar-leva-2.py, sem regravar as aulas dele
_leva2 = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_leva2.split('# ================ 1. cubo')[0])

LOTE = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-11.json').read_text())}
CINZA_CLARO = '#e4e4e4'


def abre(nome):
    q = LOTE[nome]
    return questao(q['enunciado'], [q[letra] for letra in 'ABCDE'])


def tabela(larguras, linhas, alt=30, tam=16):
    partes, y = [], 4
    for linha_ in linhas:
        x = (390 - sum(larguras)) / 2
        for w, s in zip(larguras, linha_):
            partes += [quadro(x, y, w, alt), rotulo(x + w / 2, y + alt / 2 + 6, s, tam)]
            x += w
        y += alt
    return desenho(y + 4, *partes)


# ================ 1. folha de pagamento ================
folha = [
    abre('cmwz9c4wz000dnmvi7xebrbe5'),
    ('o que o enunciado dá',
     tabela([100, 80, 100, 80], [['grupo', 'pessoas', 'salário de cada', 'aumento'],
                                  ['operários', '50', 'R$ 4 000', '12%'],
                                  ['supervisores', '30', 'R$ 10 000', 'x%']], tam=14)
     + '<b>12%</b> quer dizer 12 de cada 100<br><b>x</b>: o número do aumento dos supervisores, ainda não se sabe<br>'
       'limites: salário médio até <b>R$ 7 500</b> e folha até <b>R$ 720 000</b><br>'
       'quer: o <b>maior x inteiro</b> (sem vírgula) que respeita os dois'),
    ('a equação da folha', '<b>folha</b>: todos os salários do mês somados'
     + eq(('F', 'folha nova'), '=', ('OP', 'o que vai para operários'), '+', ('SUP', 'o que vai para supervisores'))
     + 'primeiro o OP, depois o SUP'),
    ('o salário novo do operário', contas(
        ('1 de cada 100', [('1% de 4 000', fr('4 000', 100)), ('1% de 4 000', '40')]),
        ('o aumento', [('12% de 4 000', '12 × 40'), ('12% de 4 000', '<b>480</b>')]),
        ('salário novo', [('S', '4 000 + 480'), ('S', '<b>4 480</b>')]))),
    ('os 50 operários', eq(('OP', 'todos os operários'), '=', ('50', 'pessoas'), '×', ('4 480', 'cada um'))
     + contas(('em duas partes', [('50 × 4 000', '200 000'), ('50 × 480', '24 000')]),
              ('somando', [('OP', '200 000 + 24 000'), ('OP', '<b>224 000</b>')]))),
    ('supervisores antes do aumento', eq(('SA', 'supervisores antes'), '=', ('30', 'pessoas'), '×', ('10 000', 'cada um'))
     + eq(('SA', 'supervisores antes'), '=', ('300 000', 'reais'))
     + 'o aumento de <b>x%</b> cai em cima desses 300 000'),
    ('testando aumentos', 'exemplos, para ver o que o x faz'
     + contas(('1% de cada 100', [('1% de 300 000', fr('300 000', 100)), ('1% de 300 000', '<b>3 000</b>')]),
              ('aumento de 2%', [('2% de 300 000', '2 × 3 000 = 6 000')]),
              ('aumento de 3%', [('3% de 300 000', '3 × 3 000 = 9 000')]),
              ('aumento de x%', [('x% de 300 000', '<b>3 000 × x</b>')]))
     + 'o sinal <b>×</b> é vezes; <b>x</b> é a letra'),
    ('a folha com x', eq(('SUP', 'supervisores depois'), '=', ('300 000', 'o que já era'), '+', ('3 000 × x', 'o aumento'))
     + contas(('folha', [('F', 'OP + SUP'), ('F', '224 000 + 300 000 + 3 000 × x'), ('F', '<b>524 000 + 3 000 × x</b>')]))),
    ('o limite da média', '<b>médio</b>: a folha repartida entre 50 + 30 = 80 pessoas; <b>≤</b>: "menor ou igual"'
     + eq((fr('F', 80), 'salário médio'), '≤', ('7 500', 'o limite'))
     + eq((f'{fr("F", risca(80))} × {risca(80)}', '× 80, para o F ficar só'), '≤', ('7 500 × 80', '× 80 aqui também'))
     + '7 500 = 75 × 100 e 80 = 8 × 10<br>75 × 8 = 600 e 100 × 10 = 1 000: <b>F ≤ 600 × 1 000 = 600 000</b>'),
    ('qual limite aperta', eq(('F', 'pela média'), '≤', ('600 000', 'do quadro anterior'))
     + eq(('F', 'pelo total'), '≤', ('720 000', 'do enunciado'))
     + desenho(80, seta(20, 40, 375, 40), quadro(20, 30, 200, 20, cor=AMARELO), traco(220, 20, 220, 60), traco(310, 20, 310, 60),
               rotulo(220, 76, '600 000'), rotulo(310, 76, '720 000'), rotulo(120, 20, 'cabe nos dois'))
     + 'quem fica até 600 000 já fica abaixo de 720 000:<br>basta cuidar do <b>600 000</b>'),
    ('montando a conta do x', eq(('524 000 + 3 000 × x', 'F, a folha'), '≤', ('600 000', 'o limite'))
     + '− 524 000 nos dois lados, para tirar o que não tem x'
     + eq((f'{risca("524 000")} + 3 000 × x − {risca("524 000")}', 'lado de cá'), '≤', ('600 000 − 524 000', 'lado de lá'))
     + eq(('3 000 × x', 'o aumento'), '≤', ('76 000', 'o que ainda cabe'))),
    ('deixando o x sozinho', '÷ 3 000 nos dois lados, porque o x está vezes 3 000'
     + eq((fr(f'{risca("3 000")} × x', risca('3 000')), 'lado de cá'), '≤', (fr('76 000', '3 000'), 'lado de lá'))
     + eq(('x', 'aumento'), '≤', (fr('76 000 ÷ 1 000', '3 000 ÷ 1 000'), 'os dois ÷ 1 000'), '=', (fr(76, 3), 'menor'))
     + f'3 × 25 = 75, sobra 1: {fr(76, 3)} são 25 e um terço<br>um terço é 0,33..., então <b>x ≤ 25,33...</b>'),
    ('a resposta', 'o maior inteiro que não passa de 25,33 é <b>25</b>'
     + contas(('com 25', [('F', '524 000 + 3 000 × 25'), ('F', '524 000 + 75 000 = 599 000 ✓')]),
              ('com 26', [('F', '524 000 + 3 000 × 26'), ('F', '524 000 + 78 000 = 602 000 ✗')]))
     + '602 000 passa de 600 000<br><b>x = 25%: alternativa D</b>'),
]
BLOCOS_FOLHA = [('O que a questão dá', 3), ('Os operários', 2), ('Os supervisores', 3), ('Os dois limites', 2), ('Achar o x', 2),
                ('A resposta', 1)]



# ================ 2. campanha ================
def funil(y, a, b, c):
    return (quadro(10, y, 110, 34) + rotulo(65, y + 23, a, 15) + seta(124, y + 17, 146, y + 17)
            + quadro(150, y, 100, 34) + rotulo(200, y + 23, b, 15) + seta(254, y + 17, 276, y + 17)
            + quadro(280, y, 100, 34, cor=AMARELO) + rotulo(330, y + 23, c, 15))


campanha = [
    abre('cmwz9ebf9000p12thg3zd8fad'),
    ('o que o enunciado dá',
     tabela([130, 100, 100], [['', 'plataforma A', 'plataforma B'],
                              ['visualizações', '3 000', '1 500'],
                              ['clicaram', '10%', '20%'],
                              ['dos cliques, compraram', '3%', '4%'],
                              ['investimento', 'R$ 100', 'R$ 150']], alt=28, tam=13)
     + '<b>10%</b> quer dizer 10 de cada 100<br>depois: o investimento sobe <b>50%</b> nas duas<br>'
       'quer: quanto se investe, em média, <b>por comprador</b>'),
    ('o caminho até a compra', desenho(70, funil(8, 'viram', 'clicaram', 'compraram'), rotulo(195, 66, 'cada passo é um pedaço do anterior', 15))
     + eq(('M', 'reais por comprador'), '=', (fr('INV', 'C'), 'dinheiro das duas, repartido pelos compradores das duas'))
     + '<b>INV</b>: reais investidos nas duas<br><b>C</b>: compradores das duas<br>falta achar o C'),
    ('plataforma A: quem clicou', contas(
        ('1 de cada 100', [('1% de 3 000', fr('3 000', 100)), ('1% de 3 000', '30')]),
        ('os cliques', [('10% de 3 000', '10 × 30'), ('cliques em A', '<b>300</b>')]))),
    ('plataforma A: quem comprou', 'os 3% são <b>dos 300 que clicaram</b>'
     + contas(('1 de cada 100', [('1% de 300', fr(300, 100)), ('1% de 300', '3')]),
              ('as compras', [('3% de 300', '3 × 3'), ('compradores em A', '<b>9</b>')]))),
    ('plataforma B: quem clicou', contas(
        ('1 de cada 100', [('1% de 1 500', fr('1 500', 100)), ('1% de 1 500', '15')]),
        ('os cliques', [('20% de 1 500', '20 × 15'), ('cliques em B', '<b>300</b>')]))),
    ('plataforma B: quem comprou', 'os 4% são dos 300 que clicaram em B'
     + contas(('1 de cada 100', [('1% de 300', fr(300, 100)), ('1% de 300', '3')]),
              ('as compras', [('4% de 300', '4 × 3'), ('compradores em B', '<b>12</b>')]))
     + desenho(110, funil(4, '3 000', '300', '9'), funil(48, '1 500', '300', '12'),
               rotulo(195, 102, 'em cima: plataforma A; embaixo: plataforma B', 14))
     + 'em cada linha: viram, clicaram, compraram'),
    ('o dinheiro novo', '<b>50%</b> é 50 de cada 100, ou seja, a <b>metade</b><br>aumentar 50% é somar a metade'
     + contas(('A', [('metade de 100', f'{fr(100, 2)} = 50'), ('A nova', '100 + 50 = 150')]),
              ('B', [('metade de 150', f'{fr(150, 2)} = 75'), ('B nova', '150 + 75 = 225')]),
              ('as duas', [('INV', '150 + 225 = <b>375</b>')]))),
    ('os compradores novos', '"mesmas proporções": a questão quer dizer que o público cresce junto com o dinheiro<br>'
                             'mais metade de gente vendo, mais metade clicando e comprando'
     + contas(('A', [('metade de 9', f'{fr(9, 2)} = 4,5'), ('A nova', '9 + 4,5 = 13,5')]),
              ('B', [('metade de 12', f'{fr(12, 2)} = 6'), ('B nova', '12 + 6 = 18')]),
              ('as duas', [('C', '13,5 + 18 = <b>31,5</b>')]))
     + '9 são 8 e mais 1: a metade é 4 e meio'),
    ('a conta pedida', eq(('M', 'reais por comprador'), '=', (fr('INV', 'C'), 'dinheiro sobre compradores'))
     + eq(('M', 'reais por comprador'), '=', (fr(375, '31,5'), 'os valores novos'))
     + '× 10 em cima e embaixo, para sumir a vírgula'
     + eq(('M', 'reais por comprador'), '=', (fr('375 × 10', '31,5 × 10'), 'os dois × 10'), '=', (fr('3 750', 315), 'sem vírgula'))),
    ('simplificando', eq((fr('3 750', 315), 'M'), '=', (fr('3 750 ÷ 15', '315 ÷ 15'), 'os dois ÷ 15'), '=', (fr(250, 21), 'menor'))
     + contas(('conferindo o ÷ 15', [('15 × 250', '3 750 ✓'), ('15 × 21', '315 ✓')]))
     + '<b>M</b> é 250 reais repartidos em 21'),
    ('a resposta', contas(('reais inteiros', [('21 × 11', '231'), ('sobra', '250 − 231 = 19')]),
                          ('centavos', [('19 reais', '1 900 centavos'), ('21 × 90', '1 890, quase 1 900')]),
                          ('juntando', [('M', '11 reais e uns 90 centavos')]))
     + eq(('M', 'por comprador'), '≈', ('R$ 11,90', 'alternativa B'))
     + '<b>≈</b> quer dizer "mais ou menos igual"'),
]
BLOCOS_CAMPANHA = [('O que a questão dá', 3), ('Plataforma A', 2), ('Plataforma B', 2), ('Aumentar 50%', 2), ('Por comprador', 3)]


# ================ 3. potências de fi ================
def fila_fib(y, ate, destaque=(), posicao=False):
    partes = []
    for i, v in enumerate([1, 1, 2, 3, 5, 8, 13, 21, 34][:ate]):
        x = 6 + 42 * i
        partes += [quadro(x, y, 40, 34, cor=AMARELO if i + 1 in destaque else None), rotulo(x + 20, y + 23, str(v), 17),
                   rotulo(x + 20, y + 54, 'F' + '₁₂₃₄₅₆₇₈₉'[i], 15)]
        if posicao:
            partes.append(rotulo(x + 20, y + 72, f'{i + 1}º', 15))
    return desenho(y + (82 if posicao else 64), *partes)


F = 'φ'

fi = [
    abre('cmwz9eogj000v12thqu5f04qx'),
    ('os símbolos', f'<b>{F}</b> (lê-se "fi"): o nome de um número<br><b>{F}²</b> é {F} × {F}; <b>{F}ⁿ</b> é {F} multiplicado <b>n</b> vezes<br>'
                    f'o enunciado dá a troca: <b>{F}² = {F} + 1</b><br><br><b>Fibonacci</b>: começa com 1, 1 e cada um é a soma dos dois antes'
     + fila_fib(6, 5, posicao=True) + '<b>F₃</b> é o 3º da fila<br><b>n≥1</b>: n é 1, 2, 3 e assim por diante'),
    ('o que a questão quer', 'escrever a potência deste jeito'
     + eq((f'{F}ⁿ', 'fi, n vezes'), '=', (f'a × {F}', 'a: quantos fi'), '+', ('b', 'número solto'))
     + 'quer: o <b>menor n</b> em que <b>a + b = 34</b><br>e quanto valem <b>a</b> e <b>b</b>'),
    ('n = 2 e n = 3', contas(('n = 2', [(f'{F}²', f'1 × {F} + 1'), ('a e b', '1 e 1')]),
                             ('n = 3', [(f'{F}³', f'{F}² × {F}'), (f'{F}³', f'({F} + 1) × {F}'), (f'{F}³', f'{F}² + {F}'),
                                        (f'{F}³', f'{F} + 1 + {F}'), (f'{F}³', f'<b>2 × {F} + 1</b>')]))
     + f'apareceu {F}²? troque por {F} + 1'),
    ('n = 4', contas(('n = 4', [(f'{F}⁴', f'{F}³ × {F}'), (f'{F}⁴', f'(2 × {F} + 1) × {F}'), (f'{F}⁴', f'2 × {F}² + {F}'),
                                (f'{F}⁴', f'2 × ({F} + 1) + {F}'), (f'{F}⁴', f'2 × {F} + 2 + {F}'), (f'{F}⁴', f'<b>3 × {F} + 2</b>')]))
     + 'a = 3 e b = 2'),
    ('a regra, para qualquer a e b', f'o que fizemos com números, agora com <b>a</b> e <b>b</b>'
     + contas(('um fi a mais', [('novo', f'(a × {F} + b) × {F}'), ('novo', f'a × {F}² + b × {F}'),
                                ('novo', f'a × ({F} + 1) + b × {F}'), ('novo', f'(a + b) × {F} + a')]))
     + 'o <b>a novo</b> é a + b<br>o <b>b novo</b> é o a de antes<br>conferindo: de 2 e 1 saem 2 + 1 = 3 e 2 ✓'),
    ('n = 5 e n = 6', contas(('n = 5', [('a', '3 + 2 = 5'), ('b', '3 (o a de antes)'), ('a + b', '5 + 3 = 8')]),
                             ('n = 6', [('a', '5 + 3 = 8'), ('b', '5 (o a de antes)'), ('a + b', '8 + 5 = 13')]))),
    ('n = 7 e n = 8', contas(('n = 7', [('a', '8 + 5 = 13'), ('b', '8 (o a de antes)'), ('a + b', '13 + 8 = 21')]),
                             ('n = 8', [('a', '13 + 8 = 21'), ('b', '13 (o a de antes)'), ('a + b', '<b>21 + 13 = 34</b>')]))),
    ('tudo numa tabela', f'n = 1: {F} é 1 × {F} + 0'
     + tabela([60] * 5, [['n', 'a', 'b', 'a + b', ''], ['1', '1', '0', '1', ''], ['2', '1', '1', '2', ''], ['3', '2', '1', '3', ''],
                         ['4', '3', '2', '5', ''], ['5', '5', '3', '8', ''], ['6', '8', '5', '13', ''], ['7', '13', '8', '21', ''],
                         ['8', '21', '13', '34', '← 34']], alt=26, tam=15)
     + 'a soma só cresce: antes de n = 8 não dá 34'),
    ('o atalho que a fila mostra', 'a coluna <b>a + b</b> é a fila de Fibonacci'
     + fila_fib(6, 9, destaque=(7, 8, 9))
     + contas(('em n = 8', [('a', 'F₈ = 21'), ('b', 'F₇ = 13'), ('a + b', 'F₉ = 34')]))
     + 'por quê? na fila, F₉ é a soma dos dois antes: 21 + 13 = 34<br>e esses dois são o a e o b'),
    ('a resposta', eq(('n', 'menor n'), '=', ('8', 'primeira soma 34'))
     + eq(('a', 'quantos fi'), '=', ('21', 'F₈'))
     + eq(('b', 'número solto'), '=', ('13', 'F₇'))
     + '<b>alternativa B</b>'),
]
BLOCOS_FI = [('O que a questão dá', 3), ('A regra nasce', 3), ('Subir até 34', 3), ('A resposta', 2)]


# ================ 4. lucro sobre a venda ================
def venda(y, valores=('', ''), pintar=8, ultimo_fora=False):
    partes = []
    for i in range(10):
        cor = AMARELO if i < pintar else None
        if ultimo_fora and i == 9:
            partes.append(quadro(15 + 36 * i, y, 36, 36, tracejado=True))
        else:
            partes.append(quadro(15 + 36 * i, y, 36, 36, cor=cor))
        partes.append(rotulo(33 + 36 * i, y + 24, valores[0] if i < pintar else valores[1], 14))
    return ''.join(partes)


loja = [
    abre('acima-mat-01'),
    ('o que o enunciado dá', 'custo do produto para a loja: <b>R$ 240</b><br>lucro desejado: <b>20% do preço de venda</b><br>'
                             'promoção: <b>10% de desconto</b> sobre o preço de venda<br><br>'
                             '<b>20%</b> quer dizer 20 de cada 100<br>quer: o lucro na promoção, em <b>% do custo</b>'),
    ('a venda inteira', 'o preço de venda cortado em <b>10 pedaços</b>; cada um é 10%'
     + desenho(80, venda(6, ('10%', '10%')), rotulo(159, 66, 'custo: 8 pedaços (80%)'), rotulo(339, 66, 'lucro: 2'))
     + eq(('PV', 'preço de venda'), '=', ('C', 'custo'), '+', ('L', 'lucro'))
     + 'o lucro é 20% <b>da venda</b>: o custo é o resto, 80%'),
    ('quanto vale 1 pedaço', desenho(66, venda(6, ('P', '?')), rotulo(159, 62, '8 pedaços = 240'))
     + '<b>P</b>: reais de 1 pedaço. Que número, 8 vezes, dá 240?'
     + eq(('8 × P', 'o custo'), '=', ('240', 'reais'))
     + '÷ 8 nos dois lados, para o P ficar sozinho'
     + eq(('P', '1 pedaço'), '=', (fr(240, 8), '8 × 30 = 240'), '=', ('30', 'reais'))),
    ('o preço de venda', desenho(48, venda(6, ('30', '30')))
     + eq(('PV', 'preço de venda'), '=', ('10', 'pedaços'), '×', ('30', 'cada um'), '=', ('300', 'reais'))
     + contas(('conferindo', [('L', '2 × 30 = 60'), ('C + L', '240 + 60 = 300 ✓')]))),
    ('o desconto', '10% da venda é <b>1</b> dos 10 pedaços: sai 30'
     + desenho(66, venda(6, ('30', 'sai'), pintar=9, ultimo_fora=True), rotulo(177, 62, 'o que o cliente paga'))
     + eq(('PP', 'preço na promoção'), '=', ('300', 'PV'), '−', ('30', 'desconto'), '=', ('270', 'reais'))),
    ('o lucro na promoção', 'o custo continua o mesmo'
     + eq(('G', 'ganho na promoção'), '=', ('PP', 'o que entra'), '−', ('C', 'o que custou'))
     + eq(('G', 'ganho na promoção'), '=', ('270', 'PP'), '−', ('240', 'custo'), '=', ('30', 'reais'))),
    ('sobre o custo', 'agora a questão compara com o <b>custo</b>, não com a venda'
     + eq((fr('G', 'C'), 'ganho sobre custo'), '=', (fr(30, 240), 'os valores'))
     + eq((fr(30, 240), 'o mesmo'), '=', (fr('30 ÷ 30', '240 ÷ 30'), 'os dois ÷ 30'), '=', (fr(1, 8), '1 de 8 partes'))),
    ('1 de 8, em %', 'em %, o custo inteiro é 100'
     + eq((fr(100, 8), '1 de 8 partes de 100'), '=', ('12,5', 'a conta abaixo'))
     + contas(('inteiros', [('8 × 12', '96'), ('sobra', '100 − 96 = 4')]),
              ('o resto', [(fr(4, 8), f'{fr("4 ÷ 4", "8 ÷ 4")} = {fr(1, 2)} = 0,5')]),
              ('juntando', [(fr(100, 8), '12 + 0,5 = 12,5')]))),
    ('a resposta', eq(('lucro', 'sobre o custo'), '=', ('12,5%', 'alternativa A'))),
]
BLOCOS_LOJA = [('O que a questão dá', 3), ('O preço de venda', 2), ('A promoção', 2), ('Em % do custo', 3)]


# ================ 5. bônus por faltas ================
def barra(y, n, nome):
    return (rotulo(48, y + 20, nome, 15) + ''.join(quadro(100 + 44 * i, y, 44, 28, cor=AMARELO) for i in range(n)))


def barra_lisa(y, w, nome, dentro):
    return rotulo(48, y + 20, nome, 15) + quadro(100, y, w, 28, cor=AMARELO) + rotulo(100 + w / 2, y + 20, dentro, 15)


bonus = [
    abre('acima-mat-02'),
    ('o que o enunciado dá', 'bônus total: <b>R$ 9 900</b>, para 3 funcionários<br>faltas de cada um: <b>1</b>, <b>2</b> e <b>3</b><br>'
                             'partes <b>inversamente proporcionais</b> às faltas<br><br>'
                             'quer: o <b>maior</b> bônus menos o <b>menor</b>'),
    ('o que é "inversamente"', 'quem tem 2 vezes mais faltas leva a <b>metade</b><br>quem tem 3 vezes mais faltas leva a <b>terça parte</b>'
     + desenho(125, barra_lisa(4, 264, '1 falta', '1 inteiro'), barra_lisa(48, 132, '2 faltas', 'metade'),
               barra_lisa(92, 88, '3 faltas', 'um terço'))
     + f'as partes são 1, {fr(1, 2)} e {fr(1, 3)}'),
    ('cortar em pedaços iguais', 'corte o inteiro em <b>6</b>: o 6 se reparte em 2 e em 3 sem sobrar'
     + desenho(125, barra(4, 6, '1 falta'), barra(48, 3, '2 faltas'), barra(92, 2, '3 faltas'))
     + contas(('em pedaços', [('1 falta', '6 pedaços'), ('2 faltas', f'{fr(6, 2)} = 3 pedaços'),
                              ('3 faltas', f'{fr(6, 3)} = 2 pedaços')]))),
    ('contando os pedaços', desenho(60, ''.join(quadro(30 + 30 * i, 6, 30, 30, cor=AMARELO if i < 6 else (CINZA_CLARO if i < 9 else None))
                                                for i in range(11)),
                                    rotulo(120, 56, '6'), rotulo(255, 56, '3'), rotulo(330, 56, '2'))
     + 'o bônus inteiro vira estes pedaços'
     + eq(('S', 'total de pedaços'), '=', ('6 + 3 + 2', 'dos três'), '=', ('11', 'pedaços'))),
    ('quanto vale 1 pedaço', '<b>U</b>: reais de 1 pedaço. Os 11 pedaços são o bônus todo'
     + eq(('11 × U', 'os pedaços'), '=', ('9 900', 'o bônus'))
     + '÷ 11 nos dois lados, para o U ficar sozinho'
     + eq((fr(f'{risca(11)} × U', risca(11)), 'lado de cá'), '=', (fr('9 900', 11), 'lado de lá'))
     + 'quantas vezes o 11 cabe em 9 900? 11 × 900 = 9 900<br>então <b>U = 900</b>'),
    ('cada bônus (B)', contas(('1 falta (maior)', [('B₁', '6 × 900 = 5 400')]),
                          ('2 faltas', [('B₂', '3 × 900 = 2 700')]),
                          ('3 faltas (menor)', [('B₃', '2 × 900 = 1 800')]),
                          ('conferindo', [('soma', '5 400 + 2 700 + 1 800 = 9 900 ✓')]))
),
    ('a resposta', eq(('D', 'diferença'), '=', ('B₁', 'o maior'), '−', ('B₃', 'o menor'))
     + eq(('D', 'diferença'), '=', ('5 400', 'B₁'), '−', ('1 800', 'B₃'), '=', ('3 600', 'reais'))
     + '<b>R$ 3 600: alternativa C</b>'),
]
BLOCOS_BONUS = [('O que a questão dá', 3), ('Pedaços iguais', 3), ('A resposta', 2)]

AULAS = [
    ('cmwz9c4wz000dnmvi7xebrbe5', 'Amostra no papel: a folha de pagamento', folha, BLOCOS_FOLHA),
    ('cmwz9ebf9000p12thg3zd8fad', 'Amostra no papel: a campanha nas duas plataformas', campanha, BLOCOS_CAMPANHA),
    ('cmwz9eogj000v12thqu5f04qx', 'Amostra no papel: as potências de fi', fi, BLOCOS_FI),
    ('acima-mat-01', 'Amostra no papel: o lucro sobre a venda', loja, BLOCOS_LOJA),
    ('acima-mat-02', 'Amostra no papel: o bônus por faltas', bonus, BLOCOS_BONUS),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
