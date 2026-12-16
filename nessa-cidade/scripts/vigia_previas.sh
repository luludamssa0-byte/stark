#!/bin/bash
# Gera a prévia sem voz de cada episódio assim que todas as cenas dele existem (agente Edição, modo prévia).
cd /mnt/attach/project-files/nessa-cidade 2>/dev/null || cd /mnt/project-files/nessa-cidade
for i in $(seq 1 400); do
  for ep in "$@"; do
    pv=episodios/$ep/cenas/${ep}_previa_sem_voz.mp4
    [ -f $pv ] && continue
    n=$(python3 -c "import json;print(len(json.load(open('episodios/$ep/roteiro.json'))['frases']))")
    c=$(ls episodios/$ep/cenas/c[0-9][0-9].mp4 2>/dev/null | wc -l)
    if [ "$c" -ge "$n" ] && ! pgrep -f "motor_ep.py $ep" >/dev/null; then
      python3 scripts/previa.py $ep >> relatorios/render.log 2>&1
    fi
  done
  sleep 120
done
