# Leva 23 de aula em blocos: as 5 de Geometria Plana (irrigador, terreno 10%, horta, loteamento e triângulo musical).
# Cada uma ensina com um exemplo de outros números; a conta da questão só aparece no último bloco.
# Figuras do triângulo e o h = 8 cm: página do ENEM 2021 em public/questoes-imagens (questão 146).
# Uso: python3 docs/nivel-acima/montar-leva-23.py
import json
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

AZUL = '#bcd9f5'
VERDE = '#cfe8b8'
CINZA = '#999999'
LOTE = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-23.json').read_text())}


def caixa(x, y, w, h, cor='none'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" style="fill:{cor}" stroke="#333" stroke-width="2.5"/>'


def bola(x, y, r, cor='none'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2.5"/>'


def linha(d, cor='#333', w=2.5, extra=''):
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{w}" {extra}/>'


def raiz(x=3):
    return f'<span class="rz"><span>{x}</span></span>'


def abre(nome, tam=21):
    """1º quadro: o enunciado do JSON, palavra por palavra, e as 5 alternativas."""
    q = LOTE[nome]
    texto = q['enunciado'].replace(' [IMAGEM]', '').replace('m2', 'm²').replace('\n', '<br>')
    letras = ' &nbsp; '.join(f'{l}) {q[l]}' for l in 'ABCDE')
    return ('a questão', f'<div style="font-size:{tam}px;line-height:1.4">{texto}</div>'
                         f'<div style="font-size:{max(tam, 18)}px;margin-top:18px;line-height:1.5">{letras}</div>')


def gravar(nome, titulo, aula, blocos):
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, aula, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(aula))


# ================ 1. irrigador ================
def terreno(lado, centro='irrigador', canto='canto seco'):
    return desenho(
        222, caixa(150, 8, 180, 180, VERDE), bola(240, 98, 90, AZUL), bola(240, 98, 5, '#333'),
        rotulo(240, 125, centro, 16), rotulo(240, 62, 'molhado', 16),
        rotulo(62, 24, canto, 17), seta(108, 20, 161, 17),
        rotulo(240, 212, f'{lado} m', 18), largura=390)


def raio_desenho():
    return desenho(
        215, caixa(105, 8, 180, 180), bola(195, 98, 90, AZUL), bola(195, 98, 5, '#333'),
        traco(195, 98, 285, 98, '#c0392b', 4), rotulo(240, 86, 'raio = ?', 17),
        rotulo(195, 210, '12 m', 18), largura=300)


def sobra():
    return desenho(
        130, caixa(20, 10, 90, 90, VERDE), rotulo(135, 63, '−', 30),
        bola(200, 55, 45, AZUL), rotulo(263, 63, '=', 30),
        caixa(285, 10, 90, 90, VERDE), bola(330, 55, 45, '#fffdf6'),
        rotulo(65, 122, 'quadrado', 16), rotulo(200, 122, 'círculo', 16), rotulo(330, 122, '4 cantos', 16))


irrigador = [
    abre('mat-cob-02'),
    ('o desenho', terreno(40) + 'a água faz um círculo que encosta nos <b>4 lados</b><br>'
     'a grama vai só nos <b>4 cantos</b> verdes<br>quer: o <b>gasto</b>, em reais'),
    ('outro lugar, para aprender', 'a conta do seu fica com você. Este é <b>parecido</b>:<br><br>'
     'uma praça quadrada de <b>12 m</b> de lado<br>no centro, um chafariz molha um círculo que encosta nos 4 lados<br>'
     'nos cantos vai um piso de <b>R$ 7</b> cada metro quadrado<br><br>quanto custa o piso?'),
    ('o quadrado inteiro', terreno(12, 'chafariz', 'canto')
     + '<b>área</b>: o tamanho do chão. <b>1 m²</b> é um quadradinho de 1 m por 1 m'
     + contas(('quadrado', [('Q', '12 × 12 = <b>144 m²</b>')]))),
    ('o raio do círculo', raio_desenho()
     + '<b>raio</b>: do centro até a borda do círculo<br>é a <b>metade</b> do lado'
     + contas(('raio', [('r', f'{fr(12, 2)} = <b>6 m</b>')]))),
    ('a área do círculo', 'a regra: <b>C = π × r²</b><br>'
     '<b>C</b>: área do círculo. <b>r²</b> é o raio vezes ele mesmo<br>'
     '<b>π</b> (lê "pi") é um número; aqui vale <b>3</b>'
     + contas(('círculo', [('r²', '6 × 6 = 36'), ('C', '3 × 36'), ('C', '90 + 18'), ('C', '<b>108 m²</b>')]))
     + '90 é 3 × 30 e 18 é 3 × 6'),
    ('o que sobra são os cantos', sobra()
     + contas(('cantos', [('S', '144 − 108'), ('S', '<b>36 m²</b>')]))
     + '<b>S</b>: a parte seca, os 4 cantos juntos'),
    ('o gasto', 'cada 1 m² custa <b>R$ 7</b>, e são <b>36 m²</b>'
     + contas(('gasto', [('G', '36 × 7'), ('G', '210 + 42'), ('G', '<b>R$ 252</b>')]))
     + '210 é 30 × 7 e 42 é 6 × 7<br>252 é o gasto da <b>praça</b> do exemplo'),
    ('agora o seu', 'terreno de <b>40 m</b> de lado, π = <b>3</b>, grama a <b>R$ 5</b> o m²<br><br>'
     '<b>1.</b> qual é a área do quadrado?<br><br><b>2.</b> qual é o raio? e a área do círculo?<br><br>'
     '<b>3.</b> quanto sobra nos cantos?<br><br><b>4.</b> quanto custa essa sobra?<br><br>'
     'faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('quadrado', [('Q', '40 × 40 = 1 600 m²')]),
                                   ('raio', [('r', f'{fr(40, 2)} = 20 m')]),
                                   ('círculo', [('C', '3 × 20² = 3 × 400 = 1 200 m²')]),
                                   ('cantos', [('S', '1 600 − 1 200 = 400 m²')]),
                                   ('gasto', [('G', '400 × 5 = <b>R$ 2 000</b>')]))
     + '4 ÷ 2 = 2, então 40 ÷ 2 = 20<br><b>alternativa D</b>'),
]
gravar('mat-cob-02', 'Irrigador: a grama dos cantos, no papel', irrigador,
       [('A questão', 2), ('Outra praça', 3), ('O círculo e os cantos', 3), ('Sua vez', 1), ('Conferir', 1)])


# ================ 2. terreno que cresce ================
def cresce(larg, comp, mais):
    """Terreno antigo cheio; o novo contorna por cima e pela direita."""
    return desenho(
        215, caixa(85, 8, 252, 162), caixa(85, 35, 210, 135, AZUL),
        rotulo(190, 108, 'terreno antigo', 17),
        rotulo(48, 108, f'{larg} m', 18), rotulo(190, 193, f'{comp} m', 18),
        rotulo(316, 193, mais, 17), rotulo(58, 27, mais, 17), largura=430)


def pedacos():
    return desenho(
        222, caixa(85, 35, 200, 140, AZUL), caixa(285, 35, 40, 140, AMARELO),
        caixa(85, 7, 200, 28, AMARELO), caixa(285, 7, 40, 28, AMARELO),
        rotulo(185, 111, '40 × 50', 18), rotulo(48, 111, '40 m', 17), rotulo(185, 198, '50 m', 17),
        rotulo(305, 198, '10 m', 17), rotulo(58, 27, '8 m', 17), largura=430)


dez = [
    abre('mat-jun-pla-01', 23),
    ('o desenho', cresce(20, 30, '+10%')
     + 'os <b>dois</b> lados aumentam 10%<br>quer: quantos <b>por cento</b> a <b>área</b> aumentou'),
    ('outro terreno, para aprender', 'a conta do seu fica com você. Este é <b>parecido</b>:<br><br>'
     'um terreno de <b>40 m</b> por <b>50 m</b><br>cada lado aumenta <b>20%</b><br><br>'
     'em quantos por cento a área aumenta?'),
    ('o que é 20%', '<b>20%</b> quer dizer <b>20 de cada 100</b><br>20% de um lado: 20 vezes o lado, dividido por 100'
     + contas(('lado de 40', [('a mais', f'{fr("20 × 40", 100)} = {fr(800, 100)} = 8 m')]),
              ('lado de 50', [('a mais', f'{fr("20 × 50", 100)} = {fr(1000, 100)} = 10 m')]))
     + '800 são 8 centenas; 1 000 são 10 centenas'),
    ('os lados novos', pedacos()
     + contas(('somar', [('lado', '40 + 8 = <b>48 m</b>'), ('outro', '50 + 10 = <b>60 m</b>')]))),
    ('as duas áreas', '<b>área</b> de retângulo: um lado vezes o outro<br><b>m²</b>: quadradinhos de 1 m por 1 m'
     + contas(('antes', [('A', '40 × 50 = <b>2 000 m²</b>')]),
              ('depois', [('D', '48 × 60'), ('D', '2 400 + 480'), ('D', '<b>2 880 m²</b>')]))
     + '2 400 é 40 × 60 e 480 é 8 × 60'),
    ('quanto cresceu', pedacos()
     + 'o que entrou são os pedaços amarelos'
     + contas(('a mais', [('M', '2 880 − 2 000 = <b>880 m²</b>')]))),
    ('virar por cento', 'cresceu 880 em cima dos <b>2 000 de antes</b><br>por cento é com <b>100</b> embaixo, e 2 000 ÷ 20 = 100'
     + contas(('por cento', [('P', f"{fr(880, 2000)} = {fr('880 ÷ 20', '2000 ÷ 20')} = {fr(44, 100)}"),
                             ('P', '<b>44%</b>')]))
     + '880 ÷ 20 é 88 ÷ 2 = 44<br>o lado cresceu 20% e a área cresceu <b>44%</b>'),
    ('agora o seu', 'terreno de <b>20 m</b> por <b>30 m</b>, cada lado aumenta <b>10%</b><br><br>'
     '<b>1.</b> quais são os lados novos?<br><br><b>2.</b> qual é a área antes e depois?<br><br>'
     '<b>3.</b> quantos m² entraram?<br><br><b>4.</b> quanto isso é de cada 100 da área antiga?<br><br>'
     'faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('lados', [('a', f'20 + {fr("10 × 20", 100)} = 20 + 2 = 22 m'),
                                              ('b', f'30 + {fr("10 × 30", 100)} = 30 + 3 = 33 m')]),
                                   ('áreas', [('A', '20 × 30 = 600 m²'), ('D', '22 × 33 = 660 + 66 = 726 m²')]),
                                   ('a mais', [('M', '726 − 600 = 126 m²')]),
                                   ('por cento', [('P', f"{fr(126, 600)} = {fr('126 ÷ 6', '600 ÷ 6')} = {fr(21, 100)}")]))
     + '126 ÷ 6 é 120 ÷ 6 = 20 mais 6 ÷ 6 = 1<br><b>21%, alternativa A</b>'),
]
dez[-1] = (dez[-1][0], f'<div style="margin-top:-8px;line-height:1.3">{dez[-1][1].replace("class=" + chr(34) + "ct" + chr(34), "class=" + chr(34) + "ct" + chr(34) + " style=" + chr(34) + "font-size:21px;margin:2px auto" + chr(34))}</div>')
gravar('mat-jun-pla-01', 'Terreno 10% maior: quanto cresce a área, no papel', dez,
       [('A questão', 2), ('Outro terreno', 3), ('A área cresce', 3), ('Sua vez', 1), ('Conferir', 1)])


# ================ 3. horta ================
def horta():
    return desenho(
        190, caixa(100, 30, 190, 110, VERDE), rotulo(195, 92, 'horta', 20),
        rotulo(195, 18, 'tela', 17), rotulo(195, 168, 'tela', 17),
        rotulo(68, 91, 'tela', 17), rotulo(322, 91, 'tela', 17), largura=390)


def lados():
    return desenho(
        190, caixa(110, 30, 180, 110, VERDE),
        rotulo(200, 20, 'C', 20), rotulo(200, 166, 'C', 20), rotulo(88, 91, 'L', 20), rotulo(312, 91, 'L', 20),
        largura=330)


def tres():
    """Três hortas com a mesma volta de 24 m, em escala de 12 px por metro."""
    return desenho(
        140, caixa(10, 74, 120, 24, VERDE), caixa(150, 50, 96, 48, VERDE), caixa(285, 26, 72, 72, VERDE),
        rotulo(70, 118, '2 por 10', 17), rotulo(198, 118, '4 por 8', 17), rotulo(321, 118, '6 por 6', 17),
        rotulo(70, 136, '20 m²', 16), rotulo(198, 136, '32 m²', 16), rotulo(321, 136, '36 m²', 16))


def morro():
    pontos = [(0, 0), (2, 20), (4, 32), (6, 36), (8, 32), (10, 20), (12, 0)]
    xy = [(45 + 25 * l, 150 - 3 * a) for l, a in pontos]
    partes = [traco(20, 150, 370, 150, w=2)]
    partes.append(linha('M' + ' L'.join(f'{x} {y}' for x, y in xy), CINZA, 2))
    for (l, a), (x, y) in zip(pontos, xy):
        partes += [bola(x, y, 5, AMARELO if l in (0, 6, 12) else AZUL), rotulo(x, 172, l, 15)]
        if a:
            partes.append(rotulo(x + (-18 if l < 6 else 18 if l > 6 else 0), y - 10, a, 15))
        else:
            partes.append(rotulo(x, y - 14, a, 15))
    return desenho(198, *partes, rotulo(195, 193, 'largura em metros (em cima do ponto: área em m²)', 14), largura=450)


horta_aula = [
    abre('mat-jun-pla-02', 23),
    ('o desenho', horta() + 'os <b>40 m</b> de tela dão a volta nos 4 lados<br>'
     'quer: a <b>maior área</b> (o maior chão dentro da cerca)'),
    ('outra horta, para aprender', 'a conta da sua fica com você. Esta é <b>parecida</b>:<br><br>'
     'você tem <b>24 m</b> de tela<br>vai cercar um retângulo, usando tudo<br><br>qual é a maior área que dá?'),
    ('meia volta', lados() + 'a volta tem 2 larguras (<b>L</b>) e 2 comprimentos (<b>C</b>)<br>então uma de cada gasta a <b>metade</b> da tela'
     + contas(('metade', [('L + C', f'{fr(24, 2)} = <b>12 m</b>')]))),
    ('mesma tela, áreas diferentes', tres()
     + '<b>área</b> = largura × comprimento<br><b>m²</b>: quadradinhos de 1 m por 1 m<br>'
       'nos três, L + C dá 12'),
    ('os dois zeros', 'largura <b>0</b>: o comprimento fica 12'
     + contas(('sem largura', [('A', '0 × 12 = <b>0 m²</b>')]))
     + 'largura <b>12</b>: o comprimento fica 0'
     + contas(('sem comprimento', [('A', '12 × 0 = <b>0 m²</b>')]))
     + 'nos dois casos a cerca fecha sem nada dentro'),
    ('a maior fica no meio', morro()
     + 'a área sai do 0, sobe, e desce de volta ao 0<br>o topo está <b>na metade</b> entre os dois zeros'),
    ('a conta do topo', 'a metade entre a largura 0 e a largura 12'
     + contas(('largura', [('L', f'{fr(12, 2)} = 6 m')]),
              ('comprimento', [('C', '12 − 6 = 6 m')]),
              ('área', [('A', '6 × 6 = <b>36 m²</b>')]))),
    ('agora a sua', 'são <b>40 m</b> de tela<br><br>'
     '<b>1.</b> quanto somam uma largura e um comprimento?<br><br><b>2.</b> quais larguras deixam a área em zero?<br><br>'
     '<b>3.</b> qual é a largura do meio? e o comprimento?<br><br><b>4.</b> qual é a área ali?<br><br>'
     'faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('metade', [('L + C', f'{fr(40, 2)} = 20 m')]),
                                   ('zeros', [('L', '0 ou 20')]),
                                   ('meio', [('L', f'{fr(20, 2)} = 10 m'), ('C', '20 − 10 = 10 m')]),
                                   ('área', [('A', '10 × 10 = <b>100 m²</b>')]))
     + '4 ÷ 2 = 2, então 40 ÷ 2 = 20<br><b>alternativa D</b>'),
]
gravar('mat-jun-pla-02', 'Horta: a maior área com a mesma tela, no papel', horta_aula,
       [('A questão', 2), ('Outra horta', 3), ('Do zero ao topo', 3), ('Sua vez', 1), ('Conferir', 1)])


# ================ 4. loteamento ================
def fazenda(total, ruas, lote):
    grade = ''.join(caixa(125 + 40 * i, 20 + 40 * j, 40, 40, VERDE) for i in range(5) for j in range(3))
    return desenho(
        190, caixa(55, 20, 70, 120, '#d8d4c8'), grade,
        rotulo(90, 76, 'ruas e', 16), rotulo(90, 96, 'calçadas', 16),
        rotulo(90, 164, ruas, 17), rotulo(225, 164, f'terrenos de {lote}', 17),
        rotulo(195, 186, f'tudo junto: {total}', 17), largura=450)


def fila(promo, preco_promo, preco):
    return desenho(
        78, caixa(55, 8, 120, 40, AMARELO), caixa(185, 8, 160, 40, AZUL),
        rotulo(115, 34, f'{promo} primeiros', 17), rotulo(265, 34, 'os demais', 17),
        rotulo(115, 70, f'{preco_promo} cada', 16), rotulo(265, 70, f'{preco} cada', 16))


lotes = [
    abre('mat-pla-q-a', 20),
    ('o desenho', fazenda('3 hectares', '0,9 hectare', '300 m²') + fila(20, 'R$ 20 000', 'R$ 30 000')
     + 'quer: o <b>dinheiro total</b> das vendas'),
    ('outra fazenda, para aprender', 'a conta da sua fica com você. Esta é <b>parecida</b>:<br><br>'
     'loteamento de <b>2 hectares</b>, com <b>0,4 hectare</b> de ruas<br>o resto vira terrenos de <b>400 m²</b><br>'
     'os <b>10</b> primeiros: <b>R$ 15 000</b> cada<br>os demais: <b>R$ 25 000</b> cada<br><br>quanto entra no total?'),
    ('hectare vira m²', '<b>1 hectare</b> são <b>10 000 m²</b> (o enunciado dá)<br><b>m²</b>: quadradinho de 1 m por 1 m'
     + contas(('tudo', [('T', '2 × 10 000 = 20 000 m²')]),
              ('ruas', [('R', f'0,4 × 10 000 = {fr("4 × 10 000", 10)}'), ('R', '4 × 1 000 = 4 000 m²')]))
     + '0,4 é 4 dividido por 10, e 10 000 ÷ 10 = 1 000'),
    ('o que vira terreno', fazenda('2 hectares', '0,4 hectare', '400 m²')
     + 'tire as ruas do total'
     + contas(('para vender', [('V', '20 000 − 4 000 = <b>16 000 m²</b>')]))),
    ('quantos terrenos', 'quantos pedaços de 400 cabem em 16 000? <b>N</b> é essa quantidade'
     + contas(('caber', [('400 × N', '16 000'), ('N', fr(16000, 400))]),
              ('cortar zeros', [('N', f"{fr('16 000 ÷ 100', '400 ÷ 100')} = {fr(160, 4)}"),
                                ('N', '<b>40 terrenos</b>')]))
     + '4 × 40 = 160, confere'),
    ('dois preços', fila(10, 'R$ 15 000', 'R$ 25 000')
     + 'dos 40 terrenos, 10 saem no preço promocional'
     + contas(('os demais', [('D', '40 − 10 = <b>30 terrenos</b>')]))),
    ('o dinheiro', contas(('promoção', [('P', '10 × 15 000'), ('P', '150 000')]),
                          ('demais', [('Q', '30 × 25 000'), ('Q', '750 000')]),
                          ('total', [('S', '150 000 + 750 000'), ('S', '<b>R$ 900 000</b>')]))
     + '3 × 25 = 75, por isso 30 × 25 000 = 750 000'),
    ('agora a sua', '<b>3 ha</b> (hectares), <b>0,9</b> de ruas, terrenos de <b>300 m²</b><br>'
     '<b>20</b> a R$ 20 000 e os demais a R$ 30 000<br>'
     '<b>1.</b> quantos m² sobram para vender?<br><br><b>2.</b> quantos terrenos cabem?<br><br>'
     '<b>3.</b> quantos ficam fora da promoção?<br><br><b>4.</b> some o dinheiro dos dois grupos<br><br>'
     'faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('sobra', [('V', '30 000 − 9 000 = 21 000 m²')]),
                                   ('terrenos', [('N', f'{fr(21000, 300)} = {fr("21 000 ÷ 100", "300 ÷ 100")} = {fr(210, 3)} = 70')]),
                                   ('demais', [('D', '70 − 20 = 50')]),
                                   ('dinheiro', [('P', '20 × 20 000 = 400 000'), ('Q', '50 × 30 000 = 1 500 000'),
                                                 ('S', '<b>R$ 1 900 000</b>')]))
     + '3 × 10 000 = 30 000; 0,9 × 10 000 = 9 × 1 000<br>21 ÷ 3 = 7, então 210 ÷ 3 = 70<br><b>alternativa C</b>'),
]
lotes[-1] = (lotes[-1][0], '<div style="margin-top:-6px;line-height:1.3">'
             + lotes[-1][1].replace('class="ct"', 'class="ct" style="font-size:21px;margin:2px auto"') + '</div>')
gravar('mat-pla-q-a', 'Loteamento: o dinheiro das vendas, no papel', lotes,
       [('A questão', 2), ('Outra fazenda', 3), ('Terrenos e dinheiro', 3), ('Sua vez', 1), ('Conferir', 1)])


# ================ 5. triângulo ================
def figuras(altura_px=None, h='h = 8 cm', largura=430):
    """Figura 1 (o instrumento, aberto num canto, com a haste) e Figura 2 (equilátero com a altura)."""
    instrumento = (
        linha('M121 100 L49 100 Q35 100 42 88 L83 17 Q90 5 97 17 L135 83', '#555', 6)
        + linha('M72 84 L42 129', '#555', 5) + linha('M42 129 L26 153', '#111', 8))
    triangulo = (
        linha('M200 112 L320 112 L260 8 Z')
        + linha('M260 8 L260 112', '#333', 2, 'stroke-dasharray="7 6"')
        + linha('M260 99 L273 99 L273 112', '#333', 1.5)
        + seta(261, 62, 318, 44, '#333', 1.5))
    return desenho(
        162, instrumento, triangulo, rotulo(354, 42, h, 16),
        rotulo(102, 148, 'Figura 1', 16), rotulo(260, 148, 'Figura 2', 16), largura=largura)


def abre_triangulo():
    q = LOTE['mat-pla-q-b']
    antes, meio, depois = q['enunciado'].split(' [IMAGEM]')
    # meio começa com o ponto da frase da Figura 1; depois começa com o ponto da frase da Figura 2
    primeiro = antes + '.'
    resto = (meio.lstrip('. ') + depois).replace('√3', raiz())
    letras = ' &nbsp; '.join(f'{l}) {q[l]}' for l in 'ABCDE')
    estilo = 'font-size:16px;line-height:1.28'
    fig = figuras(largura=285).replace('style="max-width:285px"', 'style="max-width:285px;margin-bottom:2px"')
    return ('a questão', f'<div style="{estilo}">{primeiro}</div>{fig}<div style="{estilo}">{resto}</div>'
                         f'<div style="font-size:18px;margin-top:8px">{letras}</div>')


def corte(base='metade de L', alt='h', lado='L'):
    return desenho(
        190, f'<path d="M195 12 L285 168 L195 168 Z" style="fill:{AZUL}" stroke="none"/>',
        linha('M105 168 L285 168 L195 12 Z'), linha('M195 12 L195 168', '#c0392b', 3),
        linha('M195 155 L208 155 L208 168', '#333', 1.5),
        rotulo(180, 110, alt, 19), rotulo(262, 84, lado, 19), rotulo(128, 84, lado, 19),
        rotulo(240, 188, base, 17), largura=340)


def meio_l():
    return fr('L', 2)


triangulo = [
    abre_triangulo(),
    ('o desenho', figuras()
     + '<b>equilátero</b>: os 3 lados iguais (chame cada um de <b>L</b>)<br>'
       'a barra dá a volta no triângulo: <b>B = L + L + L</b><br>'
       'só dão a altura <b>h</b>. quer: a <b>barra</b> B, em cm'),
    ('cortar ao meio', corte() + 'a altura <b>h</b> corta o triângulo em duas metades iguais<br>'
     'a metade azul tem um <b>canto reto</b>, e a base dela é a <b>metade de L</b>'),
    ('Pitágoras na metade', corte()
     + '<b>hipotenusa</b> é o lado de frente para o canto reto: <b>L</b><br>'
       '<b>catetos</b> são os outros dois. <b>L²</b> é L vezes ele mesmo'
     + f'<div style="font-size:27px;margin-top:8px">L² = h² + ( {meio_l()} )²</div>'),
    ('deixar o h sozinho', contas(
        ('metade ao quadrado', [(f'( {meio_l()} )²', fr('L²', 4))]),
        ('tirar dos dois lados', [('h²', f'L² − {fr("L²", 4)}'), ('h²', f'{fr("4L²", 4)} − {fr("L²", 4)} = {fr("3L²", 4)}')]),
        ('raiz nos dois lados', [(raiz('h²'), raiz(fr('3L²', 4))), ('h', f'<b>{fr("L " + raiz(), 2)}</b>')]))
     + f'{raiz()}: o número que, vezes ele mesmo, dá 3'),
    ('outro triângulo, para aprender', 'a conta do seu fica com você. Este é <b>parecido</b>:<br><br>'
     'a altura é <b>h = 15 cm</b><br>use 1,7 no lugar de ' + raiz() + '<br><br>quanto mede a barra?'
     + f'<div style="font-size:28px;margin-top:20px">15 = {fr("L " + raiz(), 2)}</div>'),
    ('isolar o L', '<b>isolar</b>: deixar o L sozinho, fazendo o mesmo dos dois lados'
     + contas(('× 2', [('15 × 2', f'{fr("L " + raiz() + " × " + risca(2), risca(2))}'), ('30', 'L ' + raiz())]),
              (f'÷ {raiz()}', [(fr(30, raiz()), fr('L ' + risca(raiz()), risca(raiz()))),
                               ('L', f'<b>{fr(30, raiz())}</b>')]))),
    ('tirar a raiz de baixo', f'{raiz()} × {raiz()} = <b>3</b><br>multiplique em cima e embaixo por {raiz()}'
     + contas(('em cima e embaixo', [('L', fr('30 × ' + raiz(), raiz() + ' × ' + raiz())), ('L', fr('30 ' + raiz(), 3))]),
              ('30 ÷ 3 = 10', [('L', '10 ' + raiz())]),
              ('com 1,7', [('L', '10 × 1,7 = <b>17 cm</b>')]))),
    ('a barra inteira', figuras(h='h = 15 cm', largura=330)
     + '17 cm é <b>um lado</b>. A barra dá a volta nos 3'
     + contas(('barra', [('B', '3 × 17 = <b>51 cm</b>')]))
     + 'a soma dos lados se chama <b>perímetro</b>'),
    ('agora o seu', 'altura <b>h = 8 cm</b>, e 1,7 no lugar de ' + raiz() + '<br><br>'
     f'<b>1.</b> escreva 8 = {fr("L " + raiz(), 2)}<br><b>2.</b> isole o L<br>'
     '<b>3.</b> a barra tem quantos lados L?<br><b>4.</b> antes de dividir, veja o que dá para cortar<br><br>'
     'faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('um lado', [('L', f'{fr(16, raiz())} = {fr("16 " + raiz(), 3)}')]),
                                   ('barra', [('B', f'{risca(3)} × {fr("16 " + raiz(), risca(3))}'),
                                              ('B', '16 ' + raiz()), ('B', '16 × 1,7'), ('B', '16 + 11,2 = <b>27,2 cm</b>')]))
     + '16 × 0,7 = 11,2, porque 16 × 7 = 112<br>o mais perto de 27,2 é <b>27,18: alternativa D</b>'),
]
gravar('mat-pla-q-b', 'Triângulo musical: o comprimento da barra, no papel', triangulo,
       [('A questão', 2), ('Altura e lado', 3), ('Outro triângulo', 3), ('A barra', 1), ('Sua vez', 1), ('Conferir', 1)])
