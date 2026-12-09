# Leva 12 de aulas em blocos: piscina (acima-mat-04), cinco números (05), coeficiente de variação (06),
# curral no muro (07) e bactérias (08). Receita: docs/nivel-acima/padrao-aprovado.md.
# Não muda enunciado, alternativa nem gabarito.
# Uso: python3 docs/nivel-acima/montar-leva-12.py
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

QUESTOES = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-12.json').read_text())}


def abre(nome):
    q = QUESTOES[nome]
    return questao(q['enunciado'], [q[letra] for letra in 'ABCDE'])


# ================ 1. piscina ================
def piscina(y, cores, h=30):
    """12 pedaços iguais; cores = lista com a cor de cada pedaço pintado, da esquerda para a direita."""
    return ''.join(quadro(27 + 28 * i, y, 28, h, cor=cores[i] if i < len(cores) else None) for i in range(12))


def xis(i, y, h=30):
    x = 27 + 28 * i
    return traco(x + 5, y + 5, x + 23, y + h - 5, VERMELHO) + traco(x + 23, y + 5, x + 5, y + h - 5, VERMELHO)


def por_hora(letra, horas, pedacos):
    """Isola os pedaços por hora: horas × letra = 12."""
    return contas(('em ' + str(horas) + ' horas', [(f'{horas} × {letra}', '12')]),
                  (f'divida os dois lados por {horas}',
                   [(fr(f'{risca(horas)} × {letra}', risca(horas)), fr(12, horas)),
                    (letra, f'<b>{pedacos}</b> (porque {horas} × {pedacos} = 12)')]))


piscina_aula = [
    abre('acima-mat-04'),
    ('o desenho', desenho(175,
                          quadro(40, 12, 80, 30, cor=VERDE), rotulo(80, 33, 'torneira A'), seta(80, 44, 125, 76),
                          quadro(270, 12, 80, 30, cor=AZUL), rotulo(310, 33, 'torneira B'), seta(310, 44, 265, 76),
                          quadro(100, 80, 190, 55, cor=AMARELO), rotulo(195, 113, 'piscina vazia'),
                          seta(195, 137, 195, 158), rotulo(195, 173, 'ralo (tira água)'))
     + 'sozinha, <b>A</b> enche em <b>6 h</b> e <b>B</b> em <b>4 h</b><br>'
       'sozinho, o <b>ralo</b> esvazia em <b>12 h</b><br>quer: o tempo para encher com <b>os três abertos</b>'),
    ('corte a piscina em pedaços', desenho(66, piscina(8, []), rotulo(195, 60, 'a piscina inteira = 12 pedaços iguais'))
     + 'por que 12? porque dá para repartir<br>pelas 6 h, pelas 4 h e pelas 12 h, sem quebrar:'
     + contas(('', [('6 × 2', '12'), ('4 × 3', '12'), ('12 × 1', '12')]))),
    ('1 hora da torneira A', '<b>A</b>: quantos pedaços a torneira A enche em 1 hora'
     + por_hora('A', 6, 2)
     + desenho(40, piscina(6, [VERDE] * 2))),
    ('1 hora da torneira B', '<b>B</b>: quantos pedaços a torneira B enche em 1 hora'
     + por_hora('B', 4, 3)
     + desenho(40, piscina(6, [AZUL] * 3))),
    ('1 hora do ralo', '<b>R</b>: quantos pedaços o ralo tira em 1 hora'
     + por_hora('R', 12, 1)
     + desenho(40, piscina(6, [AMARELO]), xis(0, 6))),
    ('1 hora com tudo aberto', desenho(66, piscina(6, [VERDE] * 2 + [AZUL] * 3), xis(4, 6),
                                       rotulo(55, 58, 'A pôs 2'), rotulo(125, 58, 'B pôs 3'),
                                       rotulo(260, 58, 'o ralo tirou 1 (✗)'))
     + eq(('J', 'ficam em 1 h, juntos'), '=', ('A', 'põe'), '+', ('B', 'põe'), '−', ('R', 'tira'))
     + eq(('J', 'ficam em 1 h'), '=', ('2 + 3 − 1', 'A, B, ralo'), '=', ('5 − 1', '2 + 3 = 5'), '=', ('4', 'pedaços'))),
    ('hora depois de hora', 'cada hora ficam mais <b>4</b> pedaços'
     + desenho(180, piscina(6, [AMARELO] * 4), rotulo(195, 50, '1 hora: 1 × 4 = 4'),
               piscina(66, [AMARELO] * 8), rotulo(195, 110, '2 horas: 2 × 4 = 8'),
               piscina(126, [AMARELO] * 12), rotulo(195, 170, '? horas: piscina cheia, 12'))),
    ('a conta do tempo', '<b>T</b>: o tempo para encher, em horas'
     + eq(('T', 'horas'), '×', ('J', 'pedaços por hora'), '=', ('12', 'piscina cheia'))
     + contas(('com o número', [('T × 4', '12')]),
              ('divida os dois lados por 4', [(fr(f'T × {risca(4)}', risca(4)), fr(12, 4)),
                                              ('T', '<b>3 h</b> (porque 3 × 4 = 12)')]))),
    ('a resposta', 'conferindo, em <b>3 horas</b>:'
     + contas(('', [('A põe', '3 × 2 = 6'), ('B põe', '3 × 3 = 9'), ('ralo tira', '3 × 1 = 3'),
                    ('na piscina', '6 + 9 − 3'), ('na piscina', '15 − 3 = 12 pedaços: cheia ✓')]))
     + eq(('T', 'tempo para encher'), '=', ('3 h', 'alternativa D'))),
]
BLOCOS_PISCINA = [('O que a questão dá', 3), ('Cada um em 1 hora', 3), ('Os três juntos', 3), ('A resposta', 1)]


# ================ 2. cinco números ================
def lugares(valores, pintado=(), y=6, nomes=True):
    partes = []
    for i, v in enumerate(valores):
        x = 45 + 62 * i
        partes.append(quadro(x, y, 52, 40, cor=AMARELO if i in pintado else None))
        partes.append(rotulo(x + 26, y + 27, v, 21))
        if nomes:
            partes.append(rotulo(x + 26, y + 58, f'{i + 1}º', 15))
    return ''.join(partes)


numeros_aula = [
    abre('acima-mat-05'),
    ('os cinco lugares', desenho(74, lugares(['?'] * 5, pintado=(4,)))
     + '<b>ordem crescente</b>: do menor para o maior<br>(pode repetir)<br>'
       '<b>inteiro positivo</b>: 1, 2, 3, ... sem vírgula<br><br>'
       'média <b>7</b>, mediana <b>6</b>, moda só o <b>4</b><br>quer: o <b>maior</b> número que cabe no <b>5º</b> lugar'),
    ('as três palavras', 'um exemplo com outra lista: <b>1, 3, 3, 5, 8</b>'
     + '<br><br><b>mediana</b>: o do meio, aqui o 3º: <b>3</b><br>'
       '<b>moda</b>: o que mais aparece: <b>3</b> (2 vezes)<br>'
       '<b>média</b>: soma de todos dividida pela quantidade'
     + contas(('média do exemplo', [('soma', '1 + 3 + 3 + 5 + 8 = 20'), ('média', f'{fr(20, 5)} = 4 (porque 5 × 4 = 20)')]))),
    ('a mediana é 6', 'mediana: o do meio, o <b>3º</b>'
     + desenho(74, lugares(['', '', '6', '', ''], pintado=(2,)))
     + 'ficam <b>2</b> lugares antes e <b>2</b> depois'),
    ('a moda é 4', 'moda só o 4: ele aparece <b>mais</b> que qualquer outro<br>então aparece pelo menos <b>2 vezes</b><br>'
                   '4 é menor que 6: vem <b>antes</b> do 3º lugar'
     + desenho(74, lugares(['4', '4', '6', '', ''], pintado=(0, 1)))
     + 'antes do 6 só há 2 lugares: os dois são 4'),
    ('o que os outros não podem', desenho(74, lugares(['4', '4', '6', 'Q', 'U']))
     + '<b>Q</b>: o quarto número<br><b>U</b>: o último número (o que a questão quer)<br><br>'
       'o 4 aparece 2 vezes<br>se outro número também aparecer 2 vezes, <b>empata</b><br>e a moda deixa de ser só o 4'),
    ('a média dá a soma', '<b>S</b>: a soma dos 5 números'
     + eq((fr('S', 5), 'soma pela quantidade'), '=', ('7', 'a média'))
     + 'multiplique <b>os dois lados</b> por 5'
     + contas(('', [(fr(f'S × {risca(5)}', risca(5)), '7 × 5'), ('S', '<b>35</b>')]))),
    ('quanto sobra para Q e U', desenho(74, lugares(['4', '4', '6', 'Q', 'U'], pintado=(3, 4)))
     + contas(('a soma', [('4 + 4 + 6 + Q + U', '35'), ('14 + Q + U', '35 (4 + 4 + 6 = 14)')]),
              ('tire 14 dos dois lados', [(f'{risca(14)} + Q + U − {risca(14)}', '35 − 14'),
                                          ('Q + U', '<b>21</b>')]))),
    ('para o U ficar grande', desenho(74, lugares(['4', '4', '6', 'Q', 'U'], pintado=(4,)))
     + eq(('Q', 'o quarto'), '+', ('U', 'o último'), '=', ('21', 'do bloco 3'))
     + 'os 21 são repartidos entre os dois:<br>o que o Q <b>não</b> usa vai para o U<br><br>'
       'então o Q tem que ser o <b>menor</b> possível<br>e, pela ordem, o Q não é menor que o 6'),
    ('o Q pode ser 6?', desenho(74, lugares(['4', '4', '6', '6', 'U'], pintado=(2, 3)))
     + 'o 6 apareceria <b>2 vezes</b>, igual ao 4:<br>duas modas ✗<br><br>'
       'o próximo inteiro depois do 6 é o <b>7</b>'
     + eq(('Q', 'o menor que serve'), '=', ('7', 'só aparece 1 vez'))),
    ('o último', eq(('Q', 'o quarto'), '+', ('U', 'o último'), '=', ('21', 'do bloco 3'))
     + contas(('com o Q', [('7 + U', '21')]),
              ('tire 7 dos dois lados', [(f'{risca(7)} + U − {risca(7)}', '21 − 7'), ('U', '<b>14</b>')]))),
    ('a resposta', desenho(74, lugares(['4', '4', '6', '7', '14'], pintado=(4,)))
     + contas(('conferindo', [('S', '4 + 4 + 6 + 7 + 14 = 35'), ('média', f'{fr(35, 5)} = 7 ✓ (5 × 7 = 35)'),
                              ('mediana', '6 ✓'), ('moda', 'só o 4 ✓')]))
     + eq(('U', 'maior último número'), '=', ('14', 'alternativa C'))),
]
BLOCOS_NUMEROS = [('O que a questão dá', 3), ('Os três primeiros', 3), ('A soma', 2), ('O último', 3), ('A resposta', 1)]


# ================ 3. coeficiente de variação ================
def reta(y, pontos, meio, nome=''):
    """Reta de 0 a 35; cada unidade mede 10."""
    partes = [traco(15, y, 375, y, CINZA, 2)]
    for v in pontos:
        partes.append(f'<circle cx="{20 + 10 * v}" cy="{y}" r="7" style="fill:{AMARELO}" stroke="#333" stroke-width="2.5"/>')
        partes.append(rotulo(20 + 10 * v, y - 13, str(v)))
    xm = 20 + 10 * meio
    partes.append(traco(xm, y - 9, xm, y + 9, VERMELHO, 3))
    partes.append(rotulo(xm, y + 25, f'média {meio}'))
    if nome:
        partes.append(rotulo(45, y + 25, nome, 15))
    return ''.join(partes)


Mn, Dn = 'M<sub>n</sub>', 'D<sub>n</sub>'

variacao_aula = [
    abre('acima-mat-06'),
    ('o que o enunciado dá', 'média: <b>10</b><br>desvio-padrão: <b>3</b><br>cada valor: <b>vezes 2</b>, depois <b>mais 5</b><br><br>'
                             'quer: o <b>coeficiente de variação</b> novo, <b>CV</b>'
     + eq(('CV', 'coeficiente'), '=', (fr('desvio novo', 'média nova'), 'o enunciado dá'))
     + 'as alternativas estão em <b>%</b>: quantos de cada 100'),
    ('um exemplo para enxergar', '<b>média</b>: o ponto de equilíbrio dos valores<br>'
                                 '<b>desvio-padrão</b>: o quanto eles ficam longe da média<br><br>'
                                 'exemplo com só 2 valores: <b>7</b> e <b>13</b>'
     + desenho(70, reta(34, [7, 13], 10))
     + contas(('média', [('média', f'{fr("7 + 13", 2)} = {fr(20, 2)}'), ('média', '10 (porque 2 × 10 = 20)')]),
              ('distâncias', [('de 7 a 10', '10 − 7 = 3'), ('de 10 a 13', '13 − 10 = 3: o desvio é 3')]))),
    ('o exemplo vezes 2', contas(('valores', [('1º', '7 × 2 = 14'), ('2º', '13 × 2 = 26')]),
                                 ('média', [('média', f'{fr("14 + 26", 2)} = {fr(40, 2)}'),
                                            ('média', '<b>20</b> (porque 2 × 20 = 40)')]))
     + 'a média também dobrou: 10 × 2 = 20'),
    ('as distâncias dobram', desenho(140, reta(30, [7, 13], 10, 'antes'), reta(100, [14, 26], 20, 'vezes 2'))
     + contas(('distâncias novas', [('de 14 a 20', '20 − 14 = 6'), ('de 20 a 26', '26 − 20 = 6')]))
     + 'o desvio foi de 3 para <b>6</b>: dobrou'),
    ('agora mais 5', contas(('valores', [('1º', '14 + 5 = 19'), ('2º', '26 + 5 = 31')]),
                            ('média', [('média', f'{fr("19 + 31", 2)} = {fr(50, 2)}'),
                                       ('média', '<b>25</b> (porque 2 × 25 = 50)')]))
     + 'a média também ganhou 5: 20 + 5 = 25'),
    ('as distâncias não mudam', desenho(140, reta(30, [14, 26], 20, 'antes'), reta(100, [19, 31], 25, 'mais 5'))
     + contas(('distâncias novas', [('de 19 a 25', '25 − 19 = 6'), ('de 25 a 31', '31 − 25 = 6')]))
     + 'todos andaram 5 juntos: o desvio continua <b>6</b>'),
    ('a média nova', 'no exemplo, a média era <b>10</b> e a nova ficou <b>25</b><br><b>M</b> = 10 (média) &nbsp; <b>M<sub>n</sub></b> = 25 (o <b>n</b> é "novo")<br><b>D</b>: desvio-padrão'
     + eq((Mn, 'média nova'), '=', ('M × 2', 'a média dobra'), '+', ('5', 'e ganha 5'))
     + contas(('com M = 10', [(Mn, '10 × 2 + 5'), (Mn, '20 + 5'), (Mn, '<b>25</b>')]))),
    ('o desvio novo', eq((Dn, 'desvio novo'), '=', ('D × 2', 'só o vezes 2'))
     + eq((Dn, 'desvio novo'), '=', ('3 × 2', 'D = 3'), '=', ('6', 'novo desvio'))
     + 'o <b>mais 5</b> não entra: ele move todos juntos<br>e não afasta ninguém'),
    ('o coeficiente', eq(('CV', 'coeficiente'), '=', (fr(Dn, Mn), 'desvio sobre média'))
     + eq(('CV', 'coeficiente'), '=', (fr(6, 25), 'do bloco 4'))
     + 'ou seja: o desvio é 6 partes de 25 da média'),
    ('de cada 100', '<b>%</b> pede o número de baixo igual a <b>100</b><br>25 × 4 = 100: multiplique em cima e embaixo por 4'
     + eq(('CV', 'coeficiente'), '=', (fr('6 × 4', '25 × 4'), 'os dois × 4'), '=', (fr(24, 100), '24 de cada 100'))
     + 'tira-prova, voltando por 4:'
     + eq((fr(24, 100), 'o achado'), '=', (fr('24 ÷ 4', '100 ÷ 4'), 'os dois ÷ 4'), '=', (fr(6, 25), 'o mesmo ✓'))),
    ('a resposta', eq(('CV', 'coeficiente novo'), '=', ('24%', '24 de cada 100'))
     + '<b>alternativa E</b>'),
]
BLOCOS_VARIACAO = [('O que a questão dá', 3), ('Vezes 2', 2), ('Mais 5', 2), ('Média e desvio novos', 2),
                   ('O coeficiente', 3)]


# ================ 4. curral ================
def curral(x_nome, y_nome, pintado=True):
    return (quadro(35, 8, 320, 18, cor='#cccccc') + rotulo(195, 22, 'muro (de graça)', 15)
            + quadro(95, 26, 200, 80, cor=AMARELO if pintado else None)
            + rotulo(70, 72, x_nome) + rotulo(320, 72, x_nome) + rotulo(195, 128, y_nome)
            + (rotulo(195, 72, 'ÁREA') if pintado else ''))


def morro(topo='?', valor=''):
    return desenho(160, traco(30, 125, 365, 125, CINZA, 2),
                   '<path d="M60 125 Q195 -75 330 125" fill="none" stroke="#333" stroke-width="3"/>',
                   '<circle cx="60" cy="125" r="6"/>', '<circle cx="330" cy="125" r="6"/>',
                   f'<circle cx="195" cy="25" r="7" style="fill:{AMARELO}" stroke="#333" stroke-width="2.5"/>',
                   traco(195, 32, 195, 125, CINZA, 2),
                   rotulo(60, 147, 'X = 0'), rotulo(330, 147, 'X = 50'), rotulo(195, 147, f'X = {topo}'),
                   rotulo(262, 27, valor or 'topo'), rotulo(40, 20, 'ÁREA'))


curral_aula = [
    abre('acima-mat-07'),
    ('o desenho', desenho(135, curral('lado', 'lado da frente'))
     + 'a <b>tela</b> cerca só <b>3 lados</b>: os 2 que saem do muro e o da frente<br><br>'
       'tela: <b>100 m</b>, toda usada<br>quer: a <b>maior ÁREA</b> (a parte amarela), em m²'),
    ('o que é área', 'um exemplo: retângulo de <b>3 m</b> por <b>2 m</b>'
     + desenho(90, ''.join(quadro(150 + 34 * c, 6 + 34 * l, 34, cor=AMARELO) for c in range(3) for l in range(2)),
               rotulo(201, 88, '3 m'), rotulo(122, 45, '2 m'))
     + eq(('ÁREA', 'do exemplo'), '=', ('3 × 2', 'lado vezes lado'), '=', ('6 m²', 'quadradinhos'))
     + '<b>m²</b>: quadradinho de 1 m de cada lado'),
    ('um curral para testar', 'se você fizer cada lado que sai do muro com <b>10 m</b>:'
     + desenho(135, curral('10', '80', pintado=False))
     + contas(('', [('os dois lados', '10 + 10 = 20 m'), ('sobra para a frente', '100 − 20 = 80 m'),
                    ('ÁREA', '10 × 80 = 800 m²')]))),
    ('a tela com letras', desenho(135, curral('X', 'Y'))
     + '<b>X</b>: cada lado que sai do muro &nbsp; <b>Y</b>: o da frente<br><b>2X</b> quer dizer X + X'
     + contas(('a tela', [('2X + Y', '100')]),
              ('tire 2X dos dois lados', [(f'{risca("2X")} + Y − {risca("2X")}', '100 − 2X'), ('Y', '100 − 2X')]))),
    ('a área com uma letra só', eq(('ÁREA', 'do curral'), '=', ('X', 'lado'), '×', ('Y', 'frente'))
     + eq(('ÁREA', 'do curral'), '=', ('X', 'lado'), '×', ('(100 − 2X)', 'o Y trocado'))
     + 'os parênteses mandam fazer a conta de dentro antes'
     + contas(('testando X = 10', [('ÁREA', '10 × (100 − 2 × 10)'), ('ÁREA', '10 × 80 = 800 ✓')]))),
    ('área zero, de um lado', 'se os lados que saem do muro têm <b>0 m</b>,<br>você não tem curral: a tela fica deitada no muro'
     + contas(('X = 0', [('ÁREA', '0 × (100 − 0)'), ('ÁREA', '0 × 100'), ('ÁREA', '<b>0</b>')]))),
    ('área zero, do outro', 'se você gastar a tela toda nos 2 lados, <b>Y = 0</b><br>quanto fica cada lado?'
     + contas(('a tela', [('2 × X', '100')]),
              ('divida os dois lados por 2', [(fr(f'{risca(2)} × X', risca(2)), fr(100, 2)),
                                              ('X', '50 (porque 2 × 50 = 100)')]),
              ('a área', [('ÁREA', '50 × 0'), ('ÁREA', '<b>0</b>')]))),
    ('o morro', morro()
     + 'a área sai do zero, <b>sobe</b>, e <b>desce</b> até o zero<br>'
       'esse morro se chama <b>parábola</b><br>os dois lados dele são <b>espelho</b> um do outro:<br>'
       'o topo fica <b>bem no meio</b> dos dois zeros'),
    ('o X do topo', morro('25')
     + 'meio: some os dois zeros e divida por 2'
     + eq(('X', 'no topo'), '=', (fr('0 + 50', 2), 'o meio'), '=', (fr(50, 2), '0 + 50'), '=', ('25 m', '2 × 25 = 50'))),
    ('a frente', eq(('Y', 'frente'), '=', ('100', 'a tela'), '−', ('2X', 'os dois lados'))
     + contas(('com X = 25', [('Y', '100 − 2 × 25'), ('Y', '100 − 50 = <b>50 m</b>')]))
     + desenho(135, curral('25', '50'), largura=360)),
    ('a resposta', eq(('ÁREA', 'a maior'), '=', ('25', 'X'), '×', ('50', 'Y'))
     + eq(('ÁREA', 'a maior'), '=', ('1 250 m²', 'alternativa B'))
     + contas(('conferindo a tela', [('tela usada', '25 + 25 + 50 = 100 ✓')]))),
]
BLOCOS_CURRAL = [('O que a questão dá', 3), ('A tela', 3), ('Os dois zeros', 3), ('O topo', 2), ('A resposta', 1)]


# ================ 5. bactérias ================
def dobras():
    partes = []
    for i, (n, t) in enumerate([('500', 'começo'), ('1 000', '20 min'), ('2 000', '40 min'), ('4 000', '60 min')]):
        x = 8 + 102 * i
        partes.append(quadro(x, 14, 68, 40, cor=AMARELO) + rotulo(x + 34, 40, n) + rotulo(x + 34, 74, t, 15))
        if i < 3:
            partes.append(seta(x + 70, 34, x + 100, 34) + rotulo(x + 85, 25, '×2', 15))
    return ''.join(partes)


POT_N = '2<sup>N</sup>'

bacterias_aula = [
    abre('acima-mat-08'),
    ('o desenho', desenho(82, dobras())
     + '<b>dobrar</b>: ficar 2 vezes o que era'
     + contas(('', [('500 × 2', '1 000'), ('1 000 × 2', '2 000'), ('2 000 × 2', '4 000')]))),
    ('o que o enunciado dá', 'começo: <b>500</b><br>dobra a cada <b>20 minutos</b><br>'
                             'só se conta logo depois de uma dobra<br><b>log 2 = 0,3</b> (o que é log vem no bloco 3)<br><br>'
                             'meta: <b>passar de 400 000</b><br>quer: o <b>menor tempo</b>'),
    ('contar as dobras', contas(('', [('1 dobra', '500 × 2'), ('2 dobras', f'500 × 2 × 2 = 500 × 2<sup>2</sup>'),
                                      ('3 dobras', f'500 × 2 × 2 × 2 = 500 × 2<sup>3</sup>')]))
     + 'o número pequeno em cima conta <b>quantas vezes</b> o 2 multiplica<br>'
       '<b>N</b>: o número de dobras'
     + eq((f'500 × {POT_N}', 'bactérias após N dobras'), '&gt;', ('400 000', 'a meta'))
     + '<b>&gt;</b>: "maior que"'),
    ('deixar o 2 sozinho', 'divida <b>os dois lados</b> por 500'
     + eq((fr(f'{risca(500)} × {POT_N}', risca(500)), 'lado de cá'), '&gt;', (fr('400 000', 500), 'lado de lá'))
     + eq((fr('400 000', 500), 'a conta'), '=', (fr('400 000 ÷ 100', '500 ÷ 100'), 'os dois ÷ 100'), '=', (fr('4 000', 5), 'menor'))
     + '4 000 por 5: como 5 × 8 = 40, então 5 × 800 = 4 000<br>'
       f'logo <b>{POT_N} &gt; 800</b> (quantas vezes cresce)'),
    ('o que é log', 'o N está lá em cima: o <b>log</b> serve para descê-lo<br><br>'
                    '<b>log</b> de um número: o número pequeno que o <b>10</b><br>precisa para virar esse número'
     + contas(('', [('log 10', '1, porque 10<sup>1</sup> = 10'), ('log 100', '2, porque 10<sup>2</sup> = 10 × 10 = 100'),
                    ('log 1 000', '3, porque 10<sup>3</sup> = 1 000')]))
     + 'o enunciado dá <b>log 2 = 0,3</b>'),
    ('vezes vira mais', contas(('com o 10', [('10 × 100', '1 000'), ('log 1 000', '3'), ('log 10 + log 100', '1 + 2 = 3 ✓')]))
     + 'o log de uma multiplicação é a <b>soma</b> dos logs<br><br>'
       'então, no 2 repetido, cada 2 soma 0,3:'
     + contas(('', [('log (2 × 2)', '0,3 + 0,3 = 0,6'), (f'log {POT_N}', 'N × 0,3')]))),
    ('o log de 800', 'quebre o 800 em partes que você conhece'
     + contas(('as partes', [('800', '8 × 100'), ('8', '2 × 2 × 2')]),
              ('os logs', [('log 8', '0,3 + 0,3 + 0,3 = 0,9'), ('log 100', '2')]),
              ('juntando', [('log 800', 'log 8 + log 100'), ('log 800', '0,9 + 2 = <b>2,9</b>')]))),
    ('log nos dois lados', eq((POT_N, 'do bloco 2'), '&gt;', ('800', 'do bloco 2'))
     + 'número maior tem log maior: o <b>&gt;</b> continua'
     + eq((f'log {POT_N}', 'lado de cá'), '&gt;', ('log 800', 'lado de lá'))
     + eq(('N × 0,3', 'do bloco 3'), '&gt;', ('2,9', 'do bloco 3'))),
    ('deixar o N sozinho', 'divida <b>os dois lados</b> por 0,3'
     + eq((fr(f'N × {risca("0,3")}', risca('0,3')), 'lado de cá'), '&gt;', (fr('2,9', '0,3'), 'lado de lá'))
     + eq(('N', 'dobras'), '&gt;', (fr('2,9 × 10', '0,3 × 10'), 'tira a vírgula'), '=', (fr(29, 3), 'os dois × 10'))
     + '29 por 3: 3 × 9 = 27, sobra 29 − 27 = 2<br>'
       'a sobra 2 são 200 centésimos: 3 × 66 = 198, sobra 2 de novo<br>'
       'o 6 se repete sem fim: <b>N &gt; 9,66...</b>'),
    ('dobra é inteira', 'só existe 1 dobra, 2 dobras...: o primeiro<br>inteiro maior que 9,66... é o <b>10</b><br><br>'
                        'o 2 multiplicado: 2, 4, 8, 16, 32, 64, 128, 256, <b>512</b> (9º), <b>1 024</b> (10º)'
     + contas(('9 dobras', [('bactérias', '500 × 512 = 256 000 (não passou)')]),
              ('10 dobras', [('bactérias', '500 × 1 024 = 512 000 (passou ✓)')]))
     + eq(('N', 'menor número de dobras'), '=', ('10', 'dobras'))),
    ('de dobras para minutos', contas(('', [('1 dobra', '1 × 20 = 20 min'), ('2 dobras', '2 × 20 = 40 min'),
                                            ('3 dobras', '3 × 20 = 60 min')]))
     + '<b>T</b>: o tempo em minutos'
     + eq(('T', 'tempo'), '=', ('N', 'dobras'), '×', ('20', 'minutos cada'))),
    ('a resposta', eq(('T', 'tempo'), '=', ('10 × 20', 'N = 10, do bloco 4'))
     + eq(('T', 'menor tempo'), '=', ('200 min', 'alternativa D'))),
]
BLOCOS_BACTERIAS = [('O que a questão dá', 3), ('Quantas vezes cresce', 2), ('O que é log', 3), ('Achar o N', 3),
                    ('O tempo', 2)]

AULAS = [
    ('acima-mat-04', 'Amostra no papel: a piscina com ralo', piscina_aula, BLOCOS_PISCINA),
    ('acima-mat-05', 'Amostra no papel: os cinco números', numeros_aula, BLOCOS_NUMEROS),
    ('acima-mat-06', 'Amostra no papel: o coeficiente de variação', variacao_aula, BLOCOS_VARIACAO),
    ('acima-mat-07', 'Amostra no papel: o curral no muro', curral_aula, BLOCOS_CURRAL),
    ('acima-mat-08', 'Amostra no papel: as bactérias que dobram', bacterias_aula, BLOCOS_BACTERIAS),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
