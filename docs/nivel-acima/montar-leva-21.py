# Leva 21 de aula em blocos: sinalizador (p26-14), vendedor (fun-01) e dois planos (fun-02).
# Cada uma ensina com um exemplo de outros números; a conta da questão só aparece no último bloco.
# Uso: python3 docs/nivel-acima/montar-leva-21.py
import json
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

AZUL = '#bcd9f5'
LOTE = {q['nome']: q for q in json.loads((AQUI / 'lotes' / 'lote-20.json').read_text())}


def do_lote(nome):
    q = LOTE[nome]
    return questao(q['enunciado'].replace('\n', '<br>'), [q[letra] for letra in 'ABCDE'])


def caixa(x, y, w, h, cor):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" style="fill:{cor}" stroke="#333" stroke-width="2.5"/>'


def gravar(nome, titulo, aula, blocos):
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, aula, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(aula))


# ================ 1. sinalizador ================
def bola(x, y, cor=AZUL, r=5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2"/>'


def altura(t):
    return -2 * t * t + 16 * t + 7


def arco(marcados=()):
    """Um ponto por segundo; o número fica acima do ponto."""
    partes = [traco(8, 196, 382, 196, w=3)]
    for t in range(9):
        x, y = 35 + 40 * t, round(180 - altura(t) * 3.6, 1)
        partes += [bola(x, y, AMARELO if t in marcados else AZUL), rotulo(x, y - 12, altura(t), 15), rotulo(x, 215, t, 14)]
    return desenho(240, *partes, rotulo(195, 235, 'segundos', 14), largura=470)


def maquina(t):
    h = altura(t)
    return contas((f't = {t}', [('h', f'−2 × {t}² + 16 × {t} + 7'), ('h', f'−{2 * t * t} + {16 * t} + 7'), ('h', f'<b>{h} m</b>')]))


BARCO = desenho(
    205, traco(10, 178, 380, 178, '#3a6ea5', 3),
    '<path d="M30 150 L110 150 L94 176 L46 176 Z" style="fill:#d9c2a0" stroke="#333" stroke-width="2.5"/>',
    '<path d="M70 146 Q205 -80 340 174" fill="none" stroke="#333" stroke-width="2.5" stroke-dasharray="7 6"/>',
    bola(70, 146, AZUL, 6), bola(201, 33, AMARELO, 8),
    rotulo(201, 15, 'o mais alto', 17), rotulo(70, 198, 'barco', 15), rotulo(255, 198, 'água', 15), largura=400)

sinal = [
    do_lote('mat-p26-14'),
    ('o desenho', BARCO + 'o sinalizador sai do barco, <b>sobe</b> e depois <b>desce</b><br>'
     'quer: a <b>altura</b> do ponto amarelo, em metros'),
    ('outro sinalizador, para aprender', 'a conta do seu fica com você. Este é <b>parecido</b>:'
     '<div style="font-size:28px;margin:18px 0">h = −2t² + 16t + 7</div>'
     '<b>t</b>: quantos <b>segundos</b> passaram<br><b>h</b>: a <b>altura</b> naquele segundo, em metros<br>'
     '<b>t²</b> é <b>t × t</b><br><b>2t²</b> é 2 vezes t²; <b>16t</b> é 16 vezes t'),
    ('a hora da saída', 'na saída passaram <b>0</b> segundos: troque t por 0' + maquina(0)
     + 'ele <b>já sai a 7 m</b> da água, porque está no barco'),
    ('um segundo depois', 'troque t por 1' + maquina(1) + '16 − 2 = 14 e 14 + 7 = 21: subiu'),
    ('todos os segundos', arco() + 'a mesma conta para 2, 3... até 8<br>em cima de cada ponto: a <b>altura</b> em metros'),
    ('os dois lados são iguais', arco(marcados=(0, 8))
     + 'sai a <b>7 m</b> no segundo 0 e passa de novo por <b>7 m</b> no segundo 8<br>a descida é o <b>espelho</b> da subida'),
    ('o mais alto fica no meio', arco(marcados=(0, 4, 8))
     + 'entre as duas alturas iguais, o mais alto está <b>na metade</b>'),
    ('quando passa de novo na saída', 'sem o desenho: em que segundo a altura volta a ser <b>7</b>?'
     + contas(('altura 7', [('−2t² + 16t + 7', '7')]),
              ('tirar 7 dos dois', [('−2t² + 16t', '0')]),
              ('tira = põe', [('2t²', '16t')]))
     + 'o que a conta tira é igual ao que ela põe'),
    ('achando o t', contas(('os 2 lados têm t: tira um de cada', [('2t', '16')]),
                           ('dividir por 2', [('t', fr(16, 2)), ('t', '<b>8</b>')]))
     + '2 × 8 = 16, confere<br><b>8</b> é o <b>segundo</b> em que passa de novo<br>não é metro, e não é o mais alto<br>'
       '(no segundo 0 não dá para dividir por t: é a própria saída)'),
    ('a metade do tempo', 'as alturas iguais são nos segundos 0 e 8'
     + contas(('metade', [('meio', fr(8, 2)), ('meio', '<b>4 segundos</b>')]))
     + '<b>4</b> é o <b>tempo</b> até o topo<br>ainda não é a altura'),
    ('a altura lá em cima', 'troque t por <b>4</b>' + maquina(4)
     + '64 − 32 = 32 e 32 + 7 = <b>39</b><br>39 é metro: é o ponto mais alto do exemplo'),
    ('agora o seu', '<div style="font-size:28px;margin-bottom:18px">h = −4t² + 24t + 5</div>'
     '<b>1.</b> qual é a altura da saída?<br><br><b>2.</b> em que segundo passa nela de novo?<br><br>'
     '<b>3.</b> qual é a metade desse tempo?<br><br><b>4.</b> ponha a metade na conta do h<br><br>'
     'faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('de novo em 5 m', [('4t²', '24t'), ('4t', '24'), ('t', f'{fr(24, 4)} = 6 s')]),
                                   ('metade', [('meio', f'{fr(6, 2)} = 3 s')]),
                                   ('t = 3', [('h', '−4 × 3² + 24 × 3 + 5'), ('h', '−36 + 72 + 5'), ('h', '<b>41 m</b>')]))
     + '4 × 6 = 24 e 2 × 3 = 6, confere<br><b>alternativa D</b>'),
]
gravar('mat-p26-14', 'Sinalizador: o ponto mais alto, no papel', sinal,
       [('A questão', 2), ('A conta do h', 3), ('O desenho do voo', 3), ('Passa de novo na saída', 2),
        ('Achar o topo', 2), ('Sua vez', 1), ('Conferir', 1)])


# ================ 2. vendedor ================
def salario(fixo, total):
    return desenho(
        140, rotulo(195, 20, f'salário que quer: R$ {total}', 18),
        caixa(20, 42, 225, 52, AZUL), caixa(245, 42, 125, 52, AMARELO),
        rotulo(132, 75, f'R$ {fixo}', 19), rotulo(307, 75, '?', 24),
        rotulo(132, 120, 'fixo', 16), rotulo(307, 120, 'parte das vendas', 16), largura=430)


vendedor = [
    do_lote('mat-jun-fun-01'),
    ('o desenho', salario('1 500', '2 300')
     + '<b>fixo</b>: ele recebe mesmo sem vender<br>a parte amarela vem das <b>vendas</b><br>'
       'quer: <b>quanto vender</b>, em reais'),
    ('outro vendedor, para aprender', 'a conta do seu fica com você. Este é <b>parecido</b>:<br><br>'
     'fixo de <b>R$ 1 200</b><br>mais <b>5%</b> do que vender<br>quer receber <b>R$ 1 800</b><br><br>'
     'quanto ele precisa vender?'),
    ('quanto falta', salario('1 200', '1 800')
     + 'o fixo você já tem. O resto sai das vendas'
     + contas(('falta', [('F', '1 800 − 1 200'), ('F', '<b>600 reais</b>')]))
     + '600 é a parte que você <b>ganha</b>, não é o que vende'),
    ('o que é 5%', '<b>5%</b> quer dizer <b>5 de cada 100</b>'
     + desenho(112, caixa(20, 18, 140, 52, AZUL), seta(172, 44, 218, 44), caixa(230, 18, 140, 52, AMARELO),
               rotulo(90, 51, 'R$ 100', 20), rotulo(300, 51, 'R$ 5', 20),
               rotulo(90, 94, 'você vende', 16), rotulo(300, 94, 'você ganha', 16))
     + 'vendeu 300? São 3 vezes 100:<br>ganha 3 × 5 = <b>15 reais</b>'),
    ('quantas vezes 100', 'quantas vendas de R$ 100 juntam os <b>600</b>?<br>chame esse número de <b>N</b>: cada uma dá 5'
     + contas(('juntar 600', [('5N', '600'), ('N', fr(600, 5))]))
     + '<b>5N</b> é 5 vezes N'),
    ('a divisão', 'parta o 600 em 500 e 100'
     + contas(('cada pedaço', [(fr(500, 5), '100'), (fr(100, 5), '20')]),
              ('juntando', [('N', '100 + 20'), ('N', '<b>120</b>')]))
     + '120 é <b>quantas</b> vendas de R$ 100<br>ainda não é dinheiro'),
    ('quanto ele vende', 'são 120 vendas de R$ 100. <b>V</b> é o total vendido'
     + contas(('vendas', [('V', '120 × 100'), ('V', '<b>R$ 12 000</b>')]))
     + 'R$ 12 000 é o que ele <b>vende</b><br>não é o que ele ganha'),
    ('tira-prova', contas(('parte das vendas', [('ganho', '120 × 5'), ('ganho', '600')]),
                          ('salário', [('S', '1 200 + 600'), ('S', '<b>1 800</b>')]))
     + 'bateu com o que ele quer receber'),
    ('agora o seu', 'fixo <b>R$ 1 500</b>, <b>4%</b> das vendas, quer <b>R$ 2 300</b><br><br>'
     '<b>1.</b> quanto falta além do fixo?<br><br><b>2.</b> o que cada R$ 100 vendidos dá?<br><br>'
     '<b>3.</b> quantas vezes 100 ele precisa?<br><br><b>4.</b> quanto isso é em vendas?<br><br>'
     'faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('falta', [('F', '2 300 − 1 500 = 800')]),
                                   ('de 100 em 100', [('4N', '800'), ('N', f'{fr(800, 4)} = 200')]),
                                   ('vendas', [('V', '200 × 100'), ('V', '<b>R$ 20 000</b>')]))
     + '8 ÷ 4 = 2, por isso 800 ÷ 4 = 200<br><b>alternativa E</b>'),
]
gravar('mat-jun-fun-01', 'Vendedor: quanto precisa vender, no papel', vendedor,
       [('A questão', 2), ('Outro vendedor', 3), ('De 100 em 100', 2), ('O total vendido', 2),
        ('Sua vez', 1), ('Conferir', 1)])


# ================ 3. dois planos ================
def comeco(nome_a, valor_a, minuto_a, nome_b, minuto_b):
    return desenho(
        205, traco(20, 150, 370, 150, w=3),
        caixa(60, 55, 90, 95, AZUL), rotulo(105, 42, valor_a, 19),
        rotulo(285, 138, 'R$ 0', 19),
        rotulo(105, 172, nome_a, 17), rotulo(285, 172, nome_b, 17),
        rotulo(105, 196, minuto_a, 15), rotulo(285, 196, minuto_b, 15), largura=430)


def frases(linhas):
    """Duas colunas: o pedaço da frase e o que ele vira na função."""
    corpo = ''.join(f'<tr><td style="text-align:left;padding:7px 14px">{a}</td>'
                    f'<td style="text-align:left;padding:7px 14px"><b>{b}</b></td></tr>' for a, b in linhas)
    return f'<table style="margin:10px auto;border-collapse:collapse">{corpo}</table>'


def grande(t):
    return f'<div style="font-size:30px;margin:14px 0">{t}</div>'


planos = [
    do_lote('mat-jun-fun-02'),
    ('o desenho', comeco('plano A', 'R$ 50', 'e R$ 0,50 por minuto', 'plano B', 'R$ 0,90 por minuto')
     + 'quer: os <b>minutos</b> em que os dois <b>custam igual</b>'),
    ('o que é f(x)', '<b>x</b>: o que você <b>não sabe</b> e pode mudar. Aqui, os <b>minutos</b>'
     + grande('f(x)')
     + 'lê "f de x": o <b>preço</b> da conta de quem falou x minutos<br><br>'
       'é uma máquina: entra o <b>minuto</b>, sai o <b>preço</b>'),
    ('outro caso, para aprender', 'a conta do seu fica com você. Este é <b>parecido</b>: alugar bicicleta<br><br>'
     '<b>plano A:</b> R$ 18 por mês e mais R$ 0,20 por minuto<br><br>'
     '<b>plano B:</b> sem mensalidade, R$ 0,80 por minuto<br><br>'
     'com quantos minutos os dois custam igual?'),
    ('a frase vira função: plano A', frases([('R$ 18 por mês', '18, sozinho'),
                                            ('mais', '+'),
                                            ('R$ 0,20 por minuto', '0,20x')])
     + grande('f(x) = 18 + 0,20x')
     + '<b>sozinho</b>: paga uma vez só<br><b>com x</b>: repete a cada minuto'),
    ('a frase vira função: plano B', frases([('sem mensalidade', 'nada sozinho'),
                                            ('R$ 0,80 por minuto', '0,80x')])
     + grande('g(x) = 0,80x')
     + 'o nome <b>g</b> é só para não confundir com o <b>f</b> do plano A'),
    ('"custam o mesmo" vira =', frases([('plano A', 'f(x)'), ('custa o mesmo que', '='), ('plano B', 'g(x)')])
     + grande('18 + 0,20x = 0,80x')
     + 'achar o x é achar os <b>minutos</b> do empate'),
    ('juntar os x de um lado', contas(('tirar 0,20x dos dois', [('18', '0,80x − 0,20x'), ('18', '0,60x')]),
                                      ('dividir', [('x', fr(18, '0,60'))]),
                                      ('os dois × 100', [('x', fr(1800, 60)), ('x', '<b>30 minutos</b>')]))),
    ('tira-prova', contas(('plano A', [('f(30)', '18 + 0,20 × 30'), ('f(30)', '18 + 6 = <b>R$ 24</b>')]),
                          ('plano B', [('g(30)', '0,80 × 30'), ('g(30)', '<b>R$ 24</b>')]))
     + '<b>f(30)</b>: o preço do plano A com 30 minutos<br>deu igual nos dois: está certo'),
    ('agora o seu', '<b>1.</b> escreva o f(x) do plano A<br><br><b>2.</b> escreva o g(x) do plano B<br><br>'
     '<b>3.</b> "custam o mesmo": iguale<br><br><b>4.</b> junte os x de um lado e ache o x<br><br>'
     'faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('funções', [('f(x)', '50 + 0,50x'), ('g(x)', '0,90x')]),
                                   ('iguais', [('50 + 0,50x', '0,90x'), ('50', '0,40x')]),
                                   ('dividir', [('x', f"{fr(50, '0,40')} = {fr(5000, 40)}"), ('x', '<b>125 minutos</b>')]))
     + '<b>alternativa B</b>'),
    ('tira-prova do seu', 'troque o x por 125 <b>nos dois</b> planos'
     + contas(('metade de 125', [('0,50 × 125', '62,5')]),
              ('plano A', [('f(125)', '50 + 62,5'), ('f(125)', '<b>R$ 112,50</b>')]),
              ('plano B', [('g(125)', '0,90 × 125'), ('g(125)', '<b>R$ 112,50</b>')]))
     + '90 × 125 = 11 250 centavos<br>no plano A não esqueça o <b>50</b>'),
]
gravar('mat-jun-fun-02', 'Dois planos: montar f(x), no papel', planos,
       [('A questão', 2), ('O que é f(x)', 2), ('A frase vira função', 2), ('O empate', 3),
        ('Sua vez', 1), ('Conferir', 2)])
