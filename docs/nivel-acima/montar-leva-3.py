# Leva 3 de aulas em blocos: raízes, número apagado, operários, aquecedor e desconto (questões que já existem).
# Receita: docs/nivel-acima/padrao-aprovado.md. Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-3.py
from pathlib import Path

# só as funções do gerador da leva 2, sem regravar as aulas dela
_leva2 = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_leva2.split('# ================ 1. cubo')[0])


def linha(s):
    return f'<div class="eq"><span class="op">{s}</span></div>'


def desig(*grupos):
    """Mesma coluna de contas, com ≤ no meio."""
    return contas(*grupos).replace('<td>=</td>', '<td>≤</td>')


# ================ 1. raízes ================
E1 = 'x² + rx + s'
E2 = 'x² + tx + r'

raizes = [
    questao(f'Os números reais r, s e t são todos diferentes de zero. Cada um dos números s e t é raiz de {E1}, '
            f'e o número 3 é raiz de {E2}. Qual é a soma de todos os valores possíveis de s?',
            ['−9', '7', '−4', '11', '15']),
    ('o que é uma raiz', '<b>raiz</b>: número que, no lugar do x, faz a conta dar <b>0</b><br>'
                         '<b>x²</b> é x × x &nbsp; e &nbsp; <b>5x</b> é 5 × x'
     + linha('um exemplo: x² − 5x + 6, com x = 2')
     + contas(('resultado E', [('E', '2 × 2 − 5 × 2 + 6'), ('E', '4 − 10 + 6'), ('E', '<b>0</b>')]))
     + 'deu 0: o 2 é raiz desse exemplo'),
    ('o que o enunciado dá', '<b>r</b>, <b>s</b>, <b>t</b>: números escondidos, nenhum é 0<br><br>'
                             f'<b>1ª conta:</b> {E1}<br>o <b>s</b> e o <b>t</b> são raízes dela<br><br>'
                             f'<b>2ª conta:</b> {E2}<br>o <b>3</b> é raiz dela<br><br>'
                             'quer: <b>somar</b> todos os valores que o <b>s</b> pode ter'),
    ('o s no lugar de x, na 1ª', 'o s é raiz: com x = s a conta dá 0'
     + eq(('x²', 'x vezes x'), '+', ('r × x', 'r vezes x'), '+', ('s', 'sozinho'), '=', ('0', 'raiz'))
     + eq(('s × s', 'x virou s'), '+', ('r × s', 'x virou s'), '+', ('s', 'sozinho'), '=', ('0', 'raiz'))),
    ('o s aparece nas 3 partes', 'com número: 3 × 5 + 2 × 5 são 3 cincos e mais 2 cincos'
     + linha('3 × 5 + 2 × 5 = (3 + 2) × 5')
     + 'aqui o <b>s</b> faz o papel do 5'
     + contas(('1ª com x = s', [('s × s + r × s + 1 × s', '0'), ('s × (s + r + 1)', '0')]))),
    ('o r, usando o s', '5 × 0 = 0, e 5 × 2 não é 0: vezes só dá 0 se um é 0<br>o s não é 0, então o parêntese é 0'
     + contas(('o parêntese', [('s + r + 1', '0')]),
              ('− s − 1 nos dois lados', [(f'{risca("s")} + r + {risca(1)} − {risca("s")} − {risca(1)}', '0 − s − 1'),
                                          ('r', '<b>−s − 1</b>')]))),
    ('o t no lugar de x, na 1ª', 'o t também é raiz da 1ª, e o <b>r = −s − 1</b> (bloco 2)'
     + contas(('x = t', [('t² + r × t + s', '0')]),
              ('troca o r', [('t² + (−s − 1) × t + s', '0')]),
              ('t vezes cada um', [('t² − s × t − t + s', '0')]))
     + '(−s) × t = −s × t &nbsp; e &nbsp; (−1) × t = −t'),
    ('juntar de dois em dois', 'mude a ordem: o −t vem para perto do t²'
     + contas(('mesma conta', [('t² − t − s × t + s', '0')]),
              ('1º par', [('t² − t', 't × (t − 1)')]),
              ('2º par', [('− s × t + s', '− s × (t − 1)')]),
              ('juntos', [('t × (t − 1) − s × (t − 1)', '0')]))
     + 'no 2º par: (−s) × (−1) = +s (menos vezes menos dá mais)'),
    ('dois casos para o t', 'com número: 7 quatros menos 2 quatros são (7 − 2) quatros'
     + linha('7 × 4 − 2 × 4 = (7 − 2) × 4')
     + 'aqui o <b>(t − 1)</b> faz o papel do 4'
     + contas(('juntando', [('t × (t − 1) − s × (t − 1)', '0'), ('(t − s) × (t − 1)', '0')]),
              ('um dos dois é 0', [('t − 1', '0, então <b>t = 1</b>'), ('t − s', '0, então <b>t = s</b>')]))),
    ('o 3 no lugar de x, na 2ª', f'2ª conta: {E2}, e o 3 é raiz'
     + eq(('3 × 3', 'x virou 3'), '+', ('t × 3', 'x virou 3'), '+', ('r', 'sozinho'), '=', ('0', 'raiz'))
     + eq(('9', '3 × 3'), '+', ('3t', '3 vezes t'), '+', ('r', 'sozinho'), '=', ('0', 'raiz'))),
    ('o s, usando o t', 'o <b>r = −s − 1</b> vem do bloco 2'
     + contas(('troca o r', [('9 + 3t − s − 1', '0')]),
              ('9 − 1 = 8', [('8 + 3t − s', '0')]),
              ('+ s nos dois lados', [(f'8 + 3t − {risca("s")} + {risca("s")}', '0 + s'), ('s', '<b>3t + 8</b>')]))),
    ('caso 1: t = 1', contas(('o s', [('s', '3t + 8'), ('s', '3 × 1 + 8'), ('s', '<b>11</b>')]),
                             ('o r', [('r', '−s − 1'), ('r', '−11 − 1'), ('r', '−12')]))
     + 'r, s e t não são 0: <b>s = 11 vale</b>'),
    ('caso 2: t = s', contas(('o s', [('s', '3t + 8'), ('s', '3s + 8')]),
                             ('− 3s nos dois lados', [(f's − 3s', f'{risca("3s")} + 8 − {risca("3s")}'), ('−2s', '8')]),
                             ('÷ (−2) nos dois', [(fr(f'{risca("−2")} × s', risca('−2')), fr(8, '−2'))]),
                             ('8 é (−2) × (−4)', [('s', fr(f'{risca("(−2)")} × (−4)', risca('(−2)'))), ('s', '<b>−4</b>')]))
     + '1 s menos 3 s são −2 s'),
    ('a resposta', 'no caso 2, r = −(−4) − 1 = 3: nenhum é 0<br>os valores possíveis: <b>11</b> e <b>−4</b>'
     + eq(('S', 'soma dos s'), '=', ('11', 'caso 1'), '+', ('(−4)', 'caso 2'))
     + eq(('S', 'soma dos s'), '=', ('11 − 4', 'somar dívida é tirar'), '=', ('7', 'alternativa B'))),
]
BLOCOS_RAIZES = [('O que a questão dá', 3), ('O s na 1ª conta', 3), ('O t na 1ª conta', 3), ('O 3 na 2ª conta', 2),
                 ('Os dois casos', 3)]


# ================ 2. número apagado ================
def lista(y, itens, apagado=None, largura=46):
    x0 = 195 - largura * len(itens) / 2
    partes = ''
    for i, n in enumerate(itens):
        x = x0 + largura * i
        partes += quadro(x, y, largura - 6, 36, cor=AMARELO if n == apagado else None)
        partes += rotulo(x + (largura - 6) / 2, y + 24, n, 18)
        if n == apagado:
            partes += traco(x, y + 36, x + largura - 6, y, '#c0392b', 3)
    return partes


def reta(*marcas):
    partes = traco(20, 30, 370, 30)
    for x, nome, cheio in marcas:
        partes += (f'<circle cx="{x}" cy="30" r="6" style="fill:{AMARELO if cheio else "#fff"}" stroke="#333" '
                   'stroke-width="2.5"/>') + rotulo(x, 60, nome, 17)
    return partes


apagado = [
    questao('Os números inteiros de 1 até N foram escritos numa lista, e um deles foi apagado. O valor de N não foi '
            'informado. A média dos números que sobraram na lista é 20,6. Qual foi o número apagado?',
            ['17', '21', '37', '40', '41']),
    ('o desenho', desenho(50, lista(6, ['1', '2', '3', '...', '?', '...', 'N'], '?'))
     + '<b>inteiros</b>: 1, 2, 3, 4..., sem vírgula<br><b>N</b>: o último número da lista (não foi dito)<br>'
       'um deles saiu<br>média dos que sobraram: <b>20,6</b><br><br>quer: <b>qual número saiu</b>'),
    ('o que é média', 'lista de 1 até 5, apagando o 3' + desenho(48, lista(6, ['1', '2', '3', '4', '5'], '3'))
     + contas(('soma', [('S', '1 + 2 + 4 + 5'), ('S', '12')]),
              ('média', [('M', fr('soma', 'quantos sobraram')), ('M', fr(12, 4)), ('M', '<b>3</b>')]))),
    ('média de números seguidos', desenho(48, lista(6, ['1', '2', '3', '4']))
     + contas(('as pontas', [('1 + 4', '5')]), ('o meio', [('2 + 3', '5')]))
     + '2 pares que somam 5: cada número vale, em média, metade de 5'
     + eq(('M', 'média'), '=', (fr('1 + 4', 2), 'primeiro + último, sobre 2'), '=', ('2,5', 'metade de 5'))),
    ('apagar a ponta, de 1 até 5', desenho(95, lista(4, ['1', '2', '3', '4', '5'], '5'),
                                           lista(52, ['1', '2', '3', '4', '5'], '1'))
     + contas(('sai o maior', [('M', fr('1 + 4', 2)), ('M', '<b>2,5</b>')]),
              ('sai o menor', [('M', fr('2 + 5', 2)), ('M', '<b>3,5</b>')]))
     + 'tirar o maior dá a menor média; tirar o menor, a maior'),
    ('as pontas, de 1 até N', '<b>N − 1</b> é o número antes do N'
     + contas(('sai o N (sobra 1 até N − 1)', [('M', fr(f'{risca(1)} + N − {risca(1)}', 2)), ('M', f'<b>{fr("N", 2)}</b>')]),
              ('sai o 1 (sobra 2 até N)', [('M', fr('2 + N', 2)), ('M', f'{fr(2, 2)} + {fr("N", 2)}'),
                                          ('M', f'<b>1 + {fr("N", 2)}</b>')]))
     + '2 sobre 2: o 2 cabe 1 vez no 2'),
    ('o lado de baixo', 'nossa média, 20,6, fica entre a menor e a maior<br><b>≤</b> quer dizer "menor ou igual"'
     + desig(('sai o maior', [(fr('N', 2), '20,6')]),
             ('× 2 nos dois lados', [(fr(f'N × {risca(2)}', risca(2)), '20,6 × 2'), ('N', '<b>41,2</b>')]))),
    ('o lado de cima', 'a nossa média também não passa da maior'
     + desig(('sai o menor', [('20,6', f'{fr("N", 2)} + 1')]),
             ('− 1 nos dois lados', [('20,6 − 1', f'{fr("N", 2)} + {risca(1)} − {risca(1)}'), ('19,6', fr('N', 2))]),
             ('× 2 nos dois lados', [('19,6 × 2', fr(f'N × {risca(2)}', risca(2))), ('<b>39,2</b>', 'N')]))),
    ('os N que sobram', 'N é inteiro e fica entre 39,2 e 41,2'
     + desenho(70, reta((60, '39,2', False), (140, '40', True), (240, '41', True), (320, '41,2', False)))
     + '<b>N = 40</b> ou <b>N = 41</b>'),
    ('a soma, a partir da média', eq(('M', 'média'), '=', (fr('S', 'q'), 'soma sobre quantos sobraram'))
     + eq(('M × q', '× q aqui'), '=', (fr(f'S × {risca("q")}', risca('q')), '× q e corta'))
     + eq(('S', 'soma dos que sobraram'), '=', ('20,6', 'média'), '×', ('q', 'quantos sobraram'))
     + 'soma de inteiros tem que dar <b>inteiro</b>'),
    ('testar o 40', 'saiu 1 número: <b>q = N − 1</b>'
     + contas(('N = 40', [('q', '40 − 1 = 39'), ('S', '20,6 × 39'), ('S', '20 × 39 + 0,6 × 39')]),
              ('0,6 é 6 sobre 10', [('0,6 × 39', fr('6 × 39', 10)), ('0,6 × 39', fr(234, 10)), ('0,6 × 39', '23,4')]),
              ('a soma', [('S', '780 + 23,4'), ('S', '803,4 &nbsp;✗')]))),
    ('testar o 41', contas(('N = 41', [('q', '41 − 1 = 40'), ('S', '20,6 × 40'), ('S', '20 × 40 + 0,6 × 40')]),
                           ('0,6 é 6 sobre 10', [('0,6 × 40', fr('6 × 40', 10)), ('0,6 × 40', fr(240, 10)),
                                                 ('0,6 × 40', '24')]),
                           ('a soma', [('S', '800 + 24'), ('S', '<b>824</b> &nbsp;✓')]))),
    ('a soma antes de apagar', 'lista inteira, de 1 até <b>41</b>: números seguidos'
     + contas(('média', [('M<sub>todos</sub>', fr('1 + 41', 2)), ('M<sub>todos</sub>', '21')]),
              ('soma', [('T', 'média × quantos'), ('T', '21 × 41'), ('T', '<b>861</b>')]))
     + 'T é a soma com o apagado dentro'),
    ('o que falta na soma', '<b>X</b>: o número apagado<br>os que sobraram mais o apagado dão todos'
     + contas(('em letras', [('S + X', 'T')]),
              ('com os números', [('824 + X', '861')]),
              ('− 824 nos dois lados', [(f'{risca(824)} + X − {risca(824)}', '861 − 824'), ('X', '<b>37</b>')]))),
    ('a resposta', 'tira-prova: sem o 37, sobram 40 números'
     + contas(('média', [('M', fr('861 − 37', 40)), ('M', fr(824, 40)), ('M', fr('824 ÷ 4', '40 ÷ 4')),
                         ('M', fr(206, 10)), ('M', '20,6 ✓')]))
     + 'o número apagado é <b>37</b>: <b>alternativa C</b>'),
]
BLOCOS_APAGADO = [('O que a questão dá', 3), ('As duas pontas', 3), ('Quanto vale N', 3), ('Qual dos dois', 3),
                  ('O apagado', 3)]


# ================ 3. operários ================
def boneco(x, y, cor=AMARELO):
    return (f'<circle cx="{x}" cy="{y}" r="9" style="fill:{cor}" stroke="#333" stroke-width="2.5"/>'
            + traco(x, y + 9, x, y + 32) + traco(x, y + 32, x - 8, y + 46) + traco(x, y + 32, x + 8, y + 46)
            + traco(x - 10, y + 18, x + 10, y + 18))


def grade(x, y, dias, op, feitos=0, w=24, h=14):
    return ''.join(quadro(x + w * d, y + h * o, w, h, cor=AMARELO if d < feitos else None)
                   for d in range(dias) for o in range(op))


operarios = [
    questao('Nove operários, todos com o mesmo ritmo, constroem um muro em 10 dias. Depois de 4 dias de trabalho, '
            '3 operários saem e não voltam. Em quantos dias, contando desde o primeiro dia, o muro fica pronto?',
            ['9', '10', '13', '14', '15']),
    ('o desenho', desenho(80, ''.join(boneco(45 + 38 * i, 18, 'none' if i > 5 else AMARELO) for i in range(9)))
     + 'começam <b>9</b> operários<br>depois do 4º dia, os <b>3</b> em branco vão embora'),
    ('o que o enunciado dá', 'plano: <b>9</b> operários, <b>10</b> dias, muro pronto<br>'
                             'na prática: 9 operários só por <b>4</b> dias<br>depois saem <b>3</b><br>'
                             'mesmo ritmo: cada um faz o mesmo por dia<br><br>'
                             'quer: o total de dias, <b>desde o primeiro</b>'),
    ('medir o trabalho', '<b>1 parte</b>: o que 1 operário faz em 1 dia (1 quadradinho)'
     + desenho(80, grade(40, 8, 1, 1, w=30, h=22), rotulo(55, 70, '1 parte'),
               grade(150, 8, 1, 2, w=30, h=22), rotulo(165, 70, '2 partes'),
               grade(260, 8, 3, 2, w=30, h=22), rotulo(305, 70, '6 partes'))
     + contas(('1 op., 1 dia', [('PARTES', '1 × 1 = 1')]), ('2 op., 1 dia', [('PARTES', '2 × 1 = 2')]),
              ('2 op., 3 dias', [('PARTES', '2 × 3 = 6')]))),
    ('a equação', eq(('PARTES', 'trabalho feito'), '=', ('OP', 'operários'), '×', ('DIAS', 'dias trabalhados'))),
    ('o muro inteiro', 'cada linha é um operário, cada coluna é um dia'
     + desenho(156, grade(75, 6, 10, 9), rotulo(45, 74, '9 op.'), rotulo(195, 152, '10 dias'))
     + eq(('MURO', 'em partes'), '=', ('9', 'operários'), '×', ('10', 'dias'), '=', ('90', 'partes'))),
    ('o que fica feito em 4 dias', desenho(156, grade(75, 6, 10, 9, feitos=4), rotulo(45, 74, '9 op.'),
                                           rotulo(123, 152, '4 dias'))
     + eq(('FEITO', 'a parte amarela'), '=', ('9', 'operários'), '×', ('4', 'dias'), '=', ('36', 'partes'))),
    ('o que falta', eq(('FALTA', 'em branco'), '=', ('MURO', 'tudo'), '−', ('FEITO', 'já pronto'))
     + eq(('FALTA', 'em branco'), '=', ('90', '9 × 10'), '−', ('36', '9 × 4'))
     + eq(('FALTA', 'em branco'), '=', ('54', 'partes'))),
    ('quem continua', desenho(66, ''.join(boneco(100 + 38 * i, 12) for i in range(6)))
     + eq(('OP', 'ficaram'), '=', ('9', 'tinha'), '−', ('3', 'saíram'), '=', ('6', 'operários'))),
    ('os 6 e o que falta', 'quantos dias os 6 levam para fazer as 54 partes?'
     + eq(('FALTA', 'partes'), '=', ('OP', 'operários'), '×', ('DIAS', 'os que faltam'))
     + eq(('54', '90 − 36'), '=', ('6', '9 − 3'), '×', ('DIAS', 'quero'))),
    ('deixar DIAS sozinho', eq(('54', 'partes'), '=', ('6 × DIAS', 'trabalho dos 6'))
     + eq((fr(54, 6), '÷ 6 aqui'), '=', (fr(f'{risca(6)} × DIAS', risca(6)), '÷ 6 e aqui'))
     + eq(('DIAS', 'depois da saída'), '=', (fr(f'{risca(6)} × 9', risca(6)), '54 é 6 × 9'), '=', ('9', 'dias'))),
    ('a resposta', 'os 9 são só os dias <b>depois</b> da saída<br>a pergunta conta desde o primeiro'
     + eq(('TOTAL', 'dias'), '=', ('4', 'com 9 op.'), '+', ('9', 'com 6 op.'))
     + eq(('TOTAL', 'dias'), '=', ('13', 'alternativa C'))
     + contas(('tira-prova', [('MURO', '9 × 4 + 6 × 9'), ('MURO', '36 + 54 = 90 ✓')]))),
]
BLOCOS_OPERARIOS = [('O que a questão dá', 3), ('O muro em partes', 3), ('Os 4 primeiros dias', 2),
                    ('Os dias que faltam', 3), ('A resposta', 1)]


# ================ 4. aquecedor ================
def panela(*extra):
    return (quadro(125, 20, 140, 90) + quadro(125, 45, 140, 65, cor='#bcd9ee')
            + '<path d="M150 5 L150 90 L170 75 L190 90 L210 75 L230 90 L240 80" fill="none" stroke="#c0392b" '
              'stroke-width="3"/>' + ''.join(extra))


TI = 'θ<sub>começo</sub>'
TF = 'θ<sub>fim</sub>'
PU = 'P<sub>útil</sub>'

aquecedor = [
    questao('Um aquecedor elétrico de 1000 W aquece 2 kg de água de 20 °C até 70 °C. Só 80% da energia do aquecedor '
            'vai para a água. O calor específico da água é 4200 J/(kg·°C). Quanto tempo leva esse aquecimento?',
            ['4,4 min', '5,6 min', '7 min', '8,75 min', '12,25 min']),
    ('o desenho', desenho(135, panela(rotulo(60, 28, 'aquecedor'), rotulo(325, 80, '2 kg de água'),
                                      rotulo(195, 130, 'de 20 °C até 70 °C')))
     + '<b>°C</b> (grau Celsius): medida de temperatura<br><b>J</b> (joule): medida de energia<br>'
       '<b>W</b> (watt): quantos J saem em cada 1 segundo'),
    ('o que o enunciado dá', 'potência <b>P = 1000 W</b>: 1000 J a cada segundo<br>massa de água <b>m = 2 kg</b><br>'
                             '<b>80%</b> da energia vai para a água<br>calor específico <b>c = 4200 J/(kg·°C)</b>:<br>'
                             'cada 1 kg, para subir 1 °C, pede 4200 J<br>(o <b>·</b> junta as unidades: kg vezes °C)<br><br>'
                             'quer: o <b>tempo</b>, em minutos'),
    ('a energia, em casos', contas(('1 kg sobe 1 °C', [('Q', '1 × 4200 × 1 = 4200 J')]),
                                   ('2 kg sobem 1 °C', [('Q', '2 × 4200 × 1 = 8400 J')]),
                                   ('2 kg sobem 3 °C', [('Q', '2 × 4200 × 3 = 25 200 J')]))
     + '<b>Q</b>: a energia que a água recebe'
     + eq(('Q', 'energia'), '=', ('m', 'massa'), '×', ('c', 'calor específico'), '×', ('Δθ', 'quanto subiu'))),
    ('quanto a água subiu', '<b>θ</b> (lê-se "téta"): temperatura<br><b>Δ</b>: variação, o fim menos o começo<br>'
                            'a palavra pequena embaixo diz de quando é'
     + eq(('Δθ', 'quanto subiu'), '=', (TF, 'no fim'), '−', (TI, 'no começo'))
     + eq(('Δθ', 'quanto subiu'), '=', ('70', 'fim'), '−', ('20', 'começo'), '=', ('50 °C', 'graus'))),
    ('a energia da água', contas(('em letras', [('Q', 'm × c × Δθ')]),
                                 ('com os números', [('Q', '2 × 4200 × 50'), ('Q', '8400 × 50'),
                                                     ('Q', '<b>420 000 J</b>')]))
     + '2 kg, 4200 J por kg e °C, subida de 50 °C'),
    ('só uma parte chega', 'de cada 1000 J que saem, cortados em 10 blocos de 100'
     + desenho(62, ''.join(quadro(20 + 35 * i, 8, 35, 28, cor=AMARELO if i < 8 else None) for i in range(10)),
               rotulo(160, 56, 'para a água'), rotulo(335, 56, 'perde'))
     + '<b>80%</b>: 80 de cada 100. <b>útil</b>: o que vai para a água'
     + contas(('por segundo', [(PU, f'{fr(80, 100)} × 1000'), (PU, fr('80 × 1000', 100)),
                               (PU, fr('80 000', 100)), (PU, '<b>800 W</b>')]))),
    ('a energia no tempo', contas(('em 1 segundo', [('Q', '800 × 1 = 800 J')]),
                                  ('em 2 segundos', [('Q', '800 × 2 = 1600 J')]),
                                  ('em 3 segundos', [('Q', '800 × 3 = 2400 J')]))
     + '<b>Δt</b>: o tempo que passou (fim menos começo)'
     + eq(('Q', 'energia'), '=', (PU, 'J em cada segundo'), '×', ('Δt', 'segundos'))),
    ('achar os segundos', 'quantos segundos até juntar os 420 000 J?'
     + contas((f'Q = {PU} × Δt', [('420 000', '800 × Δt')]),
              ('÷ 800 nos dois lados', [(fr('420 000', 800), fr(f'{risca(800)} × Δt', risca(800)))]),
              ('os dois ÷ 100', [('Δt', fr('420 000 ÷ 100', '800 ÷ 100')), ('Δt', fr(4200, 8))]),
              ('4200 = 4000 + 200', [('Δt', f'{fr(4000, 8)} + {fr(200, 8)}'), ('Δt', '500 + 25'), ('Δt', '<b>525 s</b>')]))),
    ('de segundos para minutos', 'alternativas em minutos: 1 min = 60 s, 2 min = 120 s'
     + eq(('60 × M', 'M: os minutos'), '=', ('525', 'segundos'))
     + eq((fr(f'{risca(60)} × M', risca(60)), '÷ 60 aqui'), '=', (fr(525, 60), '÷ 60 e aqui'))
     + eq(('M', 'minutos'), '=', (fr('525 ÷ 15', '60 ÷ 15'), 'os dois ÷ 15'), '=', (fr(35, 4), 'menor'))),
    ('a resposta', '4 de 4 partes fazem 1 inteiro<br>35 = 4 × 8 + 3: são 8 inteiros e 3 de 4 partes'
     + contas(('', [('M', f'8 + {fr(3, 4)}')]))
     + '1 de 4 partes de 1 é 0,25; 3 partes: 3 × 0,25 = 0,75'
     + contas(('', [('M', '8 + 0,75'), ('M', '<b>8,75 min</b>')]))
     + 'tira-prova: 800 × 525 = 420 000 J ✓<br><b>alternativa D</b>'),
]
BLOCOS_AQUECEDOR = [('O que a questão dá', 3), ('A energia da água', 3), ('O que o aquecedor entrega', 3),
                    ('Em minutos', 2)]


# ================ 5. desconto ================
def barra(y, valor, nome, cor=AMARELO):
    return quadro(90, y, valor * 1.9, 28, cor=cor) + rotulo(45, y + 20, nome, 17) + rotulo(355, y + 20, f'{valor}', 18)


desconto = [
    questao('Uma loja aumentou o preço de um produto em 25%. Depois, numa liquidação, deu um desconto sobre o preço já '
            'aumentado, e o produto ficou 10% mais barato que o preço original. Qual foi o desconto da liquidação?',
            ['15%', '25%', '28%', '30%', '35%']),
    ('o desenho', desenho(118, quadro(90, 6, 190, 28), rotulo(45, 26, 'original'),
                          quadro(90, 46, 237.5, 28, cor=AMARELO), rotulo(45, 66, 'subiu'),
                          quadro(90, 86, 171, 28), rotulo(45, 106, 'final'))
     + 'o preço <b>sobe</b>, depois <b>desce</b><br>e termina abaixo de onde começou'),
    ('o que o enunciado dá', '<b>%</b> quer dizer "de cada 100"<br><br>1º: sobe <b>25%</b> do preço original<br>'
                             '2º: desconto sobre o preço <b>já aumentado</b><br>'
                             'fim: <b>10%</b> abaixo do <b>original</b><br><br>quer: o desconto, em <b>%</b><br><br>'
                             'só há %: escolha o preço original <b>100</b>'),
    ('quanto sobe', contas(('25% de 100', [('SOBE', f'{fr(25, 100)} × 100'), ('SOBE', fr('25 × 100', 100)),
                                           ('SOBE', fr(2500, 100)), ('SOBE', '<b>25 reais</b>')]))),
    ('o preço aumentado', desenho(78, barra(6, 100, 'original', 'none'), barra(46, 125, 'subiu'))
     + eq(('AUM', 'preço aumentado'), '=', ('100', 'original'), '+', ('25', 'o que subiu'))
     + eq(('AUM', 'preço aumentado'), '=', ('125', 'reais'))),
    ('o preço final', '10% mais barato que o <b>original</b> (100, e não 125)'
     + contas(('10% de 100', [('MENOS', f'{fr(10, 100)} × 100'), ('MENOS', fr('10 × 100', 100)),
                              ('MENOS', fr(1000, 100)), ('MENOS', '<b>10</b>')]),
              ('o final', [('FIM', '100 − 10'), ('FIM', '<b>90 reais</b>')]))),
    ('o desconto em reais', desenho(78, barra(6, 125, 'subiu'), barra(46, 90, 'final', 'none'))
     + 'a liquidação levou o preço de 125 para 90'
     + eq(('DESC', 'desconto em reais'), '=', ('AUM', 'antes dele'), '−', ('FIM', 'depois'))
     + eq(('DESC', 'desconto em reais'), '=', ('125', '100 + 25'), '−', ('90', '100 − 10'), '=', ('35', 'reais'))),
    ('de cada 100, quanto?', 'se fosse <b>10%</b> do 125:'
     + contas(('', [('DESC', f'{fr(10, 100)} × 125'), ('DESC', fr(1250, 100)), ('DESC', '12,5')]))
     + '<b>d</b>: o número que fica no lugar do 10'
     + eq((fr('d', 100), 'd de cada 100'), '×', ('125', 'AUM'), '=', ('35', 'DESC'))),
    ('deixar o d sozinho', contas(
        ('× 100 nos dois lados', [(f'{fr("d", risca(100))} × 125 × {risca(100)}', '35 × 100'), ('d × 125', '3500')]),
        ('÷ 125 nos dois lados', [(fr(f'd × {risca(125)}', risca(125)), fr(3500, 125))]),
        ('os dois ÷ 25', [('d', fr('3500 ÷ 25', '125 ÷ 25')), ('d', fr(140, 5)), ('d', '<b>28</b>')]))
     + '3500 é 35 centenas, e cada 100 tem 4 vezes 25: 35 × 4 = 140'),
    ('tira-prova', 'tirar <b>28%</b> de 125 tem que dar 90'
     + contas(('o desconto', [('DESC', fr('28 × 125', 100)), ('DESC', fr(3500, 100)), ('DESC', '35')]),
              ('o final', [('FIM', '125 − 35'), ('FIM', '<b>90 ✓</b>')]))),
    ('a resposta', 'o <b>35</b> são os reais tirados de 125<br>em %, esses 35 reais são <b>28 de cada 100</b>'
     + eq(('d%', 'desconto da liquidação'), '=', ('28%', 'alternativa C'))),
]
BLOCOS_DESCONTO = [('O que a questão dá', 3), ('O aumento', 2), ('O preço final', 1), ('O desconto', 3),
                   ('A resposta', 2)]

AULAS = [
    ('raizes', 'Amostra no papel: as raízes escondidas', raizes, BLOCOS_RAIZES),
    ('apagado', 'Amostra no papel: o número apagado', apagado, BLOCOS_APAGADO),
    ('operarios', 'Amostra no papel: o muro dos operários', operarios, BLOCOS_OPERARIOS),
    ('aquecedor', 'Amostra no papel: o aquecedor de água', aquecedor, BLOCOS_AQUECEDOR),
    ('desconto', 'Amostra no papel: o desconto da liquidação', desconto, BLOCOS_DESCONTO),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
