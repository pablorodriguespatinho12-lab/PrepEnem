# Gráfico por faixas, em papel, com OUTRO imposto (10/12/2026): o Pablo pediu para ver o desenho.
# 40% antes de 10% de propósito: a forma não é a da questão dele.
# Uso: python3 docs/nivel-acima/montar-grafico-imposto.py
import re
from pathlib import Path

_base = (Path(__file__).parent / 'montar-leva-2.py').read_text()
exec(_base.split('# ================ 1. cubo')[0])


def px(preco):
    return round(64 + preco * 0.047, 1)


def py(imposto):
    return round(190 - imposto * 0.15, 1)


def bola(preco, imposto):
    return f'<circle cx="{px(preco)}" cy="{py(imposto)}" r="5" style="fill:#333"/>'


def guia(preco, imposto):
    """Tracejado do ponto até os dois eixos."""
    return (f'<path d="M64 {py(imposto)} L{px(preco)} {py(imposto)} L{px(preco)} 190" fill="none" '
            'stroke="#999" stroke-width="1.2" stroke-dasharray="5 5"/>')


def trecho(a, b):
    return traco(px(a[0]), py(a[1]), px(b[0]), py(b[1]), w=4)


def grafico(pontos, trechos=(), guias=(), alturas=()):
    partes = [guia(*g) for g in guias]
    partes += [seta(64, 190, 378, 190, w=1.8), seta(64, 190, 64, 16, w=1.8),
               rotulo(36, 22, 'imposto', 14), rotulo(366, 232, 'preço', 14)]
    partes += [trecho(a, b) for a, b in trechos]
    partes += [bola(*p) for p in pontos]
    partes += [rotulo(34, py(v) + 5, v, 14) for v in alturas]
    partes += [rotulo(px(r), 211, f'{r}', 13) for r in (0, 1000, 2000, 3000, 4000, 5000, 6000)]
    return desenho(240, *partes, largura=470)


CHAO = [(0, 0), (1000, 0), (2000, 0)]
DEITADO = ((0, 0), (2000, 0))
EMPE = ((2000, 0), (4000, 800))
POUCO = ((4000, 800), (6000, 1000))

TABELA = ('<table style="margin:14px auto;border-collapse:collapse">'
          + ''.join(f'<tr><td style="border:1.5px solid #333;padding:7px 16px">{a}</td>'
                    f'<td style="border:1.5px solid #333;padding:7px 16px">{b}</td></tr>'
                    for a, b in (('preço', 'imposto'), ('até 2000', 'isento (zero)'),
                                 ('de 2000 até 4000', '40% do que passa de 2000'),
                                 ('de 4000 até 6000', '800 + 10% do que passa de 4000')))
          + '</table>')

aula = [
    ('outro imposto', 'este <b>não é o seu</b>: é para aprender o desenho' + TABELA),
    ('isento: 3 preços', grafico(CHAO) + 'preço 0, 1000 e 2000: todos pagam <b>zero</b><br>3 pontos <b>no chão</b>'),
    ('isento vira um trecho', grafico(CHAO, [DEITADO]) + 'juntando, vira um trecho <b>deitado</b>'),
    ('40%: sobe muito', grafico(CHAO + [(3000, 400), (4000, 800)], [DEITADO, EMPE],
                                [(3000, 400), (4000, 800)], (400, 800))
     + 'preço 3000 paga 400, preço 4000 paga 800<br>a cada 1000 de preço, sobe <b>400</b>'),
    ('10%: sobe pouco', grafico(CHAO + [(4000, 800), (6000, 1000)], [DEITADO, EMPE, POUCO],
                                [(4000, 800), (6000, 1000)], (800, 1000))
     + 'a cada 1000 de preço, agora sobe só <b>100</b><br>porcentagem menor: linha <b>mais deitada</b>'),
    ('ler o desenho', grafico([(0, 0), (2000, 0), (4000, 800), (6000, 1000)], [DEITADO, EMPE, POUCO])
     + '<b>deitado</b>: não paga &nbsp; <b>em pé</b>: 40% &nbsp; <b>pouco</b>: 10%<br>no seu, olhe as suas porcentagens'),
]
BLOCOS = [('A tabela', 1), ('O trecho isento', 2), ('As subidas', 2), ('Ler', 1)]

html = re.sub(r'<meta name="claude:search"[^>]*>', '', pagina('Gráfico por faixas: outro imposto, no papel', aula, BLOCOS))
(AQUI / 'grafico-imposto.html').write_text(html)
print('quadros', len(aula))
