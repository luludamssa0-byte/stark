#!/usr/bin/env python3
"""montar_sem_voz.py — monta o episódio 3D low poly de qualquer canal SEM voz (agente Edição).

Junta as cenas renderizadas pelo motor 3D (scripts/motor_ep.py --canal ...: <episodios>/EPxx/cenas/cNN.mp4),
põe o texto na tela de cada fala (texto_tela do roteiro), a legenda karaokê da fala distribuída no tempo da cena
e a trilha + efeitos gerados por código (scripts/som_sintetico.py: grátis, sem licença). -14 LUFS.
Não gasta crédito, não posta, não mexe no Quadro.

Uso (da pasta nessa-cidade/):
  python scripts/montar_sem_voz.py --canal c2 EP01
  python scripts/montar_sem_voz.py --canal c2 EP01 --sem-legenda --semente 3 --bpm 100
Saída: <episodios do canal>/EPxx/teste/EPxx_3d_sem_voz.mp4 (marcado TESTE · SEM VOZ)
"""
import argparse, json, os, re, shutil, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import canal as canais  # noqa: E402

W, H = 1080, 1920


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())


def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def esc(t):
    return t.replace("{", "(").replace("}", ")").replace("\n", "\\N")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ep"); ap.add_argument("--canal")
    ap.add_argument("--sem-legenda", action="store_true", help="só o texto na tela, sem a fala escrita")
    ap.add_argument("--semente", type=int, default=2); ap.add_argument("--bpm", type=float, default=104)
    ap.add_argument("--rascunho", action="store_true", help="aceita cenas abaixo de 30 q/s (só prévia, nunca para postar)")
    a = ap.parse_args()
    c = canais.resolver(a.canal)
    ep = a.ep.upper()
    base = os.path.join(canais.caminho(c, "episodios"), ep)
    cen, out = os.path.join(base, "cenas"), os.path.join(base, "teste")
    r = json.load(open(os.path.join(base, "roteiro.json"), encoding="utf-8"))
    falas = [f[2] if isinstance(f, list) else f["texto"] for f in r["frases"]]
    tela = r.get("texto_tela") or [""] * len(falas)
    clips = [os.path.join(cen, f"c{i:02d}.mp4") for i in range(1, len(falas) + 1)]
    faltam = [p for p in clips if not os.path.isfile(p)]
    if faltam:
        sys.exit("faltam cenas renderizadas: " + ", ".join(os.path.basename(p) for p in faltam)
                 + f"\nrode antes: python scripts/motor_ep.py {ep} --canal {c['id']}")
    rasc = []
    for p in clips:
        j = p[:-4] + ".json"
        info = json.load(open(j, encoding="utf-8")) if os.path.isfile(j) else {}
        if info.get("fps_render", 30) < 30:
            rasc.append(os.path.basename(p))
    if rasc and not a.rascunho:
        sys.exit("cenas renderizadas abaixo de 30 q/s (quadro repetido = vídeo travado): " + ", ".join(rasc)
                 + f"\nrefaça: python scripts/motor_ep.py {ep} --canal {c['id']} --refazer (ou --rascunho para uma prévia)")
    os.makedirs(out, exist_ok=True)
    durs = [dur(p) for p in clips]
    inis = [sum(durs[:i]) for i in range(len(durs))]
    total = sum(durs)

    # ---- legenda (ASS): texto na tela em cima, fala karaokê embaixo, selo de teste
    ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
           "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, "
           "MarginV, Encoding",
           "Style: K,Inter ExtraBold,72,&H00FFFFFF,&H00FFFFFF,&H00140F0F,&H64000000,0,0,0,0,100,100,0,0,1,8,2,2,90,90,430,1",
           "Style: T,Inter ExtraBold,70,&H00141414,&H00141414,&H000AD6FF,&H00000000,0,0,0,0,100,100,0,0,3,18,0,8,80,80,260,1",
           "Style: W,Inter ExtraBold,30,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,3,2,0,7,40,40,120,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
           f"Dialogue: 0,{ts(0)},{ts(total)},W,,0,0,0,,TESTE · SEM VOZ · NÃO POSTAR"]
    for fala, t_tela, ini, d in zip(falas, tela, inis, durs):
        if t_tela:
            ass.append(f"Dialogue: 2,{ts(ini + 0.1)},{ts(ini + d - 0.05)},T,,0,0,0,,{esc(t_tela)}")
        if a.sem_legenda:
            continue
        pal = fala.split()
        blocos, atual = [], []
        for w in pal:
            atual.append(w)
            if len(atual) >= 4 or (w.endswith((".", ",", "?", "!", ":")) and len(atual) >= 2):
                blocos.append(atual); atual = []
        if atual:
            blocos.append(atual)
        # sem voz: cada palavra ganha um tempo proporcional ao número de letras, dentro da cena
        pesos = [len(re.sub(r"\W", "", w)) + 2 for w in pal]
        passo = (d - 0.3) / sum(pesos)
        t = ini + 0.15; k = 0
        for b in blocos:
            for j in range(len(b)):
                t1 = t + pesos[k] * passo
                txt = " ".join(("{\\c&H28DEFF&}" + esc(x) + "{\\c&HFFFFFF&}") if q == j else esc(x) for q, x in enumerate(b))
                ass.append(f"Dialogue: 1,{ts(t)},{ts(t1)},K,,0,0,0,,{txt}")
                t = t1; k += 1
    ass_p = os.path.join(out, f"{ep}_3d_sem_voz.ass")
    open(ass_p, "w", encoding="utf-8").write("\n".join(ass) + "\n")

    # ---- trilha e efeitos gerados por código (grátis)
    aud = os.path.join(out, "audio"); os.makedirs(aud, exist_ok=True)
    trilha = os.path.join(aud, "trilha.wav")
    py = sys.executable
    subprocess.run([py, os.path.join(AQUI, "som_sintetico.py"), "trilha", "--semente", str(a.semente), "--bpm", str(a.bpm),
                    "--dur", f"{total + 1:.1f}", "-o", trilha], check=True)
    fx = os.path.join(aud, "efeitos")
    subprocess.run([py, os.path.join(AQUI, "som_sintetico.py"), "efeitos", "-o", fx + os.sep], check=True)
    marcas = [("ding", 0.02)] + [("whoosh", max(0.0, i - 0.25)) for i in inis[1:]] + [("pop", inis[-1] + 0.15)]

    lst = os.path.join(out, "_lista.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(p).replace(os.sep, '/')}'\n" for p in clips))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", trilha]
    filtros = []
    for k, (nome, t) in enumerate(marcas):
        cmd += ["-i", os.path.join(fx, nome + ".wav")]
        ms = int(t * 1000)
        filtros.append(f"[{2 + k}:a]adelay={ms}|{ms},volume=0.8[f{k}]")
    filtros.append(f"[1:a]atrim=0:{total:.2f},volume=0.6[tr]")
    filtros.append("[tr]" + "".join(f"[f{k}]" for k in range(len(marcas))) + f"amix=inputs={1 + len(marcas)}:normalize=0[pre]")
    filtros.append("[pre]loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false[a]")
    fd = os.path.join(canais.RAIZ, "ferramentas", "fontes")
    fd = f":fontsdir={fd.replace(os.sep, '/')}" if os.path.isdir(fd) else ""
    ass_f = ass_p.replace(os.sep, "/").replace(":", "\\:")  # caminho do Windows (C:) precisa escapar o ":" no filtro
    filtros.append(f"[0:v]ass={ass_f}{fd}[v]")
    saida = os.path.join(out, f"{ep}_3d_sem_voz.mp4")
    subprocess.run(cmd + ["-filter_complex", ";".join(filtros), "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
                          "-pix_fmt", "yuv420p", "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                          "-movflags", "+faststart", "-t", f"{total:.2f}", saida], check=True)
    os.remove(lst)
    print(saida, f"{total:.1f} s", "cenas:", " ".join(f"{d:.1f}" for d in durs))
    # qualidade quadro a quadro do vídeo montado (os cortes entre cenas não contam como tranco)
    q = subprocess.run([sys.executable, os.path.join(AQUI, "qa_video.py"), "--canal", c["id"], ep, "--arquivo",
                        os.path.relpath(saida, base)], capture_output=True, text=True)
    print(q.stdout.strip().splitlines()[-1] if q.stdout.strip() else q.stderr.strip()[-300:],
          "· relatório em", os.path.join(base, "qa"))


if __name__ == "__main__":
    main()
