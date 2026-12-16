#!/bin/bash
# Refaz as cenas listadas em relatorios/cenas-a-refazer.txt ("EPxx N") depois que a fila principal termina, e refaz as prévias.
cd /mnt/attach/project-files/nessa-cidade 2>/dev/null || cd /mnt/project-files/nessa-cidade
while pgrep -f "scripts/fila_render.sh" >/dev/null || pgrep -f "python3 scripts/motor_ep.py EP" >/dev/null; do sleep 30; done
eps=""
while read ep n; do
  [ -z "$ep" ] && continue
  cd /mnt/project-files/nessa-cidade; echo "$(date +%T) refazer $ep cena $n" >> relatorios/render.log
  ESCALA=60 PYTHONPATH=ferramentas/blender-py python3 scripts/motor_ep.py $ep --amostras 6 --fps 15 --so $n --refazer < /dev/null 2>&1 \
    | grep --line-buffered -E "ok |Error|Traceback" >> relatorios/render.log
  eps="$eps $ep"
done < relatorios/cenas-a-refazer.txt
for ep in $(echo $eps | tr ' ' '\n' | sort -u); do
  cd /mnt/project-files/nessa-cidade; python3 scripts/previa.py $ep < /dev/null >> relatorios/render.log 2>&1
done
echo "$(date +%T) refazer: fim" >> relatorios/render.log
