# Leva 20 de aula em blocos: o foguete de brinquedo (d2-banco-mat-p26-13, Funções).
# Ensina com OUTRO foguete: o Pablo está resolvendo a questão (10/12/2026), então a conta dela não aparece.
# Uso: python3 docs/nivel-acima/montar-leva-20.py
import re
from pathlib import Path

# funções de desenho e de conta da leva 2, sem regravar as aulas dela
_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])

AZUL = '#bcd9f5'
ALTURAS = [-3 * t * t + 30 * t for t in range(11)]


def bola(x, y, cor=AZUL, r=5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{cor}" stroke="#333" stroke-width="2"/>'


def arco_do_voo(marcados=(), alturas=True, tempos=True):
    """Um ponto por segundo; o rótulo fica acima do ponto, sem linha entre eles."""
    partes = [traco(8, 196, 382, 196, w=3)]
    for t, h in enumerate(ALTURAS):
        x, y = 25 + 34 * t, round(188 - h * 2.1, 1)
        partes.append(bola(x, y, AMARELO if t in marcados else AZUL))
        if alturas:
            partes.append(rotulo(x, y - 11, h, 15))
        if tempos:
            partes.append(rotulo(x, 214, t, 14))
    return desenho(240, *partes, rotulo(195, 234, 'segundos', 14), largura=470)


SOBE_DESCE = desenho(
    190, traco(20, 170, 370, 170, w=3),
    '<path d="M60 168 Q195 -90 330 168" fill="none" stroke="#333" stroke-width="2.5" stroke-dasharray="7 6"/>',
    bola(195, 39, AMARELO, 8), rotulo(195, 20, 'o mais alto', 17),
    rotulo(60, 187, 'sai', 15), rotulo(330, 187, 'volta', 15), largura=400)


def frases(linhas):
    """Duas colunas: o pedaço da frase e o que ele vira na função."""
    corpo = ''.join(f'<tr><td style="text-align:left;padding:7px 14px">{a}</td>'
                    f'<td style="text-align:left;padding:7px 14px"><b>{b}</b></td></tr>' for a, b in linhas)
    return f'<table style="margin:10px auto;border-collapse:collapse">{corpo}</table>'


def grande(t):
    return f'<div style="font-size:30px;margin:14px 0">{t}</div>'


def voo(t):
    h = -3 * t * t + 30 * t
    return contas((f't = {t}', [(f'h({t})', f'−3 × {t}² + 30 × {t}'), (f'h({t})', f'−3 × {t * t} + {30 * t}'),
                                (f'h({t})', f'−{3 * t * t} + {30 * t}'), (f'h({t})', f'<b>{h} m</b>')]))


aula = [
    questao('Um foguete de brinquedo é lançado do chão. Sua altura h, em metros, t segundos depois do lançamento, '
            'é dada por h = −2t² + 12t, até ele voltar ao chão.<br>A altura máxima que o foguete atinge é de',
            ['3 m', '18 m', '12 m', '36 m', '16 m']),
    ('o desenho', SOBE_DESCE + 'o foguete <b>sobe</b>, para lá em cima e <b>desce</b><br>quer: a <b>altura</b> do ponto amarelo'),
    ('o que é h(t)', 'a prova costuma escrever <b>f(x)</b>: uma <b>função</b>, uma máquina<br>entra um número, sai outro'
     + grande('h(t)')
     + 'em f(x), o <b>f</b> é de <b>f</b>unção e o <b>x</b> é o que entra<br>'
       'aqui a letra diz o assunto:<br>f vira <b>h</b>, de altura (<b>h</b> de "height", em inglês)<br>'
       'x vira <b>t</b>, de <b>t</b>empo: os segundos<br>'
       'lê "h de t": a <b>altura</b> no segundo t'),
    ('outro foguete, para aprender', 'a conta da sua fica com você. Este é <b>parecido</b>:<br><br>'
     '"Um foguete é lançado do chão. Sua altura, em metros, t segundos depois, é h = −3t² + 30t.<br>'
     'Qual é a altura máxima?"'),
    ('a frase vira função', frases([('altura, em metros', 'h(t), o que sai'),
                                    ('t segundos depois', 't, o que entra'),
                                    ('lançado do chão', 'h(0) = 0'),
                                    ('altura máxima', 'o maior h(t)')])
     + grande('h(t) = −3t² + 30t')
     + '<b>t²</b> é <b>t × t</b>; <b>3t²</b> é 3 vezes t²; <b>30t</b> é 30 vezes t<br>'
       'o h(0), com t = 0: −3 × 0² + 30 × 0 = 0 + 0 = <b>0</b>'),
    ('um segundo depois', '<b>h(1)</b> é a altura no segundo 1: troque t por 1' + voo(1)
     + '−3 + 30: tenho 30 e tiro 3, sobra <b>27</b>'),
    ('mais um segundo', 'no segundo 2, troque t por 2' + voo(2) + '60 − 12 = 48: subiu mais'),
    ('todos os segundos', arco_do_voo() + 'fiz a mesma máquina para 3, 4, 5... até 10. <br>t = 3: 3² = 9 e 3 × 9 = 27; 30 × 3 = 90<br>−27 + 90 = <b>63</b>, a altura em metros'),
    ('os dois lados são iguais', arco_do_voo(marcados=(2, 8))
     + 'no segundo <b>2</b> e no segundo <b>8</b>: <b>48 m</b> nos dois<br>a descida é o <b>espelho</b> da subida<br>também: 27 e 27, 63 e 63, 72 e 72'),
    ('o mais alto fica no meio', arco_do_voo(marcados=(0, 5, 10))
     + 'saiu no segundo <b>0</b>, voltou no segundo <b>10</b><br>o mais alto está <b>na metade</b>: segundo <b>5</b>'),
    ('quando ele volta ao chão', 'no chão a altura é <b>0</b>. Some <b>3t²</b> nos dois lados:'
     + contas(('h(t) = 0', [('30t − 3t²', '0')]),
              ('+ 3t² nos dois', [(f'30t {risca("− 3t²")} {risca("+ 3t²")}', '0 + 3t²'), ('30t', '3t²')]),
              ('o mesmo, virado', [('3t²', '30t')]))
     + '−3t² e +3t² se cortam: dá zero'),
    ('dividir os dois lados por t', contas(('÷ t nos dois', [(fr(f'3t{risca("²")}', risca('t')), fr(f'30{risca("t")}', risca('t'))),
                                                          ('3t', '30')]))
     + 't² são dois t: o corte tira um (o ²)<br>teste com t = 10: 3 × 10² = 300<br>300 ÷ 10 = <b>30</b>, e 3 × 10 = <b>30</b><br>'
       'aqui t <b>não é zero</b>: no segundo 0 ele está saindo, e não se divide por zero'),
    ('dividir os dois lados por 3', contas(('÷ 3 nos dois', [(fr(f'{risca(3)} × t', risca(3)), fr(30, 3)), ('t', '<b>10</b>')]))
     + '<b>10</b> é o <b>segundo</b> em que volta ao chão<br>não é o mais alto, e não é metro'),
    ('a metade do tempo no ar', 'ficou no ar do segundo 0 ao segundo 10'
     + contas(('metade do voo', [('meio', fr(10, 2)), ('meio', '<b>5 segundos</b>')]))
     + 'cuidado: <b>5</b> é o <b>tempo</b>, ainda não é a altura'),
    ('a altura lá em cima', 'põe o <b>5</b> na máquina' + voo(5) + 'é o maior número do desenho: <b>75</b>'),
    ('agora o seu', '<div style="font-size:28px;margin-bottom:18px">h = −2t² + 12t</div>'
     '<b>1.</b> escreva o h(t)<br><br><b>2.</b> em que segundo volta ao chão?<br><br><b>3.</b> qual é a metade?<br><br>'
     '<b>4.</b> ponha a metade no h(t)<br><br>faça no papel e marque a alternativa'),
    ('só depois de tentar', contas(('função', [('h(t)', '−2t² + 12t')]),
                                   ('+ 2t² nos dois', [(f'12t {risca("− 2t²")} {risca("+ 2t²")}', '0 + 2t²'), ('2t²', '12t')]),
                                   ('÷ t (não é zero)', [(fr(f'2t{risca("²")}', risca('t')), fr(f'12{risca("t")}', risca('t'))), ('2t', '12')]))),
    ('o resto da conta', contas(('÷ 2 nos dois', [(fr(f'{risca(2)} × t', risca(2)), f'{fr(12, 2)} = 6 s')]),
                                ('metade', [('meio', f'{fr(6, 2)} = 3 s')]),
                                ('t = 3', [('h(3)', '−2 × 3² + 12 × 3'), ('h(3)', '−18 + 36'), ('h(3)', '<b>18 m</b>')]))
     + '<b>alternativa B</b>'),
]
BLOCOS = [('A questão', 2), ('A frase vira função', 3), ('A máquina', 3), ('O desenho do voo', 2), ('Quando volta ao chão', 3), ('Achar o topo', 2), ('Sua vez', 1), ('Conferir', 2)]

html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina('Foguete: o ponto mais alto, no papel', aula, BLOCOS))
(AQUI / 'amostra-mat-p26-13.html').write_text(html)
print('mat-p26-13', len(aula))
