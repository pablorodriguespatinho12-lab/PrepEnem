"""Fotos do quadro que mostram a progressão da aula, ligadas à fala.

Usa as miniaturas prontas do YouTube (formato sb0: 320x180, 1 a cada ~10 s), sem baixar o vídeo.
Em cada janela de 2 min fica a miniatura com o quadro mais cheio, e só se o quadro mudou.
Onde a imagem mexe o tempo todo (o professor) não conta como mudança.

Uso: python3 scripts/fotos-por-mudanca.py ID...
Vale para quadro branco e lousa verde (o script decide pela cor do fundo).
Saída (fora do git): docs/universo-narrado/bruto/fotos/<ID>/ e linha-do-tempo/<ID>.json.
"""
import json, re, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parent.parent / "docs/universo-narrado"
YTDLP = Path.home() / ".local/bin/yt-dlp"
LARG, ALT = 320, 180
JANELA = 120          # no máximo 1 foto a cada 2 min
TINTA = 200           # canal mais escuro abaixo disso, em área clara, é traço
MEXE = 0.15           # pixel que muda em mais de 15% dos pares é professor ou animação
MUDOU = 0.12          # fração do traço que precisa ser diferente da última foto
TINTA_MINIMA = 0.005  # quadro quase vazio não vira foto
CLARO_MINIMO = 0.6    # menos que isso de fundo na área = câmera ou vinheta, não é o quadro
INTERVALO = 60        # duas fotos nunca a menos de 1 min
GIZ = 90              # vermelho acima disso (e verde >= vermelho) na lousa é giz
BLOCO = 400           # miniaturas processadas por vez


def decodificar(dados, largura, altura):
    cmd = ["ffmpeg", "-loglevel", "error", "-i", "pipe:0", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"]
    cru = subprocess.run(cmd, input=dados, capture_output=True, check=True).stdout
    return np.frombuffer(cru, np.uint8).reshape(altura, largura, 3)


def baixar(url):
    for tentativa in range(3):
        try:
            return urllib.request.urlopen(url, timeout=60).read()
        except OSError:
            if tentativa == 2:
                raise


def miniaturas(vid):
    saida = subprocess.run([str(YTDLP), "-J", vid], capture_output=True, text=True, check=True).stdout
    info = json.loads(saida)
    sb = next(f for f in info["formats"] if f["format_id"] == "sb0")
    if (sb["width"], sb["height"]) != (LARG, ALT):
        sys.exit(f"PARE: {vid} tem miniatura {sb['width']}x{sb['height']}")
    with ThreadPoolExecutor(8) as pool:
        folhas = list(pool.map(baixar, [f["url"] for f in sb["fragments"]]))
    quadros = []
    for folha in folhas:
        # a última folha pode ter menos linhas
        dim = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0", "pipe:0"],
                             input=folha, capture_output=True, check=True).stdout.decode()
        w, h = (int(x) for x in dim.strip().split(",")[:2])
        img = decodificar(folha, w, h)
        for y in range(0, h - ALT + 1, ALT):
            for x in range(0, w - LARG + 1, LARG):
                quadros.append(img[y:y + ALT, x:x + LARG])
    total = min(len(quadros), int(info["duration"] * sb["fps"]))
    return np.stack(quadros[:total]), 1 / sb["fps"]


def cores(bloco):
    """Por pixel: claro (quadro branco), verde (lousa) e giz (traço claro esverdeado ou neutro)."""
    r, g, b = (bloco[..., k].astype(np.int16) for k in range(3))
    claro = bloco.min(axis=3) >= TINTA
    verde = (g > r + 15) & (g >= b)
    giz = (r > GIZ) & (g >= r)
    return claro, verde, giz


def mascaras(quadros):
    """Traço de cada miniatura dentro da parte parada do quadro, branco ou lousa verde.

    Em blocos: o vídeo de 28 h inteiro em ponto flutuante não cabe na memória.
    """
    n = len(quadros)
    mudou, n_claro, n_verde = (np.zeros((ALT, LARG), np.int64) for _ in range(3))
    for ini in range(0, n, BLOCO):
        cinza = quadros[max(ini - 1, 0):ini + BLOCO].mean(axis=3, dtype=np.float32)
        mudou += (np.abs(np.diff(cinza, axis=0)) > 30).sum(axis=0)
        claro, verde, _ = cores(quadros[ini:ini + BLOCO])
        n_claro += claro.sum(axis=0)
        n_verde += verde.sum(axis=0)
    lousa = n_verde.sum() > n_claro.sum()
    # o quadro = onde a tela tem a cor do fundo na maior parte do vídeo (fora ficam barra lateral e faixa)
    area = (mudou / max(1, n - 1) < MEXE) & ((n_verde if lousa else n_claro) > n / 2)
    tinta = np.zeros((n, ALT, LARG), bool)
    for ini in range(0, n, BLOCO):
        claro, verde, giz = cores(quadros[ini:ini + BLOCO])
        traco = (giz if lousa else ~claro) & area
        # menos fundo à vista que o mínimo = câmera, slide ou vinheta, não é o quadro
        fundo = ((verde | giz) if lousa else claro) & area
        no_quadro = fundo.sum(axis=(1, 2)) >= CLARO_MINIMO * area.sum()
        tinta[ini:ini + BLOCO] = traco & no_quadro[:, None, None]
    return tinta, area


def escolher(tinta, area, passo):
    janela = max(1, round(JANELA / passo))
    tamanho = area.sum()
    escolhidas, ultima = [], None
    for ini in range(0, len(tinta), janela):
        cheios = tinta[ini:ini + janela].sum(axis=(1, 2))
        i = ini + int(cheios.argmax())
        if cheios.max() < TINTA_MINIMA * tamanho:
            continue
        if ultima is not None:
            if (i - ultima) * passo < INTERVALO:
                continue
            diferente = (tinta[i] ^ tinta[ultima]).sum() / max(1, (tinta[i] | tinta[ultima]).sum())
            if diferente < MUDOU:
                continue
        escolhidas.append(i)
        ultima = i
    return escolhidas


def falas(vid):
    texto = (BASE / f"bruto/{vid}.txt").read_text()
    blocos = []
    for m in re.finditer(r"\[(\d+):(\d\d):(\d\d)\] (.*)", texto):
        h, mi, s = (int(m.group(k)) for k in (1, 2, 3))
        blocos.append((h * 3600 + mi * 60 + s, m.group(4)))
    return blocos


def hora(t):
    return f"{t//3600}:{t%3600//60:02d}:{t%60:02d}"


def processar(vid):
    fala = falas(vid)
    quadros, passo = miniaturas(vid)
    tinta, area = mascaras(quadros)
    escolhidas = escolher(tinta, area, passo)
    if not escolhidas:
        sys.exit(f"PARE: 0 fotos em {vid} (área do quadro: {area.mean():.0%})")
    pasta = BASE / f"bruto/fotos/{vid}"
    pasta.mkdir(parents=True, exist_ok=True)
    linha, anterior = [], 0
    for i in escolhidas:
        t = round(i * passo)
        nome = f"{vid}-{hora(t).replace(':', '')}.jpg"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{LARG}x{ALT}",
                        "-i", "pipe:0", "-frames:v", "1", "-q:v", "3", str(pasta / nome)],
                       input=quadros[i].tobytes(), check=True)
        # a fala que acompanhou o desenho: do instante da foto anterior até esta
        dito = " ".join(x for tf, x in fala if anterior <= tf < t)
        linha.append({"t": t, "hora": hora(t), "foto": f"bruto/fotos/{vid}/{nome}", "fala": dito})
        anterior = t
    (BASE / "linha-do-tempo").mkdir(exist_ok=True)
    (BASE / f"linha-do-tempo/{vid}.json").write_text(json.dumps(linha, ensure_ascii=False, indent=1))
    horas = len(quadros) * passo / 3600
    print(f"{vid}: {len(linha)} fotos em {horas:.1f} h ({len(quadros)} miniaturas, quadro = {area.mean():.0%} da tela)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for video in sys.argv[1:]:
        processar(video)
