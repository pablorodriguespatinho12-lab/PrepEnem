# Leva 29 de aulas em blocos: contagem e probabilidade (6 questões da escada).
# Cada aula ensina com um exemplo parecido; a conta da questão só aparece no bloco "Conferir".
# Uso: python3 docs/nivel-acima/montar-leva-29.py
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

AZUL = '#bcd9f5'
VERMELHO = '#e89b93'
VERDE = '#cfe8c0'


def grande(t):
    return f'<div style="font-size:27px;margin:16px 0">{t}</div>'


def bola(x, y, cor=AZUL, r=15):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2"/>'


def bolas(*cores):
    ini = 195 - len(cores) * 22
    return desenho(50, *[bola(ini + 44 * i + 22, 25, c) for i, c in enumerate(cores)])


def grupos(nome_a, a, nome_b, b):
    """Duas fileiras de caixinhas: quantas opções há de cada coisa."""
    partes = []
    for y, nome, n, cor in ((24, nome_a, a, AMARELO), (92, nome_b, b, AZUL)):
        partes.append(rotulo(195, y - 8, f'{n} {nome}', 17))
        ini = 195 - (n * 44 - 12) / 2
        partes += [quadro(ini + 44 * i, y, 32, cor=cor) for i in range(n)]
    return desenho(132, *partes)


def agora(*passos):
    return ''.join(f'<b>{i}.</b> {p}<br><br>' for i, p in enumerate(passos, 1)) + 'faça no papel e marque a alternativa'


# ================ e01: sanduíches (árvore) ================
def arvore(pontas, ramos):
    """Cada opção do 1º grupo se abre em todas as do 2º."""
    larg = 390 / len(pontas)
    partes = []
    for i, nome in enumerate(pontas):
        cx = larg * (i + 0.5)
        partes.append(rotulo(cx, 22, nome, 17))
        passo = larg / (len(ramos) + 0.2)
        for j, r in enumerate(ramos):
            x = round(cx + (j - (len(ramos) - 1) / 2) * passo, 1)
            partes += [traco(cx, 34, x, 84), rotulo(x, 108, r, 16)]
    return desenho(118, *partes, largura=460)


e01 = [
    questao('Uma lanchonete tem 3 tipos de pão e 4 tipos de recheio. Quantos sanduíches diferentes dá para montar com '
            '1 pão e 1 recheio?', ['12', '7', '34', '1', '24']),
    ('o desenho', grupos('pães', 3, 'recheios', 4) + 'o sanduíche leva <b>1 de cima</b> e <b>1 de baixo</b><br>'
     'quer: quantos sanduíches <b>diferentes</b>'),
    ('outra lanchonete, para aprender', 'Esta é <b>parecida</b>:<br><br>"Há <b>2</b> pães e <b>3</b> recheios. Quantos '
     'sanduíches com 1 pão e 1 recheio?"' + grupos('pães', 2, 'recheios', 3)),
    ('o 1º pão', 'pegue o pão <b>A</b> e troque só o recheio (x, y, z)' + arvore(['pão A'], ['x', 'y', 'z'])
     + 'com 1 pão: <b>3</b> sanduíches'),
    ('o outro pão', arvore(['pão A', 'pão B'], ['x', 'y', 'z'])
     + 'o pão B abre os mesmos 3<br>' + eq(('3', 'com o pão A'), '+', ('3', 'com o pão B'), '=', ('6', 'sanduíches'))),
    ('a conta curta', 'somar 3 duas vezes é <b>2 × 3</b>'
     + eq(('PÃO', 'quantos pães'), '×', ('REC', 'quantos recheios'), '=', ('SAN', 'sanduíches'))
     + eq(('2', 'pães'), '×', ('3', 'recheios'), '=', ('6', 'sanduíches'))),
    ('× ou +?', '2 + 3 = 5 só conta as <b>peças</b> na prateleira<br>o sanduíche é um <b>par</b>: pão com recheio'
     + grande('Ax, Ay, Az<br>Bx, By, Bz') + 'são <b>6</b> pares, e não 5'),
    ('agora o seu', agora('quantos pães há?', 'cada pão abre quantos sanduíches?', 'monte PÃO × REC')),
    ('a árvore do seu', arvore(['pão A', 'pão B', 'pão C'], ['w', 'x', 'y', 'z'])
     + 'w, x, y, z: os <b>4</b> recheios<br>cada um dos 3 pães abre <b>4</b>'),
    ('o resultado', eq(('SAN', 'sanduíches'), '=', ('3 × 4', 'PÃO × REC'), '=', ('12', ''))
     + 'tira-prova: 4 + 4 + 4 = 12<br><br><b>alternativa A</b>'),
]
B1 = [('A questão', 2), ('Outra lanchonete', 3), ('A conta', 2), ('Sua vez', 1), ('Conferir', 2)]


# ================ e03: salgado e suco (tabela) ================
def tabela(linhas, colunas, cheia=True, parte=None):
    cel = 'border:1.5px solid #333;padding:6px 11px;text-align:center'
    topo = f'<tr><td style="{cel}"></td>' + ''.join(f'<td style="{cel}"><b>{c}</b></td>' for c in colunas) + '</tr>'
    corpo = ''
    for i, l in enumerate(linhas):
        corpo += f'<tr><td style="{cel}"><b>{l}</b></td>' + ''.join(
            f'<td style="{cel}">{l[-1] + c[-1] if cheia and (parte is None or i < parte) else "&nbsp;"}</td>'
            for c in colunas) + '</tr>'
    return f'<table style="margin:14px auto;border-collapse:collapse;font-size:18px">{topo}{corpo}</table>'


CAMISAS = ['camisa A', 'camisa B', 'camisa C']
CALCAS = ['calça 1', 'calça 2', 'calça 3', 'calça 4', 'calça 5']

e03 = [
    questao('Numa cantina, o lanche é montado com 1 salgado e 1 suco. Há 4 tipos de salgado e 3 tipos de suco. De '
            'quantas maneiras diferentes dá para montar o lanche?', ['7', '4', '64', '12', '24']),
    ('o desenho', grupos('salgados', 4, 'sucos', 3) + 'o lanche é um <b>par</b>: 1 salgado com 1 suco<br>'
     'quer: quantos pares <b>diferentes</b>'),
    ('outro par, para aprender', 'Este é <b>parecido</b>, com roupa:<br><br>"Há <b>3</b> camisas e <b>5</b> calças. De '
     'quantas maneiras dá para se vestir com 1 camisa e 1 calça?"' + grupos('camisas', 3, 'calças', 5)),
    ('uma linha', 'faça uma tabela. Comece só com a camisa A' + tabela(CAMISAS, CALCAS, parte=1)
     + '"A1" é camisa A com calça 1<br>só a camisa A já dá <b>5</b> maneiras'),
    ('a tabela cheia', tabela(CAMISAS, CALCAS) + '3 linhas, cada uma com 5'
     + eq(('5 + 5 + 5', 'linha por linha'), '=', ('15', 'maneiras'))),
    ('a conta curta', eq(('CAM', 'quantas camisas'), '×', ('CAL', 'quantas calças'), '=', ('MAN', 'maneiras'))
     + eq(('3', 'camisas'), '×', ('5', 'calças'), '=', ('15', 'maneiras'))
     + 'linhas × colunas da tabela'),
    ('agora o seu', agora('desenhe a tabela: salgados nas linhas, sucos nas colunas', 'quantas casas tem cada linha?',
                          'monte SAL × SUC')),
    ('a tabela do seu', tabela(['salgado A', 'salgado B', 'salgado C', 'salgado D'], ['suco 1', 'suco 2', 'suco 3'])
     + '4 linhas, cada uma com <b>3</b>'),
    ('o resultado', eq(('MAN', 'maneiras'), '=', ('4 × 3', 'SAL × SUC'), '=', ('12', ''))
     + 'tira-prova: 3 + 3 + 3 + 3 = 12<br><br><b>alternativa D</b>'),
]
B3 = [('A questão', 2), ('A tabela', 3), ('A conta', 1), ('Sua vez', 1), ('Conferir', 2)]


# ================ e02: dado ================
def faces(nomes, *marcadas):
    ini = 195 - len(nomes) * 23
    partes = []
    for i, n in enumerate(nomes):
        x = ini + 46 * i + 5
        partes += [quadro(x, 6, 36, cor=AMARELO if n in marcadas else '#fff'), rotulo(x + 18, 31, n, 20)]
    return desenho(50, *partes, largura=430)


OITO = [1, 2, 3, 4, 5, 6, 7, 8]
SEIS = [1, 2, 3, 4, 5, 6]

e02 = [
    questao('Num dado comum de 6 faces, qual é a chance de sair o número 5?',
            [fr(1, 5), fr(5, 6), fr(1, 2), fr(1, 6), '5%']),
    ('o desenho', 'as 6 faces do dado, uma ao lado da outra' + faces(SEIS)
     + 'ao jogar, <b>uma</b> delas sai, e todas têm a mesma chance<br>quer: a chance de ser a do <b>5</b>'),
    ('outro dado, para aprender', 'Este é <b>parecido</b>:<br><br>"Num dado de <b>8</b> faces, numeradas de 1 a 8, qual é '
     'a chance de sair o número <b>3</b>?"' + faces(OITO)),
    ('o que pode sair', faces(OITO) + 'podem sair <b>8</b> faces diferentes' + grande('TOTAL = 8')),
    ('o que serve', faces(OITO, 3) + 'quantas faces têm o 3? <b>uma</b>' + grande('SERVEM = 1')
     + 'o <b>3</b> é o <b>nome</b> da face, não é quantidade de faces'),
    ('a fração', eq(('CHANCE', 'de sair o 3'), '=', (fr('SERVEM', 'TOTAL'), 'faces que servem sobre todas'))
     + eq(('CHANCE', 'de sair o 3'), '=', (fr(1, 8), '1 serve, 8 no total'))
     + 'lê "1 em 8"'),
    ('se servissem duas', '"sair o 3 <b>ou</b> o 4": agora duas faces servem' + faces(OITO, 3, 4) + eq(('SERVEM', 'o 3 e o 4'), '=', ('1 + 1', ''), '=', ('2', ''))
     + eq(('CHANCE', '3 ou 4'), '=', (fr(2, 8), '2 em 8'))
     + 'em cima vai <b>quantas faces</b>, nunca o número escrito nelas'),
    ('agora o seu', agora('qual é o TOTAL de faces?', 'quantas faces SERVEM?', 'monte a fração')),
    ('o que serve no seu', faces(SEIS, 5) + eq(('SERVEM', 'só a face 5'), '=', ('1', ''))
     + eq(('TOTAL', 'faces do dado'), '=', ('6', ''))),
    ('a chance', eq(('CHANCE', 'de sair o 5'), '=', (fr(1, 6), 'SERVEM sobre TOTAL'))
     + 'lê "1 em 6"<br><br><b>alternativa D</b>'),
]
B2 = [('A questão', 2), ('Outro dado', 3), ('A fração', 2), ('Sua vez', 1), ('Conferir', 2)]


# ================ j01: duas vermelhas ================
def pares(n, cor_de):
    """Grade 1ª bola x 2ª bola, sem a mesma bola duas vezes; pinta os pares que servem."""
    lado, x0, y0 = 30, 195 - n * 15 + 15, 62
    partes = [rotulo(x0 + n * 15, 16, '2ª bola', 15), rotulo(x0 - 80, y0 + n * 15, '1ª bola', 15)]
    for i in range(n):
        partes += [bola(x0 + lado * i + 15, 42, cor_de(i), 10), bola(x0 - 22, y0 + lado * i + 15, cor_de(i), 10)]
        for j in range(n):
            if i != j:
                serve = cor_de(i) == cor_de(j) == cor_de(0)
                partes.append(quadro(x0 + lado * j + 2, y0 + lado * i + 2, 26, cor=AMARELO if serve else '#fff'))
    return desenho(y0 + n * lado + 4, *partes, largura=390 if n < 6 else 340)


def verm3(i):
    return VERMELHO if i < 3 else AZUL


def amar3(i):
    return AMARELO if i < 3 else VERDE


SEIS_BOLAS = [AMARELO] * 3 + [VERDE] * 3

j01 = [
    questao('Numa caixa há 3 bolas vermelhas e 2 azuis, todas iguais ao toque. Uma pessoa tira 2 bolas, uma depois da '
            'outra, sem devolver a primeira. Qual é a probabilidade de as duas serem vermelhas?',
            ['36%', '30%', '60%', '15%', '40%']),
    ('o desenho', bolas(*[VERMELHO] * 3, *[AZUL] * 2) + '3 vermelhas e 2 azuis: 3 + 2 = <b>5</b> bolas<br>'
     '"iguais ao toque": não dá para escolher pela mão<br>"sem devolver": a 1ª fica <b>fora</b> da caixa<br>'
     'quer: a chance de <b>as duas</b> saírem vermelhas'),
    ('outra caixa, para aprender', 'Esta é <b>parecida</b>:<br><br>"Há <b>3</b> bolas amarelas e <b>3</b> verdes. Tiram-se 2, '
     'sem devolver a primeira. Qual é a probabilidade de as duas serem amarelas?"' + bolas(*SEIS_BOLAS)),
    ('todos os pares', '<b>par</b>: as 2 bolas tiradas<br>na 1ª tirada há 6 bolas; sobram 6 − 1 = <b>5</b> para a 2ª<br>cada 1ª bola abre 5 segundas'
     + eq(('6', '1ª bola'), '×', ('5', '2ª bola'), '=', ('30', 'TOTAL de pares'))),
    ('os pares que servem', 'só amarelas: 3 na 1ª; sobram 3 − 1 = <b>2</b> para a 2ª'
     + eq(('3', '1ª amarela'), '×', ('2', '2ª amarela'), '=', ('6', 'pares que SERVEM'))),
    ('os pares desenhados', pares(6, amar3) + 'cada quadradinho é um par: são 30<br>os 6 pintados são amarela com amarela'),
    ('a fração', eq(('CHANCE', 'duas amarelas'), '=', (fr('SERVEM', 'TOTAL'), 'pares que servem sobre todos'))
     + eq(('CHANCE', 'duas amarelas'), '=', (fr(6, 30), '6 em 30'))),
    ('simplificar', 'divida o de cima <b>e</b> o de baixo por 6'
     + grande(f'{fr(6, 30)} = {fr("6 ÷ 6", "30 ÷ 6")} = {fr(1, 5)}')
     + '6 sobre 6: 6 vezes quanto dá 6? 6 × <b>1</b> = 6<br>30 sobre 6: 6 vezes quanto dá 30? 6 × <b>5</b> = 30'),
    ('virar porcentagem', '<b>%</b> quer dizer "de cada 100"<br>de 5 para chegar em 100: 5 × <b>20</b> = 100<br>'
     'multiplique em cima e embaixo por 20'
     + grande(f'{fr(1, 5)} = {fr("1 × 20", "5 × 20")} = {fr(20, 100)} = <b>20%</b>')
     + f'de volta: {fr(20, 100)} = {fr("20 ÷ 20", "100 ÷ 20")}, o mesmo {fr(1, 5)}'),
    ('agora o seu', agora('quantas bolas na 1ª tirada? e na 2ª?', 'quantos pares ao todo?',
                          'quantos pares só de vermelhas?', 'monte a fração e passe para %')),
    ('os pares do seu', contas(('todos', [('TOTAL', '5 × 4'), ('TOTAL', '<b>20</b>')]),
                               ('vermelhas', [('SERVEM', '3 × 2'), ('SERVEM', '<b>6</b>')]))
     + pares(5, verm3).replace('max-width:390px', 'max-width:250px')),
    ('a porcentagem', grande(f'{fr(6, 20)} = {fr("6 ÷ 2", "20 ÷ 2")} = {fr(3, 10)}')
     + '6 sobre 2: 2 vezes quanto dá 6? 2 × <b>3</b> = 6<br>20 sobre 2: 2 vezes quanto dá 20? 2 × <b>10</b> = 20<br>'
       'de 10 para 100: 10 × 10 = 100'
     + grande(f'{fr("3 × 10", "10 × 10")} = {fr(30, 100)} = <b>30%</b>') + '<b>alternativa B</b>'),
]
BJ1 = [('A questão', 2), ('Contar os pares', 3), ('A fração', 3), ('Porcentagem', 1), ('Sua vez', 1), ('Conferir', 2)]


# ================ j02: apertos de mão ================
def roda(apertos):
    """4 pessoas nos cantos; 'apertos' diz quais linhas aparecem."""
    p = {'a': (120, 40), 'b': (270, 40), 'c': (270, 170), 'd': (120, 170)}
    fora = {'a': (88, 34), 'b': (302, 34), 'c': (302, 188), 'd': (88, 188)}
    partes = [traco(*p[x], *p[y]) for x, y in apertos]
    for n in p:
        partes += [bola(*p[n], AZUL, 11), rotulo(*fora[n], n, 20)]
    return desenho(200, *partes, largura=300)


TODOS = ['ab', 'ac', 'ad', 'bc', 'bd', 'cd']

j02 = [
    questao('No fim de uma reunião, cada pessoa apertou a mão de todas as outras uma única vez. Ao todo, foram 45 apertos '
            'de mão. Quantas pessoas estavam na reunião?', ['9', '45', '10', '90', '15']),
    ('o desenho', roda(['ab']) + 'cada bolinha é uma pessoa; cada <b>linha</b> é um aperto<br>'
     'o enunciado dá os apertos: <b>45</b><br>quer: quantas <b>pessoas</b>'),
    ('uma reunião pequena', '4 pessoas. A pessoa <b>a</b> aperta a mão das outras' + roda(['ab', 'ac', 'ad'])
     + '4 − 1 = <b>3</b> apertos (ninguém aperta a própria mão)'),
    ('cada uma faz 3', roda(TODOS)
     + eq(('4', 'pessoas'), '×', ('3', 'apertos de cada uma'), '=', ('12', 'contagens'))
     + 'mas no desenho só há <b>6</b> linhas'),
    ('contou em dobro', 'o aperto de a com b entrou na conta do <b>a</b> e na do <b>b</b><br>é um só: divida por 2'
     + grande(f'{fr(12, 2)} = <b>6</b> apertos')
     + '12 sobre 2: 2 vezes quanto dá 12? 2 × <b>6</b> = 12'),
    ('com uma palavra no lugar', 'com 4 pessoas: ' + fr('4 × 3', 2) + '. Com 5 pessoas: ' + fr('5 × 4', 2)
     + '<br>para um número qualquer, <b>PES</b> (quantas pessoas)'
     + grande(f'{fr("PES × (PES − 1)", 2)} = APERTOS')
     + '(PES − 1) são as <b>outras</b> pessoas'),
    ('outra reunião, para aprender', 'Esta é <b>parecida</b> com a sua:<br><br>"Cada pessoa apertou a mão de todas as outras '
     'uma vez. Foram <b>21</b> apertos. Quantas pessoas havia?"'
     + grande(f'{fr("PES × (PES − 1)", 2)} = 21')),
    ('tirar o 2 de baixo', 'multiplique <b>os dois lados</b> por 2'
     + grande(f'{fr("PES × (PES − 1) × " + risca(2), risca(2))} = 21 × 2')
     + grande('PES × (PES − 1) = 42')),
    ('procurar os vizinhos', 'PES e PES − 1 são <b>vizinhos</b>, como 5 e 4. Teste:'
     + contas(('PES = 5', [('5 × 4', '20, pouco')]), ('PES = 6', [('6 × 5', '30, pouco')]),
              ('PES = 7', [('7 × 6', '<b>42</b>, serve')]))
     + 'depois do 7 só passa de 42 (8 × 7 = 56)<br>havia <b>7</b> pessoas'),
    ('agora o seu', agora('escreva a conta com PES', 'multiplique os dois lados por 2',
                          'ache os dois vizinhos', 'qual dos dois é o PES?')),
    ('a conta do seu', grande(f'{fr("PES × (PES − 1)", 2)} = 45')
     + grande(f'{fr("PES × (PES − 1) × " + risca(2), risca(2))} = 45 × 2')
     + grande('PES × (PES − 1) = 90')),
    ('os vizinhos', contas(('PES = 9', [('9 × 8', '72, pouco')]), ('PES = 10', [('10 × 9', '<b>90</b>, serve')]))
     + '<b>PES = 10</b>, o maior dos dois vizinhos<br>tira-prova: ' + f'{fr("10 × 9", 2)} = {fr(90, 2)}'
     + '<br>90 sobre 2: 2 vezes quanto dá 90? 2 × <b>45</b> = 90<br><br><b>alternativa C</b>'),
]
BJ2 = [('A questão', 2), ('Reunião pequena', 3), ('A conta', 1), ('Outra reunião', 3), ('Sua vez', 1), ('Conferir', 2)]


# ================ e04: pódio ================
def podio(nomes):
    """3 degraus: 2º, 1º, 3º. 'nomes' vai em cima de cada um, nessa ordem."""
    partes = []
    for i, (lugar, topo, nome) in enumerate(zip(['2º', '1º', '3º'], [70, 45, 90], nomes)):
        x = 90 + 70 * i
        partes += [quadro(x, topo, 70, 130 - topo, cor='#fff'), rotulo(x + 35, topo + 27, lugar, 19),
                   rotulo(x + 35, topo - 12, nome, 22)]
    return desenho(136, *partes, largura=340)


def atletas(letras):
    ini = 195 - len(letras) * 22
    partes = []
    for i, n in enumerate(letras):
        partes += [bola(ini + 44 * i + 22, 22, AZUL), rotulo(ini + 44 * i + 22, 60, n, 18)]
    return desenho(68, *partes)


e04 = [
    questao('Numa corrida com 5 atletas, de quantas maneiras diferentes pode ficar o pódio com 1º, 2º e 3º lugar? Não há '
            'empate.', ['125', '60', '15', '10', '12']),
    ('o desenho', atletas('abcde') + podio(['?', '?', '?'])
     + '5 atletas, 3 degraus<br>"sem empate": um atleta por degrau'),
    ('outra corrida, para aprender', 'Esta é <b>parecida</b>:<br><br>"Com <b>4</b> atletas, de quantas maneiras pode ficar '
     'o pódio com 1º, 2º e 3º?"' + atletas('abcd') + podio(['?', '?', '?'])),
    ('a ordem importa', 'os mesmos três atletas, em degraus trocados:' + podio(['b', 'a', 'c']) + podio(['a', 'b', 'c'])
     + 'o campeão mudou: são <b>2 pódios</b> diferentes'),
    ('o 1º lugar', 'qualquer um dos 4 pode vencer' + atletas('abcd') + grande('1º lugar: <b>4</b> escolhas')),
    ('o 2º e o 3º', 'quem já subiu não corre para outro degrau'
     + contas(('2º lugar', [('sobram', '4 − 1 = 3 atletas')]), ('3º lugar', [('sobram', '3 − 1 = 2 atletas')]))
     + 'o 4º atleta fica <b>fora</b> do pódio: são só 3 degraus'),
    ('a conta', '<b>cada</b> campeão abre 3 vices, e cada par abre 2 terceiros'
     + eq(('4', '1º'), '×', ('3', '2º'), '×', ('2', '3º'), '=', ('24', 'pódios'))
     + '4 × 3 = 12, e 12 × 2 = 24'),
    ('agora o seu', agora('desenhe os 3 degraus', 'quantos podem ser o 1º?', 'e o 2º? e o 3º?', 'multiplique')),
    ('os 3 degraus', atletas('abcde')
     + contas(('1º lugar', [('escolhas', '5')]), ('2º lugar', [('escolhas', '5 − 1 = 4')]),
              ('3º lugar', [('escolhas', '4 − 1 = 3')]))),
    ('o resultado', contas(('pódios', [('total', '5 × 4 × 3'), ('total', '20 × 3'), ('total', '<b>60</b>')]))
     + 'a conta para no 3º: o pódio tem 3 degraus<br><br><b>alternativa B</b>'),
]
B4 = [('A questão', 2), ('Outra corrida', 2), ('Os degraus', 3), ('Sua vez', 1), ('Conferir', 2)]

AULAS = [
    ('mat-com-e01', 'Sanduíches da lanchonete, no papel', e01, B1),
    ('mat-com-e02', 'O dado, no papel', e02, B2),
    ('mat-com-j01', 'Duas bolas vermelhas, no papel', j01, BJ1),
    ('mat-com-j02', 'Apertos de mão, no papel', j02, BJ2),
    ('mat-com-e03', 'Salgado e suco, no papel', e03, B3),
    ('mat-com-e04', 'O pódio, no papel', e04, B4),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
