# Leva 24 de aula em blocos: 5 de Geometria Espacial (caixa, cubo, forma de bolo, copos na jarra, coluna).
# Cada uma ensina com um exemplo de outros números; a conta da questão só aparece no último bloco.
# Uso: python3 docs/nivel-acima/montar-leva-24.py
import json
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

AZUL = '#bcd9f5'
VERDE = '#cfe8b8'
LOTE = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-24.json').read_text())}


def abre(nome, tam=23):
    """1º quadro: o enunciado do JSON, palavra por palavra, e as 5 alternativas."""
    q = LOTE[nome]
    texto = q['enunciado'].replace('\n', '<br>')
    letras = ' &nbsp; '.join(f'{l}) {q[l]}' for l in 'ABCDE')
    return ('a questão', f'<div style="font-size:{tam}px;line-height:1.45">{texto}</div>'
                         f'<div style="font-size:21px;margin-top:22px;line-height:1.6">{letras}</div>')


def gravar(nome, titulo, aula, blocos):
    assert sum(n for _, n in blocos) == len(aula), nome
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, aula, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(aula))


def forma(d, cor='none', w=2.5):
    return f'<path d="{d}" style="fill:{cor}" stroke="#333" stroke-width="{w}"/>'


def bloco(x, y, larg, alt, fx, fy):
    """Caixa em perspectiva: (x, y) é o canto de cima à esquerda da frente; (fx, fy) é o fundo."""
    return (forma(f'M{x} {y} L{x + larg} {y} L{x + larg} {y + alt} L{x} {y + alt} Z', AZUL)
            + forma(f'M{x} {y} L{x + fx} {y - fy} L{x + larg + fx} {y - fy} L{x + larg} {y} Z', AMARELO)
            + forma(f'M{x + larg} {y} L{x + larg + fx} {y - fy} L{x + larg + fx} {y + alt - fy} L{x + larg} {y + alt} Z', VERDE))


def caixa_medida(comp, larg, alt):
    return desenho(
        190, bloco(105, 60, 150, 90, 50, 35),
        rotulo(180, 174, comp, 18), rotulo(66, 111, alt, 18), rotulo(314, 146, larg, 18), largura=420)


def grade(x, y, colunas, linhas, lado=30, cor=AZUL):
    return ''.join(forma(f'M{x + lado * i} {y + lado * j} L{x + lado * (i + 1)} {y + lado * j} L{x + lado * (i + 1)} {y + lado * (j + 1)} L{x + lado * i} {y + lado * (j + 1)} Z', cor, 2)
                   for i in range(colunas) for j in range(linhas))


def camada(colunas, linhas, comp, larg):
    """O fundo visto de cima, um cubinho por quadrado."""
    w, h = 30 * colunas, 30 * linhas
    x = 195 - w // 2
    return desenho(h + 48, grade(x, 8, colunas, linhas),
                   rotulo(195, h + 34, comp, 17), rotulo(x - 38, 8 + h // 2 + 6, larg, 17), largura=360)


# ================ 1. caixa ================
def pilha():
    andar = lambda y, cor: bloco(110, y, 150, 30, 40, 25) if cor else ''
    divisorias = ''.join(traco(110 + 25 * i, y, 110 + 25 * i, y + 30, w=1.5) for i in range(1, 6) for y in (45, 75))
    return desenho(
        135, andar(75, True), andar(45, True), divisorias, traco(110, 75, 260, 75),
        rotulo(65, 66, '2º andar', 16), rotulo(65, 96, '1º andar', 16), largura=420)


caixa = [
    abre('mat-esp-f18'),
    ('o desenho', caixa_medida('10 cm', '5 cm', '4 cm')
     + '<b>volume</b>: quanto espaço tem <b>dentro</b> da caixa<br>quer: o volume, em <b>cm³</b>'),
    ('outra caixa, para aprender', 'a conta da sua fica com você. Esta é <b>parecida</b>:<br>'
     + caixa_medida('6 cm', '3 cm', '2 cm')
     + '<b>1 cm³</b> é um cubinho de 1 cm de cada lado<br>quantos cubinhos cabem aqui?'),
    ('o 1º andar', camada(6, 3, '6 cm', '3 cm')
     + 'o fundo visto de cima: cada quadrado é um cubinho<br>são 3 filas de 6'
     + contas(('1º andar', [('N', '6 × 3 = <b>18 cubinhos</b>')]))),
    ('empilhar os andares', pilha()
     + 'a altura é 2 cm: cabem <b>2 andares</b> de 18'
     + contas(('volume', [('V', '18 cm³ × 2'), ('V', '<b>36 cm³</b>')]))
     + 'então: <b>comprimento × largura × altura</b>'),
    ('agora a sua', 'caixa de <b>10 cm</b>, <b>5 cm</b> e <b>4 cm</b><br><br>'
     '<b>1.</b> quantos cubinhos cabem no 1º andar?<br><br><b>2.</b> quantos andares cabem?<br><br>'
     '<b>3.</b> quantos cubinhos são ao todo?<br><br>faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('1º andar', [('N', '10 × 5 = 50 cubinhos')]),
                                   ('volume', [('V', '50 cm³ × 4'), ('V', '<b>200 cm³</b>')]))
     + '4 andares, porque a altura é 4 cm<br><br><b>alternativa D</b>'),
]
gravar('mat-esp-f18', 'Caixa: o volume, no papel', caixa,
       [('A questão', 2), ('Outra caixa', 3), ('Sua vez', 1), ('Conferir', 1)])


# ================ 2. cubo ================
def cubo(aresta):
    return desenho(
        200, bloco(125, 65, 105, 105, 45, 35),
        rotulo(177, 193, aresta, 18), rotulo(86, 123, aresta, 18), rotulo(302, 166, aresta, 18), largura=400)


cubo_aula = [
    abre('mat-esp-f19'),
    ('o desenho', cubo('3 cm')
     + '<b>cubo</b>: caixa com todas as medidas iguais<br><b>aresta</b>: cada uma das beiradas<br>'
       '<b>volume</b>: o espaço de dentro. quer: em <b>cm³</b>'),
    ('outro cubo, para aprender', 'a conta do seu fica com você. Este é <b>parecido</b>:<br>'
     + cubo('5 cm')
     + '<b>1 cm³</b> é um cubinho de 1 cm de cada lado<br>quantos cubinhos cabem num cubo de <b>5 cm</b>?'),
    ('o 1º andar', camada(5, 5, '5 cm', '5 cm')
     + '5 filas de 5 cubinhos'
     + contas(('1º andar', [('N', '5 × 5 = <b>25 cubinhos</b>')]))),
    ('os andares', 'a altura também é 5 cm: são <b>5 andares</b> de 25'
     + contas(('volume', [('V', '25 cm³ × 5'), ('V', '<b>125 cm³</b>')]))
     + '25 × 5 é 100 (20 × 5) mais 25 (5 × 5)<br>tudo numa linha só:'
     + contas(('curto', [('V', '5 × 5 × 5 = 5³'), ('V', '<b>125 cm³</b>')]))
     + '<b>5³</b> (lê "5 ao cubo"): o 5 escrito 3 vezes, multiplicando'),
    ('agora o seu', 'cubo de <b>3 cm</b> de aresta<br><br>'
     '<b>1.</b> quantos cubinhos cabem no 1º andar?<br><br><b>2.</b> quantos andares cabem?<br><br>'
     '<b>3.</b> quantos cubinhos são ao todo?<br><br>faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('1º andar', [('N', '3 × 3 = 9 cubinhos')]),
                                   ('volume', [('V', '9 cm³ × 3'), ('V', '<b>27 cm³</b>')]))
     + 'é o mesmo que 3³ = 3 × 3 × 3<br><br><b>alternativa B</b>'),
]
gravar('mat-esp-f19', 'Cubo: o volume, no papel', cubo_aula,
       [('A questão', 2), ('Outro cubo', 3), ('Sua vez', 1), ('Conferir', 1)])


# ================ 3. forma de bolo ================
def assadeira(comp, larg, massa):
    """Forma aberta, com a massa até uma parte da altura."""
    return desenho(
        200, bloco(105, 110, 150, 55, 50, 35),
        # paredes vazias acima da massa
        traco(105, 110, 105, 70), traco(255, 110, 255, 70), traco(305, 75, 305, 35), traco(155, 75, 155, 35),
        forma('M105 70 L155 35 L305 35 L255 70 Z'),
        rotulo(180, 189, comp, 18), rotulo(62, 143, massa, 18), rotulo(316, 160, larg, 18), largura=400)


def litro():
    return desenho(
        168, bloco(145, 55, 80, 80, 35, 28),
        rotulo(185, 159, '10 cm', 17), rotulo(108, 101, '10 cm', 17), rotulo(290, 136, '10 cm', 17), largura=360)


bolo = [
    abre('mat-esp-m18'),
    ('o desenho', assadeira('30 cm', '20 cm', '5 cm')
     + 'a massa (colorida) é uma <b>caixa</b> baixa<br>quer: quanto espaço ela ocupa, em <b>litros</b> (<b>L</b>)'),
    ('outra forma, para aprender', 'a conta da sua fica com você. Esta é <b>parecida</b>:<br>'
     + assadeira('40 cm', '25 cm', '4 cm')
     + 'fundo de 40 cm por 25 cm, massa até 4 cm<br>quantos litros de massa?'),
    ('o volume da massa', '<b>volume</b>: o espaço que a massa ocupa<br>'
     '<b>1 cm³</b> é um cubinho de 1 cm de cada lado'
     + contas(('fundo', [('F', '40 cm × 25 cm = <b>1 000 cm²</b>')]),
              ('volume', [('V', '1 000 cm² × 4 cm'), ('V', '<b>4 000 cm³</b>')]))
     + '800 é 40 × 20 e 200 é 40 × 5: juntos, 1 000<br><b>F</b>: o chão da forma, em <b>cm²</b> (quadradinhos de 1 cm)<br>cada andar de 1 cm tem 1 000 cubinhos, e são 4'),
    ('o que é 1 litro', litro()
     + '<b>1 litro</b> enche um cubo de <b>10 cm</b> de cada lado'
     + contas(('1 litro', [('1 L', '10 cm × 10 cm × 10 cm'), ('1 L', '<b>1 000 cm³</b>')]))),
    ('cm³ vira litro', 'quantos grupos de 1 000 cm³ cabem em 4 000 cm³?'
     + contas(('litros', [('M', fr('4 000 cm³', '1 000 cm³')),
                          ('M', fr('4 000 ÷ 1 000', '1 000 ÷ 1 000') + ' = ' + fr(4, 1)),
                          ('M', '<b>4 L</b>')]))
     + '<b>M</b>: a massa em litros. 4 000 são 4 milhares'),
    ('agora a sua', 'fundo de <b>30 cm</b> por <b>20 cm</b>, massa até <b>5 cm</b><br><br>'
     '<b>1.</b> qual é a área do fundo?<br><br><b>2.</b> qual é o volume da massa, em cm³?<br><br>'
     '<b>3.</b> quantos grupos de 1 000 cm³ cabem nele?<br><br>faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('fundo', [('F', '30 cm × 20 cm = 600 cm²')]),
                                   ('volume', [('V', '600 cm² × 5 cm = 3 000 cm³')]),
                                   ('litros', [('M', fr('3 000 cm³ ÷ 1 000', '1 000 cm³ ÷ 1 000') + ' = <b>3 L</b>')]))
     + '3 × 2 = 6, então 30 × 20 = 600<br><br><b>alternativa C</b>'),
]
gravar('mat-esp-m18', 'Forma de bolo: quantos litros, no papel', bolo,
       [('A questão', 2), ('Outra forma', 2), ('Em litros', 2), ('Sua vez', 1), ('Conferir', 1)])


# ================ 4. copos na jarra ================
def oval(cx, cy, rx, ry, cor):
    kx, ky = round(rx * 0.55, 1), round(ry * 0.55, 1)
    return forma(f'M{cx - rx} {cy} C{cx - rx} {cy - ky} {cx - kx} {cy - ry} {cx} {cy - ry} '
                 f'C{cx + kx} {cy - ry} {cx + rx} {cy - ky} {cx + rx} {cy} '
                 f'C{cx + rx} {cy + ky} {cx + kx} {cy + ry} {cx} {cy + ry} '
                 f'C{cx - kx} {cy + ry} {cx - rx} {cy + ky} {cx - rx} {cy} Z', cor)


def cilindro(cx, topo, rx, alt, ry=22):
    base = topo + alt
    k = round(rx * 0.55, 1)
    corpo = (f'M{cx - rx} {topo} L{cx - rx} {base} '
             f'C{cx - rx} {base + ry * 0.55} {cx - k} {base + ry} {cx} {base + ry} '
             f'C{cx + k} {base + ry} {cx + rx} {base + ry * 0.55} {cx + rx} {base} L{cx + rx} {topo} Z')
    return forma(corpo, AZUL) + oval(cx, topo, rx, ry, AMARELO)


def copo(raio, alt):
    return desenho(
        185, cilindro(195, 40, 70, 110),
        traco(195, 40, 265, 40, '#c0392b', 4), rotulo(320, 46, f'raio {raio}', 18),
        rotulo(82, 103, alt, 18), largura=390)


def fundo(raio):
    return desenho(
        90, oval(195, 45, 90, 34, VERDE), traco(195, 45, 285, 45, '#c0392b', 4),
        rotulo(335, 51, f'r = {raio}', 18), rotulo(195, 32, 'fundo', 16), largura=340)


copos = [
    abre('mat-esp-m19'),
    ('o desenho', copo('4 cm', '10 cm')
     + '<b>cilindro</b>: fundo redondo, igual de baixo até em cima<br><b>raio</b>: do centro até a borda<br>'
       'quer: quantos <b>copos</b> enchem a jarra'),
    ('outro copo, para aprender', 'a conta do seu fica com você. Este é <b>parecido</b>:<br>'
     + copo('3 cm', '10 cm')
     + 'a jarra é de <b>1,35 litro</b>. use π = 3<br>quantos copos cheios enchem a jarra?'),
    ('o fundo do copo', fundo('3 cm')
     + 'área do círculo: <b>F = π × r²</b><br><b>r²</b> é o raio vezes ele mesmo<br><b>π</b> (lê "pi") é um número; aqui vale 3'
     + contas(('fundo', [('F', '3 × 3²'), ('F', '3 × 9 = <b>27 cm²</b>')]))
     + '<b>cm²</b>: quadradinhos de 1 cm por 1 cm'),
    ('quanto cabe no copo', 'em cima de cada quadradinho do fundo vai 1 cubinho<br>'
     'um andar: <b>27 cm³</b>. a altura é 10 cm: 10 andares'
     + contas(('1 copo', [('C', '27 cm² × 10 cm'), ('C', '<b>270 cm³</b>')]))
     + '<b>1 cm³</b> é um cubinho de 1 cm de cada lado<br><b>C</b>: o que cabe em 1 copo'),
    ('a jarra em cm³', '<b>1 litro = 1 000 cm³</b><br>(um cubo de 10 cm de cada lado: 10 × 10 × 10)'
     + contas(('jarra', [('J', '1,35 × 1 000'),
                         ('J', fr(135, 100) + ' × 1 000'),
                         ('J', '135 × 10 = <b>1 350 cm³</b>')]))
     + '1,35 é 135 ÷ 100, e 1 000 ÷ 100 = 10'),
    ('quantos copos', 'quantos copos de 270 cm³ cabem em 1 350 cm³?'
     + contas(('copos', [('N', fr('1 350 cm³', '270 cm³')),
                         ('N', fr('1 350 ÷ 10', '270 ÷ 10') + ' = ' + fr(135, 27)),
                         ('N', '<b>5 copos</b>')]))
     + '135 ÷ 27 = 5, porque 27 × 5 = 100 + 35 = 135'),
    ('agora o seu', 'raio <b>4 cm</b>, altura <b>10 cm</b>, jarra de <b>1,44 litro</b>, π = <b>3</b><br><br>'
     '<b>1.</b> qual é a área do fundo?<br><br><b>2.</b> quantos cm³ cabem em 1 copo?<br><br>'
     '<b>3.</b> quantos cm³ tem a jarra?<br><br><b>4.</b> quantos copos cabem nela?<br>'
     'faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('fundo', [('F', '3 × 4² = 3 × 16 = 48 cm²')]),
                                   ('copo', [('C', '48 cm² × 10 cm = 480 cm³')]),
                                   ('jarra', [('J', fr(144, 100) + ' × 1 000 = 144 × 10 = 1 440 cm³')]),
                                   ('copos', [('N', fr('1 440 ÷ 10', '480 ÷ 10') + ' = ' + fr(144, 48) + ' = <b>3</b>')]))
     + '48 × 3 = 144<br><b>3 copos, alternativa B</b>'),
]
gravar('mat-esp-m19', 'Copos na jarra: volume do cilindro, no papel', copos,
       [('A questão', 2), ('O copo', 3), ('A jarra', 2), ('Sua vez', 1), ('Conferir', 1)])


# ================ 5. coluna ================
def coluna(diam, alt):
    return desenho(
        205, cilindro(195, 45, 45, 125, 16),
        traco(150, 45, 240, 45, '#c0392b', 4), rotulo(195, 17, f'diâmetro {diam}', 18),
        rotulo(108, 114, alt, 18), largura=390)


def aberta(alt, volta):
    return desenho(
        165, cilindro(65, 30, 35, 90, 12), seta(112, 78, 152, 78),
        forma('M172 30 L322 30 L322 120 L172 120 Z', AZUL),
        rotulo(247, 81, 'faixa aberta', 17), rotulo(247, 147, volta, 17), rotulo(353, 81, alt, 17),
        rotulo(65, 158, f'altura {alt}', 16))


def roda(diam, volta):
    return desenho(
        150, oval(195, 75, 60, 60, AMARELO), traco(135, 75, 255, 75, '#c0392b', 4),
        rotulo(195, 62, diam, 18), rotulo(325, 40, volta, 17), seta(292, 41, 248, 40, w=1.5), largura=360)


coluna_aula = [
    abre('mat-esp-p09'),
    ('o desenho', coluna('1 m', '3 m')
     + 'o tecido cobre só o <b>lado</b> (azul), sem o topo e sem a base<br>'
       '<b>diâmetro</b>: de borda a borda, passando pelo centro<br>quer: a <b>área</b> do tecido, em <b>m²</b>'),
    ('outra coluna, para aprender', 'a conta da sua fica com você. Esta é <b>parecida</b>:<br>'
     + coluna('2 m', '5 m')
     + 'quanto tecido cobre só o lado? use π = 3'),
    ('abrir a faixa', aberta('5 m', 'volta = ?')
     + 'corte o tecido de cima a baixo e estique<br>vira um <b>retângulo</b><br>'
       'um lado é a <b>altura</b>, o outro é a <b>volta</b> da coluna'),
    ('quanto mede a volta', roda('2 m', 'a volta')
     + 'a volta de um círculo é <b>π vezes o diâmetro</b><br><b>π</b> (lê "pi") é um número; aqui vale 3'
     + contas(('volta', [('C', '3 × 2 m = <b>6 m</b>')]))
     + '<b>C</b>: o comprimento da volta'),
    ('a área do tecido', aberta('5 m', 'volta = 6 m')
     + '<b>área</b> do retângulo: um lado vezes o outro<br><b>1 m²</b>: um quadrado de 1 m por 1 m'
     + contas(('tecido', [('A', '6 m × 5 m = <b>30 m²</b>')]))),
    ('agora a sua', 'coluna de <b>1 m</b> de diâmetro e <b>3 m</b> de altura, π = <b>3</b><br><br>'
     '<b>1.</b> quanto mede a volta?<br><br><b>2.</b> abra a faixa: quais são os dois lados do retângulo?<br><br>'
     '<b>3.</b> qual é a área dele?<br><br>faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('volta', [('C', '3 × 1 m = 3 m')]),
                                   ('tecido', [('A', '3 m × 3 m = <b>9 m²</b>')]))
     + '<br><b>alternativa A</b>'),
]
gravar('mat-esp-p09', 'Coluna: o tecido da lateral, no papel', coluna_aula,
       [('A questão', 2), ('Outra coluna', 3), ('A área', 1), ('Sua vez', 1), ('Conferir', 1)])
