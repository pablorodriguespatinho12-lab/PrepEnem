#!/usr/bin/env bash
# Um quadro inteiro de um horário. Uso: tirar-quadro-um.sh <ID> <h:mm:ss>
# Teto de 60 chamadas por hora (registro em ffmpeg.log); depois de um erro 403/429, pausa de 30 min.
set -euo pipefail
id=${1:?id do vídeo}
hora=${2:?h:mm:ss}
base=/home/pablo/prepenem-app/docs/universo-narrado
log=$base/ffmpeg.log
agora=$(date +%s)
touch "$log"
ultima_hora=$(awk -v lim=$((agora - 3600)) '$1 >= lim' "$log" | wc -l)
[ "$ultima_hora" -lt 60 ] || { echo "PARADO: 60 chamadas na última hora"; exit 1; }
pausa=$(awk -v lim=$((agora - 1800)) '$1 >= lim && $2 == "ERRO"' "$log" | wc -l)
[ "$pausa" -eq 0 ] || { echo "PARADO: houve erro 403/429 há menos de 30 min"; exit 1; }
saida=$base/guia-visual/_quadros/$id
mkdir -p "$saida"
arquivo=$saida/$id-${hora//:/-}.jpg
url=$(yt-dlp -f 'bv*[height<=480]' -g "https://www.youtube.com/watch?v=$id" | head -1)
if ffmpeg -loglevel error -y -ss "$hora" -i "$url" -frames:v 1 "$arquivo"; then
  echo "$agora ok $id $hora" >>"$log"
  echo "$arquivo"
else
  echo "$agora ERRO $id $hora" >>"$log"
  echo "ERRO ao tirar o quadro (pausa de 30 min)"
  exit 1
fi
