# Leva 30 de aulas em blocos: Combinatória (4) e Estatística (2).
# Cada aula ensina com um exemplo parecido; a conta da questão só aparece no bloco "Conferir".
# Divisão nunca em linha: fração em pé, ou a pergunta "em 84 sobre 12: 12 vezes quanto dá 84?".
# Uso: python3 docs/nivel-acima/montar-leva-30.py
import math
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

AZUL = '#bcd9f5'
NBSP = '&nbsp;'


def grande(t):
    return f'<div style="font-size:27px;margin:16px 0">{t}</div>'


def bola(x, y, cor=AZUL, r=11):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2"/>'


def agora(*passos):
    return ''.join(f'<b>{i}.</b> {p}<br><br>' for i, p in enumerate(passos, 1)) + 'faça no papel e marque a alternativa'


def roda(letras, linhas=(), raio=66, altura=232):
    """Pessoas numa roda; cada linha liga duas pessoas (uma dupla). Nome fora do círculo."""
    n = len(letras)
    cx, cy = 195, altura / 2
    pos = {}
    partes = []
    for i, nome in enumerate(letras):
        a = -math.pi / 2 + 2 * math.pi * i / n
        pos[nome] = (round(cx + raio * math.cos(a), 1), round(cy + raio * math.sin(a), 1))
    partes += [traco(*pos[x], *pos[y], w=2) for x, y in linhas]
    for i, nome in enumerate(letras):
        a = -math.pi / 2 + 2 * math.pi * i / n
        partes += [bola(*pos[nome]), rotulo(round(cx + (raio + 36) * math.cos(a) - 6, 1),
                                           round(cy + (raio + 36) * math.sin(a) + 7, 1), nome, 19)]
    return desenho(altura, *partes, largura=330)


def todas(letras):
    return [(a, b) for i, a in enumerate(letras) for b in letras[i + 1:]]


def grade(linhas, cols, pintados, rotulo_pintado, tam=26):
    """Fila de quadradinhos em linhas; os primeiros 'pintados' ficam amarelos."""
    partes = []
    larg = cols * (tam + 6)
    for k in range(linhas * cols):
        x, y = 195 - larg / 2 + (k % cols) * (tam + 6), 6 + (k // cols) * (tam + 6)
        partes.append(quadro(x, y, tam, cor=AMARELO if k < pintados else '#fff'))
    alt = 6 + linhas * (tam + 6) + 8
    return desenho(alt, *partes, largura=430)


def tabela(linhas, colunas):
    cel = 'border:1.5px solid #333;padding:6px 12px;text-align:center'
    topo = f'<tr><td style="{cel}"></td>' + ''.join(f'<td style="{cel}"><b>{c}</b></td>' for c in colunas) + '</tr>'
    corpo = ''.join(f'<tr><td style="{cel}"><b>{l}</b></td>'
                    + ''.join(f'<td style="{cel}">{l[-1] + c[-1]}</td>' for c in colunas) + '</tr>' for l in linhas)
    return f'<table style="margin:14px auto;border-collapse:collapse;font-size:18px">{topo}{corpo}</table>'


def dados(linhas, cab):
    cel = 'border:1.5px solid #333;padding:4px 10px;text-align:center'
    topo = '<tr>' + ''.join(f'<td style="{cel}"><b>{c}</b></td>' for c in cab) + '</tr>'
    corpo = ''.join('<tr>' + ''.join(f'<td style="{cel}">{c}</td>' for c in l) + '</tr>' for l in linhas)
    return f'<table style="margin:8px auto;border-collapse:collapse;font-size:15px">{topo}{corpo}</table>'


# ================ e05: dupla entre 6 alunos ================
e05 = [
    questao('Um professor vai escolher uma dupla entre 6 alunos para apresentar um trabalho. Os dois têm a mesma função. '
            'Quantas duplas diferentes podem ser formadas?', ['15', '30', '36', '12', '11']),
    ('o desenho', roda('abcdef') + '6 alunos, sem nenhuma dupla ainda<br>quer: quantas <b>duplas</b> diferentes<br>'
     '<b>dupla</b> = 2 alunos; "a e b" é a <b>mesma</b> dupla que "b e a"'),
    ('outra turma, para aprender', 'Esta é <b>parecida</b>:<br><br>"Um professor escolhe uma dupla entre <b>5</b> alunos, '
     'os dois com a mesma função. Quantas duplas diferentes?"' + roda('abcde')),
    ('escolhendo um depois do outro', 'primeiro um aluno, depois outro'
     + eq(('5', 'alunos para o 1º'), '×', ('4', 'sobram para o 2º'), '=', ('20', 'jeitos de escolher'))
     + '× porque <b>cada</b> um dos 5 abre 4 escolhas<br>(ninguém forma dupla consigo mesmo: 5 − 1 = 4)'),
    ('contou em dobro', 'escolher <b>a</b> e depois <b>b</b>, ou <b>b</b> e depois <b>a</b>:'
     + grande('ab &nbsp; e &nbsp; ba')
     + 'é a <b>mesma</b> dupla, contada <b>2 vezes</b><br>nos 20 jeitos, toda dupla apareceu 2 vezes'),
    ('dividir por 2', grande(f'{fr(20, 2)} = <b>10</b> duplas')
     + 'em 20 sobre 2: 2 vezes quanto dá 20? 2 × <b>10</b> = 20'),
    ('as 10 linhas', 'cada linha liga as 2 pessoas de uma dupla' + roda('abcde', todas('abcde'))
     + 'contando as linhas: <b>10</b>, igual à conta'),
    ('agora o seu', agora('quantos alunos podem ser o 1º?', 'e o 2º?', 'multiplique',
                          'cada dupla foi contada quantas vezes?', 'divida')),
    ('os 6 alunos', roda('abcdef')
     + contas(('em ordem', [('jeitos', '6 × 5'), ('jeitos', '<b>30</b>')]))
     + '(ninguém forma dupla consigo mesmo: 6 − 1 = 5)'),
    ('as duplas', f'cada dupla contada 2 vezes: {fr(30, 2)}'
     + grande(f'{fr("6 × 5", 2)} = {fr(30, 2)} = <b>15</b>')
     + 'em 30 sobre 2: 2 vezes quanto dá 30? 2 × <b>15</b> = 30<br><br><b>alternativa A</b>'),
]
B_e05 = [('A questão', 2), ('Outra turma', 3), ('Contar as duplas', 2), ('Sua vez', 1), ('Conferir', 2)]

# ================ e06: rifa ================
e06 = [
    questao('Numa rifa há 20 bilhetes, e um único bilhete será sorteado. Lia comprou 3 deles. Qual é a probabilidade de '
            'Lia ganhar?', [fr(3, 17), fr(1, 20), fr(1, 3), fr(17, 20), fr(3, 20)]),
    ('o desenho', grade(2, 10, 3, '') + '20 bilhetes; os <b>3</b> amarelos são da Lia<br>um só será sorteado, ao acaso: '
     'todos têm a mesma chance<br>quer: a chance de sair um dos amarelos'),
    ('outra rifa, para aprender', 'Esta é <b>parecida</b>:<br><br>"Numa rifa há <b>10</b> bilhetes e um será sorteado. '
     'Beto comprou <b>4</b>. Qual é a probabilidade de Beto ganhar?"' + grade(1, 10, 4, '')),
    ('o que serve e o que pode sair', grade(1, 10, 4, '')
     + eq(('SERVEM', 'os do Beto'), '=', ('4', ''))
     + eq(('TOTAL', 'todos os bilhetes'), '=', ('10', ''))
     + 'o TOTAL conta <b>todos</b>, inclusive os do Beto'),
    ('a fração', eq(('CHANCE', 'de Beto ganhar'), '=', (fr('SERVEM', 'TOTAL'), 'os que servem sobre todos'))
     + eq(('CHANCE', 'de Beto ganhar'), '=', (fr(4, 10), '4 em 10'))),
    ('simplificar', 'divida o de cima <b>e</b> o de baixo por 2'
     + grande(f'{fr(4, 10)} = {fr("4 ÷ 2", "10 ÷ 2")} = {fr(2, 5)}')
     + 'em 4 sobre 2: 2 vezes quanto dá 4? 2 × <b>2</b> = 4<br>em 10 sobre 2: 2 vezes quanto dá 10? 2 × <b>5</b> = 10'),
    ('por que parar no 2 sobre 5', 'dá para dividir de novo?'
     + contas(('o 2', [('divide 2', 'só o 1 e o 2')]), ('o 5', [('2 × 2', '4, e 2 × 3 = 6: não dá 5')]))
     + 'nenhum número, além do 1, divide o de cima e o de baixo: <b>parou</b>'),
    ('agora o seu', agora('quantos bilhetes tem a rifa?', 'quantos são da Lia?', 'monte a fração',
                          'dá para dividir em cima e embaixo?')),
    ('a fração da Lia', contas(('Lia', [('SERVEM', '3'), ('TOTAL', '20')]))
     + eq(('CHANCE', 'de Lia ganhar'), '=', (fr(3, 20), 'SERVEM sobre TOTAL'))),
    ('dá para simplificar?', 'o de cima é 3: só o 1 e o 3 dividem o 3'
     + contas(('o 20', [('3 × 6', '18'), ('3 × 7', '21')]))
     + 'o 20 está entre 18 e 21: o 3 <b>não</b> divide o 20<br>a fração já está <b>no menor jeito</b><br><br>'
       f'<b>alternativa E</b>'),
]
B_e06 = [('A questão', 2), ('Outra rifa', 3), ('Simplificar', 2), ('Sua vez', 1), ('Conferir', 2)]


# ================ e07: chuva ================
def cem(pintados):
    partes = []
    for k in range(100):
        partes.append(quadro(110 + (k % 10) * 17, 4 + (k // 10) * 17, 15, cor=AMARELO if k < pintados else '#fff'))
    return desenho(178, *partes, largura=280)


e07 = [
    questao('A previsão diz que a probabilidade de chover amanhã é de 30%. Qual é a probabilidade de não chover?',
            ['30%', '3%', '70%', '130%', '50%']),
    ('o desenho', cem(30) + '100 quadradinhos = <b>100%</b>, todas as possibilidades do dia<br>os amarelos '
     '(30) são o dia de chuva<br>quer: os que <b>sobram</b>'),
    ('outro caso, para aprender', 'Este é <b>parecido</b>:<br><br>"A chance de uma carta sorteada ser de copas é <b>35%</b>. '
     'Qual é a chance de <b>não</b> ser de copas?"' + cem(35)),
    ('o que é 100%', 'toda carta sorteada <b>é</b> de copas <b>ou não é</b>: não existe terceira possibilidade'
     + eq(('COPAS', 'chance de ser'), '+', ('NÃO', 'chance de não ser'), '=', ('100%', 'a chance de qualquer coisa'))),
    ('tirar o que já sei', 'troque COPAS por 35%'
     + contas(('conta', [('35% + NÃO', '100%')]), ('tirar 35%', [('NÃO', '100% − 35%')]))
     + 'para subtrair: 100 − 30 = 70, e 70 − 5 = <b>65</b>' + grande('NÃO = 65%')),
    ('passou de 100%?', 'o dia de chuva e o de sol <b>juntos</b> enchem os 100 quadradinhos' + cem(65)
     + 'sobraram 65 amarelos: <b>65%</b><br>chance <b>nunca passa de 100%</b>: 100% é tudo'),
    ('agora o seu', agora('quantos % é "tudo"?', 'qual % a previsão deu?', 'monte a conta com CHOVE e NÃO',
                          'tire o que já sabe')),
    ('o desenho do seu', cem(30)
     + eq(('CHOVE', 'a previsão'), '+', ('NÃO', 'o que sobra'), '=', ('100%', 'tudo'))),
    ('a conta do seu', contas(('conta', [('30% + NÃO', '100%')]), ('tirar 30%', [('NÃO', '100% − 30%'), ('NÃO', '<b>70%</b>')]))
     + '100 − 30 = 70<br><br><b>alternativa C</b>'),
]
B_e07 = [('A questão', 2), ('Outro caso', 3), ('O que sobra', 1), ('Sua vez', 1), ('Conferir', 2)]

# ================ e08: senha ================
e08 = [
    questao('Uma senha tem uma letra seguida de um número. A letra é A, B ou C, e o número é 1, 2, 3 ou 4. Alguém tenta '
            'uma senha ao acaso, uma única vez. Qual é a probabilidade de acertar?',
            [fr(1, 7), fr(1, 12), fr(2, 12), fr(1, 4), fr(1, 3)]),
    ('o desenho', '3 letras: A, B, C<br>4 números: 1, 2, 3, 4<br>senha = <b>1 letra</b> seguida de <b>1 número</b>, '
     'por exemplo <b>B3</b><br>"ao acaso": todas as senhas têm a mesma chance<br>quer: a chance de a tentada ser a certa'),
    ('outra senha, para aprender', 'Esta é <b>parecida</b>:<br><br>"A senha tem uma letra, P ou Q, seguida de um número de '
     '1 a 5. Alguém tenta uma senha ao acaso, uma vez. Qual é a probabilidade de acertar?"'),
    ('quantas senhas existem', 'faça uma tabela: letras nas linhas, números nas colunas'
     + tabela(['letra P', 'letra Q'], ['nº 1', 'nº 2', 'nº 3', 'nº 4', 'nº 5'])
     + '"P3" é a letra P com o número 3'),
    ('a conta curta', '2 linhas, cada uma com 5 casas'
     + eq(('2', 'letras'), '×', ('5', 'números'), '=', ('10', 'senhas'))
     + 'cada letra abre 5 senhas, então multiplica<br><b>não</b> soma: 2 + 5 = 7 conta só as peças, não as senhas'),
    ('a chance', 'só <b>1</b> das 10 senhas é a certa'
     + eq(('SERVEM', 'a senha certa'), '=', ('1', ''))
     + eq(('TOTAL', 'todas as senhas'), '=', ('10', ''))
     + eq(('CHANCE', 'de acertar'), '=', (fr(1, 10), 'SERVEM sobre TOTAL'))),
    ('agora o seu', agora('desenhe a tabela: 3 letras, 4 números', 'quantas senhas existem?', 'quantas servem?',
                          'monte a fração')),
    ('a tabela do seu', tabela(['letra A', 'letra B', 'letra C'], ['nº 1', 'nº 2', 'nº 3', 'nº 4'])
     + '3 linhas, cada uma com <b>4</b> casas'),
    ('a chance do seu', eq(('TOTAL', '3 letras × 4 números'), '=', ('3 × 4', ''), '=', ('12', 'senhas'))
     + eq(('CHANCE', 'de acertar'), '=', (fr(1, 12), '1 certa em 12')) + '<b>alternativa B</b>'),
]
B_e08 = [('A questão', 2), ('Outra senha', 3), ('A chance', 1), ('Sua vez', 1), ('Conferir', 2)]

# ================ est-q1: médicos por mil habitantes ================
EX_TABELA = dados([['1980', '80', '28'], ['1990', '95', '31'], ['2000', '120', '36']],
                  ['Ano', 'Bicicletas', 'População (em milhar)'])

est_q1 = [
    ('a questão', '<div style="font-size:14.5px;line-height:1.3">A demografia médica é o estudo da população de médicos no '
     'Brasil nos aspectos quantitativo e qualitativo, sendo um dos seus objetivos fazer projeções sobre a necessidade da '
     'formação de novos médicos. Um desses estudos gerou um conjunto de dados que aborda a evolução do número de médicos '
     'e da população brasileira por várias décadas. O quadro apresenta parte desses dados.</div>'
     + dados([['1990', '219 000', '147 000'], ['2000', '292 000', '170 000'], ['2010', '365 000', '191 000']],
             ['Ano', 'Médicos', 'População brasileira (em milhar)'])
     + '<div style="font-size:14.5px;line-height:1.3">Segundo uma projeção estatística, a variação do número de médicos e '
       'da população brasileira de 2010 para 2020 será a média entre a variação de 1990 para 2000 e a de 2000 para 2010. '
       'Com o resultado dessa projeção, determina-se o número de médicos por mil habitantes no ano de 2020. O número, com '
       'duas casas na parte decimal, mais próximo do número de médicos por mil habitantes no ano de 2020 seria de</div>'
     '<div style="font-size:14.5px;line-height:1.4;margin-top:6px">A) 0,17 &nbsp; B) 0,49 &nbsp; C) 1,71 &nbsp; '
     'D) 2,06 &nbsp; E) 3,32</div>'),
    ('o plano', 'o enunciado manda fazer, em ordem:<br><br><b>1.</b> variação (quanto mudou) de cada coluna, nas duas décadas<br>'
     '<b>2.</b> a média das duas variações<br><b>3.</b> somar essa média ao último ano (de 2010 para 2020)<br>'
     '<b>4.</b> dividir: médicos por mil habitantes<br><br>vamos treinar numa conta <b>parecida</b>'),
    ('outra cidade, para aprender', 'Esta é <b>parecida</b>:<br><br>"O quadro mostra as bicicletas e a população de uma '
     'cidade. A variação de 2000 para 2010 será a média das variações de 1980 para 1990 e de 1990 para 2000. Quantas '
     'bicicletas há por mil habitantes em 2010?"' + EX_TABELA + '"em milhar": 28 quer dizer 28 mil pessoas'),
    ('o que é variação', '<b>variação</b> é quanto mudou: o número <b>de depois</b> menos o <b>de antes</b>'
     + contas(('bicicletas', [('1980 → 1990', '95 − 80 = 15')]), ('população', [('1980 → 1990', '31 − 28 = 3')]))
     + 'subiu 15 bicicletas e 3 milhares de pessoas'),
    ('as duas variações', contas(('bicicletas', [('1980 → 1990', '95 − 80 = 15'), ('1990 → 2000', '120 − 95 = 25')]),
                                 ('população', [('1980 → 1990', '31 − 28 = 3'), ('1990 → 2000', '36 − 31 = 5')]))),
    ('a média das variações', 'média = soma das duas, sobre 2'
     + contas(('bicicletas', [('VAR', f'{fr("15 + 25", 2)} = {fr(40, 2)} = 20')]),
              ('população', [('VAR', f'{fr("3 + 5", 2)} = {fr(8, 2)} = 4')]))
     + 'em 40 sobre 2: 2 vezes quanto dá 40? 2 × 20 = 40<br>em 8 sobre 2: 2 × 4 = 8'),
    ('o ano que vem', 'de 2000 para 2010 sobe a <b>média</b>: some ao valor de 2000'
     + contas(('bicicletas', [('2010', '120 + 20 = 140')]), ('população', [('2010', '36 + 4 = 40 (milhares)')]))),
    ('por mil habitantes', '<b>40 milhares</b> são 40 mil habitantes<br>"por mil" quer dizer: para <b>cada</b> milhar de pessoas'
     + eq(('BIC', 'bicicletas em 2010'), ' ', ('POP', 'milhares em 2010'))
     + grande(f'{fr("BIC", "POP")} = {fr(140, 40)}')
     + 'em 140 sobre 40: 40 vezes quanto dá 140?'),
    ('a divisão com vírgula', contas(('inteiros', [('40 × 3', '120'), ('sobram', '140 − 120 = 20')]),
                                     ('o resto', [('20 sobre 40', 'metade de 40 é 20: 0,5')]))
     + grande(f'{fr(140, 40)} = 3 + 0,5 = <b>3,5</b>')),
    ('arredondar', 'o enunciado pede <b>duas casas</b> depois da vírgula<br>olhe a <b>3ª casa</b>: 5 ou mais, a 2ª sobe; 4 ou menos, fica'
     + contas(('3,27<b>6</b>', [('3ª casa', '6: sobe, vira 3,28')]), ('3,27<b>1</b>', [('3ª casa', '1: fica, 3,27')]))),
    ('agora o seu', agora('as 4 variações (2 colunas, 2 décadas)', 'a média de cada coluna', 'some ao valor de 2010',
                          'divida os médicos pela população', 'arredonde para 2 casas')),
    ('variações e médias', contas(('médicos', [('90–00', '292 000 − 219 000 = 73 000'),
                                               ('00–10', '365 000 − 292 000 = 73 000'),
                                               ('média', f'{fr("73 000 + 73 000", 2)} = {fr("146 000", 2)} = 73 000')]),
                                 ('população', [('90–00', '170 000 − 147 000 = 23 000'),
                                                ('00–10', '191 000 − 170 000 = 21 000'),
                                                ('média', f'{fr("23 000 + 21 000", 2)} = {fr("44 000", 2)} = 22 000')]))),
    ('2020', contas(('médicos', [('2020', '365 000 + 73 000 = 438 000')]),
                    ('população', [('2020', '191 000 + 22 000 = 213 000 (milhares)')]))
     + 'em 146 000 sobre 2: 2 × 73 000 = 146 000<br>em 44 000 sobre 2: 2 × 22 000 = 44 000<br>de 2010 para 2020 sobe a média<br>'
       'a coluna já está em <b>milhares</b>: 213 000 milhares'),
    ('a divisão', grande(f'{fr("MED", "POP")} = {fr("438 000", "213 000")} = {fr("438 000 ÷ 1 000", "213 000 ÷ 1 000")} = {fr(438, 213)}')
     + contas(('inteiros', [('213 × 2', '426'), ('sobram', '438 − 426 = 12')]))
     + f'o resto, 12 sobre 213, na calculadora: {fr(12, 213)} ≈ 0,056<br>2 + 0,056 = 2,056: a 3ª casa é <b>6</b>, a 2ª sobe: <b>2,06</b>'
       '<br><br><b>alternativa D</b>'),
]
B_estq1 = [('A questão', 2), ('Variação', 3), ('Média e projeção', 2), ('Por mil habitantes', 3), ('Sua vez', 1),
           ('Conferir', 3)]
est_q1 = [est_q1[0]] + est_q1[1:]

# ================ est-j01: média com aumento de 10% ================
est_j01 = [
    questao('Em 4 provas, um aluno tirou 6, 7, 8 e 7. Por causa de um erro na correção, o professor decidiu aumentar cada '
            'nota em 10%. Qual é a nova média do aluno?', ['7,7', '7,1', '8', '17', '7']),
    ('o desenho', 'notas: 6, 7, 8, 7' + desenho(
        110, *[p for i, h in enumerate((6, 7, 8, 7)) for p in (quadro(95 + 62 * i, 100 - h * 10, 44, h * 10, cor=AZUL),
                                                              rotulo(111 + 62 * i, 94 - h * 10, h, 16))],
        traco(80, 100, 340, 100, w=3), largura=380)
     + '4 notas; todas sobem <b>10%</b> (10 em cada 100)<br>quer: a <b>média</b> depois do aumento'),
    ('outro aluno, para aprender', 'Este é <b>parecido</b>:<br><br>"Em 3 provas, um aluno tirou <b>5, 7 e 9</b>. Cada nota '
     'aumenta <b>20%</b>. Qual é a nova média?"'),
    ('o que é 20%', '<b>20%</b> quer dizer 20 em cada 100: a fração de 20 sobre 100<br>'
     '20% de uma nota = <b>20 × nota</b>, sobre 100'
     + contas(('nota 5', [('20% de 5', f'{fr("20 × 5", 100)} = {fr(100, 100)} = 1')]))
     + 'em 100 sobre 100: 100 vezes 1 dá 100'),
    ('as outras notas', contas(('nota 7', [('20% de 7', f'{fr("20 × 7", 100)} = {fr(140, 100)} = 1,4')]),
                               ('nota 9', [('20% de 9', f'{fr("20 × 9", 100)} = {fr(180, 100)} = 1,8')]))
     + 'dividir por 100 anda a vírgula 2 casas para a esquerda: 140 vira 1,40<br>e 180 vira 1,80'),
    ('as notas novas', 'nota nova = nota antiga + o aumento'
     + contas(('5', [('nova', '5 + 1 = 6')]), ('7', [('nova', '7 + 1,4 = 8,4')]), ('9', [('nova', '9 + 1,8 = 10,8')]))),
    ('a média', 'média = soma das notas novas, sobre quantas são (3)'
     + contas(('soma', [('SOMA', '6 + 8,4 + 10,8'), ('SOMA', '14,4 + 10,8 = 25,2')]))
     + grande(f'MÉDIA = {fr("25,2", 3)}')
     + 'em 25,2 sobre 3: 3 × 8 = 24, sobra 1,2; 3 × 0,4 = 1,2<br>' + grande('MÉDIA = <b>8,4</b>')),
    ('agora o seu', agora('quanto é 10% de cada nota?', 'monte as 4 notas novas', 'some as notas novas',
                          'divida por 4')),
    ('os 10%', contas(('nota 6', [('10% de 6', f'{fr("10 × 6", 100)} = {fr(60, 100)} = 0,6')]),
                      ('nota 7', [('10% de 7', f'{fr("10 × 7", 100)} = {fr(70, 100)} = 0,7')]),
                      ('nota 8', [('10% de 8', f'{fr("10 × 8", 100)} = {fr(80, 100)} = 0,8')]))
     + 'em 60 sobre 100: a vírgula anda 2 casas: 0,6'),
    ('as notas novas', contas(('6', [('nova', '6 + 0,6 = 6,6')]), ('7', [('nova', '7 + 0,7 = 7,7')]),
                              ('8', [('nova', '8 + 0,8 = 8,8')]), ('7', [('nova', '7 + 0,7 = 7,7')]))),
    ('a média', contas(('soma', [('SOMA', '6,6 + 7,7 = 14,3'), ('SOMA', '8,8 + 7,7 = 16,5'),
                                 ('SOMA', '14,3 + 16,5 = 30,8')]))
     + grande(f'MÉDIA = {fr("30,8", 4)} = <b>7,7</b>')
     + 'em 30,8 sobre 4: 4 × 7 = 28, sobra 2,8; 4 × 0,7 = 2,8<br><br><b>alternativa A</b>'),
]
B_estj01 = [('A questão', 2), ('Outro aluno', 3), ('A média', 2), ('Sua vez', 1), ('Conferir', 3)]

AULAS = [
    ('mat-com-e05', 'Dupla entre 6 alunos, no papel', e05, B_e05),
    ('mat-com-e06', 'A rifa da Lia, no papel', e06, B_e06),
    ('mat-com-e07', 'Chuva e não chuva, no papel', e07, B_e07),
    ('mat-com-e08', 'A senha, no papel', e08, B_e08),
    ('mat-est-q1', 'Médicos por mil habitantes, no papel', est_q1, B_estq1),
    ('mat-est-j01', 'Média com aumento de 10%, no papel', est_j01, B_estj01),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
