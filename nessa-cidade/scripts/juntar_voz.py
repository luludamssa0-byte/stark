"""Acha os MP3 da voz enviados no chat (uploads/hearth, nomes sem extensão) ou soltos em episodios/EPxx/audio/,
descobre o episódio de cada um pela duração (cada take tem duração única) e exporta as versões finais.
Uso (da pasta nessa-cidade/): python3 scripts/juntar_voz.py"""
import glob, json, os, shutil, subprocess, sys
def dur(p):
    try: return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]).decode())
    except Exception: return None
alvos = {json.load(open(f))["episodio"]: float(json.load(open(f))["duracao_s"]) for f in glob.glob("episodios/EP*/audio/voz_elevenlabs.json")}
cands = glob.glob("/mnt/project-files/uploads/hearth/*") + glob.glob("episodios/EP*/audio/*.mp3")
achou = {}
for c in cands:
    d = dur(c)
    if not d: continue
    for ep, t in alvos.items():
        if abs(d - t) < 0.35: achou[ep] = c
for ep in sorted(alvos):
    if ep not in achou: print(ep, "sem MP3 ainda"); continue
    dest = f"episodios/{ep}/audio/voz.mp3"
    if os.path.abspath(achou[ep]) != os.path.abspath(dest): shutil.copyfile(achou[ep], dest)
    subprocess.run([sys.executable, "scripts/montar_com_voz.py", ep, "--mp3", dest], check=True)
