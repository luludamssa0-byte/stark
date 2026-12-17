"""Edição com a voz real (agente Edição). Usa os tempos por palavra que o ElevenLabs devolveu
(episodios/EPxx/audio/voz_elevenlabs.json) para:
  - ajustar a duração de cada cena à frase falada (setpts);
  - pôr a legenda karaokê exatamente no tempo de cada palavra;
  - mixar voz + trilha (abaixa quando a voz fala) + efeitos, em -14 LUFS e pico -1,5 dBTP.

Uso (da pasta nessa-cidade/):
  python3 scripts/montar_com_voz.py EP06            # sem MP3: montagem no tempo da voz, só trilha e efeitos
  python3 scripts/montar_com_voz.py EP06 --mp3 episodios/EP06/audio/voz.mp3   # com MP3: as 3 versões finais
Saída sem MP3: episodios/EPxx/cenas/EPxx_montagem_tempo_da_voz.mp4
Saída com MP3: episodios/EPxx/final/EPxx_youtube.mp4, EPxx_instagram.mp4, EPxx_tiktok.mp4
"""
import argparse, json, os, shutil, subprocess, sys

a = argparse.ArgumentParser(); a.add_argument("ep"); a.add_argument("--mp3")
a = a.parse_args()
ep = a.ep
base = os.path.join("episodios", ep)
cen, aud, fin = (os.path.join(base, x) for x in ("cenas", "audio", "final"))
rot = json.load(open(os.path.join(base, "roteiro.json")))
voz = json.load(open(os.path.join(aud, "voz_elevenlabs.json")))
frases = rot["frases"]
total = float(voz["duracao_s"])

# --- frases pelos tempos reais (cada tag de emoção abre uma frase)
words = voz["words"]
tags = [i for i, w in enumerate(words) if w["text"].startswith("[")]
if len(tags) != len(frases):
    sys.exit(f"{ep}: {len(tags)} tags na voz, {len(frases)} frases no roteiro")
inicios = [0.0] + [words[i]["start"] for i in tags[1:]]
fins = inicios[1:] + [total]
frase_words = []
for k, i in enumerate(tags):
    j = tags[k + 1] if k + 1 < len(tags) else len(words)
    frase_words.append([w for w in words[i + 1:j] if not w["text"].startswith("[")])


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                          "csv=p=0", p]).decode())


# --- cenas esticadas/encurtadas para a duração de cada frase
tmp = os.path.join(cen, "_tempo_voz"); os.makedirs(tmp, exist_ok=True)
lista = []
for n, (ini, fim) in enumerate(zip(inicios, fins), 1):
    c = os.path.join(cen, f"c{n:02d}.mp4")
    alvo = fim - ini
    fator = alvo / dur(c)
    out = os.path.join(tmp, f"t{n:02d}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", c, "-vf", f"setpts={fator:.5f}*PTS,fps=30",
                    "-t", f"{alvo:.3f}", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", out], check=True)
    lista.append((out, alvo, fator))
lst = os.path.join(tmp, "lista.txt")
open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p, _, _ in lista))


# --- legenda karaokê nos tempos reais
def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "", "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
       "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, "
       "MarginV, Encoding",
       "Style: K,Inter ExtraBold,78,&H00FFFFFF,&H00FFFFFF,&H00140F0F,&H64000000,0,0,0,0,100,100,0,0,1,8,2,2,90,90,470,1",
       "Style: W,Inter ExtraBold,34,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,3,2,0,7,40,40,200,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
if not a.mp3:
    ass.append(f"Dialogue: 0,{ts(0)},{ts(total)},W,,0,0,0,,SEM VOZ · TEMPO DA VOZ REAL")
for fw, fim_frase in zip(frase_words, fins):
    blocos, atual = [], []
    for w in fw:
        atual.append(w)
        if len(atual) >= 5 or w["text"].endswith((".", ",", "?", "!", ":")) and len(atual) >= 2:
            blocos.append(atual); atual = []
    if atual:
        blocos.append(atual)
    for bi, b in enumerate(blocos):
        fim_bloco = blocos[bi + 1][0]["start"] if bi + 1 < len(blocos) else min(fim_frase, b[-1]["end"] + 0.6)
        for j, w in enumerate(b):
            ini = w["start"]; fim = b[j + 1]["start"] if j + 1 < len(b) else fim_bloco
            txt = " ".join(("{\\c&H28DEFF&}" + x["text"] + "{\\c&HFFFFFF&}") if k == j else x["text"] for k, x in enumerate(b))
            ass.append(f"Dialogue: 1,{ts(ini)},{ts(max(fim, ini + 0.05))},K,,0,0,0,,{txt}")
ass_p = os.path.join(cen, f"{ep}_legenda_tempo_da_voz.ass")
open(ass_p, "w").write("\n".join(ass) + "\n")

# --- efeitos nos inícios das frases
fx = os.path.join(aud, "efeitos")
marcas = [("ding", 0.02)]
for i, (f, ini) in enumerate(zip(frases, inicios)):
    if i > 0:
        marcas.append(("whoosh", max(0, ini - 0.25)))
    if f[0] == "virada" and frases[i - 1][0] != "virada":
        marcas.append(("suspense", ini))
    if f[0] == "climax":
        marcas.append(("tum", ini))
    if f[0] == "cta":
        marcas.append(("pop", ini + 0.15))

cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", os.path.join(aud, "trilha.wav")]
nin = 2
if a.mp3:
    cmd += ["-i", a.mp3]; vi = nin; nin += 1
filtros = []
for k, (nome, t) in enumerate(marcas):
    cmd += ["-i", os.path.join(fx, nome + ".wav")]
    ms = int(t * 1000)
    filtros.append(f"[{nin + k}:a]adelay={ms}|{ms},volume={0.5 if a.mp3 else 0.9}[f{k}]")
fxmix = "".join(f"[f{k}]" for k in range(len(marcas)))
if a.mp3:
    filtros.append(f"[{vi}:a]aresample=48000,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,asplit=2[v1][vsc]")
    filtros.append(f"[1:a]atrim=0:{total:.2f},volume=0.35[tr]")
    filtros.append("[tr][vsc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[trd]")
    filtros.append(f"[v1][trd]{fxmix}amix=inputs={2 + len(marcas)}:normalize=0[pre]")
else:
    filtros.append(f"[1:a]atrim=0:{total:.2f},volume=0.55[tr]")
    filtros.append(f"[tr]{fxmix}amix=inputs={1 + len(marcas)}:normalize=0[pre]")
med = subprocess.run([x if x != "error" else "info" for x in cmd] + ["-filter_complex", ";".join(filtros + ["[pre]loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[a]"]),
                            "-map", "[a]", "-t", f"{total:.2f}", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
mj = json.loads(med[med.rindex("{"):med.rindex("}") + 1])
ln = ("loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:"
      "measured_thresh={input_thresh}:offset={target_offset}").format(**mj)
filtros.append(f"[pre]{ln},alimiter=limit=0.84:level=false[a]")
# no Windows o filtro do ffmpeg quer barra normal; fontes do projeto em ferramentas/fontes/ (Inter), se existirem
_fd = ":fontsdir=ferramentas/fontes" if os.path.isdir(os.path.join("ferramentas", "fontes")) else ""
filtros.append(f"[0:v]ass={ass_p.replace(os.sep, '/')}{_fd}[v]")
saida = os.path.join(fin, f"{ep}_youtube.mp4") if a.mp3 else os.path.join(cen, f"{ep}_montagem_tempo_da_voz.mp4")
os.makedirs(os.path.dirname(saida), exist_ok=True)
subprocess.run(cmd + ["-filter_complex", ";".join(filtros), "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
                      "-pix_fmt", "yuv420p", "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                      "-movflags", "+faststart", "-t", f"{total:.2f}", saida], check=True)
if a.mp3:
    for rede in ("instagram", "tiktok"):
        shutil.copyfile(saida, os.path.join(fin, f"{ep}_{rede}.mp4"))
shutil.rmtree(tmp, ignore_errors=True)
fat = [round(f, 2) for _, _, f in lista]
print(saida, f"{total:.1f} s", "fatores de tempo das cenas:", min(fat), "a", max(fat))
