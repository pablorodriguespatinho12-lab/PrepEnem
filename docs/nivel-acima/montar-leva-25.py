# Leva 25 de aula em blocos: as 5 de Geometria Espacial (tanque, maquete, piscina, octaedro e caneca).
# Cada uma ensina com um exemplo de outros números; a conta da questão só aparece no último bloco.
# Figuras do octaedro e da caneca: página do ENEM 2021 em public/questoes-imagens (questões 145 e 147).
# Uso: python3 docs/nivel-acima/montar-leva-25.py
import json
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

AZUL = '#bcd9f5'
VERDE = '#cfe8b8'
CINZA = '#999999'
VERMELHO = '#c0392b'
LOTE = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-25.json').read_text())}


def forma(d, cor='none', traco_cor='#333', w=2.5, extra=''):
    return f'<path d="{d}" style="fill:{cor}" stroke="{traco_cor}" stroke-width="{w}" {extra}/>'


def poligono(pontos, cor='none', traco_cor='#333', w=2.5):
    return forma('M' + ' L'.join(f'{x} {y}' for x, y in pontos) + ' Z', cor, traco_cor, w)


def elipse_d(cx, cy, rx, ry):
    kx, ky = round(rx * 0.55, 1), round(ry * 0.55, 1)
    return (f'M{cx - rx} {cy} C{cx - rx} {cy - ky} {cx - kx} {cy - ry} {cx} {cy - ry} '
            f'C{cx + kx} {cy - ry} {cx + rx} {cy - ky} {cx + rx} {cy} '
            f'C{cx + rx} {cy + ky} {cx + kx} {cy + ry} {cx} {cy + ry} '
            f'C{cx - kx} {cy + ry} {cx - rx} {cy + ky} {cx - rx} {cy} Z')


def bloco3d(x, y, w, h, d, cor='none'):
    """Bloco com a frente em (x, y + d), largura w, altura h e fundo d."""
    return (poligono([(x, y + d), (x + w, y + d), (x + w, y + d + h), (x, y + d + h)], cor)
            + poligono([(x, y + d), (x + d, y), (x + w + d, y), (x + w, y + d)], cor)
            + poligono([(x + w, y + d), (x + w + d, y), (x + w + d, y + h), (x + w, y + d + h)], cor))


def abre(nome, tam=21):
    """1º quadro: o enunciado do JSON, palavra por palavra, e as 5 alternativas."""
    q = LOTE[nome]
    texto = q['enunciado'].replace('\n', '<br>')
    letras = ' &nbsp; '.join(f'{l}) {q[l]}' for l in 'ABCDE')
    return ('a questão', f'<div style="font-size:{tam}px;line-height:1.4">{texto}</div>'
                         f'<div style="font-size:{max(tam, 18)}px;margin-top:18px;line-height:1.5">{letras}</div>')


def apertado(aula, tam=21):
    """Último quadro com muitas linhas: conta menor para não rolar."""
    titulo, corpo = aula[-1]
    corpo = corpo.replace('class="ct"', f'class="ct" style="font-size:{tam}px;margin:2px auto"')
    aula[-1] = (titulo, f'<div style="margin-top:-6px;line-height:1.3">{corpo}</div>')


def gravar(nome, titulo, aula, blocos):
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, aula, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(aula))


# ================ 1. tanque ================
def cilindro(raio_txt, alt_txt):
    parede = ('M130 38 C130 55 160 62 200 62 C240 62 270 55 270 38 L270 158 '
              'C270 175 240 182 200 182 C160 182 130 175 130 158 Z')
    return desenho(
        190, forma(parede, AMARELO), forma(elipse_d(200, 38, 70, 24), '#fffdf6'),
        traco(200, 38, 270, 38, VERMELHO, 3), rotulo(296, 40, raio_txt, 15),
        rotulo(305, 116, alt_txt, 17), rotulo(86, 116, 'parede', 17), seta(116, 110, 145, 110), largura=390)


def aberta(volta, alt):
    return desenho(
        150, poligono([(60, 12), (300, 12), (300, 112), (60, 112)], AMARELO),
        rotulo(180, 68, 'a parede aberta', 17), rotulo(342, 68, alt, 17), rotulo(180, 138, volta, 17), largura=410)


def roda(raio_txt):
    return desenho(
        140, forma(elipse_d(195, 68, 62, 62), AZUL), traco(195, 68, 257, 68, VERMELHO, 3),
        rotulo(225, 58, raio_txt, 16), rotulo(66, 44, 'volta', 17), seta(92, 44, 140, 50), largura=360)


tanque = [
    abre('mat-esp-p10', 23),
    ('o desenho', cilindro('2 m', '5 m')
     + '<b>cilindro</b>: o formato de uma lata. <b>raio</b>: do centro até a borda<br>'
       'pinta só a <b>parede</b> amarela<br>quer: quantos <b>litros</b> de tinta'),
    ('outro tanque, para aprender', 'a conta do seu fica com você. Este é <b>parecido</b>:<br><br>'
     'um cilindro com <b>3 m</b> de raio e <b>4 m</b> de altura<br>só a parede lateral será pintada<br>'
     'cada litro de tinta cobre <b>8 m²</b>, e π = <b>3</b><br><br>quantos litros de tinta?'),
    ('abra a parede', aberta('a volta do tanque', '4 m')
     + 'corte a parede de cima a baixo e estique: vira um <b>retângulo</b><br>'
       'um lado é a <b>altura</b>, o outro é a <b>volta</b> do círculo'),
    ('quanto mede a volta', roda('3 m')
     + '<b>π</b> (lê "pi") é quantas vezes a largura do círculo cabe na volta<br>a largura são 2 raios (<b>r</b> é o raio)'
     + contas(('volta', [('V', '2 × π × r'), ('V', '2 × 3 × 3 = <b>18 m</b>')]))),
    ('a área da parede', aberta('18 m', '4 m')
     + '<b>área</b> de retângulo: um lado vezes o outro<br><b>m²</b>: quadradinho de 1 m por 1 m'
     + contas(('parede', [('P', '18 × 4 = <b>72 m²</b>')]))),
    ('quantos litros', '1 litro pinta <b>8 m²</b><br>quantos pedaços de 8 m² cabem em 72 m²? <b>T</b> é a tinta'
     + contas(('caber', [('8 × T', '72'), ('T', f'{fr("8 × T", 8)} = {fr(72, 8)}'), ('T', '<b>9 L</b>')]))
     + '÷ 8 nos dois lados deixa o T sozinho<br>9 × 8 = 72, então 72 ÷ 8 = 9<br>9 L é do tanque do <b>exemplo</b>'),
    ('agora o seu', 'raio <b>2 m</b>, altura <b>5 m</b>, π = <b>3</b>, 1 L cobre <b>6 m²</b><br><br>'
     '<b>1.</b> quanto mede a volta do tanque?<br><br><b>2.</b> qual é a área da parede aberta?<br><br>'
     '<b>3.</b> quantos pedaços de 6 m² cabem nela?<br><br>faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('volta', [('V', '2 × 3 × 2 = 12 m')]),
                                   ('parede', [('P', '12 × 5 = 60 m²')]),
                                   ('tinta', [('6 × T', '60'), ('T', fr(60, 6)), ('T', '<b>10 L</b>')]))
     + '10 × 6 = 60, então 60 ÷ 6 = 10<br><b>alternativa D</b>'),
]
gravar('mat-esp-p10', 'Tanque cilíndrico: a tinta da parede, no papel', tanque,
       [('A questão', 2), ('Outro tanque', 3), ('Área e tinta', 2), ('Sua vez', 1), ('Conferir', 1)])


# ================ 2. maquete ================
def duas_caixas(escala_txt, maq='maquete', litros='2 L'):
    return desenho(
        185, bloco3d(40, 100, 34, 34, 14, AMARELO), bloco3d(200, 12, 110, 110, 40, AZUL),
        rotulo(60, 170, maq, 17), rotulo(60, 92, litros, 17), rotulo(260, 182, 'de verdade: ? L', 17),
        rotulo(135, 112, escala_txt, 16), seta(100, 124, 172, 124), largura=420)


def fileiras():
    """1 cubinho, uma fileira de 2, um chão de 4 e um bloco de 8."""
    um = bloco3d(20, 66, 28, 28, 12, AMARELO)
    dois = ''.join(bloco3d(105 + 28 * i, 66, 28, 28, 12, AMARELO) for i in range(2))
    chao = ''.join(bloco3d(218 + 28 * i + 12 * k, 66 - 12 * k, 28, 28, 12, AMARELO) for k in (1, 0) for i in range(2))
    bloco = ''.join(bloco3d(310 + 24 * i + 10 * k, 70 - 24 * j - 10 * k, 24, 24, 10, AMARELO)
                    for k in (1, 0) for j in (0, 1) for i in (0, 1))
    return desenho(
        136, um, dois, chao, bloco, rotulo(36, 128, '1', 17), rotulo(139, 128, '2', 17),
        rotulo(252, 128, '2 × 2 = 4', 16), rotulo(340, 128, '4 × 2 = 8', 16))


maquete = [
    abre('mat-jun-esp-01', 23),
    ('o desenho', duas_caixas('10 vezes')
     + '<b>escala 1 : 10</b>: 1 cm na maquete vale 10 cm de verdade<br>'
       '<b>litro</b> mede o quanto cabe dentro<br>quer: os litros da caixa de <b>verdade</b>'),
    ('outra caixa, para aprender', 'a conta da sua fica com você. Esta é <b>parecida</b>:<br><br>'
     'uma maquete na escala <b>1 : 5</b><br>cada medida de verdade é <b>5 vezes</b> maior<br>'
     'a maquete, cheia, guarda <b>3 L</b><br><br>quantos litros guarda a de verdade?'),
    ('comece com 2 vezes', fileiras()
     + 'um cubinho que fica <b>2 vezes</b> maior em cada direção:<br>'
       'dobra o comprimento, depois o fundo, depois a altura<br>cabem <b>8</b> cubinhos, e não 2'),
    ('a regra das 3 direções', 'o quanto cabe cresce em <b>comprimento</b>, <b>largura</b> e <b>altura</b><br>'
     '<b>k</b> é quantas vezes cada medida cresce<br><b>k³</b> é o k três vezes, multiplicando'
     + contas(('quanto cabe', [('vezes', 'k³')]),
              ('conferir com 2', [('vezes', '2 × 2 × 2 = <b>8</b>')]))
     + 'bate com o desenho'),
    ('agora com 5 vezes', duas_caixas('5 vezes', litros='3 L')
     + contas(('quanto cabe', [('vezes', '5 × 5 × 5'), ('vezes', '25 × 5 = <b>125</b>')]))),
    ('os litros de verdade', 'cabem <b>125 maquetes</b> dentro da caixa de verdade<br>cada maquete leva <b>3 L</b>. <b>Q</b>: quanto cabe'
     + contas(('verdade', [('Q', '125 × 3 L'), ('Q', '<b>375 L</b>')]))
     + '375 L é da caixa do <b>exemplo</b>'),
    ('agora a sua', 'escala <b>1 : 10</b>, a maquete guarda <b>2 L</b><br><br>'
     '<b>1.</b> quantas vezes cada medida cresce?<br><br><b>2.</b> quantas maquetes cabem na caixa de verdade?<br><br>'
     '<b>3.</b> quantos litros isso dá?<br><br>faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('cada medida', [('k', '10')]),
                                   ('maquetes', [('vezes', '10 × 10 × 10 = 1 000')]),
                                   ('litros', [('Q', '1 000 × 2 L'), ('Q', '<b>2 000 L</b>')]))
     + '<b>alternativa C</b>'),
]
gravar('mat-jun-esp-01', 'Maquete 1 : 10: quanto cabe de verdade, no papel', maquete,
       [('A questão', 2), ('Outra maquete', 3), ('Os litros', 2), ('Sua vez', 1), ('Conferir', 1)])


# ================ 3. piscina ================
def piscina(comp, larg, prof, cheio):
    """Bloco aberto com água até uma parte da altura."""
    agua = bloco3d(75, 55, 200, 66, 36, AZUL)
    borda = (traco(75, 91, 75, 47) + traco(275, 91, 275, 47) + traco(311, 55, 311, 11)
             + traco(75, 47, 275, 47) + traco(275, 47, 311, 11) + traco(75, 47, 111, 11)
             + traco(111, 11, 311, 11) + traco(111, 11, 111, 55, CINZA, 1.5))
    return desenho(
        190, agua, borda, rotulo(175, 128, cheio, 17), rotulo(175, 182, comp, 17),
        rotulo(335, 130, larg, 17), rotulo(40, 107, prof, 17), largura=420)


piscina_aula = [
    abre('mat-jun-esp-02', 23),
    ('o desenho', piscina('10 m', '5 m', '2 m', 'água: 80%')
     + '<b>bloco retangular</b>: formato de caixa de sapato<br><b>profundidade</b>: a altura da piscina<br>'
       'quer: os <b>litros</b> de água'),
    ('outra piscina, para aprender', 'a conta da sua fica com você. Esta é <b>parecida</b>:<br><br>'
     'uma piscina de <b>8 m</b> de comprimento, <b>4 m</b> de largura<br>e <b>5 m</b> de profundidade<br>'
     'enchida até <b>60%</b> da profundidade<br>1 m³ tem 1 000 litros<br><br>quantos litros de água?'),
    ('a altura da água', '<b>60%</b> quer dizer <b>60 de cada 100</b><br>60% de 5 m: 60 vezes 5, dividido por 100'
     + contas(('água', [('h', f'{fr("60 × 5", 100)} = {fr(300, 100)}'), ('h', '<b>3 m</b>')]))
     + '300 ÷ 100 = 3. Se sobrar quebrado, a vírgula anda 2 casas:<br>240 ÷ 100 = 2,4<br><b>h</b>: a altura só da água'),
    ('o bloco de água', piscina('8 m', '4 m', '5 m', 'água: 3 m')
     + '<b>volume</b>: o espaço que a água ocupa<br><b>m³</b>: um cubo de 1 m de cada lado'
     + contas(('água', [('V', '8 × 4 × 3'), ('V', '32 × 3 = <b>96 m³</b>')]))),
    ('virar litros', 'cada <b>1 m³</b> são <b>1 000 L</b>, e são <b>96 m³</b><br><b>Q</b>: a quantidade de água'
     + contas(('litros', [('Q', '96 × 1 000 L'), ('Q', '<b>96 000 L</b>')]))
     + '96 000 L é da piscina do <b>exemplo</b>'),
    ('agora a sua', '<b>10 m</b> por <b>5 m</b>, profundidade <b>2 m</b>, cheia até <b>80%</b><br><br>'
     '<b>1.</b> qual é a altura da água, em metros?<br><br><b>2.</b> qual é o volume da água, em m³?<br><br>'
     '<b>3.</b> quantos litros isso dá?<br><br>faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('altura', [('h', f'{fr("80 × 2", 100)} = {fr(160, 100)} = 1,6 m')]),
                                   ('volume', [('V', '10 × 5 × 1,6'), ('V', '50 × 1,6 = 80 m³')]),
                                   ('litros', [('Q', '80 × 1 000 = <b>80 000 L</b>')]))
     + '160 ÷ 100: a vírgula anda 2 casas, dá 1,6<br>50 × 16 = 800, então 50 × 1,6 = 80<br><b>alternativa E</b>'),
]
gravar('mat-jun-esp-02', 'Piscina: os litros de água, no papel', piscina_aula,
       [('A questão', 2), ('Outra piscina', 3), ('Os litros', 1), ('Sua vez', 1), ('Conferir', 1)])


# ================ 4. octaedro ================
# pontas do octaedro desenhado: cima, baixo, esquerda, direita, frente, trás
PONTAS = {'C': (195, 30), 'B': (195, 202), 'E': (70, 112), 'D': (320, 112), 'F': (222, 138), 'T': (168, 86)}


def cinza(pontos):
    """Face cinza: riscada com linhas cinza (triângulo de base na horizontal)."""
    base_y = pontos[0][1]
    topo = pontos[2]
    riscos = ''
    for k in range(1, 12):
        f = k / 12
        y = round(base_y + (topo[1] - base_y) * f, 1)
        x1 = round(pontos[0][0] + (topo[0] - pontos[0][0]) * f, 1)
        x2 = round(pontos[1][0] + (topo[0] - pontos[1][0]) * f, 1)
        riscos += traco(x1, y, x2, y, '#6f6f6f', 2.5)
    return riscos


def solido(pintar=(), nomes=True, vermelha=None, escala=1.0, dx=0, dy=0):
    p = {n: (round(dx + x * escala, 1), round(dy + y * escala, 1)) for n, (x, y) in PONTAS.items()}
    partes = [poligono([p[n] for n in face], cor, 'none', 0) for face, cor in pintar]
    for par in ('TC', 'TE', 'TD', 'TB'):
        partes.append(forma(f'M{p[par[0]][0]} {p[par[0]][1]} L{p[par[1]][0]} {p[par[1]][1]}',
                            traco_cor=CINZA, w=1.8, extra='stroke-dasharray="6 5"'))
    for a, b in ('CE', 'CF', 'CD', 'EF', 'FD', 'BE', 'BF', 'BD'):
        partes.append(traco(*p[a], *p[b]))
    if vermelha:
        partes.append(traco(*p[vermelha[0]], *p[vermelha[1]], VERMELHO, 5))
    if nomes:
        for n, (x, y) in {'C': (195, 20), 'B': (195, 222), 'E': (54, 118), 'D': (337, 118),
                          'F': (238, 155), 'T': (190, 80)}.items():
            partes.append(rotulo(x, y, n, 17))
    return ''.join(partes)


def rede_pontos(x0, y0, s):
    h = round(s * 0.866, 1)
    colunas = {'A': (0, 0), 'B': (1, 0), 'C': (2, 0), 'D': (.5, 1), 'E': (1.5, 1), 'F': (1, 2), 'G': (2, 2),
               'H': (.5, 3), 'I': (1.5, 3), 'J': (2.5, 3)}
    return {n: (round(x0 + c * s, 1), round(y0 + linha * h, 1)) for n, (c, linha) in colunas.items()}


FACES = {'1': 'ABD', '2': 'DEB', '3': 'BCE', '4': 'DEF', 'u': 'EFG', 'v': 'FHI', 'w': 'FGI', 'cinza': 'IJG'}


def rede(x0, y0, s, pontas=None, pintar=(), tam=16):
    p = rede_pontos(x0, y0, s)
    partes = [poligono([p[n] for n in FACES[face]], cor, 'none', 0) for face, cor in pintar]
    partes.append(cinza([p['I'], p['J'], p['G']]))
    partes += [poligono([p[n] for n in verts]) for verts in FACES.values()]
    for face in '1234':
        xs, ys = zip(*(p[n] for n in FACES[face]))
        partes.append(rotulo(round(sum(xs) / 3, 1), round(sum(ys) / 3 + tam * .35, 1), face, tam))
    if pontas:
        desloca = {'A': (-12, -6), 'B': (0, -8), 'C': (12, -6), 'D': (-15, 6), 'E': (16, 6), 'F': (-16, 6),
                   'G': (16, 4), 'H': (-8, 20), 'I': (0, 20), 'J': (10, 20)}
        for n, letra in pontas.items():
            partes.append(rotulo(p[n][0] + desloca[n][0], p[n][1] + desloca[n][1], letra, 17))
    return ''.join(partes)


# planificação do exemplo: fita de 4 triângulos e 1 pendurado embaixo do 3º
EX = {'u0': (120, 30), 'u1': (200, 30), 'u2': (280, 30), 'b0': (80, 99), 'b1': (160, 99), 'b2': (240, 99),
      'w': (200, 168)}
EX_FACES = [('', ('b0', 'b1', 'u0')), ('M', ('u0', 'u1', 'b1')), ('N', ('b1', 'b2', 'u1')),
            ('P', ('u1', 'u2', 'b2')), ('Q', ('b1', 'b2', 'w'))]
EX_ROTULO = {'u0': (120, 20), 'u1': (200, 20), 'u2': (280, 20), 'b0': (66, 112), 'b1': (146, 121),
             'b2': (254, 121), 'w': (200, 188)}


def exemplo(pontas=None, pintar=()):
    partes = [poligono([EX[n] for n in EX_FACES[i][1]], cor, 'none', 0) for i, cor in pintar]
    partes.append(cinza([EX['b0'], EX['b1'], EX['u0']]))
    for nome, verts in EX_FACES:
        partes.append(poligono([EX[n] for n in verts]))
        if nome:
            xs, ys = zip(*(EX[n] for n in verts))
            partes.append(rotulo(round(sum(xs) / 3, 1), round(sum(ys) / 3 + 7, 1), f'<tspan font-weight="700">{nome}</tspan>', 19))
    for n, letra in (pontas or {}).items():
        partes.append(rotulo(*EX_ROTULO[n], letra, 17))
    return desenho(194, *partes, largura=370)


def abre_octaedro():
    q = LOTE['mat-esp-q-a']
    antes, depois = q['enunciado'].split(' [IMAGEM]')
    corte = depois.index('Qual(is)')
    primeiro = antes + depois[:corte].rstrip()
    letras = ' &nbsp; '.join(f'{l}) {q[l]}' for l in 'ABCDE')
    figura = desenho(168, solido(nomes=False, escala=.68, dx=-27, dy=0), rede(222, 10, 52, tam=15), largura=380)
    estilo = 'font-size:18px;line-height:1.3'
    return ('a questão', f'<div style="{estilo}">{primeiro}</div>{figura}'
                         f'<div style="{estilo}">{depois[corte:]}</div>'
                         f'<div style="font-size:18px;margin-top:10px">{letras}</div>')


PONTAS_REDE = {'A': 'F', 'B': 'D', 'C': 'C', 'D': 'B', 'E': 'T', 'F': 'E', 'G': 'C', 'H': 'B', 'I': 'F', 'J': 'D'}

octaedro = [
    abre_octaedro(),
    ('o sólido', desenho(228, solido(), largura=340)
     + '<b>octaedro</b>: 8 <b>faces</b> (os lados planos), todas triângulos<br>'
       '<b>vértice</b>: ponta. <b>aresta</b>: linha entre duas pontas<br>'
       '3 pares de pontas contrárias: <b>C</b> cima e <b>B</b> baixo,<br>'
       '<b>F</b> frente e <b>T</b> trás, <b>D</b> direita e <b>E</b> esquerda'),
    ('a face oposta', desenho(228, solido(pintar=[('CFD', AMARELO), ('BTE', AZUL)]), largura=320)
     + 'cada face usa <b>1 ponta de cada par</b><br>oposta: usa as <b>3 pontas contrárias</b><br>'
       'amarela <b>C F D</b>: a oposta é a azul <b>B T E</b>'),
    ('pular para a face vizinha', desenho(228, solido(pintar=[('CFD', AMARELO), ('BFD', AZUL)], vermelha='FD'), largura=320)
     + 'duas vizinhas dividem uma aresta (a vermelha, <b>F D</b>)<br>'
       'da amarela para a azul: F e D <b>ficam</b><br>sai o <b>C</b> e entra o contrário dele, o <b>B</b>'),
    ('outra planificação, para aprender', exemplo()
     + 'a conta da sua fica com você. Esta é <b>parecida</b><br>'
       '<b>planificação</b>: o sólido aberto e esticado no papel<br><br>qual face fica oposta à cinza: M, N, P ou Q?'),
    ('dar nome às pontas', exemplo({'u0': 'C', 'b0': 'F', 'b1': 'D', 'u1': 'T'}, [(1, AMARELO)])
     + 'as 3 pontas da cinza ganham <b>C</b>, <b>F</b>, <b>D</b><br>'
       'a <b>M</b> divide com ela a aresta C D<br>sobra o F da cinza: a ponta nova da M é o contrário, <b>T</b>'),
    ('repetir até o fim', exemplo({'u0': 'C', 'b0': 'F', 'b1': 'D', 'u1': 'T', 'b2': 'B', 'u2': 'E', 'w': 'F'},
                                  [(3, AZUL)])
     + 'cinza: <b>C F D</b>, então a oposta é <b>B T E</b><br>'
       'M: C T D &nbsp; N: D B T &nbsp; Q: D B F<br>'
       '<b>P: T E B</b>, as três contrárias: a oposta é a <b>P</b>'),
    ('agora a sua', desenho(232, rede(98, 28, 70, {'G': 'C', 'I': 'F', 'J': 'D'}), largura=330)
     + '<b>1.</b> a cinza já ganhou C, F, D<br><b>2.</b> passe de face em face, trocando 1 ponta pelo contrário<br>'
       '<b>3.</b> ache a face com B, T, E e marque'),
    ('só depois de tentar', desenho(232, rede(98, 28, 70, PONTAS_REDE, [('4', AZUL)]), largura=330)
     + '1: F D B &nbsp; 2: B T D &nbsp; 3: D C T<br><b>4: B T E</b>, o contrário de C F D<br>'
       'a face oposta é a 4: <b>alternativa E</b>'),
]
gravar('mat-esp-q-a', 'Octaedro: a face oposta, no papel', octaedro,
       [('A questão', 2), ('As pontas', 2), ('Outra planificação', 3), ('Sua vez', 1), ('Conferir', 1)])


# ================ 5. caneca ================
def caneca_corpo(folga_cima, folga_baixo):
    corpo = ('M100 36 L140 182 C145 198 245 198 250 182 L290 36 C285 12 105 12 100 36 Z')
    return (forma(corpo, AMARELO)
            + forma(elipse_d(195, 36, 95, 22), '#fffdf6')
            + forma('M290 46 C345 30 350 80 262 142', w=5)
            + traco(108, 36, 195 - folga_cima, 36, CINZA, 2) + traco(195 + folga_cima, 36, 282, 36, CINZA, 2)
            + (traco(148, 180, 195 - folga_baixo, 180, CINZA, 2)
               + traco(195 + folga_baixo, 180, 242, 180, CINZA, 2) if folga_baixo < 40 else ''))


def caneca(d_cima, d_baixo, alt, largura=390):
    return desenho(
        200, caneca_corpo(52 if len(d_cima) > 1 else 18, 45 if len(d_baixo) > 1 else 18), rotulo(195, 42, d_cima, 17), rotulo(195, 186, d_baixo, 17),
        traco(62, 36, 62, 92), traco(62, 122, 62, 182), traco(48, 36, 76, 36), traco(48, 182, 76, 182),
        rotulo(62, 113, alt, 17), largura=largura)


def abre_caneca():
    q = LOTE['mat-esp-q-b']
    antes, depois = q['enunciado'].split(' [IMAGEM]')
    letras = ' &nbsp; '.join(f'{l}) {q[l]}' for l in 'ABCDE')
    estilo = 'font-size:18px;line-height:1.35'
    return ('a questão', f'<div style="{estilo}">{antes}.</div>{caneca("D", "d", "h", 250)}'
                         f'<div style="{estilo}">{depois.lstrip(". ")}</div>'
                         f'<div style="font-size:18px;margin-top:10px">{letras}</div>')


def cone_inteiro(raio_cima, raio_baixo, alt_caneca, alt_ponta, total=None):
    """Cone de ponta para baixo, em escala: a parte de cima é a caneca, a ponta é a que falta."""
    partes = [
        poligono([(105, 20), (285, 20), (255, 90), (135, 90)], AMARELO),
        poligono([(135, 90), (255, 90), (195, 230)], AZUL),
        traco(195, 20, 285, 20, VERMELHO, 3), rotulo(240, 12, raio_cima, 16),
        traco(195, 90, 255, 90, VERMELHO, 3), rotulo(225, 82, raio_baixo, 16),
        rotulo(195, 60, 'caneca', 17), rotulo(195, 124, 'ponta', 17),
        rotulo(52, 60, alt_caneca, 17), rotulo(52, 164, alt_ponta, 17),
        traco(88, 22, 88, 87, CINZA, 2), traco(88, 93, 88, 230, CINZA, 2),
    ]
    if total:
        partes += [traco(310, 20, 310, 230, CINZA, 2), rotulo(349, 130, total, 17)]
    return desenho(236, *partes, largura=330)


def tres_cones():
    return desenho(
        130, forma('M30 24 L30 92 C30 108 130 108 130 92 L130 24', AZUL), forma(elipse_d(80, 24, 50, 12), '#fffdf6'),
        rotulo(165, 66, '=', 28),
        *[forma(f'M{x} 24 L{x + 27} 96 L{x + 54} 24 Z', AMARELO) for x in (195, 261, 327)],
        rotulo(80, 124, '1 cilindro', 16), rotulo(288, 124, '3 cones', 16))


caneca_aula = [
    abre_caneca(),
    ('o desenho', caneca('D = 10 cm', 'd = 8 cm', '12 cm')
     + '<b>diâmetro</b>: a largura do círculo, passando pelo centro<br>'
       '<b>capacidade</b>: o quanto cabe. 1 cm³ (cubo de 1 cm de lado) = 1 mL<br>'
       'quer: quantos <b>mL</b> cabem'),
    ('outra caneca, para aprender', 'a conta da sua fica com você. Esta é <b>parecida</b>:<br><br>'
     'topo com diâmetro <b>12 cm</b>, base com <b>8 cm</b><br>altura <b>10 cm</b>, e π = <b>3</b><br>'
     '<b>raio</b> é a metade do diâmetro'
     + contas(('topo', [('R', f'{fr(12, 2)} = 6 cm')]), ('base', [('r', f'{fr(8, 2)} = 4 cm')]))),
    ('complete o bico', cone_inteiro('6 cm', '4 cm', '10 cm', '? cm')
     + 'estique os lados até fecharem: vira um <b>cone</b> (casquinha)<br>caneca = cone grande sem a ponta'),
    ('a altura que falta', 'descendo <b>10 cm</b>, o raio vai de 6 cm para 4 cm: perde <b>2 cm</b><br>'
     f'perdeu 2 cm em 10 cm: 1 cm a cada {fr(10, 2)} = <b>5 cm</b><br>para sumir os 6 cm do topo:'
     + contas(('cone grande', [('H', '6 × 5 = <b>30 cm</b>')]),
              ('ponta', [('p', '30 − 10 = <b>20 cm</b>')]))),
    ('a fórmula do cone', tres_cones()
     + 'cilindro: área do círculo (<b>π × r²</b>) vezes a altura<br>'
       '<b>r²</b> é o raio vezes ele mesmo<br>3 cones iguais em base e altura enchem 1 cilindro'
     + f'<div style="font-size:27px;margin-top:6px">cone = {fr("π × r² × altura", 3)}</div>'),
    ('os dois cones', contas(
        ('grande', [('G', fr('3 × 6² × 30', 3)), ('G', f'{fr(risca(3) + " × 36 × 30", risca(3))} = 36 × 30'),
                    ('G', '<b>1 080 cm³</b>')]),
        ('ponta', [('P', fr('3 × 4² × 20', 3)), ('P', f'{fr(risca(3) + " × 16 × 20", risca(3))} = 16 × 20'),
                   ('P', '<b>320 cm³</b>')]))
     + 'o π = 3 de cima corta com o 3 de baixo'),
    ('tirar a ponta', cone_inteiro('6 cm', '4 cm', '10 cm', '20 cm', '30 cm')
     + contas(('caneca', [('C', '1 080 − 320 = <b>760 mL</b>')]))),
    ('agora a sua', 'diâmetros <b>10 cm</b> e <b>8 cm</b>, altura <b>12 cm</b>, π = <b>3</b><br><br>'
     '<b>1.</b> quais são os dois raios?<br><br><b>2.</b> em quantos cm o raio perde 1 cm? e as 2 alturas?<br><br>'
     '<b>3.</b> qual o volume de cada cone?<br><br><b>4.</b> tire a ponta<br><br>faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(
        ('raios', [('R', f'{fr(10, 2)} = 5 cm'), ('r', f'{fr(8, 2)} = 4 cm')]),
        ('alturas', [('H', '5 × 12 = 60 cm'), ('p', '60 − 12 = 48 cm')]),
        ('grande', [('G', '25 × 60 = 1 500 cm³')]),
        ('ponta', [('P', '16 × 48 = 768 cm³')]),
        ('caneca', [('C', '1 500 − 768 = <b>732 mL</b>')]))
     + 'perde 5 − 4 = 1 cm de raio a cada 12 cm<br>o π = 3 já cortou com o ÷ 3<br><b>alternativa C</b>'),
]
apertado(caneca_aula, 20)
gravar('mat-esp-q-b', 'Caneca de sopa: quanto cabe, no papel', caneca_aula,
       [('A questão', 2), ('Outra caneca', 3), ('Os dois cones', 3), ('Sua vez', 1), ('Conferir', 1)])
