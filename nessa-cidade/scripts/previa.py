"""Prévia sem voz de um episódio: junta as cenas, põe legenda karaokê no tempo estimado, trilha e efeitos feitos em
código. Serve para a Lulu ver o episódio enquanto o MP3 do ElevenLabs não chega. NÃO é o Resultado: quando a voz
chegar, a Edição refaz o tempo de cada cena e da legenda pela fala real e exporta as 3 versões finais.

Uso (da pasta nessa-cidade/): python3 scripts/previa.py EP02
Saída: episodios/EPxx/cenas/EPxx_previa_sem_voz.mp4 e EPxx_previa_legenda.ass
"""
import json, os, re, subprocess, sys

ep = sys.argv[1]
base = os.path.join("episodios", ep)
cen = os.path.join(base, "cenas")
aud = os.path.join(base, "audio")
rot = json.load(open(os.path.join(base, "roteiro.json")))
frases = rot["frases"]
n = int(ep[2:])

clips = []
for i in range(1, len(frases) + 1):
    p = os.path.join(cen, f"c{i:02d}.mp4")
    if not os.path.exists(p):
        sys.exit(f"falta {p}")
    clips.append(p)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                          "csv=p=0", p]).decode())


durs = [dur(c) for c in clips]
total = sum(durs)

# --- legenda karaokê (uma linha de evento por palavra ativa)
def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
       "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, "
       "MarginV, Encoding",
       "Style: K,Inter ExtraBold,78,&H00FFFFFF,&H00FFFFFF,&H00140F0F,&H64000000,0,0,0,0,100,100,0,0,1,8,2,2,90,90,470,1",
       "Style: W,Inter ExtraBold,34,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,3,2,0,7,40,40,200,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
ass.append(f"Dialogue: 0,{ts(0)},{ts(total)},W,,0,0,0,,PRÉVIA SEM VOZ")
t0 = 0.0
for (tempo, tag, texto), d in zip(frases, durs):
    palavras = texto.split()
    blocos, atual = [], []
    for w in palavras:
        atual.append(w)
        if len(atual) >= 5 or w.endswith((".", ",", "?", "!", ":")) and len(atual) >= 2:
            blocos.append(atual); atual = []
    if atual:
        blocos.append(atual)
    fala = max(0.5, d - 0.35)
    pesos = [len(w) + 2 for w in palavras]
    por = fala / sum(pesos)
    t = t0 + 0.05
    idx = 0
    for b in blocos:
        for j in range(len(b)):
            ini = t; fim = t + pesos[idx] * por
            txt = " ".join(("{\\c&H28DEFF&}" + w + "{\\c&HFFFFFF&}") if k == j else w for k, w in enumerate(b))
            ass.append(f"Dialogue: 1,{ts(ini)},{ts(fim)},K,,0,0,0,,{txt}")
            t = fim; idx += 1
    t0 += d
ass_p = os.path.join(cen, f"{ep}_previa_legenda.ass")
open(ass_p, "w").write("\n".join(ass) + "\n")

# --- trilha e efeitos (gerados em código)
os.makedirs(aud, exist_ok=True)
tr = os.path.join(aud, "trilha.wav")
if not os.path.exists(tr):
    subprocess.run([sys.executable, "scripts/som_sintetico.py", "trilha", "--semente", str(n), "--bpm", str(96 + (n * 7) % 30),
                    "--tom", str((n * 5) % 12 - 5), "--dur", str(round(total + 1, 1)), "-o", tr], check=True)
fx = os.path.join(aud, "efeitos")
if not os.path.exists(os.path.join(fx, "whoosh.wav")):
    subprocess.run([sys.executable, "scripts/som_sintetico.py", "efeitos", "-o", fx], check=True, capture_output=True)
marcas = []
t0 = 0.0
for i, ((tempo, tag, texto), d) in enumerate(zip(frases, durs)):
    if i == 0:
        marcas.append(("ding", 0.05))
    else:
        marcas.append(("whoosh", max(0, t0 - 0.25)))
    if tempo == "virada" and frases[i - 1][0] != "virada":
        marcas.append(("suspense", t0))
    if tempo == "climax":
        marcas.append(("tum", t0))
    if tempo == "desfecho" and frases[i - 1][0] != "desfecho":
        marcas.append(("risada_corneta", t0 + 0.6))
    if tempo == "cta":
        marcas.append(("pop", t0 + 0.2))
    t0 += d

lista = os.path.join(cen, "_lista.txt")
open(lista, "w").write("".join(f"file '{os.path.abspath(c)}'\n" for c in clips))
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-i", tr]
filtros = ["[1:a]volume=0.55,atrim=0:%.2f[tr]" % total]
mix = ["[tr]"]
for k, (nome, t) in enumerate(marcas):
    cmd += ["-i", os.path.join(fx, nome + ".wav")]
    ms = int(t * 1000)
    filtros.append(f"[{k + 2}:a]adelay={ms}|{ms},volume=0.9[f{k}]")
    mix.append(f"[f{k}]")
# loudnorm em duas passadas (medir, depois aplicar em modo linear) para chegar em -14 LUFS e pico -1,5 dBTP
pre = cmd + ["-filter_complex", ";".join(filtros + ["".join(mix) + f"amix=inputs={len(mix)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[a]"]),
             "-map", "[a]", "-t", "%.2f" % total, "-f", "null", "-"]
pre = [x if x != "error" else "info" for x in pre]
med = subprocess.run(pre, capture_output=True, text=True).stderr
mj = json.loads(med[med.rindex("{"):med.rindex("}") + 1])
ln = ("loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:"
      "measured_thresh={input_thresh}:offset={target_offset}").format(**mj)
filtros.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0,{ln},alimiter=limit=0.84:level=false[a]")
# no Windows o filtro do ffmpeg quer barra normal; fontes do projeto em ferramentas/fontes/ (Inter), se existirem
_fd = ":fontsdir=ferramentas/fontes" if os.path.isdir(os.path.join("ferramentas", "fontes")) else ""
filtros.append(f"[0:v]ass={ass_p.replace(os.sep, '/')}{_fd}[v]")
saida = os.path.join(cen, f"{ep}_previa_sem_voz.mp4")
cmd += ["-filter_complex", ";".join(filtros), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", "%.2f" % total, saida]
subprocess.run(cmd, check=True)
os.remove(lista)
print(saida, "%.1f s" % total, len(marcas), "efeitos")
