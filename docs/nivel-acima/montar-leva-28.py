# Leva 28 de aulas em blocos: Análise Combinatória e Probabilidade (6 questões).
# Cada aula ensina com um exemplo parecido; a conta da questão só aparece no bloco "Conferir".
# Uso: python3 docs/nivel-acima/montar-leva-28.py
import math
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

AZUL = '#bcd9f5'


def grande(t):
    return f'<div style="font-size:27px;margin:16px 0">{t}</div>'


def bola(x, y, cor=AZUL, r=9):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2"/>'


def curva(x1, x2, y, desvio):
    return (f'<path d="M{x1} {y} Q{(x1 + x2) / 2} {y + 2 * desvio} {x2} {y}" fill="none" '
            f'stroke="#333" stroke-width="2"/>')


def mapa(lugares, trechos):
    """Lugares em linha; cada trecho tem n caminhos (None = escondido)."""
    passo = 326 / (len(lugares) - 1)
    xs = [round(32 + passo * i, 1) for i in range(len(lugares))]
    partes = []
    for i, n in enumerate(trechos):
        a, b = xs[i] + 11, xs[i + 1] - 11
        if n is None:
            partes += [rotulo((a + b) / 2, 76, '?', 30)]
        else:
            partes += [curva(a, b, 70, (k - (n - 1) / 2) * 13) for k in range(n)]
    for x, nome in zip(xs, lugares):
        partes += [bola(x, 70), rotulo(x, 134, nome, 14)]
    return desenho(146, *partes, largura=470)


def poligono(pontos, cor):
    d = ' L'.join(f'{x} {y}' for x, y in pontos)
    return f'<path d="M{d} Z" style="fill:{cor}" stroke="none"/>'


def dentro(frente, dx, dy, k):
    """Dois prismas um dentro do outro. Devolve (frente, fundo) do grande e do pequeno."""
    fundo = [(x + dx, y + dy) for x, y in frente]
    todos = frente + fundo
    cx = sum(x for x, _ in todos) / len(todos)
    cy = sum(y for _, y in todos) / len(todos)

    def menor(ps):
        return [(round(cx + k * (x - cx), 1), round(cy + k * (y - cy), 1)) for x, y in ps]

    return (frente, fundo), (menor(frente), menor(fundo))


def hastes(grande_, pequeno, pintado=None):
    partes = [poligono(pintado, AMARELO)] if pintado else []
    n = len(grande_[0])
    for solido, cor, w in ((grande_, '#bbb', 6), (pequeno, '#222', 1.8)):
        for face in solido:
            partes += [traco(*face[i], *face[(i + 1) % n], cor=cor, w=w) for i in range(n)]
        partes += [traco(*solido[0][i], *solido[1][i], cor=cor, w=w) for i in range(n)]
    for f in (0, 1):
        partes += [traco(*grande_[f][i], *pequeno[f][i], cor='#777', w=3.5) for i in range(n)]
    return partes


# ================ q1: fantasia (tecidos e pedras) ================
def expr(a, b, sinal, c, d):
    return f'{fr(a, b)} {sinal} {fr(c, d)}'


def loja(nt, np_, leva_t, leva_p):
    partes = [rotulo(195, 18, f'{nt} tecidos: leva {leva_t}', 17)]
    ini = 195 - (nt * 36 - 10) / 2
    partes += [quadro(ini + 36 * i, 30, 26, cor=AZUL) for i in range(nt)]
    partes += [rotulo(195, 90, f'{np_} pedras: leva {leva_p}', 17)]
    por_linha = min(np_, 8)
    ini = 195 - (por_linha * 32) / 2 + 16
    partes += [bola(ini + 32 * (i % 8), 114 + 28 * (i // 8), AMARELO, 10) for i in range(np_)]
    return desenho(114 + 28 * ((np_ - 1) // 8) + 18, *partes)


q1 = [
    questao('Uma pessoa produzirá uma fantasia utilizando como materiais: 2 tipos de tecidos diferentes e 5 tipos '
            'distintos de pedras ornamentais. Essa pessoa tem à sua disposição 6 tecidos diferentes e 15 pedras '
            'ornamentais distintas.<br>A quantidade de fantasias com materiais diferentes que podem ser produzidas é '
            'representada pela expressão',
            [expr('6!', '4!2!', '×', '15!', '10!5!'), expr('6!', '4!2!', '+', '15!', '10!5!'),
             expr('6!', '2!', '×', '15!', '5!'), expr('6!', '2!', '+', '15!', '5!'), fr('21!', '7!14!')]),
    ('o desenho', loja(6, 15, 2, 5) + 'quer: <b>quantas fantasias diferentes</b><br>'
     'a resposta é uma <b>conta montada</b>, sem calcular<br>o sinal <b>!</b> se explica no bloco 3'),
    ('outra fantasia, para aprender', 'Esta é <b>parecida</b>, com outros números:<br><br>'
     '"Há <b>5</b> tecidos e <b>7</b> pedras. A fantasia leva <b>2</b> tecidos diferentes e <b>3</b> pedras diferentes.<br>'
     'Quantas fantasias dá?"' + loja(5, 7, 2, 3)),
    ('os 2 tecidos', 'chame os 5 tecidos de a, b, c, d, e<br>pegue um, depois outro'
     + eq(('5', 'jeitos de pegar o 1º'), '×', ('4', 'sobram para o 2º'), '=', ('20', 'jeitos, em ordem'))
     + '× porque <b>cada um</b> dos 5 primeiros<br>abre 4 escolhas para o segundo'),
    ('a ordem não importa', 'pegar <b>a depois b</b> ou <b>b depois a</b><br>dá a <b>mesma fantasia</b>'
     + grande('a b &nbsp; = &nbsp; b a')
     + 'nos 20, cada dupla apareceu <b>2 vezes</b>: divida por 2'
     + contas(('duplas', [('duplas', fr(20, 2)), ('duplas', '<b>10</b>, porque 2 × 10 = 20')]))),
    ('o sinal !', '<b>5!</b> se lê "5 fatorial":<br>multiplique do 5 descendo até o 1'
     + contas(('exemplos', [('5!', '5 × 4 × 3 × 2 × 1'), ('3!', '3 × 2 × 1'), ('2!', '2 × 1')]))),
    ('o 5 × 4 escrito com !', 'queremos só o <b>5 × 4</b>. O 5! tem um rabo a mais: 3 × 2 × 1<br>'
     'divida pelo rabo, que é o 3!, e corte'
     + contas(('cortar', [(fr('5!', '3!'), fr(f'5 × 4 × {risca("3 × 2 × 1")}', risca('3 × 2 × 1'))),
                          (fr('5!', '3!'), '<b>5 × 4</b>')]))
     + 'o <b>3</b> é quantos tecidos <b>ficam</b>: 5 − 2 = 3'),
    ('e a ordem repetida', 'falta dividir por 2, que é o <b>2!</b> (2 × 1 = 2)'
     + grande(f'{fr("5!", "3! 2!")}')
     + eq(('5', 'tecidos que há'), ' ', ('3', 'os que ficam'), ' ', ('2', 'os que vão'))
     + f'é a conta do bloco 2: 5 × 4 = 20, e {fr(20, 2)} = <b>10</b>'),
    ('as 3 pedras: em ordem', 'agora 3 pedras entre 7'
     + eq(('7', '1ª pedra'), '×', ('6', '2ª pedra'), '×', ('5', '3ª pedra'))
     + 'mas a mesma trinca a, b, c saiu em várias ordens:<br>3 escolhas para o 1º lugar, 2 para o 2º, 1 para o 3º'
     + grande('3 × 2 × 1 = 6 ordens, o <b>3!</b>')),
    ('as 3 pedras: com !', 'o rabo que sobra do 7! são os que ficam: 7 − 3 = <b>4</b>'
     + contas(('em ordem', [(fr('7!', '4!'), fr(f'7 × 6 × 5 × {risca("4!")}', risca('4!'))), (fr('7!', '4!'), '7 × 6 × 5')]))
     + 'e divide pelas 6 ordens, o 3!'
     + grande(fr('7!', '4! 3!'))),
    ('a mesma forma', 'serve para os dois grupos'
     + eq((fr('5!', '3! 2!'), 'tecidos: há 5, ficam 3, vão 2'))
     + eq((fr('7!', '4! 3!'), 'pedras: há 7, ficam 4, vão 3'))
     + 'embaixo, os dois números <b>somam</b> o de cima:<br>3 + 2 = 5 &nbsp;e&nbsp; 4 + 3 = 7'),
    ('juntar: × ou +?', '<b>cada</b> dupla de tecidos combina com <b>todas</b> as trincas de pedras<br>'
     'com 2 duplas e 3 trincas, dá para listar:'
     + grande('D1T1, D1T2, D1T3<br>D2T1, D2T2, D2T3')
     + '2 × 3 = <b>6</b> fantasias, e não 2 + 3 = 5<br>então é <b>×</b>'),
    ('o exemplo montado', grande(f'{fr("5!", "3! 2!")} × {fr("7!", "4! 3!")}')
     + 'essa é a resposta do exemplo: a conta <b>montada</b>'),
    ('agora o seu', '<b>1.</b> tecidos: quantos há, quantos vão, quantos ficam?<br><br>'
     '<b>2.</b> monte a fração com !<br><br><b>3.</b> faça o mesmo com as pedras<br><br>'
     '<b>4.</b> junte as duas com × ou +?<br><br>faça no papel e marque a alternativa'),
    ('os dois grupos', contas(('tecidos', [('ficam', '6 − 2 = 4'), ('TEC', fr('6!', '4! 2!'))]),
                              ('pedras', [('ficam', '15 − 5 = 10'), ('PED', fr('15!', '10! 5!'))]))
     + '<b>TEC</b>: duplas de tecido; <b>PED</b>: grupos de pedras<br>embaixo, 4! 2! é 4! <b>×</b> 2!'),
    ('a fantasia', 'cada escolha de tecido combina com todas as de pedra: <b>×</b>'
     + grande(expr('6!', '4!2!', '×', '15!', '10!5!'))
     + '<b>alternativa A</b>'),
]
B1 = [('A questão', 2), ('Os tecidos do exemplo', 3), ('Escrever com !', 3), ('As pedras', 3), ('Juntar', 2),
      ('Sua vez', 1), ('Conferir', 2)]

# ================ q2: brinquedo de hastes ================
CUBO_G, CUBO_P = dentro([(30, 75), (230, 75), (230, 275), (30, 275)], 75, -55, 0.45)
PRISMA_G, PRISMA_P = dentro([(20, 250), (230, 250), (125, 80)], 125, -45, 0.45)


def brinquedo(largura):
    return desenho(295, *hastes(CUBO_G, CUBO_P), largura=largura)


def prisma(pintado=None, largura=300):
    return svg('0 15 390 260', *hastes(PRISMA_G, PRISMA_P, pintado), estilo=f'max-width:{largura}px')


def moldura(pintar):
    fora = [(95, 10), (295, 10), (295, 210), (95, 210)]
    meio = [(160, 75), (230, 75), (230, 145), (160, 145)]
    partes = [poligono([fora[0], fora[1], meio[1], meio[0]], AMARELO)] if pintar else []
    for i in range(4):
        partes += [traco(*fora[i], *fora[(i + 1) % 4], cor='#bbb', w=6),
                   traco(*meio[i], *meio[(i + 1) % 4], cor='#222', w=2),
                   traco(*fora[i], *meio[i], cor='#777', w=3.5)]
    return svg('85 0 220 222', *partes, estilo='max-width:170px')


q2 = [
    ('a questão', '<div style="font-size:15px;line-height:1.3">Muitos brinquedos que frequentemente são encontrados em '
     'praças e parques públicos apresentam formatos de figuras geométricas bidimensionais e tridimensionais. Uma empresa '
     'foi contratada para desenvolver uma nova forma de brinquedo. A proposta apresentada pela empresa foi de uma '
     'estrutura formada apenas por hastes metálicas, conectadas umas às outras, como apresentado na figura. As hastes de '
     'mesma tonalidade e espessura são congruentes.</div>' + brinquedo(125) +
     '<div style="font-size:15px;line-height:1.3">Com base na proposta apresentada, quantas figuras geométricas planas '
     'de cada tipo são formadas pela união das hastes?</div>'
     '<div style="font-size:15px;line-height:1.35;margin-top:6px">A) 12 trapézios isósceles e 12 quadrados.<br>'
     'B) 24 trapézios isósceles e 12 quadrados.<br>C) 12 paralelogramos e 12 quadrados.<br>'
     'D) 8 trapézios isósceles e 12 quadrados.<br>E) 12 trapézios escalenos e 12 retângulos.</div>'),
    ('o desenho', brinquedo(300) + 'cinza claro grosso: um <b>cubo grande</b><br>preto fino: um <b>cubo pequeno</b> dentro<br>'
     'cinza escuro: hastes ligando <b>canto com canto</b><br><b>congruentes</b> = do mesmo tamanho'),
    ('primeiro no chato', 'um quadrado dentro de outro, cantos ligados' + moldura(False)
     + '<b>quadrados</b>: o grande e o pequeno, 1 + 1 = <b>2</b>'),
    ('a figura entre os dois', moldura(True) + 'o pedaço amarelo tem 4 lados:<br>o de cima e o de baixo são <b>paralelos</b> '
     '(nunca se encontram),<br>um comprido e um curto<br>os outros 2 são inclinados<br>4 lados com um par paralelo: '
     '<b>trapézio</b>'),
    ('qual trapézio', moldura(True) + 'os 2 lados inclinados são hastes <b>iguais</b>: trapézio <b>isósceles</b><br>'
     'se fossem diferentes, seria <b>escaleno</b><br><b>paralelogramo</b> pede 2 pares paralelos: aqui é só 1<br>'
     'há um trapézio <b>em cada lado</b> do quadrado: <b>4</b>'),
    ('outro brinquedo, em 3D', 'Este é <b>parecido</b> com o seu: um prisma de 3 lados (formato de barraca)<br>'
     'dentro de outro, cantos ligados. Todas as hastes de cada prisma são iguais' + prisma(largura=330)),
    ('as faces de um prisma', '<b>face</b> é cada "parede" da peça' + prisma(largura=240)
     + contas(('um prisma', [('triângulos', 'frente e fundo = 2'),
                             ('quadrados', 'chão e 2 telhados = 3')]))),
    ('os dois prismas', 'o pequeno tem as mesmas faces do grande'
     + contas(('quadrados', [('total', '3 do grande + 3 do pequeno'), ('total', '<b>6</b>')]),
              ('triângulos', [('total', '2 do grande + 2 do pequeno'), ('total', '<b>4</b>')]))),
    ('onde nasce cada trapézio', 'cada <b>aresta</b> (haste do prisma) do pequeno, a aresta igual do grande<br>'
     'e 2 hastes de ligação fecham um <b>trapézio</b>'
     + prisma([PRISMA_G[0][0], PRISMA_G[0][1], PRISMA_P[0][1], PRISMA_P[0][0]], 300)
     + 'então: quantas arestas, tantos trapézios'),
    ('contar as arestas', prisma(largura=240)
     + contas(('um prisma', [('arestas', '3 na frente + 3 no fundo + 3 ligando os dois'), ('arestas', '<b>9</b>')]))
     + 'exemplo: <b>9</b> trapézios, <b>6</b> quadrados e 4 triângulos<br>'
       'conte só as de <b>um</b> prisma: a do outro é o par dela, no mesmo trapézio'),
    ('agora o seu', 'no seu, são cubos<br><br><b>1.</b> quantas faces quadradas tem um cubo?<br><br>'
     '<b>2.</b> quantos quadrados nos dois cubos?<br><br><b>3.</b> quantas arestas tem um cubo?<br><br>'
     '<b>4.</b> que trapézio é?<br><br>faça no papel e marque a alternativa'),
    ('os quadrados', brinquedo(220)
     + contas(('um cubo', [('faces', 'frente, fundo, cima, baixo, 2 lados'), ('faces', '<b>6</b>')]),
              ('dois cubos', [('quadrados', '6 + 6 = <b>12</b>')]))),
    ('os trapézios', contas(('um cubo', [('arestas', '4 na frente + 4 no fundo + 4 ligando'), ('arestas', '<b>12</b>')]))
     + 'uma aresta, um trapézio: <b>12</b><br>os lados inclinados são iguais: <b>isósceles</b>'
     + grande('12 trapézios isósceles e 12 quadrados')
     + '<b>alternativa A</b>'),
]
B2 = [('A questão', 2), ('No chato', 3), ('Parecido: os quadrados', 3), ('Parecido: os trapézios', 2), ('Sua vez', 1),
      ('Conferir', 2)]


# ================ q3: Ás no baralho ================
def fichas(n, marcadas):
    ini = 195 - n * 22
    return desenho(50, *[bola(ini + 44 * i + 22, 25, AMARELO if i < marcadas else AZUL, 16) for i in range(n)])


def baralho40(pintar):
    nomes = ['A', '2', '3', '4', '5', '6', '7', 'Q', 'J', 'R']
    partes = []
    for l, naipe in enumerate(['copas', 'ouros', 'espadas', 'paus']):
        partes.append(rotulo(34, 25 + 42 * l, naipe, 14))
        for c, nome in enumerate(nomes):
            x, y = 72 + 31 * c, 4 + 42 * l
            partes.append(quadro(x, y, 25, 34, cor=AMARELO if pintar and nome == 'R' else '#fff'))
            partes.append(rotulo(x + 12.5, y + 23, nome, 14))
    return desenho(170, *partes, largura=470)


def um_naipe():
    partes = []
    for c, nome in enumerate(['A', '2', '3', '4', '5', '6', '7', 'Q', 'J', 'R']):
        partes += [quadro(42 + 31 * c, 8, 25, 34, cor=AMARELO if nome == 'R' else '#fff'), rotulo(54.5 + 31 * c, 31, nome, 14)]
    return desenho(50, *partes)


def naipes():
    partes = []
    for i, nome in enumerate(['copas', 'ouros', 'espadas', 'paus']):
        x = 40 + 85 * i
        partes += [quadro(x, 8, 55, 74, cor='#fff'), rotulo(x + 27.5, 53, '?', 24), rotulo(x + 27.5, 104, nome, 15)]
    return desenho(116, *partes)


q3 = [
    questao('Em um baralho de 52 cartas, qual é a probabilidade de retirar um Ás ao acaso?',
            [fr(1, 52), fr(1, 26), fr(1, 13), fr(1, 4), fr(4, 13)]),
    ('o desenho', 'o baralho de 52 cartas tem <b>4 naipes</b> (4 famílias):' + naipes()
     + 'cada naipe tem <b>1 Ás</b><br><b>ao acaso</b> = sem olhar: toda carta tem a mesma chance'),
    ('um caso pequeno', '5 fichas num saco, <b>1</b> amarela. Você pega sem olhar' + fichas(5, 1)
     + 'são <b>5</b> fichas que podem sair<br>só <b>1</b> serve'
     + grande(f'chance de amarela: {fr(1, 5)}')
     + 'lê "1 em 5"'),
    ('a conta com palavras', '<b>probabilidade</b> é essa chance em forma de fração'
     + eq(('P', 'probabilidade'), '=', (fr('SERVEM', 'TOTAL'), 'as que servem sobre todas'))
     + 'com 2 amarelas nas mesmas 5 fichas:' + fichas(5, 2)
     + eq(('P', 'amarela'), '=', (fr(2, 5), '2 servem, 5 no total'))),
    ('outro baralho, para aprender', 'Este é <b>parecido</b>:<br>"Um baralho tem <b>40</b> cartas: 4 naipes com 10 cada.<br>'
     'Qual é a probabilidade de retirar um <b>Rei</b> ao acaso?"' + baralho40(False).replace('max-width:470px', 'max-width:340px')
     + 'R = Rei'),
    ('quantas servem', baralho40(True) + 'um Rei em cada naipe'
     + eq(('SERVEM', 'os Reis'), '=', ('1 + 1 + 1 + 1', 'um por naipe'), '=', ('4', ''))),
    ('a fração', eq(('P', 'Rei'), '=', (fr('SERVEM', 'TOTAL'), 'a regra'))
     + eq(('P', 'Rei'), '=', (fr(4, 40), '4 Reis em 40 cartas'))
     + 'não pare aqui: dá para diminuir os dois números'),
    ('simplificar', 'divida o de cima <b>e</b> o de baixo por 4'
     + grande(f'{fr(4, 40)} = {fr("4 ÷ 4", "40 ÷ 4")} = {fr(1, 10)}')
     + f'{fr(4, 4)}: 4 × <b>1</b> = 4 &nbsp; e &nbsp; {fr(40, 4)}: 4 × <b>10</b> = 40'),
    ('o que quer dizer', 'olhe um naipe só: 10 cartas, 1 Rei' + um_naipe()
     + f'a mesma chance do baralho todo: <b>{fr(1, 10)}</b>'),
    ('agora o seu', '<b>1.</b> qual é o TOTAL de cartas?<br><br><b>2.</b> quantas SERVEM?<br><br>'
     '<b>3.</b> monte a fração<br><br><b>4.</b> divida em cima e embaixo pelo mesmo número<br><br>'
     'faça no papel e marque a alternativa'),
    ('a fração do Ás', naipes() + eq(('SERVEM', '1 Ás por naipe'), '=', ('4', ''))
     + eq(('P', 'Ás'), '=', (fr(4, 52), '4 Ases em 52'))),
    ('simplificando', grande(f'{fr(4, 52)} = {fr("4 ÷ 4", "52 ÷ 4")} = {fr(1, 13)}')
     + f'falta o 52 ÷ 4 de baixo: 4 vezes quanto dá 52?<br>4 × 10 = 40, faltam 52 − 40 = 12<br>4 × 3 = 12, então 10 + 3 = <b>13</b><br><br><b>alternativa C</b>'),
]
B3 = [('A questão', 2), ('O que é probabilidade', 2), ('Outro baralho', 3), ('Simplificar', 2), ('Sua vez', 1),
      ('Conferir', 2)]


# ================ q4: livros na prateleira ================
def estante(livros, vagas):
    cores = {'a': AZUL, 'b': AMARELO, 'c': '#cfe8c0', 'd': '#f3c6c6', '?': '#fff'}

    def fila(itens, y):
        ini = 195 - len(itens) * 22
        partes = []
        for i, nome in enumerate(itens):
            x = ini + 44 * i + 6
            partes += [quadro(x, y, 32, 62, cor=cores[nome]), rotulo(x + 16, y + 38, nome, 20)]
        return partes + [traco(ini - 5, y + 66, ini + 44 * len(itens) + 5, y + 66, w=4)]

    return desenho(176, *fila(livros, 6), *fila(['?'] * vagas, 98))


ARVORE = desenho(
    210,
    *[rotulo(x, 25, n, 22) for x, n in ((65, 'a'), (195, 'b'), (325, 'c'))],
    *[p for x, par in ((65, ('b', 'c')), (195, ('a', 'c')), (325, ('a', 'b')))
      for p in (traco(x - 8, 38, x - 30, 82), traco(x + 8, 38, x + 30, 82),
                rotulo(x - 33, 104, par[0], 22), rotulo(x + 33, 104, par[1], 22))],
    *[p for x, ult in ((32, 'c'), (98, 'b'), (162, 'c'), (228, 'a'), (292, 'b'), (358, 'a'))
      for p in (traco(x, 118, x, 160), rotulo(x, 184, ult, 22))])

q4 = [
    questao('Na análise combinatória, de quantas formas diferentes 4 livros podem ser organizados em uma prateleira?',
            ['4', '8', '16', '24', '256']),
    ('o desenho', estante(['a', 'b', 'c', 'd'], 4) + 'em cima, os 4 livros; embaixo, os 4 lugares<br>'
     'quer: <b>quantas ordens</b> diferentes dá para montar'),
    ('outra prateleira, para aprender', 'Esta é <b>parecida</b>:<br><br>"De quantas formas diferentes <b>3</b> livros '
     'podem ser organizados em uma prateleira?"' + estante(['a', 'b', 'c'], 3)),
    ('o 1º lugar', 'o 1º lugar pode receber <b>a</b>, <b>b</b> ou <b>c</b>'
     + estante(['a', 'b', 'c'], 3)
     + grande('1º lugar: <b>3</b> escolhas')),
    ('o 2º e o 3º', 'um livro já está na prateleira: não se usa de novo'
     + contas(('2º lugar', [('sobram', '3 − 1 = 2 livros')]),
              ('3º lugar', [('sobra', '2 − 1 = 1 livro')]))),
    ('por que multiplica', '<b>cada</b> escolha do 1º lugar abre 2 no 2º, e depois sobra 1' + ARVORE
     + 'as pontas de baixo: <b>6</b> caminhos'),
    ('a conta', eq(('3', '1º lugar'), '×', ('2', '2º lugar'), '×', ('1', '3º lugar'), '=', ('6', 'formas'))
     + '3 × 2 = 6, e 6 × 1 = 6'),
    ('conferindo na árvore', 'lendo cada caminho de cima para baixo:'
     + grande('abc &nbsp; acb<br>bac &nbsp; bca<br>cab &nbsp; cba')
     + 'são <b>6</b>, igual à conta'),
    ('o nome disso', 'trocar a ordem de todos se chama <b>permutação</b><br>e a conta tem um atalho de escrita, o <b>!</b>'
     + grande('3! = 3 × 2 × 1 = 6')
     + 'lê "3 fatorial": multiplica descendo até o 1'),
    ('agora o seu', '<b>1.</b> desenhe os 4 lugares<br><br><b>2.</b> quantos livros cabem no 1º?<br><br>'
     '<b>3.</b> e no 2º, 3º e 4º?<br><br><b>4.</b> multiplique<br><br>faça no papel e marque a alternativa'),
    ('os 4 lugares', estante(['a', 'b', 'c', 'd'], 4)
     + eq(('4', '1º'), '×', ('3', '2º'), '×', ('2', '3º'), '×', ('1', '4º'))),
    ('o resultado', contas(('passo a passo', [('formas', '4 × 3 × 2 × 1'), ('formas', '12 × 2 × 1'),
                                              ('formas', '24 × 1'), ('formas', '<b>24</b>')]))
     + '<b>alternativa D</b>'),
]
B4 = [('A questão', 2), ('Os lugares', 3), ('Multiplicar', 3), ('O nome', 1), ('Sua vez', 1), ('Conferir', 2)]

# ================ p02: trilhas do parque ================
PARQUE = ['portaria', 'lago', 'mirante', 'cachoeira', 'saída']
PEQUENO = ['A', 'B', 'C']

p02 = [
    questao('Num parque, o passeio vai da portaria ao lago, do lago ao mirante, do mirante à cachoeira e da cachoeira à '
            'saída, nessa ordem. Da portaria ao lago há 4 trilhas, e da cachoeira à saída há 3. O mapa não mostra quantas '
            'trilhas ligam o lago ao mirante nem o mirante à cachoeira, mas há mais trilhas entre o lago e o mirante. Ao '
            'todo, há 84 caminhos diferentes da portaria até a saída.<br>O número de trilhas entre o lago e o mirante é',
            ['12', '7', '77', '21', '28']),
    ('o mapa', mapa(PARQUE, [4, None, None, 3]) + 'quer: quantas trilhas há do <b>lago ao mirante</b><br>'
     'o <b>84</b> conta <b>caminhos inteiros</b>, da portaria à saída'),
    ('um mapa pequeno', '2 trilhas de A até B, e 3 de B até C' + mapa(PEQUENO, [2, 3])
     + 'pegando a 1ª trilha, você ainda tem 3 para seguir<br>pegando a 2ª, mais 3'
     + eq(('2', 'de A a B'), '×', ('3', 'de B a C'), '=', ('6', 'caminhos'))),
    ('mais trechos', 'com mais um trecho de 2 trilhas, cada um dos 6 caminhos abre 2'
     + eq(('6', 'até C'), '×', ('2', 'de C a D'), '=', ('12', 'caminhos'))
     + 'regra: <b>multiplique</b> as trilhas de todos os trechos'),
    ('outro parque, para aprender', 'Este é <b>parecido</b>:<br>"Da portaria ao lago há <b>2</b> trilhas e da cachoeira '
     'à saída há <b>5</b>.<br>Há mais trilhas do lago ao mirante do que do mirante à cachoeira. Ao todo são <b>30</b> '
     'caminhos. Quantas há do lago ao mirante?"' + mapa(PARQUE, [2, None, None, 5]).replace('max-width:470px', 'max-width:400px')),
    ('montar a conta', 'se os escondidos fossem 2 e 2, daria 2 × 2 × 2 × 5 = 40<br>não sabemos os dois: damos um nome a cada'
     + eq(('LM', 'lago → mirante'), ' ', ('MC', 'mirante → cachoeira'))
     + grande('2 × LM × MC × 5 = 30')),
    ('juntar os conhecidos', 'numa multiplicação a ordem não muda o resultado'
     + contas(('exemplo', [('conta', '2 × LM × MC × 5 = 30'), ('2 × 5', '10'), ('conta', '10 × LM × MC = 30')]))),
    ('tirar o 10', 'para LM × MC ficar sozinho, divida <b>os dois lados</b> por 10'
     + grande(f'{fr(risca(10) + " × LM × MC", risca(10))} = {fr(30, 10)}')
     + f'{fr(30, 10)}: quanto vezes 10 dá 30? 10 × <b>3</b> = 30'
     + grande('LM × MC = 3')),
    ('que par dá 3', 'trilha é número inteiro. Só dois pares dão 3:'
     + contas(('par 1', [('LM × MC', '3 × 1 = 3')]), ('par 2', [('LM × MC', '1 × 3 = 3')]))
     + 'o texto diz: <b>mais</b> trilhas do lago ao mirante<br>3 é maior que 1: <b>LM = 3</b> e MC = 1'),
    ('tira-prova', mapa(PARQUE, [2, 3, 1, 5])
     + contas(('caminhos', [('total', '2 × 3 × 1 × 5'), ('total', '6 × 1 × 5'), ('total', '<b>30</b>')]))
     + 'bate com o exemplo'),
    ('agora o seu', '<b>1.</b> escreva a conta com LM e MC<br><br><b>2.</b> multiplique os dois números conhecidos<br><br>'
     '<b>3.</b> divida os dois lados<br><br><b>4.</b> ache o par e releia qual é maior<br><br>'
     'faça no papel e marque a alternativa'),
    ('a conta do seu', contas(('montar', [('4 × LM × MC × 3', '84')]),
                              ('4 × 3 = 12', [('12 × LM × MC', '84')]),
                              ('dividir por 12', [('LM × MC', fr(84, 12))]))
     + 'a fração é 84 ÷ 12: 12 vezes quanto dá 84?<br>10 × 7 = 70 e 2 × 7 = 14<br>70 + 14 = 84, então 12 × <b>7</b> = 84'),
    ('o par', grande('LM × MC = 7')
     + 'só dão 7: 7 × 1 e 1 × 7<br>mais trilhas do lago ao mirante: <b>LM = 7</b>, MC = 1<br><br>'
       'tira-prova: 4 × 7 × 1 × 3 = 28 × 3 = <b>84</b><br><br><b>alternativa B</b>'),
]
BP02 = [('A questão', 2), ('Por que multiplica', 2), ('Outro parque: montar', 3), ('Outro parque: achar', 3),
        ('Sua vez', 1), ('Conferir', 2)]

# ================ p04: estradas do ônibus ================
CIDADES = ['A', 'B', 'C', 'D', 'E']

p04 = [
    questao('Um ônibus vai da cidade A à cidade E passando, nesta ordem, por B, C e D. De A a B há 3 estradas, e de D a E '
            'há 4. O mapa não mostra quantas estradas ligam B a C nem C a D, mas há menos estradas entre C e D do que '
            'entre B e C. Ao todo existem 132 rotas diferentes de A até E.<br>O número de estradas entre C e D é',
            ['11', '12', '33', '7', '1']),
    ('o mapa', mapa(CIDADES, [3, None, None, 4]) + 'quer: quantas estradas há de <b>C a D</b><br>'
     'uma <b>rota</b> é uma viagem inteira, de A até E'),
    ('outro mapa, para aprender', 'Este é <b>parecido</b>:<br><br>"De A a B há <b>2</b> estradas e de D a E há <b>5</b>.<br>'
     'Há menos estradas de C a D do que de B a C.<br>São <b>50</b> rotas. Quantas estradas há de <b>B a C</b>?"'
     + mapa(CIDADES, [2, None, None, 5])),
    ('só as pontas', 'comece com o que o mapa mostra. Cada uma das 2 estradas do começo<br>pode terminar por qualquer '
     'uma das 5 do fim' + eq(('2', 'de A a B'), '×', ('5', 'de D a E'), '=', ('10', 'jeitos nas pontas'))),
    ('o meio escondido', 'cada um desses 10 jeitos ainda se abre no meio<br>chute: 2 estradas de B a C e 1 de C a D'
     + contas(('chute', [('rotas', '10 × 2 × 1'), ('rotas', '20, e o exemplo pede 50')]))
     + 'então o meio, junto, tem de ser outro número'),
    ('a conta', 'cada trecho escondido ganha o nome das cidades'
     + eq(('BC', 'estradas B → C'), ' ', ('CD', 'estradas C → D'))
     + grande('10 × BC × CD = 50')),
    ('quanto vale o meio', 'divida <b>os dois lados</b> por 10'
     + grande(f'{fr(risca(10) + " × BC × CD", risca(10))} = {fr(50, 10)}')
     + f'{fr(50, 10)}: quanto vezes 10 dá 50? 10 × <b>5</b> = 50'
     + grande('BC × CD = 5')),
    ('qual é qual', contas(('par 1', [('BC × CD', '5 × 1 = 5')]), ('par 2', [('BC × CD', '1 × 5 = 5')]))
     + '<b>menos</b> estradas de C a D: CD é o menor<br>fica o par 1: <b>BC = 5</b> e <b>CD = 1</b><br><br>'
       'o exemplo pede B a C: <b>5</b><br>leia qual trecho a pergunta quer'),
    ('tira-prova', mapa(CIDADES, [2, 5, 1, 5])
     + contas(('rotas', [('total', '2 × 5 × 1 × 5'), ('total', '10 × 1 × 5'), ('total', '<b>50</b>')]))),
    ('agora o seu', '<b>1.</b> multiplique as pontas<br><br><b>2.</b> escreva a conta com BC e CD<br><br>'
     '<b>3.</b> divida os dois lados<br><br><b>4.</b> qual trecho a pergunta quer?<br><br>'
     'faça no papel e marque a alternativa'),
    ('a conta do seu', contas(('pontas', [('3 × 4', '12')]),
                              ('montar', [('12 × BC × CD', '132')]),
                              ('dividir por 12', [('BC × CD', fr(132, 12))]))
     + 'a fração é 132 ÷ 12: 12 vezes quanto dá 132?<br>12 × 10 = 120, faltam 132 − 120 = 12<br>12 × <b>11</b> = 132'),
    ('o par', grande('BC × CD = 11')
     + 'só dão 11: 11 × 1 e 1 × 11<br>CD é o menor: BC = 11 e <b>CD = 1</b><br><br>'
       'tira-prova: 3 × 11 × 1 × 4 = 33 × 4 = <b>132</b><br><br><b>alternativa E</b>'),
]
BP04 = [('A questão', 2), ('Outro mapa', 3), ('Achar o meio', 3), ('Conferindo o exemplo', 1), ('Sua vez', 1),
        ('Conferir', 2)]

AULAS = [
    ('mat-com-q1', 'Fantasia: tecidos e pedras, no papel', q1, B1),
    ('mat-com-q2', 'Brinquedo de hastes, no papel', q2, B2),
    ('mat-com-q3', 'O Ás do baralho, no papel', q3, B3),
    ('mat-com-q4', 'Livros na prateleira, no papel', q4, B4),
    ('mat-com-p02', 'Trilhas do parque, no papel', p02, BP02),
    ('mat-com-p04', 'Estradas do ônibus, no papel', p04, BP04),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
