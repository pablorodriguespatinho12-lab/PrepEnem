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


def voo(t):
    h = -3 * t * t + 30 * t
    return contas((f't = {t}', [('h', f'−3 × {t}² + 30 × {t}'), ('h', f'−3 × {t * t} + {30 * t}'), ('h', f'−{3 * t * t} + {30 * t}'),
                                ('h', f'<b>{h} m</b>')]))


aula = [
    questao('Um foguete de brinquedo é lançado do chão. Sua altura h, em metros, t segundos depois do lançamento, '
            'é dada por h = −2t² + 12t, até ele voltar ao chão.<br>A altura máxima que o foguete atinge é de',
            ['3 m', '18 m', '12 m', '36 m', '16 m']),
    ('o desenho', SOBE_DESCE + 'o foguete <b>sobe</b>, para lá em cima e <b>desce</b><br>quer: a <b>altura</b> do ponto amarelo'),
    ('outro foguete, para aprender', 'a conta da sua fica com você. Este é <b>parecido</b>:'
     '<div style="font-size:28px;margin:18px 0">h = −3t² + 30t</div>'
     '<b>t</b>: quantos <b>segundos</b> passaram<br><b>h</b>: a <b>altura</b> naquele segundo, em metros<br>'
     '<b>t²</b> é <b>t × t</b>'),
    ('a fórmula é uma máquina', 'entra o <b>segundo</b>, sai a <b>altura</b><br>no segundo 1, troque t por 1' + voo(1)
     + '−3 + 30: tenho 30 e tiro 3, sobra <b>27</b>'),
    ('mais um segundo', 'no segundo 2, troque t por 2' + voo(2) + '60 − 12 = 48: subiu mais'),
    ('todos os segundos', arco_do_voo() + 'fiz a mesma máquina para 3, 4, 5... até 10. Exemplo: t = 3 dá −27 + 90 = <b>63</b><br>em cima do ponto: a altura em metros'),
    ('os dois lados são iguais', arco_do_voo(marcados=(2, 8))
     + 'no segundo <b>2</b> e no segundo <b>8</b>: <b>48 m</b> nos dois<br>a descida é o <b>espelho</b> da subida<br>também: 27 e 27, 63 e 63, 72 e 72, sempre assim'),
    ('o mais alto fica no meio', arco_do_voo(marcados=(0, 5, 10))
     + 'saiu no segundo <b>0</b>, voltou no segundo <b>10</b><br>o mais alto está <b>na metade</b>: segundo <b>5</b>'),
    ('quando ele volta ao chão', 'no chão a altura é <b>0</b>: o que a conta <b>tira</b> é igual ao que ela <b>põe</b>'
     + contas(('no chão', [('30t − 3t²', '0')]),
              ('tira = põe', [('3t²', '30t')]))
     + 'como em 8 − 8 = 0'),
    ('achando o t', contas(('dividir os dois por t', [('3t²', '30t'), ('3t', '30')]),
                           ('dividir por 3', [('t', fr(30, 3)), ('t', '<b>10</b>')]))
     + '<b>10</b> é o <b>segundo</b> em que volta ao chão<br>não é o mais alto, e não é metro'),
    ('a metade do tempo no ar', 'ficou no ar do segundo 0 ao segundo 10'
     + contas(('metade do voo', [('meio', fr(10, 2)), ('meio', '<b>5 segundos</b>')]))
     + 'cuidado: <b>5</b> é o <b>tempo</b>, ainda não é a altura'),
    ('a altura lá em cima', 'põe o <b>5</b> na máquina' + voo(5) + 'é o maior número do desenho: <b>75</b>'),
    ('agora o seu', '<div style="font-size:28px;margin-bottom:18px">h = −2t² + 12t</div>'
     '<b>1.</b> em que segundo volta ao chão?<br><br><b>2.</b> qual é a metade?<br><br>'
     '<b>3.</b> ponha a metade na máquina<br><br>faça no papel e marque a alternativa'),
    ('só depois de tentar', 'metade do voo: <b>t = 3</b> segundos'
     + contas(('t = 3', [('h', '−2 × 3² + 12 × 3'), ('h', '−2 × 9 + 36'), ('h', '−18 + 36'), ('h', '<b>18 m</b>')]))
     + '<b>alternativa B</b>'),
]
BLOCOS = [('A questão', 2), ('A máquina', 3), ('O desenho do voo', 3), ('Quando volta ao chão', 2), ('Achar o topo', 2), ('Sua vez', 1), ('Conferir', 1)]

html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina('Foguete: o ponto mais alto, no papel', aula, BLOCOS))
(AQUI / 'amostra-mat-p26-13.html').write_text(html)
print('mat-p26-13', len(aula))
