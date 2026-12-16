#!/usr/bin/env python3
"""Voz do narrador do Nessa Cidade, grátis e offline (Kokoro fp32 + limpeza de estúdio no FFmpeg).

Uso, a partir da pasta nessa-cidade/:
  PYTHONPATH=ferramentas/voz/py python3 scripts/voz_nessa.py roteiro.txt -o voz.mp3 [--voz mistura|alex]

roteiro.txt: uma frase por linha, no formato   texto | velocidade | pausa_depois_em_s
  ex.: Nessa cidade, | 0.92 | 0.18
Velocidade e pausa são opcionais (padrão 1.0 e 0.25). Mais lento = mais misterioso.
Saída 48 kHz, −16 LUFS, pausas em silêncio total. No mix final, a Edição leva o vídeo a −14 LUFS.
"""
import argparse, os, subprocess, tempfile
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ferramentas", "voz", "modelos")
LIMPEZA = ("aresample=48000:resampler=soxr,highpass=f=75,afftdn=nr=8:nf=-50,"
           "equalizer=f=220:t=o:w=1.2:g=-2,equalizer=f=3200:t=o:w=1:g=2,equalizer=f=9000:t=h:w=2000:g=1.5,"
           "deesser=i=0.4,acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2,"
           "agate=threshold=0.006:ratio=3:attack=2:release=150,loudnorm=I=-16:TP=-1.5:LRA=7")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("roteiro"); ap.add_argument("-o", "--saida", default="voz.mp3")
    ap.add_argument("--voz", default="mistura", choices=["mistura", "alex"])
    a = ap.parse_args()
    k = Kokoro(os.path.join(BASE, "kokoro-v1.0.onnx"), os.path.join(BASE, "voices-v1.0.bin"))
    estilo = "pm_alex" if a.voz == "alex" else 0.5 * k.get_voice_style("pm_alex") + 0.5 * k.get_voice_style("pm_santa")
    partes = [np.zeros(3600, np.float32)]
    for linha in open(a.roteiro, encoding="utf-8"):
        if not linha.strip():
            continue
        c = [x.strip() for x in linha.split("|")]
        vel = float(c[1]) if len(c) > 1 and c[1] else 1.0
        pausa = float(c[2]) if len(c) > 2 and c[2] else 0.25
        au, sr = k.create(c[0], voice=estilo, speed=vel, lang="pt-br")
        i = np.where(np.abs(au) > 0.01)[0]
        au = au[max(0, i[0] - 240): i[-1] + 480] if len(i) else au
        partes += [au.astype(np.float32), np.zeros(int(24000 * pausa), np.float32)]
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as t:
        sf.write(t.name, np.concatenate(partes), 24000)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", t.name, "-af", LIMPEZA, "-ar", "48000", a.saida], check=True)
    os.unlink(t.name)
    print(a.saida)

if __name__ == "__main__":
    main()
