# Leva 27 de aula em blocos: 3 questões de Funções Base (tanque, corrida, plano de celular).
# Molde: o foguete (montar-leva-20.py) e a regra 61. Ensina com um exemplo PARECIDO; a conta dele só no bloco "Conferir".
# Toda letra (t, x, p, F) nasce depois de um caso com número.
# Uso: python3 docs/nivel-acima/montar-leva-27.py
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

AZUL = '#bcd9f5'


def frases(linhas):
    """Duas colunas: o pedaço da frase e o que ele vira na função."""
    corpo = ''.join(f'<tr><td style="text-align:left;padding:7px 14px">{a}</td>'
                    f'<td style="text-align:left;padding:7px 14px"><b>{b}</b></td></tr>' for a, b in linhas)
    return f'<table style="margin:10px auto;border-collapse:collapse">{corpo}</table>'


def grande(t):
    return f'<div style="font-size:30px;margin:14px 0">{t}</div>'


def caixa(x, y, w, h, cor=AZUL):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" style="fill:{cor}" stroke="#333" stroke-width="2"/>'


def tanques(itens):
    """Um tanque por momento: nome em cima, água em azul, legenda embaixo."""
    partes = []
    for i, (nome, agua, legenda) in enumerate(itens):
        x = 30 + 125 * i
        partes += [caixa(x, 30, 80, 90, '#fff'), caixa(x, 120 - agua, 80, agua),
                   rotulo(x + 40, 18, nome, 16), rotulo(x + 40, 142, legenda, 17)]
    return desenho(152, *partes, largura=400)


def tabela(linhas):
    corpo = ''.join(f'<tr><td style="border:1.5px solid #333;padding:3px 22px">{a}</td>'
                    f'<td style="border:1.5px solid #333;padding:3px 22px">{b}</td></tr>' for a, b in linhas)
    return f'<table style="margin:8px auto;border-collapse:collapse">{corpo}</table>'


def passos(itens):
    return ('<br><br>'.join(f'<b>{i}.</b> {t}' for i, t in enumerate(itens, 1))
            + '<br><br>faça no papel e marque a alternativa')


# ================ 4. tanque ================
tanque = [
    questao('A água de um tanque, em litros, é dada por f(t) = 60 − 5t, em que t é o tempo em minutos. '
            'Depois de quantos minutos o tanque fica vazio?', ['60', '55', '300', '5', '12']),
    ('o desenho', tanques([('no começo', 80, 'cheio'), ('depois', 40, 'saindo'), ('no fim', 0, 'vazio')])
     + 'a água vai saindo<br>quer: <b>quantos minutos</b> até não sobrar nada'),
    ('outro tanque, para aprender', 'a conta da sua fica com você. Este é <b>parecido</b>:<br><br>'
     '"O tanque tem 42 litros e perde 6 litros a cada minuto.<br>Depois de quantos minutos fica vazio?"'),
    ('minuto a minuto', tanques([('começo', 84, '42 litros'), ('1 minuto', 72, '36 litros'),
                                 ('2 minutos', 60, '30 litros')])
     + contas(('1 minuto', [('sobra', '42 − 6 × 1 = 42 − 6 = 36')]),
              ('2 minutos', [('sobra', '42 − 6 × 2 = 42 − 12 = 30')]))),
    ('o que é f(t)', contas(('1 minuto', [('f(1)', '42 − 6 × 1')]),
                            ('2 minutos', [('f(2)', '42 − 6 × 2')]),
                            ('t minutos', [('f(t)', '42 − 6t')]))
     + 'os minutos mudam: no lugar deles escrevo <b>t</b> (de tempo)<br>'
       '<b>f(t)</b>, "f de t": os litros que sobram no minuto t<br><b>6t</b> é <b>6 vezes t</b>'),
    ('cada pedaço da frase', frases([('a água, em litros', 'f(t)'),
                                     ('o tempo em minutos', 't'),
                                     ('fica vazio', 'f(t) = 0'),
                                     ('depois de quantos minutos', 'quanto vale t')])
     + grande('42 − 6t = 0')),
    ('tirar o − 6t', 'somo <b>6t</b> nos dois lados, para o t ficar com sinal de +'
     + contas(('vazio', [('42 − 6t', '0')]),
              ('+ 6t nos dois', [(f'42 {risca("− 6t")} {risca("+ 6t")}', '0 + 6t'), ('42', '6t')]))
     + '−6t e +6t se cortam: dá zero'),
    ('um t sozinho', '÷ 6 nos dois lados, para sobrar um t só'
     + contas(('÷ 6 nos dois', [(fr(42, 6), fr(f'{risca(6)} × t', risca(6))), ('7', 't')]))
     + 't = <b>7 minutos</b><br>tira-prova: f(7) = 42 − 6 × 7 = 42 − 42 = 0'),
    ('agora o seu', '<div style="font-size:28px;margin-bottom:18px">f(t) = 60 − 5t</div>'
     + passos(['quanto vale f(t) com o tanque vazio?', 'some 5t nos dois lados', 'deixe um t sozinho'])),
    ('só depois de tentar', contas(('vazio', [('60 − 5t', '0')]),
                                   ('+ 5t nos dois', [(f'60 {risca("− 5t")} {risca("+ 5t")}', '0 + 5t'), ('60', '5t')]),
                                   ('÷ 5 nos dois', [(fr(60, 5), fr(f'{risca(5)} × t', risca(5))), ('12', 't')]))
     + '12 minutos<br><b>alternativa E</b>'),
]
BLOCOS_TANQUE = [('A questão', 2), ('Minuto a minuto', 3), ('A frase vira função', 1), ('Quando esvazia', 2),
                 ('Sua vez', 1), ('Conferir', 1)]

# ================ 5. corrida ================
corrida = [
    questao('Uma tabela mostra o preço de uma corrida: 1 km custa R$ 8,00; 2 km, R$ 11,00; 3 km, R$ 14,00. '
            'Mantido o padrão, quanto custam 4 km, em reais?', ['16', '17', '32', '22', '15']),
    ('o desenho', tabela([('km', 'reais'), (1, 8), (2, 11), (3, 14), (4, '?')])
     + 'quer: o preço da linha de <b>4 km</b>'),
    ('outra corrida, para aprender', 'a conta da sua fica com você. Esta é <b>parecida</b>:'
     + tabela([('km', 'reais'), (1, 9), (2, 14), (3, 19), (4, '?')])
     + 'mantido o padrão, quanto custam 4 km?'),
    ('quanto sobe a cada km', contas(('do 1 ao 2', [('sobe', '14 − 9 = 5')]),
                                     ('do 2 ao 3', [('sobe', '19 − 14 = 5')]))
     + 'cada km a mais soma <b>5 reais</b><br>esse é o <b>padrão</b>'),
    ('antes do 1º km', 'volto um km: tiro 5 reais do preço de 1 km'
     + contas(('0 km', [('começo', '9 − 5 = 4')]),
              ('1 km', [('preço', '4 + 5 × 1 = 4 + 5 = 9')]),
              ('2 km', [('preço', '4 + 5 × 2 = 4 + 10 = 14')]),
              ('3 km', [('preço', '4 + 5 × 3 = 4 + 15 = 19')]))
     + 'bate com a tabela'),
    ('o que é f(x)', contas(('1 km', [('f(1)', '5 × 1 + 4')]),
                            ('2 km', [('f(2)', '5 × 2 + 4')]),
                            ('3 km', [('f(3)', '5 × 3 + 4')]),
                            ('x km', [('f(x)', '5x + 4')]))
     + 'os km mudam: no lugar deles escrevo <b>x</b><br>'
       '<b>f(x)</b>, "f de x": o preço de x km<br><b>5x</b> é <b>5 vezes x</b>'),
    ('cada pedaço da frase', frases([('o preço de uma corrida', 'f(x)'),
                                     ('1 km custa R$ 9,00', 'f(1) = 9'),
                                     ('mantido o padrão', 'segue somando 5'),
                                     ('quanto custam 4 km', 'f(4)')])
     + grande('f(x) = 5x + 4')),
    ('a conta do exemplo', contas(('4 km', [('f(4)', '5 × 4 + 4'), ('f(4)', '20 + 4'), ('f(4)', '<b>24 reais</b>')]))
     + 'tira-prova: o preço de 3 km mais 5<br>19 + 5 = 24'),
    ('agora o seu', passos(['quanto sobe de uma linha para a outra?', 'quanto seria com 0 km?', 'escreva o f(x)',
                            'ponha os km no lugar do x'])),
    ('só depois de tentar', contas(('do 1 ao 2', [('sobe', '11 − 8 = 3')]), ('do 2 ao 3', [('sobe', '14 − 11 = 3')]),
                                   ('0 km', [('começo', '8 − 3 = 5')]),
                                   ('função', [('f(x)', '3x + 5')]),
                                   ('4 km', [('f(4)', '3 × 4 + 5'), ('f(4)', '12 + 5'), ('f(4)', '<b>17 reais</b>')]))
     + '<b>alternativa B</b>'),
]
BLOCOS_CORRIDA = [('A questão', 2), ('O padrão', 3), ('A frase vira função', 2), ('A conta', 1), ('Sua vez', 1),
                  ('Conferir', 1)]

# ================ 6. celular ================
celular = [
    questao('Num plano de celular, a conta é um valor fixo mais um preço por gigabyte usado. Com 2 gigabytes a conta '
            'foi de R$ 30,00, e com 6 gigabytes, R$ 50,00. Quanto será a conta com 10 gigabytes, em reais?',
            ['70', '150', '80', '60', '50']),
    ('o desenho', tabela([('gigabytes', 'conta em reais'), (2, 30), (6, 50), (10, '?')])
     + 'toda conta tem um pedaço <b>fixo</b> (sempre igual)<br>e um pedaço que cresce com os gigabytes<br>'
       'quer: a conta de <b>10</b>'),
    ('outro plano, para aprender', 'a conta da sua fica com você. Este é <b>parecido</b>. '
     '<b>GB</b> quer dizer gigabyte:<br><br>'
     '"A conta é um valor fixo mais um preço por GB. Com 3 GB foi R$ 29,00, e com 8 GB, R$ 64,00.<br>'
     'Quanto será com 11 GB?"'),
    ('o que é f(x)', contas(('3 GB', [('f(3)', '29')]),
                            ('8 GB', [('f(8)', '64')]),
                            ('11 GB', [('f(11)', '?')]))
     + 'dentro do parêntese vão os GB; do outro lado, os reais<br>'
       'sem dizer quantos GB, escrevo <b>x</b>:<br><b>f(x)</b>, "f de x", é a conta de x GB'),
    ('cada pedaço da frase', frases([('um valor fixo', 'soma uma vez só'),
                                     ('um preço por GB', 'repete a cada GB'),
                                     ('com 3 GB foi 29', 'f(3) = 29'),
                                     ('com 8 GB foi 64', 'f(8) = 64'),
                                     ('quanto será com 11', 'f(11)')])),
    ('o que mudou entre as contas', contas(('GB a mais', [('GB', '8 − 3 = 5')]),
                                           ('reais a mais', [('reais', '64 − 29 = 35')]))
     + 'o fixo é igual nas duas<br>então os 35 reais vieram só dos 5 GB'),
    ('o preço de 1 GB', 'teste: se 1 GB custasse 2, os 5 dariam 5 × 2 = 10<br>'
     'deram 35. O preço certo eu chamo de <b>p</b>:<br><b>5p = 35</b> (5 vezes p)'
     + contas(('÷ 5 nos dois', [(fr(f'{risca(5)} × p', risca(5)), fr(35, 5)), ('p', '<b>7 reais</b>')]))
     + 'tira-prova: 5 × 7 = 35'),
    ('o valor fixo', 'com 3 GB: 3 × 7 = 21 reais de GB<br>teste: fixo de 10 daria 10 + 21 = 31, e foi 29<br>'
     'o fixo certo eu chamo de <b>F</b>'
     + contas(('conta de 3 GB', [('F + 21', '29')]),
              ('− 21 nos dois', [(f'F {risca("+ 21")} {risca("− 21")}', '29 − 21'), ('F', '<b>8 reais</b>')]))),
    ('a função', contas(('3 GB', [('f(3)', '7 × 3 + 8 = 21 + 8 = 29')]),
                        ('8 GB', [('f(8)', '7 × 8 + 8 = 56 + 8 = 64')]),
                        ('x GB', [('f(x)', '7x + 8')]))
     + 'as duas contas do enunciado batem<br><b>7x</b>: 7 por GB; <b>8</b>: o fixo'),
    ('a conta do exemplo', contas(('11 GB', [('f(11)', '7 × 11 + 8'), ('f(11)', '77 + 8'),
                                             ('f(11)', '<b>85 reais</b>')]))),
    ('agora o seu', passos(['quantos GB e quantos reais a mais?', 'quanto custa 1 GB?', 'quanto é o fixo?',
                            'escreva o f(x) e ponha os 10'])),
    ('só depois de tentar', contas(('a mais', [('GB', '6 − 2 = 4'), ('reais', '50 − 30 = 20')]),
                                   ('4 GB de p', [('4p', '20')]),
                                   ('÷ 4 nos dois', [(fr(f'{risca(4)} × p', risca(4)), fr(20, 4)),
                                                     ('p', '<b>5 reais</b>')]))
     + '<b>p</b> é o preço de 1 GB'),
    ('o resto da conta', contas(('2 GB', [('preço', '2 × 5 = 10'), ('F + 10', '30')]),
                                ('− 10 nos dois', [(f'F {risca("+ 10")} {risca("− 10")}', '30 − 10'), ('F', '20')]),
                                ('função', [('f(x)', '5x + 20')]),
                                ('10 GB', [('f(10)', '5 × 10 + 20'), ('f(10)', '50 + 20'),
                                           ('f(10)', '<b>70 reais</b>')]))
     + '<b>F</b> é o fixo · <b>alternativa A</b>'),
]
BLOCOS_CELULAR = [('A questão', 2), ('A frase vira função', 3), ('O preço de 1 GB', 2), ('O fixo e a função', 2),
                  ('A conta', 1), ('Sua vez', 1), ('Conferir', 2)]

AULAS = [
    ('mat-fun-b04', 'O tanque: quando fica vazio', tanque, BLOCOS_TANQUE),
    ('mat-fun-b05', 'A corrida: o padrão da tabela', corrida, BLOCOS_CORRIDA),
    ('mat-fun-b06', 'O plano de celular: fixo mais preço', celular, BLOCOS_CELULAR),
]
for nome, titulo, quadros, blocos in AULAS:
    html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina(titulo, quadros, blocos))
    (AQUI / f'amostra-{nome}.html').write_text(html)
    print(nome, len(quadros))
