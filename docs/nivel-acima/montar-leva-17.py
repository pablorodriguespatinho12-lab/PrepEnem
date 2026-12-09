# Leva 17 de aulas em blocos: função repetida, planta copiada, robô, ração do abrigo e relógio ao
# contrário. Receita: docs/nivel-acima/padrao-aprovado.md.
# Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-17.py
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


CINZA = '#999999'
VERMELHO = '#c0392b'

QUESTOES = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-17.json').read_text())}


def raiz(x):
    return f'<span class="rz"><span>{x}</span></span>'


def celulas(linhas, tam=None):
    estilo = 'border:1.5px solid #333;padding:1px 9px'
    letra = f';font-size:{tam}px' if tam else ''
    corpo = ''.join('<tr>' + ''.join(f'<td style="{estilo}">{c}</td>' for c in linha) + '</tr>' for linha in linhas)
    return f'<table style="border-collapse:collapse;margin:6px auto{letra}">{corpo}</table>'


def abre(nome, tam=21):
    """1º quadro: o enunciado do JSON, palavra por palavra, e as 5 alternativas."""
    q = QUESTOES[nome]
    partes = []
    for bloco in q['enunciado'].split('\n\n'):
        if ' | ' in bloco:
            partes.append(celulas([[c.strip() for c in linha.split('|')] for linha in bloco.split('\n')], tam - 1))
        else:
            partes.append(f'<div style="margin-top:6px">{bloco}</div>')
    letras = ' &nbsp; '.join(f'{letra}) {q[letra]}' for letra in 'ABCDE')
    return ('a questão', f'<div style="font-size:{tam}px;line-height:1.3">{"".join(partes)}</div>'
                         f'<div style="font-size:{tam + 1}px;margin-top:10px;line-height:1.4">{letras}</div>')


def linha(s):
    return f'<div class="eq"><span class="op">{s}</span></div>'


# ================ 1. função repetida ================
UM_X = fr(1, '1 − x')
MEIO = fr(1, 2)
F26 = 'f<sup>2026</sup>(x)'


def maquina(entra, sai_):
    return desenho(75, rotulo(60, 42, entra, 20), seta(95, 36, 140, 36), quadro(145, 8, 100, 56, cor=AMARELO),
                   rotulo(195, 43, 'máquina f', 20), seta(250, 36, 295, 36), rotulo(340, 42, sai_, 20))


RODA = desenho(112, quadro(30, 12, 70, 40, cor=AMARELO), rotulo(65, 39, '2', 21), seta(105, 32, 155, 32),
               quadro(160, 12, 70, 40), rotulo(195, 39, '−1', 21), seta(235, 32, 285, 32), quadro(290, 12, 70, 40),
               rotulo(325, 39, '1/2', 21), traco(325, 57, 325, 80), traco(325, 80, 65, 80), seta(65, 80, 65, 57),
               rotulo(195, 104, '3ª vez: voltou ao 2'))

funcao = [
    abre('mat-ita-fun-00d', 20),
    ('o que é f', maquina('x', 'f(x)')
     + '<b>f</b> é uma máquina: entra um número, sai outro'
     + linha(f'f(x) = {UM_X}')
     + 'ela faz 1 menos o que entrou, e divide 1 por isso'),
    ('o que o enunciado pede', 'aplicar de novo é pôr o que saiu para entrar outra vez'
     + contas(('2 vezes', [('f<sup>2</sup>(x)', 'f(f(x))')]), ('3 vezes', [('f<sup>3</sup>(x)', 'f(f(f(x)))')]))
     + 'o número pequeno no alto conta <b>quantas vezes</b> (não é potência)<br><br>'
       'quer: <b>quantos</b> números x entram, passam <b>2026 vezes</b><br>e saem iguais: ' + f'<b>{F26} = x</b>'),
    ('testar com x = 2', 'um número de exemplo, para ver o que a máquina faz'
     + contas(('1ª vez', [('f(2)', f'{fr(1, "1 − 2")} = {fr(1, "−1")}'), ('f(2)', '<b>−1</b>, pois (−1) × (−1) = 1')]),
              ('2ª vez', [('f(−1)', f'{fr(1, "1 − (−1)")} = {fr(1, "1 + 1")}'), ('f(−1)', f'<b>{MEIO}</b>')]))),
    ('a 3ª vez', f'o 1 é {fr(2, 2)}: 2 metades fazem 1 inteiro'
     + contas(('de baixo', [(f'1 − {MEIO}', f'{fr(2, 2)} − {MEIO} = {MEIO}')]),
                        ('3ª vez', [(f'f({MEIO})', f'{fr(1, MEIO)} = <b>2</b> (2 metades em 1)')]))
     + RODA),
    ('com x qualquer: 2 vezes', 'com x = 2, entrou o −1 que saiu: 1 dividido por (1 − (−1))<br>'
     f'vale para todo x? no lugar do −1 entra {UM_X}'
     + linha(f'f<sup>2</sup>(x) = {fr(1, f"1 − {UM_X}")}')
     + f'a parte de baixo: o 1 vira {fr("1 − x", "1 − x")} (como {fr(5, 5)} = 1)'
     + contas(('de baixo', [(f'1 − {UM_X}', fr('1 − x − 1', '1 − x')), (f'1 − {UM_X}', fr('−x', '1 − x'))]))),
    ('virar a fração', f'1 dividido por uma fração é ela virada: {fr(1, MEIO)} = {fr(2, 1)}'
     + contas(('2 vezes', [('f<sup>2</sup>(x)', fr('1 − x', '−x')),
                           ('f<sup>2</sup>(x)', f'{fr("(1 − x) × (−1)", "(−x) × (−1)")} = {fr("x − 1", "x")}')]))
     + 'em cima e embaixo × (−1), para tirar o menos de baixo<br><br>'
       f'teste com x = 2: {fr("2 − 1", 2)} = {MEIO}, igual ao exemplo ✓'),
    ('3 vezes', f'a 3ª vez: 1 dividido por (1 − f<sup>2</sup>(x))'
     + contas(('de baixo', [(f'1 − {fr("x − 1", "x")}', f'{fr("x − x + 1", "x")} = {fr(1, "x")}')]),
              ('3 vezes', [('f<sup>3</sup>(x)', fr(1, fr(1, 'x'))), ('f<sup>3</sup>(x)', '<b>x</b> (virou a fração)')]))
     + 'com qualquer x, 3 vezes <b>devolve o x</b>'),
    ('cada 3 vezes some', 'de 3 em 3 você volta ao ponto de partida'
     + contas(('3 vezes', [('f<sup>3</sup>(x)', 'x')]),
              ('6 vezes', [('f<sup>6</sup>(x)', 'x')]),
              ('7 vezes = 6 + 1', [('f<sup>7</sup>(x)', 'f(x)')]))
     + 'só importa o que <b>sobra</b> depois dos grupos de 3'),
    ('o que sobra de 2026', 'quantos grupos de 3 cabem em 2026?'
     + contas(('600 grupos', [('3 × 600', '1800'), ('2026 − 1800', '226 (ainda falta)')]),
              ('mais 75', [('3 × 75', '225'), ('226 − 225', '<b>1</b> (sobra)')]),
              ('ao todo', [('grupos', '600 + 75 = 675'), (F26, '<b>f(x)</b>')]))),
    ('a equação que sobra', f'{F26} = x virou <b>f(x) = x</b>'
     + linha(f'{UM_X} = x')
     + '× (1 − x) nos dois lados, para tirar a fração (x não é 1)'
     + linha(f'{fr("1 × " + risca("(1 − x)"), risca("(1 − x)"))} = x × (1 − x)')
     + linha('1 = x − x<sup>2</sup> (x<sup>2</sup> é x × x)')),
    ('tudo de um lado', 'some <b>x<sup>2</sup></b> e tire <b>x</b> dos dois lados'
     + contas(('antes', [('1', 'x − x<sup>2</sup>')]),
              ('+ x<sup>2</sup> − x', [('1 + x<sup>2</sup> − x', f'{risca("x")} {risca("− x<sup>2</sup>")} '
                                       f'{risca("+ x<sup>2</sup>")} {risca("− x")}'),
                                      ('x<sup>2</sup> − x + 1', '<b>0</b>')]))
     + 'é uma equação do 2º grau'),
    ('existe algum x?', f'na fórmula de Bhaskara existe a raiz {raiz("Δ")}<br>'
     '<b>Δ</b> aqui é o nome do número de dentro dela (delta):'
     + linha('Δ = b<sup>2</sup> − 4 × a × c')
     + '<b>a</b>, <b>b</b>, <b>c</b>: o que multiplica x<sup>2</sup>, o x e o número solto<br>aqui: a = 1, b = −1, c = 1'
     + contas(('delta', [('Δ', '(−1)<sup>2</sup> − 4 × 1 × 1'), ('Δ', '1 − 4'), ('Δ', '<b>−3</b>')]))),
    ('a resposta', f'a conta pede {raiz("−3")}: um número que vezes ele mesmo dá −3<br>'
     'não existe: 2 × 2 = 4 e (−2) × (−2) = 4, nunca negativo<br><br>'
     'então <b>nenhum</b> x real serve'
     + eq(('N', 'quantos x servem'), '=', ('0', 'nenhum'))
     + '<b>alternativa E</b>'),
]
BLOCOS_FUNCAO = [('O que a questão dá', 3), ('Testar com um número', 2), ('Vale para qualquer x', 3),
                 ('As 2026 vezes', 2), ('A equação que sobra', 3), ('A resposta', 1)]


# ================ 2. planta copiada ================
def folha(x, w, h, nome, fundo='none'):
    return quadro(x, 120 - h, w, h, cor=fundo if fundo != 'none' else None) + rotulo(x + w / 2, 140, nome, 15)


def barra(y, w, nome, texto):
    return quadro(110, y, w, 22, cor=AMARELO) + rotulo(55, y + 17, nome, 16) + rotulo(110 + w + 40, y + 17, texto, 16)


escala = [
    abre('mat-ita-gra-00a', 16),
    ('o desenho', desenho(148, folha(40, 100, 110, 'planta'), folha(175, 50, 55, '1ª cópia'),
                          folha(260, 75, 83, '2ª cópia', AMARELO))
     + 'a 1ª cópia é <b>menor</b> que a planta<br>a 2ª é <b>maior que a 1ª</b>, mas ainda menor que a planta<br><br>'
       'o terreno foi medido na <b>2ª cópia</b>: 17,5 cm²'),
    ('o que o enunciado dá', '<b>1 : 30 000</b>: 1 cm na planta é 30 000 cm no chão<br>'
     'depois: <b>50%</b> (50 de cada 100) e <b>150%</b> (150 de cada 100)<br>'
     'desenho do terreno na 2ª cópia: <b>17,5 cm²</b><br>1 hectare = <b>10 000 m²</b><br>'
     'os R$ 15 do imposto <b>não entram</b><br><br>quer: <b>H</b>, a área real em hectares'),
    ('a equação', 'cada 1 cm² do desenho vale um pedaço do chão'
     + eq(('H', 'área real'), '=', ('17,5', 'cm² no desenho'), '×', ('Q', 'hectares que 1 cm² vale'))
     + 'falta o <b>Q</b>. um quadradinho de <b>1 cm²</b> tem <b>1 cm</b> de cada lado:<br>'
       'primeiro, quanto vale esse lado de 1 cm no chão?'),
    ('um lado de exemplo', 'invente um lado de <b>10 cm</b> na planta'
     + desenho(98, barra(4, 160, 'planta', '10 cm'), barra(36, 80, '1ª cópia', '5 cm'), barra(68, 120, '2ª cópia', '7,5 cm'))
     + contas(('50% de 10', [('1ª cópia', f'{fr("50 × 10", 100)} = {fr(500, 100)} = <b>5</b>')]),
              ('150% de 5', [('2ª cópia', f'{fr("150 × 5", 100)} = {fr(750, 100)} = <b>7,5</b>')]))),
    ('o chão não mudou', 'esse lado, no chão, pela escala da planta:'
     + contas(('no chão', [('lado', '10 × 30 000'), ('lado', '<b>300 000</b> cm')]))
     + 'na 2ª cópia os mesmos 300 000 cm<br>estão desenhados em só <b>7,5 cm</b><br><br>'
       '<b>K</b> = quanto 1 cm da 2ª cópia vale no chão'
     + eq(('7,5', 'cm na cópia'), '×', ('K', 'chão de cada cm'), '=', ('300 000', 'cm no chão'))),
    ('achar o K', '÷ 7,5 nos dois lados, para o K ficar sozinho'
     + linha(f'K = {fr("300 000", "7,5")}')
     + '× 10 em cima e embaixo, para tirar a vírgula'
     + linha(f'K = {fr("300 000 × 10", "7,5 × 10")} = {fr("3 000 000", "75")}')
     + '75 × 4 = 300, então 75 × 40 000 = 3 000 000<br><b>K = 40 000 cm</b>'),
    ('em metros', 'o hectare é dado em m², então passe para metros<br>100 cm = 1 m'
     + linha(f'K = {fr("40 000", 100)} = {fr("40 000 ÷ 100", "100 ÷ 100")} = <b>400 m</b>')
     + desenho(75, traco(120, 35, 150, 35, w=5), rotulo(135, 62, '1 cm no desenho'), seta(185, 35, 225, 35),
               traco(245, 35, 355, 35, w=5), rotulo(300, 62, '400 m no chão'))),
    ('por que o lado entra 2 vezes', 'um quadradinho de <b>1 cm²</b> tem 1 cm de cada lado<br>'
     'no chão, <b>os dois lados</b> viram 400 m'
     + desenho(135, quadro(60, 50, 30, cor=AMARELO), rotulo(75, 100, '1 cm'), rotulo(38, 70, '1 cm'),
               seta(120, 65, 170, 65), quadro(200, 8, 105, cor=AMARELO), rotulo(252, 130, '400 m'),
               rotulo(340, 65, '400 m'))
     + contas(('1 cm² vale', [('área', '400 × 400'), ('área', '<b>160 000</b> m² (4 × 4 = 16 e 4 zeros)')]))),
    ('em hectares', '1 hectare = 10 000 m²<br>quantos 10 000 cabem em 160 000?'
     + linha(f'Q = {fr("160 000", "10 000")} = {fr("160 000 ÷ 10 000", "10 000 ÷ 10 000")} = <b>16</b>')
     + 'cada 1 cm² do desenho vale <b>16 hectares</b>'),
    ('a resposta', eq(('H', 'área real'), '=', ('17,5', 'cm²'), '×', ('16', 'Q'))
     + contas(('17,5 = 17 + 0,5', [('17 × 16', '17 × 10 + 17 × 6'), ('17 × 16', '170 + 102 = 272'), ('0,5 × 16', f'{fr("5 × 16", 10)} = {fr(80, 10)} = 8')]),
              ('juntando', [('H', '272 + 8'), ('H', '<b>280</b> hectares')]))
     + '<b>alternativa B</b>'),
]
BLOCOS_ESCALA = [('O que a questão dá', 3), ('O caminho', 1), ('As duas cópias', 2), ('1 cm da cópia', 2),
                 ('A área', 2), ('A resposta', 1)]


# ================ 3. robô ================
def pista(velocidades):
    partes = []
    for i in range(8):
        x = 15 + 45 * i
        partes.append(quadro(x, 22, 45, 30, cor=AMARELO if i == 0 else None))
        partes.append(rotulo(x + 22, 15, f'{i + 1}º', 15))
        partes.append(rotulo(x + 22, 43, velocidades[i], 16))
    return desenho(78, *partes, rotulo(195, 72, 'cada trecho mede 1 m'), largura=520)


def relogio_trecho(pedacos, cheios):
    w = 240 / pedacos
    return desenho(48, *[quadro(75 + w * i, 6, w, 34, cor=AMARELO if i < cheios else None) for i in range(pedacos)],
                   rotulo(40, 29, '1 min'))


robo = [
    abre('mat-ita-gra-00b', 21),
    ('o desenho', pista(['4', '2', '1', '?', '?', '?', '?', '?'])
     + 'o número dentro é a velocidade, em m/min<br><b>4 m/min</b>: anda 4 metros em 1 minuto<br><br>'
       'terminou o trecho, a velocidade vira a <b>metade</b>:<br>metade de 4 é 2, metade de 2 é 1'),
    ('o que o enunciado dá', '<b>8</b> trechos de <b>1 m</b><br>1º trecho: <b>4 m/min</b><br>'
     'cada trecho seguinte: <b>metade</b> da velocidade<br><br>quer: <b>T</b>, o tempo dos 8 m'
     + eq(('T', 'tempo todo'), '=', ('os 8 tempos', 'um de cada trecho, somados'))),
    ('a fórmula que você conhece', eq(('VM', 'velocidade'), '=', (fr('ΔS', 'ΔT'), 'distância sobre tempo'))
     + '<b>ΔS</b>: a distância; <b>ΔT</b>: o tempo<br>quero o <b>ΔT</b>: × ΔT nos dois lados'
     + linha(f'VM × ΔT = {fr("ΔS × " + risca("ΔT"), risca("ΔT"))}')
     + linha('VM × ΔT = ΔS')),
    ('o tempo sozinho', linha('VM × ΔT = ΔS')
     + '÷ VM nos dois lados'
     + linha(f'{fr(risca("VM") + " × ΔT", risca("VM"))} = {fr("ΔS", "VM")}')
     + eq(('ΔT', 'tempo do trecho'), '=', (fr('ΔS', 'VM'), 'distância sobre velocidade'))),
    ('o 1º trecho', 'ΔS = 1 m e VM = 4 m/min'
     + linha(f'ΔT = {fr(1, 4)} de minuto')
     + '1 minuto cortado em 4 partes iguais: o trecho leva 1 delas'
     + relogio_trecho(4, 1)
     + '1 minuto = 60 segundos'
     + linha(f'ΔT = {fr(60, 4)} = <b>15 s</b> (4 × 15 = 60)')),
    ('o 2º e o 3º', contas(('2º: 2 m/min', [('ΔT', f'{MEIO} de minuto = <b>30 s</b> (metade de 60)')]),
                           ('3º: 1 m/min', [('ΔT', f'{fr(1, 1)} = <b>1 min</b>')]))
     + desenho(70, quadro(60, 8, 40, 24, cor=AMARELO), rotulo(80, 55, '15 s'), quadro(130, 8, 80, 24, cor=AMARELO),
               rotulo(170, 55, '30 s'), quadro(230, 8, 150, 24, cor=AMARELO), rotulo(305, 55, '60 s'))
     + 'metade da velocidade, o mesmo 1 m<br>leva o <b>dobro</b> do tempo'),
    ('os 8 tempos', 'é só ir dobrando'
     + celulas([['trecho', '1º', '2º', '3º', '4º'], ['tempo', '15 s', '30 s', '1 min', '2 min']])
     + celulas([['trecho', '5º', '6º', '7º', '8º'], ['tempo', '4 min', '8 min', '16 min', '32 min']])
     + '2 × 1 = 2, 2 × 2 = 4, 2 × 4 = 8, 2 × 8 = 16, 2 × 16 = 32'),
    ('somar', contas(('segundos', [('1º + 2º', '15 + 30 = <b>45 s</b>')]),
                     ('minutos', [('3º + 4º', '1 + 2 = 3'), ('+ 5º', '3 + 4 = 7'), ('+ 6º', '7 + 8 = 15'),
                                  ('+ 7º', '15 + 16 = 31'), ('+ 8º', '31 + 32 = <b>63 min</b>')]))),
    ('a resposta', '1 hora = 60 minutos'
     + contas(('o que passa', [('63 − 60', '3 min')]), ('63 minutos', [('63 min', '1 h 03 min')]))
     + eq(('T', 'tempo todo'), '=', ('1 h 03 min 45 s', '63 min e 45 s'))
     + '<b>alternativa C</b>'),
]
BLOCOS_ROBO = [('O que a questão dá', 3), ('O tempo de um trecho', 2), ('Os primeiros tempos', 2),
               ('Todos os tempos', 2), ('A resposta', 1)]


# ================ 4. ração do abrigo ================
def dias():
    partes = [quadro(20 + 70 * 0, 24, 70, 30, cor=CINZA), quadro(90, 24, 280, 30, cor=AMARELO)]
    return desenho(100, *partes, rotulo(55, 16, '5 dias'), rotulo(55, 45, '60 cães', 15),
                   rotulo(230, 45, '40 cães, 250 g cada', 16), rotulo(230, 16, 'quantos dias? (Z)'),
                   seta(90, 86, 90, 58), rotulo(210, 90, 'chega a doação e saem 20 cães', 15))


def doacao():
    return desenho(62, quadro(40, 8, 100, 28, cor=AMARELO), quadro(140, 8, 100, 28, cor=AMARELO),
                   quadro(240, 8, 100, 28, tracejado=True), rotulo(140, 56, 'o comprado: 2 metades'),
                   rotulo(290, 56, 'doação: 1 metade'))


Q60, Q200, Q180 = fr(60, 40), fr(200, 250), fr(180, 210)
D = fr(15, 'Z')

racao = [
    abre('mat-ita-gra-00c', 16),
    ('o desenho', dias()
     + 'nos <b>5 primeiros dias</b> comem os 60 cães<br>no 6º dia muda tudo:<br>'
       'entra ração, saem cães e cada um come mais'),
    ('o que o enunciado dá', 'comprado: <b>60 cães</b>, <b>200 g</b> cada por dia, <b>15 dias</b><br>'
     'depois de 5 dias: doação de <b>50%</b> do comprado<br>saem <b>20</b> cães: 60 − 20 = <b>40</b><br>'
     'esses comem <b>250 g</b> cada por dia<br><br>quer: <b>Z</b>, os dias a partir do 6º'),
    ('quanto foi comprado', '1 000 g = 1 kg<br><b>R</b> = a ração comprada'
     + contas(('por dia', [('60 × 200', '12 000 g'), ('em kg', f'{fr("12 000", "1 000")} = {fr("12 000 ÷ 1 000", "1 000 ÷ 1 000")} = <b>12</b>')]),
              ('15 dias', [('R', '12 × 15'), ('R', '12 × 10 + 12 × 5 = 120 + 60'), ('R', '<b>180 kg</b>')]))),
    ('a doação', doacao()
     + contas(('50% de 180', [('doação', f'{fr("50 × 180", 100)} = {fr("9 000", 100)}'), ('doação', '<b>90 kg</b> (90 × 100 = 9 000)')]),
              ('ao todo', [('ração', '180 + 90 = <b>270 kg</b>')]))),
    ('o que ainda há', '<b>F</b> = a ração que sobra no 6º dia<br>em 5 dias comeram 12 kg por dia'
     + contas(('já comido', [('comido', '5 × 12 = 60 kg')]))
     + eq(('F', 'sobra'), '=', ('270', 'ao todo'), '−', ('60', 'comido'))
     + eq(('F', 'sobra'), '=', ('210 kg', 'para os 40 cães'))),
    ('antes e agora', celulas([['', 'cães', 'g por cão', 'dias', 'ração (kg)'],
                               ['antes', '60', '200', '15', '180'],
                               ['agora', '40', '250', 'Z', '210']])
     + 'em qualquer das duas linhas:'
     + eq(('cães', 'quantos'), '×', ('gramas', 'por cão por dia'), '×', ('dias', 'quantos'), '=', ('ração', 'gasta'))
     + 'confira antes: 60 × 200 × 15 = 12 000 × 15<br>= 180 000 g, os 180 kg ✓'),
    ('as duas contas', contas(('antes (em g)', [('60 × 200 × 15', '180 000')]), ('agora (em g)', [('40 × 250 × Z', '210 000')]))
     + 'divida a conta de <b>antes</b> pela de <b>agora</b><br>cada coluna vira uma fração, antes em cima'
     + linha(f'{Q60} × {Q200} × {D} = {fr("180 000 ÷ 1 000", "210 000 ÷ 1 000")} = {Q180}')),
    ('simplificar cada fração', 'o mesmo número divide em cima e embaixo'
     + linha(f'{Q60} = {fr("60 ÷ 20", "40 ÷ 20")} = {fr(3, 2)}')
     + linha(f'{Q200} = {fr("200 ÷ 50", "250 ÷ 50")} = {fr(4, 5)}')
     + linha(f'{Q180} = {fr("180 ÷ 30", "210 ÷ 30")} = {fr(6, 7)}')),
    ('de volta na equação', linha(f'{fr(3, 2)} × {fr(4, 5)} × {D} = {fr(6, 7)}')
     + f'metade de uma metade é 1 de 4: {MEIO} × {MEIO} = {fr("1 × 1", "2 × 2")} = {fr(1, 4)}<br>'
       'cima com cima, baixo com baixo. nas duas primeiras:'
     + linha(f'{fr("3 × 4", "2 × 5")} = {fr(12, 10)} = {fr("12 ÷ 2", "10 ÷ 2")} = {fr(6, 5)}')
     + linha(f'{fr(6, 5)} × {D} = {fr(6, 7)}')),
    ('uma fração só', linha(f'{fr(6, 5)} × {D} = {fr("6 × 15", "5 × Z")} = {fr(90, "5 × Z")}')
     + '÷ 5 em cima e embaixo'
     + linha(f'{fr(90, "5 × Z")} = {fr("90 ÷ 5", "5 × Z ÷ 5")} = {fr(18, "Z")} (5 × 18 = 90)')
     + linha(f'{fr(18, "Z")} = {fr(6, 7)}')),
    ('tirar o Z de baixo', '× Z e × 7 nos dois lados, para sumir com as frações'
     + linha(f'{fr("18 × " + risca("Z") + " × 7", risca("Z"))} = {fr("6 × Z × " + risca("7"), risca("7"))}')
     + linha('18 × 7 = 6 × Z, ou seja, 126 = 6 × Z')),
    ('a resposta', '126 = 6 × Z: ÷ 6 nos dois lados'
     + contas(('o Z', [('Z', fr(126, 6)), ('Z', f'{fr(120, 6)} + {fr(6, 6)} = 20 + 1'), ('Z', '<b>21 dias</b>')]),
                          ('conferindo', [('por dia', '40 × 250 = 10 000 g = 10 kg'), ('21 dias', '21 × 10 = 210 kg ✓')]))
     + '<b>alternativa D</b>'),
]
BLOCOS_RACAO = [('O que a questão dá', 3), ('A ração em kg', 3), ('Antes e agora', 2), ('Simplificar', 3),
                ('Achar o Z', 2)]


# ================ 5. relógio ao contrário ================
def circulo(cx, cy, r):
    k = round(r * 0.5523, 1)
    return (f'<path d="M{cx - r} {cy} C{cx - r} {cy - k} {cx - k} {cy - r} {cx} {cy - r} '
            f'C{cx + k} {cy - r} {cx + r} {cy - k} {cx + r} {cy} C{cx + r} {cy + k} {cx + k} {cy + r} {cx} {cy + r} '
            f'C{cx - k} {cy + r} {cx - r} {cy + k} {cx - r} {cy} Z" fill="none" stroke="#333" stroke-width="2.5"/>')


def mostrador(cx, hora, nome, sentido):
    cy, r = 66, 52
    a = math.radians(30 * hora)
    partes = [circulo(cx, cy, r),
              seta(cx, cy, round(cx + 30 * math.sin(a), 1), round(cy - 30 * math.cos(a), 1), VERMELHO, 3)]
    for n in (12, 3, 6, 9):
        b = math.radians(30 * n)
        partes.append(rotulo(round(cx + 41 * math.sin(b), 1), round(cy - 41 * math.cos(b) + 5, 1), str(n), 14))
    partes.append(rotulo(cx, 138, nome, 16))
    partes.append(rotulo(cx, 156, sentido, 15))
    return ''.join(partes)


def dia():
    partes = [traco(20, 30, 370, 30)]
    for h in (0, 6, 12, 18, 24):
        x = round(20 + 350 * h / 24, 1)
        partes += [traco(x, 24, x, 36), rotulo(x, 55, f'{h} h', 14)]
    for i in range(8):
        x = round(20 + 350 * (0.5 + 3 * i) / 24, 1)
        partes += [circulo(x, 30, 5), rotulo(x, 16, str(i + 1), 14)]
    return desenho(62, *partes, largura=520)


relogio = [
    abre('mat-ita-gra-00d', 19),
    ('o desenho', desenho(162, mostrador(100, 3, 'relógio certo', 'anda 1 h por hora'),
                          mostrador(290, 5, 'relógio errado', 'volta 3 h por hora'))
     + 'exemplo: agora o certo marca <b>3 h</b><br>e o errado marca <b>5 h</b> (inventei para testar)'),
    ('o que o enunciado dá', 'o errado <b>volta 3 horas</b> a cada hora<br>o mostrador só vai até <b>12</b><br>'
     'os ponteiros combinam: basta olhar a hora<br>o tempo olhado: <b>24 horas</b><br><br>'
     'quer: <b>N</b>, quantas vezes os dois<br>mostram a <b>mesma hora</b>'),
    ('hora a hora', 'no exemplo, uma hora de cada vez'
     + celulas([['passou', '0 h', '1 h', '2 h', '3 h'],
                ['certo', '3', '4', '5', '6'],
                ['errado', '5', '2', '11', '8']])
     + contas(('o errado volta 3', [('5 − 3', '2'), ('2 − 3', '−1, no mostrador 12 − 1 = 11'), ('11 − 3', '8')]))),
    ('quanto eles se aproximam', 'no exemplo o errado está 5 − 3 = <b>2 h</b> na frente<br><br>'
     'em 1 hora o certo vem <b>1</b> para a frente<br>e o errado vem <b>3</b> para trás, ao encontro dele'
     + desenho(70, traco(40, 36, 350, 36), seta(60, 36, 130, 36, VERMELHO, 4), seta(330, 36, 150, 36, VERMELHO, 4),
               rotulo(90, 20, 'certo: 1'), rotulo(250, 20, 'errado: 3'))
     + contas(('por hora', [('aproximação', '1 + 3 = <b>4 h</b>')]))),
    ('o 1º encontro', '<b>ΔT</b> = quanto tempo passa até os dois marcarem igual<br>'
     'são 4 h de aproximação por hora, e faltam 2'
     + linha('4 × ΔT = 2')
     + '÷ 4 nos dois lados'
     + linha(f'ΔT = {fr(2, 4)} = {fr("2 ÷ 2", "4 ÷ 2")} = {MEIO} hora')
     + 'meia hora: certo 3h30<br>errado 5h menos 1h30 (3 × 30 min) = 3h30 ✓'),
    ('o próximo encontro', 'saindo juntos, eles se separam e voltam a marcar igual<br>'
     'quando a separação completa <b>uma volta de 12 h</b><br><b>I</b> = tempo entre um encontro e o outro<br>'
     'por hora: 1 do certo + 3 do errado = 4 h de separação'
     + linha('4 × I = 12')
     + '÷ 4 nos dois lados'
     + linha(f'I = {fr(12, 4)} = <b>3 h</b> (4 × 3 = 12)')),
    ('conferindo as 3 horas', 'saia do encontro das 3h30 e espere 3 h'
     + contas(('certo', [('3h30 + 3 h', '<b>6h30</b>')]),
              ('errado volta', [('3 × 3', '9 h para trás'), ('até o 12', 'volta 3h30'),
                                ('ainda falta voltar', '9 h − 3h30 = 5h30'), ('marca', '12 h − 5h30 = <b>6h30</b> ✓')]))),
    ('o dia inteiro', 'encontros depois de meia hora, 3h30, 6h30, 9h30,<br>12h30, 15h30, 18h30 e 21h30 de espera'
     + dia()
     + 'o seguinte seria 21h30 + 3 h = 24h30:<br>já passou das 24 h'),
    ('a resposta', 'com outra hora errada, o errado está menos de 12 h na frente:<br>'
     'a 4 h por hora, o 1º encontro vem antes de 3 h (4 × 3 = 12)<br>'
     'depois, um a cada 3 h'
     + eq(('N', 'encontros'), '=', (fr(24, 3), '24 h de 3 em 3'))
     + eq(('N', 'encontros'), '=', ('8', '3 × 8 = 24'))
     + '<b>alternativa E</b>'),
]
BLOCOS_RELOGIO = [('O que a questão dá', 3), ('Hora a hora', 2), ('Os encontros', 3), ('O dia inteiro', 2)]

AULAS = [
    ('mat-ita-fun-00d', 'Amostra no papel: a função 2026 vezes', funcao, BLOCOS_FUNCAO),
    ('mat-ita-gra-00a', 'Amostra no papel: a planta copiada', escala, BLOCOS_ESCALA),
    ('mat-ita-gra-00b', 'Amostra no papel: o robô que freia', robo, BLOCOS_ROBO),
    ('mat-ita-gra-00c', 'Amostra no papel: a ração do abrigo', racao, BLOCOS_RACAO),
    ('mat-ita-gra-00d', 'Amostra no papel: o relógio ao contrário', relogio, BLOCOS_RELOGIO),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
