#!/bin/bash
# Renderiza os episódios em ordem (agente Cenas), retomando de onde parou. Espera a decupagem de cada um existir.
# Uso: bash scripts/fila_render.sh EP02 EP03 ...   Log: relatorios/render.log
cd /mnt/project-files/nessa-cidade
for ep in "$@"; do
  while pgrep -f "python3 scripts/motor_ep.py EP" >/dev/null; do sleep 20; done
  n=0; while [ ! -f episodios/$ep/cenas/cena_$ep.py ] && [ $n -lt 720 ]; do sleep 15; n=$((n+1)); done
  cd /mnt/attach/project-files/nessa-cidade 2>/dev/null || cd /mnt/project-files/nessa-cidade
  echo "$(date +%T) inicio $ep" >> relatorios/render.log
  ESCALA=60 PYTHONPATH=ferramentas/blender-py python3 scripts/motor_ep.py $ep --amostras 6 --fps 15 2>&1 \
    | grep --line-buffered -E "cena|ok |já existe|Error|Traceback|line [0-9]" >> relatorios/render.log
  echo "$(date +%T) fim $ep" >> relatorios/render.log
done
