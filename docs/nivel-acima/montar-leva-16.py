# Leva 16 de aulas em blocos: bolas de gude, média das turmas, mediana das notas, abono (CV) e
# equação com t⁴. Receita: docs/nivel-acima/padrao-aprovado.md.
# Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-16.py
import json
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


AZUL = '#bcd9f5'
VERDE = '#bfe3b4'
CINZA = '#999999'
VERMELHO = '#c0392b'

QUESTOES = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-16.json').read_text())}


def celulas(linhas):
    dados = [[c.strip() for c in linha.split('|')] for linha in linhas]
    estilo = 'border:1.5px solid #333;padding:0 8px'
    corpo = ''.join('<tr>' + ''.join(f'<td style="{estilo}">{c}</td>' for c in linha) + '</tr>' for linha in dados)
    return f'<table style="border-collapse:collapse;margin:4px auto">{corpo}</table>'


def abre(nome, tam=21):
    """1º quadro: o enunciado do JSON, palavra por palavra, e as 5 alternativas."""
    q = QUESTOES[nome]
    partes = []
    for bloco in q['enunciado'].split('\n\n'):
        if ' | ' in bloco:
            partes.append(celulas(bloco.split('\n')))
        else:
            partes.append(f'<div style="margin-top:5px">{bloco}</div>')
    letras = ' &nbsp; '.join(f'{l}) {q[l]}' for l in 'ABCDE')
    return ('a questão', f'<div style="font-size:{tam}px;line-height:1.3">{"".join(partes)}</div>'
                         f'<div style="font-size:{tam + 1}px;margin-top:10px;line-height:1.4">{letras}</div>')


def bola(x, y, r, cor=AMARELO):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2"/>'


# ================ 1. bolas de gude ================
def caixa_bolas(x, y, linhas, r=20):
    """Caixa vista de frente: 2 bolas por camada na largura."""
    partes = [quadro(x, y, 4 * r, 2 * r * linhas)]
    partes += [bola(x + r + 2 * r * c, y + r + 2 * r * l, r) for c in range(2) for l in range(linhas)]
    return ''.join(partes)


def tercos(textos, cores):
    return desenho(56, *[quadro(60 + 90 * i, 4, 90, 36, cor=c) for i, c in enumerate(cores)],
                   *[rotulo(105 + 90 * i, 28, t) for i, t in enumerate(textos)])


R3 = 'r<sup>3</sup>'

bolas_aula = [
    abre('mat-ita-esp-00d', 19),
    ('o desenho', desenho(200, caixa_bolas(60, 70, 2), caixa_bolas(250, 6, 4),
                          rotulo(100, 168, 'caixa cúbica'), rotulo(100, 187, '(vista de frente)'),
                          rotulo(290, 186, 'tubo'), rotulo(36, 114, '2r + 2r'), rotulo(220, 90, '4 camadas'))
     + '<b>r</b> é o raio: do centro da bola até a beirada<br>uma bola mede <b>2r</b> de lado a lado (r + r)<br>'
       'na caixa há mais 4 atrás; no tubo as 8 aparecem'),
    ('o que o enunciado quer', desenho(170, caixa_bolas(75, 66, 2), caixa_bolas(235, 66, 2),
                                       quadro(235, 22, 80, 44, tracejado=True), rotulo(275, 48, '?'),
                                       rotulo(115, 164, 'cúbica'), rotulo(275, 164, 'nova'))
     + 'caixa nova: <b>mesma base</b>, <b>mais alta</b><br>fração vazia <b>igual à do tubo</b><br>use <b>π = 3</b> (π lê-se "pi")<br>'
       'quer: quantos <b>%</b> a altura cresce<br>% quer dizer "de cada 100"'),
    ('a altura da caixa cúbica', desenho(110, caixa_bolas(155, 6, 2), rotulo(195, 105, '4r'), rotulo(135, 52, '4r'))
     + '2 bolas em cada direção, cada uma com 2r'
     + contas(('cada lado', [('lado', '2r + 2r'), ('lado', '<b>4r</b>')]))
     + 'altura de hoje: <b>H<sub>antes</sub> = 4r</b><br>base: um quadrado de <b>4r</b> por <b>4r</b>'),
    ('o volume de 1 bola', 'volume é o espaço ocupado. Fórmula da bola: <b>fato já medido</b><br>e provado pelos matemáticos; aqui é só usar'
     + eq(('V', '1 bola'), '=', (fr(4, 3), 'quatro terços'), '×', ('π', 'é 3'), '×', (R3, 'r × r × r'))
     + contas(('com π = 3', [(f'{fr(4, 3)} × 3', f'{fr("4 × 3", 3)} = {fr(12, 3)}'),
                             (fr(12, 3), f'{fr("12 ÷ 3", "3 ÷ 3")} = {fr(4, 1)} = 4'),
                             ('V', f'<b>4 × {R3}</b>')]))
     + f'o <b>3</b> pequeno em {R3}: r multiplicado 3 vezes'),
    ('as 8 bolas', desenho(60, *[bola(48 + 42 * i, 26, 18) for i in range(8)])
     + 'cada uma ocupa 4 × ' + R3
     + contas(('8 bolas', [('V<sub>bolas</sub>', f'8 × 4 × {R3}'), ('V<sub>bolas</sub>', f'<b>32 × {R3}</b>')]))
     + 'as bolas são as mesmas nas 3 embalagens'),
    ('o tubo por dentro', desenho(150, f'<circle cx="95" cy="70" r="60" fill="none" stroke="#333" stroke-width="2.5"/>',
                                  bola(65, 70, 30), bola(125, 70, 30), traco(95, 70, 155, 70, VERMELHO, 3),
                                  rotulo(95, 148, 'visto de cima'), rotulo(128, 62, '2r'),
                                  caixa_bolas(270, 6, 4, 15), rotulo(300, 148, '8r'))
     + '2 bolas lado a lado: o tubo tem <b>4r</b> de lado a lado<br>raio do tubo (metade): <b>2r</b><br>'
       '4 camadas de 2r cada'
     + contas(('altura do tubo', [('altura', '4 × 2r'), ('altura', '<b>8r</b>')]))),
    ('o volume do tubo', 'tubo = a área do círculo do fundo, empilhada até em cima'
     + eq(('V<sub>tubo</sub>', 'volume'), '=', ('π × raio × raio', 'área do fundo'), '×', ('altura', 'do tubo'))
     + contas(('com os números', [('V<sub>tubo</sub>', '3 × 2r × 2r × 8r'),
                                  ('só os números', '3 × 2 × 2 × 8 = 12 × 8 = 96'),
                                  ('só as letras', f'r × r × r = {R3}'),
                                  ('V<sub>tubo</sub>', f'<b>96 × {R3}</b>')]))),
    ('que pedaço do tubo é bola?', eq((fr('V<sub>bolas</sub>', 'V<sub>tubo</sub>'), 'bolas sobre tubo'), '=',
                                     (fr(f'32 × {risca(R3)}', f'96 × {risca(R3)}'), f'o {R3} corta'))
     + eq((fr(32, 96), 'o que sobrou'), '=', (fr('32 ÷ 32', '96 ÷ 32'), 'os dois ÷ 32'), '=', (fr(1, 3), 'um terço'))
     + tercos(['bolas', 'vazio', 'vazio'], [AMARELO, None, None])
     + 'o tubo tem <b>2 de 3 partes vazias</b>'),
    ('o volume da caixa nova', 'mesmo vazio que o tubo: as bolas são <b>1 de 3 partes</b> dela'
     + tercos([f'32 {R3.replace("<sup>3</sup>", "³")}', '32 r³', '32 r³'], [AMARELO, None, None])
     + 'cada parte tem o tamanho da parte das bolas'
     + contas(('3 partes', [('V<sub>nova</sub>', f'3 × 32 × {R3}'), ('V<sub>nova</sub>', f'<b>96 × {R3}</b>')]))),
    ('a altura da caixa nova', 'volume = base × altura; base: 4r × 4r = <b>16 × r × r</b>'
     + eq(('16 × r × r', 'base'), '×', ('H', 'altura nova'), '=', ('96 × r × r × r', 'volume novo'))
     + 'para o H ficar sozinho, divida os dois lados por 16 × r × r'
     + eq(('H', 'altura nova'), '=', (fr(f'96 × {risca("r × r")} × r', f'16 × {risca("r × r")}'), 'r × r corta'))
     + f'16 × 6 = 96, então 96 ÷ 16 = 6 e H = {fr(96, 16)} × r = <b>6r</b>'),
    ('quanto a altura cresceu', desenho(148, caixa_bolas(85, 46, 2), caixa_bolas(225, 46, 2),
                                        quadro(225, 6, 80, 40, tracejado=True), rotulo(125, 143, '4r'),
                                        rotulo(265, 143, '6r'), rotulo(325, 32, '2r'))
     + contas(('o que cresceu', [('ΔH', 'H − H<sub>antes</sub>'), ('ΔH', '6r − 4r'), ('ΔH', '<b>2r</b>')]))),
    ('quantos por cento', '"maior que a cúbica": compare com a altura <b>de antes</b>'
     + eq((fr('ΔH', 'H<sub>antes</sub>'), 'cresceu sobre antes'), '=', (fr('2r', '4r'), 'os valores'), '=',
          (fr('2r ÷ 2r', '4r ÷ 2r'), 'os dois ÷ 2r'), '=', (fr(1, 2), 'metade'))
     + 'metade de cada 100: 50 + 50 = 100, então é <b>50</b> de cada 100'),
    ('a resposta', tercos(['bolas', 'vazio', 'vazio'], [AMARELO, None, None])
     + 'tira-prova na caixa nova: 16 × 6 = 96 ✓'
     + eq(('a altura cresce', 'metade da antiga'), '=', ('50%', 'alternativa D'))),
]
BLOCOS_BOLAS = [('O que a questão dá', 3), ('Caixa cúbica e bolas', 3), ('O tubo', 3), ('A caixa nova', 2),
                ('A porcentagem', 3)]


# ================ 2. média das turmas ================
def grupos_de_cinco():
    partes = []
    for g in range(6):
        x = 16 + 61 * g
        partes += [bola(x + 10 * i, 14, 4.5, AZUL) for i in range(5)]
        partes += [bola(x + 10 * i, 44, 4.5, AMARELO) for i in range(4)]
    return desenho(76, *partes, rotulo(195, 33, '9º A: 6 grupos de 5'), rotulo(195, 68, '9º C: 4 para cada grupo'))


def barras(nomes, valores, cores):
    larg = [140, 140, 100]
    partes, x = [], 5
    for n, v, c, w in zip(nomes, valores, cores, larg):
        partes += [quadro(x, 22, w, 38, cor=c), rotulo(x + w / 2, 16, n), rotulo(x + w / 2, 47, v)]
        x += w
    return desenho(66, *partes)


turmas_aula = [
    abre('mat-ita-est-00a', 19),
    ('o que o enunciado dá', '9º A: <b>30</b> alunos, média <b>5,8</b><br>9º B: <b>20% a mais</b> que o A, média <b>6,5</b><br>'
                             '9º C: <b>4</b> alunos para cada <b>5</b> do A<br>'
                             'saem da conta: <b>6</b> alunos do B, nota <b>8,0</b> cada<br>meta da escola: média <b>6,2</b>, no mínimo<br><br>'
                             'quer: a menor média do 9º C, <b>M</b>'),
    ('o que é média', 'exemplo: notas 4 e 8<br>soma 12, são 2 alunos'
     + contas(('média', [('média', f'{fr(12, 2)} = 6, porque 2 × 6 = 12')]))
     + 'é como se cada um tivesse tirado 6: 6 + 6 = 12<br>então, de trás para a frente:'
     + eq(('SOMA', 'todos os pontos'), '=', ('média', 'de cada um'), '×', ('alunos', 'quantos são'))),
    ('alunos do 9º B', '20% quer dizer 20 de cada 100'
     + contas(('20% de 30', [('a mais', fr('20 × 30', 100)), ('a mais', f'{fr(600, 100)} = 6, porque 6 × 100 = 600')]),
              ('9º B', [('alunos', '30 + 6'), ('alunos', '<b>36</b>')]))),
    ('alunos do 9º C', 'o 9º A tem 30 alunos: quantos grupos de 5?<br>6 grupos, porque 6 × 5 = 30'
     + grupos_de_cinco()
     + contas(('9º C', [('alunos', '6 × 4'), ('alunos', '<b>24</b>')]))),
    ('quem entra na conta', 'do 9º B saem os 6 da prova adaptada'
     + contas(('9º B que conta', [('alunos', '36 − 6'), ('alunos', '<b>30</b>')]),
              ('a escola', [('total', '9º A + 9º B + 9º C'), ('total', '30 + 30 + 24'), ('total', '<b>84</b>')]))),
    ('a equação da escola', 'os pontos das 3 turmas têm de juntar o total da meta'
     + barras(['9º A', '9º B', '9º C'], ['pontos', 'pontos', '?'], [AZUL, VERDE, AMARELO])
     + eq(('A', 'pontos do 9º A'), '+', ('B', 'pontos do 9º B'), '+', ('C', 'pontos do 9º C'), '=', ('TOTAL', 'meta'))),
    ('o total da meta', eq(('TOTAL', 'meta'), '=', ('6,2', 'média'), '×', ('84', 'alunos'))
     + 'separe 6,2 em 6 + 0,2; &nbsp; ÷ 10 anda a vírgula 1 casa'
     + contas(('pedaço 6', [('6 × 84', '504')]),
              ('pedaço 0,2', [('0,2 × 84', f'{fr("2 × 84", 10)} = {fr(168, 10)} = 16,8')]),
              ('somando', [('TOTAL', '504 + 16,8'), ('TOTAL', '<b>520,8</b>')]))),
    ('os pontos do 9º A', eq(('A', 'pontos'), '=', ('5,8', 'média'), '×', ('30', 'alunos'))
     + contas(('pedaço 5', [('5 × 30', '150')]),
              ('pedaço 0,8', [('0,8 × 30', f'{fr("8 × 30", 10)} = {fr(240, 10)} = 24')]),
              ('somando', [('A', '150 + 24'), ('A', '<b>174</b>')]))
     + '240 ÷ 10: a vírgula anda 1 casa, 24,0'),
    ('os pontos do 9º B', 'a média 6,5 é dos <b>36</b>: some todos, depois tire os 6'
     + contas(('os 36', [('6 × 36', '216'), ('0,5 × 36', '18 (metade de 36)'), ('6,5 × 36', '216 + 18 = 234')]),
              ('os 6 que saem', [('pontos deles', '6 × 8 = 48')]),
              ('9º B que conta', [('B', '234 − 48'), ('B', '<b>186</b>')]))),
    ('o que falta para o 9º C', eq(('174', 'A'), '+', ('186', 'B'), '+', ('C', '9º C'), '=', ('520,8', 'TOTAL'))
     + '174 + 186 = 360<br>tire 360 dos dois lados, para o C ficar sozinho'
     + eq((f'{risca("360")} + C {risca("− 360")}', 'lado de cá'), '=', ('520,8 − 360', 'lado de lá'))
     + eq(('C', 'pontos do 9º C'), '=', ('160,8', 'o que falta'))),
    ('a média do 9º C', eq(('M', 'média do 9º C'), '=', (fr('160,8', 24), 'pontos por aluno'))
     + contas(('6 para cada um', [('24 × 6', '144'), ('sobra', '160,8 − 144 = 16,8')]),
              ('a sobra por 24', [(fr('16,8', 24), f'{fr("16,8 × 10", "24 × 10")} = {fr(168, 240)}'),
                                  (fr(168, 240), f'{fr("168 ÷ 24", "240 ÷ 24")} = {fr(7, 10)} = 0,7')]),
              ('somando', [('M', '6 + 0,7 = <b>6,7</b>')]))),
    ('a resposta', barras(['9º A', '9º B', '9º C'], ['174', '186', '160,8'], [AZUL, VERDE, AMARELO])
     + contas(('tira-prova', [('pontos', '174 + 186 + 160,8 = 520,8 ✓')]))
     + '"no mínimo": com menos que 6,7 faltariam pontos'
     + eq(('M', 'média do 9º C'), '=', ('6,7', 'alternativa E'))),
]
BLOCOS_TURMAS = [('O que a questão dá', 3), ('Quantos alunos', 3), ('A meta', 2), ('Os pontos que já há', 2),
                 ('O 9º C', 3)]

# ================ 3. mediana ================
NOTAS = [4, 4, 5, 5, 5, 7, 7, 7, 8, 8, 10]


def fila(notas, pintado=(), novas=(), posicoes=True):
    n = len(notas)
    w = 28
    x0 = 195 - w * n / 2
    partes = []
    for i, v in enumerate(notas):
        x = x0 + w * i
        cor = AMARELO if i in pintado else (VERDE if i in novas else None)
        partes += [quadro(x, 8, w, 32, cor=cor), rotulo(x + w / 2, 30, v)]
        if posicoes:
            partes.append(rotulo(x + w / 2, 58, f'{i + 1}º', 13))
    return desenho(64 if posicoes else 46, *partes, largura=520)


notas_aula = [
    abre('mat-ita-est-00b', 19),
    ('as 11 notas em fila', 'a tabela diz quantos alunos tiraram cada nota<br>"2 alunos tiraram 4" vira 4, 4'
     + fila(NOTAS, pintado=(5,))
     + '<b>mediana</b>: a nota do meio, com todas em ordem<br>a 6ª tem 5 notas antes e 5 depois: <b>7</b>, como diz o enunciado'),
    ('o que a questão quer', 'entram <b>2 notas novas</b>, inteiras de 0 a 10<br>a turma passa a ter <b>13</b> notas<br>'
                             'a mediana tem de virar <b>6</b><br><br>quer: quantos <b>pares</b> de notas fazem isso<br>'
                             '{5, 6} e {6, 5} contam como <b>um só</b> par<br><br>'
                             '(a nota 6 de aprovação não muda a contagem)'),
    ('o meio de 13', fila(['', '', '', '', '', '', '6', '', '', '', '', '', ''], pintado=(6,))
     + contas(('o meio', [('13 notas', '6 antes + 1 do meio + 6 depois')]))
     + 'o meio é a <b>7ª</b> nota: ela tem de ser <b>6</b>'),
    ('ninguém tirou 6', fila(NOTAS, pintado=(0, 1, 2, 3, 4), posicoes=False)
     + 'das 11 notas de antes, <b>nenhuma é 6</b><br>então o 6 da 7ª vaga é uma <b>nota nova</b><br><br>'
       'em amarelo: <b>5 notas menores que 6</b>'),
    ('nova menor que 6: quantas?', 'se as <b>duas</b> novas fossem menores, por exemplo 0 e 1:'
     + fila([0, 1, 4, 4, 5, 5, 5, 7, 7, 7, 8, 8, 10], pintado=(6,), novas=(0, 1))
     + contas(('menores que 6', [('quantas', '5 + 2 = 7')]))
     + 'vale para <b>quaisquer</b> duas menores: com 7 abaixo de 6,<br>elas enchem as vagas 1 a 7, e a 7ª não é 6<br>no máximo <b>1</b> nova menor que 6'),
    ('nova maior que 6?', 'uma nova é o 6; teste a outra <b>maior</b>, por exemplo 9:'
     + fila([4, 4, 5, 5, 5, 6, 7, 7, 7, 8, 8, 9, 10], pintado=(6,), novas=(5, 11))
     + 'o 6 ficou na 6ª vaga e a 7ª é 7: <b>não serve</b><br><br>'
       'então a outra nova é <b>6 ou menos</b><br>escreve-se: outra <b>≤ 6</b> ("menor ou igual a 6")'),
    ('um par que serve', 'uma nova é 6 e a outra, por exemplo, 3:'
     + fila([3, 4, 4, 5, 5, 5, 6, 7, 7, 7, 8, 8, 10], pintado=(6,), novas=(0, 6))
     + 'a 7ª é <b>6</b>: serve<br><br>o par é sempre {<b>6</b>, outra}, com outra ≤ 6'),
    ('contando os pares', 'a outra: de 0 a 5 são <b>6</b> números (o 0 conta), ou o próprio 6'
     + desenho(100, *[quadro(14 + 52 * i, 8, 48, 34, cor=AMARELO if i == 6 else None) for i in range(7)],
               *[rotulo(38 + 52 * i, 30, f'6 e {i}') for i in range(7)],
               rotulo(168, 66, 'outra de 0 a 5'), rotulo(350, 66, 'dois 6'), largura=520)
     + contas(('pares', [('N', 'com outra de 0 a 5 + o par {6, 6}'), ('N', '6 + 1'), ('N', '<b>7</b>')]))),
    ('a resposta', 'são 6 pares com outra de 0 a 5, mais o par {6, 6}'
     + eq(('N', 'pares que servem'), '=', ('7', 'alternativa A'))),
]
BLOCOS_NOTAS = [('O que a questão dá', 3), ('O meio de 13', 2), ('As duas notas novas', 3), ('Contar os pares', 2)]


# ================ 4. abono ================
def salarios(a, meio, b, ya=40):
    """Dois salários numa régua, com a média no meio."""
    return desenho(86, traco(30, ya, 360, ya), bola(70, ya, 8), bola(320, ya, 8), traco(195, ya - 14, 195, ya + 14, VERMELHO, 3),
                   rotulo(70, ya - 18, a), rotulo(320, ya - 18, b), rotulo(195, ya - 20, f'média {meio[0]}'),
                   rotulo(133, ya + 30, meio[1]), rotulo(258, ya + 30, meio[1]))


MENOR = '<'

abono_aula = [
    abre('mat-ita-est-00c', 18.5),
    ('o que o enunciado dá', 'hoje: média <b>2 500</b>, desvio-padrão <b>300</b><br>1º: reajuste de <b>10%</b> para todos<br>'
                             '2º: um <b>abono</b> igual para todos, em reais inteiros<br>'
                             'divulga se o <b>CV</b> for <b>menor que 10%</b><br><br>quer: o <b>menor abono</b>, AB<br><br>'
                             'os 8 funcionários e o CV de hoje não entram na conta'),
    ('o que é desvio-padrão', 'é o quanto os salários ficam <b>longe da média</b><br>exemplo com só 2 salários: 1 000 e 1 400'
     + salarios('1 000', ('1 200', '200'), '1 400')
     + contas(('média', [('média', f'{fr("1 000 + 1 400", 2)} = {fr("2 400", 2)}'), ('média', '1 200, porque 2 × 1 200 = 2 400')]))
     + 'cada um está a <b>200</b> da média: o desvio é 200'),
    ('no exemplo: reajuste de 10%', '10% é 10 de cada 100: 100 em 1 000, 140 em 1 400'
     + salarios('1 100', ('1 320', '220'), '1 540')
     + contas(('média', [('média', f'{fr("1 100 + 1 540", 2)} = {fr("2 640", 2)}'), ('média', '1 320, porque 2 × 1 320 = 2 640')]),
              ('desvio', [('desvio', '1 540 − 1 320 = 220')]))
     + 'cresceram <b>10%</b>: 1 200 + 120 e 200 + 20'),
    ('no exemplo: abono de 100', 'os dois salários e a média <b>andam 100</b> juntos'
     + salarios('1 200', ('1 420', '220'), '1 640')
     + contas(('média', [('média', '1 320 + 100 = 1 420')]),
              ('desvio', [('desvio', '1 640 − 1 420 = 220')]))
     + 'o abono <b>aumenta a média</b><br>e <b>não muda o desvio</b>: as distâncias são as mesmas'),
    ('a empresa: o reajuste', contas(('10% da média', [('a mais', fr('10 × 2 500', 100)), ('a mais', f'{fr("25 000", 100)} = 250')]),
                                     ('média', [('média', '2 500 + 250 = <b>2 750</b>')]),
                                     ('10% do desvio', [('a mais', fr('10 × 300', 100)), ('a mais', f'{fr("3 000", 100)} = 30')]),
                                     ('desvio', [('DP', '300 + 30 = <b>330</b>')]))),
    ('a empresa: o abono', 'o abono soma na média, o desvio fica'
     + contas(('no fim', [('MÉDIA', '2 750 + AB'), ('DP', '330')]))
     + 'o enunciado diz o que é o CV:'
     + eq(('CV', 'coeficiente'), '=', (fr('DP', 'MÉDIA'), 'desvio sobre média'))),
    ('o que precisa acontecer', '<b>&lt;</b> quer dizer "menor que"<br>10% = 10 de cada 100'
     + eq((fr(10, 100), '10%'), '=', (fr('10 ÷ 10', '100 ÷ 10'), 'os dois ÷ 10'), '=', (fr(1, 10), '1 de cada 10'))
     + eq((fr(330, 'MÉDIA'), 'CV novo'), MENOR, (fr(1, 10), '10%'))),
    ('tirar a média de baixo', 'MÉDIA e 10 estão dividindo: <b>× MÉDIA</b> solta a de cá,<br>e <b>× 10</b> solta a de lá (são positivos: o &lt; não vira)'
     + eq((fr(f'330 × {risca("MÉDIA")}', risca('MÉDIA')), '× MÉDIA'), MENOR, (fr('MÉDIA', 10), '× MÉDIA'))
     + eq((f'330 × 10', '× 10'), MENOR, (fr(f'MÉDIA × {risca(10)}', risca(10)), '× 10'))
     + '330 × 10 = 3 300, então <b>3 300 &lt; MÉDIA</b>'),
    ('entra o abono', '3 300 &lt; MÉDIA, e a média no fim é 2 750 + AB (bloco 3)'
     + eq(('3 300', 'tem de passar'), MENOR, ('2 750 + AB', 'MÉDIA'))
     + 'tire 2 750 dos dois lados, para o AB ficar sozinho'
     + eq(('3 300 − 2 750', 'lado de cá'), MENOR, (f'{risca("2 750")} + AB {risca("− 2 750")}', 'lado de lá'))
     + '3 300 − 2 750 = 550, então <b>550 &lt; AB</b>'),
    ('550 serve?', '550 &lt; AB: o abono passa de 550. Teste o 550:'
     + contas(('com 550', [('MÉDIA', '2 750 + 550 = 3 300'),
                           ('CV', f'{fr(330, "3 300")} = {fr("330 ÷ 330", "3 300 ÷ 330")} = {fr(1, 10)}')]))
     + 'é <b>exatamente</b> 10%, não é menor: vai o <b>551</b>'),
    ('a resposta', contas(('com 551', [('MÉDIA', '2 750 + 551 = 3 301')]))
     + '330 repartido por 3 301 dá um pouco menos<br>do que repartido por 3 300: fica abaixo de 10% ✓'
     + eq(('AB', 'menor abono'), '=', ('R$ 551', 'alternativa B'))),
]
BLOCOS_ABONO = [('O que a questão dá', 2), ('Um exemplo', 3), ('A empresa', 2), ('O limite', 2), ('O abono', 3)]


# ================ 5. t⁴ ================
def px(u):
    return round(40 + (u + 2) * 31, 1)


def py(h):
    return round(104 - h * 7.5, 1)


def curva(*extra, altura=196, largura=390):
    # a parábola exata: o ponto de controle é o encontro das tangentes das pontas
    eixos = (traco(30, py(0), 360, py(0), CINZA, 1.5) + traco(px(0), 4, px(0), 180, CINZA, 1.5)
             + rotulo(374, py(0) + 5, 'u') + rotulo(px(0) + 14, 13, 'h'))
    arco_h = (f'<path d="M{px(-1.5)} {py(11.25)} Q{px(3)} {py(-29.25)} {px(7.5)} {py(11.25)}" fill="none" '
              f'stroke="#333" stroke-width="2.5"/>')
    return desenho(altura, eixos, arco_h, *extra, largura=largura)


def marca(u, h, cor=AMARELO):
    return bola(px(u), py(h), 5.5, cor)


def corte(h):
    return traco(30, py(h), 360, py(h), VERMELHO, 2)


T4, T2, U2 = 't<sup>4</sup>', 't<sup>2</sup>', 'u<sup>2</sup>'

quarta_aula = [
    abre('mat-ita-fun-00c', 20),
    ('o que a questão quer', f'a equação: <b>{T4} − 6{T2} + k = 0</b><br>'
                             f'{T4} é t × t × t × t; &nbsp; {T2} é t × t<br><b>6{T2}</b> é 6 × {T2}<br>'
                             '<b>k</b>: um inteiro de −10 a 20 (cada k faz uma equação)<br>'
                             '<b>solução</b>: um valor de t que faz a conta dar 0<br><br>'
                             'quer: em quantos valores de <b>k</b> há <b>exatamente 2</b> soluções'),
    ('trocar t × t por u', f'dê um nome: <b>u = {T2}</b>'
     + contas(('o t⁴', [(T4, f'(t × t) × (t × t)'), (T4, f'u × u = {U2}')]),
              ('a equação', [(f'{U2} − 6u + k', '0')]))
     + 'tire k dos dois lados'
     + eq((f'{U2} − 6u {risca("+ k")} {risca("− k")}', 'lado de cá'), '=', ('0 − k', 'lado de lá'))
     + f'<b>{U2} − 6u = −k</b><br>o lado de cá é o <b>h(u)</b> da questão'),
    ('o desenho de h', '<b>h(u)</b> = u × u − 6 × u<br>com u = 4: 16 − 24 = −8'
     + curva(marca(-1, 7), marca(0, 0), marca(3, -9), marca(4, -8), marca(6, 0), marca(7, 7),
             rotulo(px(-1) - 22, py(7), '7'), rotulo(px(7) + 22, py(7), '7'), rotulo(px(3), py(-9) + 18, '−9 (u = 3)'),
             rotulo(px(6) + 12, py(0) + 18, '6'), rotulo(px(4) + 22, py(-8) + 4, '−8'), largura=350)),
    ('quantos t cada u dá?', f'agora volte: t × t = u'
     + contas(('u positivo', [('t × t', '4'), ('t', '2 ou −2, pois (−2) × (−2) = 4')]),
              ('u zero', [('t × t', '0'), ('t', '0')]),
              ('u negativo', [('t × t', '−1'), ('t', 'nenhum')]))
     + 'um número vezes ele mesmo nunca dá negativo<br><br>'
       'u positivo: <b>2</b> soluções &nbsp; u = 0: <b>1</b> &nbsp; u negativo: <b>0</b>'),
    ('o plano', '<b>altura</b> no desenho = valor de h<br>cada k pede a altura −k, porque h(u) = −k<br>'
                '1) riscar a linha nessa altura<br>2) ver em quais u ela corta a curva<br>3) contar os t de cada u'
     + curva(corte(5), rotulo(195, py(5) - 7, 'altura −k'), marca(-0.74, 5), marca(6.74, 5))),
    ('k negativo', 'exemplo: <b>k = −7</b>, então −k = <b>7</b><br>a tabela mostra: h(−1) = 7 e h(7) = 7'
     + curva(corte(7), marca(-1, 7), marca(7, 7), rotulo(px(-1), py(7) - 10, 'u = −1'), rotulo(px(7), py(7) - 10, 'u = 7'))
     + contas(('soluções', [('u = −1', '0 valores de t'), ('u = 7', '2 valores de t'), ('total', '<b>2</b>: serve')]))),
    ('todos os k negativos', 'à esquerda de 0 e à direita de 6, a curva sai da altura 0<br>'
                             'e só sobe: h(−2) = 4 + 12 = 16 e h(8) = 64 − 48 = 16'
     + curva(corte(2), corte(10), marca(-0.32, 2), marca(6.32, 2), marca(-1.36, 10), marca(7.36, 10), largura=340)
     + 'passa por toda altura de 1 a 10, <b>uma vez de cada lado</b><br>k de −10 até −1: <b>10 valores</b> que servem'),
    ('k = 0 e k de 1 a 8', curva(corte(-5), marca(0, 0, VERDE), marca(6, 0, VERDE), marca(1, -5), marca(5, -5),
                                rotulo(335, py(-5) + 16, 'k = 5'))
     + contas(('k = 0', [('u', '0 ou 6'), ('soluções', '1 + 2 = 3: não')]),
              ('k = 5', [('u', '1 ou 5'), ('soluções', '2 + 2 = 4: não')]))
     + 'de 1 a 8, os dois u são positivos: 4 soluções'),
    ('k = 9 e acima', curva(corte(-9), marca(3, -9), rotulo(px(3), py(-9) + 18, 'só u = 3'))
     + contas(('k = 9', [('u', '3, positivo'), ('soluções', '<b>2</b>: serve')]))
     + 'k de 10 a 20: a linha passa <b>abaixo do fundo</b><br>não corta: 0 soluções'),
    ('juntando', contas(('servem', [('N', 'k negativos + o k = 9'), ('N', '10 + 1'), ('N', '<b>11</b>')]))
     + eq(('N', 'valores de k'), '=', ('11', 'alternativa D'))),
]
BLOCOS_QUARTA = [('O que a questão dá', 2), ('A troca', 2), ('De u para t', 2), ('Os k negativos', 2),
                 ('Os outros k', 2), ('A resposta', 1)]

AULAS = [
    ('mat-ita-esp-00d', 'Amostra no papel: as bolas de gude', bolas_aula, BLOCOS_BOLAS),
    ('mat-ita-est-00a', 'Amostra no papel: a média das turmas', turmas_aula, BLOCOS_TURMAS),
    ('mat-ita-est-00b', 'Amostra no papel: a mediana das notas', notas_aula, BLOCOS_NOTAS),
    ('mat-ita-est-00c', 'Amostra no papel: o abono da folha', abono_aula, BLOCOS_ABONO),
    ('mat-ita-fun-00c', 'Amostra no papel: a equação com t elevado a 4', quarta_aula, BLOCOS_QUARTA),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
