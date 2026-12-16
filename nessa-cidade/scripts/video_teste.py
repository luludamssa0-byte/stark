#!/usr/bin/env python3
"""video_teste.py — vídeo TESTE de um roteiro, de qualquer canal, só com ferramentas grátis.

Serve para avaliar voz, ritmo, texto na tela e legenda ANTES de filmar ou renderizar de verdade.
No lugar de cada cena entra um quadro com a descrição do que filmar (o vídeo real vem depois).
Voz: Kokoro (grátis, offline; kit em ~/kit-livre ou $KIT_LIVRE). Conferência: Parakeet (grátis).
Não gasta crédito, não posta, não mexe no Quadro.

Uso (da raiz do projeto):
  python scripts/video_teste.py --canal c2 EP01
  python scripts/video_teste.py --canal c2 EP01 --voz dora --velocidade 1.05
Saída: <episodios do canal>/EPxx/teste/  (video_teste.mp4, narracao.wav, relatorio.md, quadros/)
"""
import argparse, json, os, re, subprocess, sys, textwrap, unicodedata

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import canal as canais  # noqa: E402

KIT = os.environ.get("KIT_LIVRE") or os.path.expanduser("~/kit-livre")
MOD = os.path.join(KIT, "modelos")
W, H, FPS = 1080, 1920, 30
VOZES = {"alex": "pm_alex", "dora": "pf_dora", "santa": "pm_santa"}


def fonte(peso, tam):
    for d in (os.path.join(canais.RAIZ, "ferramentas", "fontes"), "/usr/share/fonts/opentype/inter",
              "C:/Windows/Fonts", os.path.expanduser("~/AppData/Local/Microsoft/Windows/Fonts")):
        for n in (f"Inter-{peso}.otf", f"Inter-{peso}.ttf", "arialbd.ttf" if peso != "Regular" else "arial.ttf"):
            p = os.path.join(d, n)
            if os.path.isfile(p):
                return ImageFont.truetype(p, tam)
    return ImageFont.load_default(tam)


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.findall(r"[a-z0-9]+", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def seg(t):
    n = [float(x.replace(",", ".")) for x in re.findall(r"\d+(?:[.,]\d+)?", str(t))]
    return (n[0], n[-1]) if len(n) >= 2 else (None, None)


def falar(textos, voz, vel):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(MOD, "kokoro-v1.0.fp16.onnx"), os.path.join(MOD, "voices-v1.0.bin"))
    out = []
    for t in textos:
        a, sr = k.create(t, voice=VOZES[voz], speed=vel, lang="pt-br")
        out.append(a.astype(np.float32))
    return out, sr


def transcrever(wav):
    """Tempo por palavra com o Parakeet (grátis); usado para a legenda e para conferir a fala."""
    import sherpa_onnx
    p = os.path.join(MOD, "sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8")
    rec = sherpa_onnx.OfflineRecognizer.from_transducer(
        encoder=os.path.join(p, "encoder.int8.onnx"), decoder=os.path.join(p, "decoder.int8.onnx"),
        joiner=os.path.join(p, "joiner.int8.onnx"), tokens=os.path.join(p, "tokens.txt"),
        model_type="nemo_transducer", num_threads=max(1, os.cpu_count() or 1))
    a, sr = sf.read(wav, dtype="float32")
    if sr != 16000:
        import tempfile
        t = tempfile.mktemp(suffix=".wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-ac", "1", "-ar", "16000", t], check=True)
        a, sr = sf.read(t, dtype="float32"); os.unlink(t)
    s = rec.create_stream(); s.accept_waveform(sr, a); rec.decode_stream(s)
    pal = []
    for tok, t in zip(s.result.tokens, s.result.timestamps):
        if tok.startswith("▁") or not pal:
            pal.append({"p": tok.replace("▁", ""), "ini": float(t)})
        else:
            pal[-1]["p"] += tok
    return " ".join(x["p"] for x in pal)


def quadro(beat_cena, tela, rotulo, saida):
    im = Image.new("RGB", (W, H), (22, 27, 34))
    d = ImageDraw.Draw(im)
    for y in range(H):  # degradê discreto
        c = int(22 + 18 * y / H)
        d.line([(0, y), (W, y)], fill=(c, c + 5, c + 12))
    d.text((60, 70), rotulo, font=fonte("SemiBold", 34), fill=(150, 160, 175))
    d.text((W - 60, 70), "TESTE · NÃO POSTAR", font=fonte("Bold", 34), fill=(255, 120, 90), anchor="ra")
    # área da cena (vai ser o vídeo filmado)
    x0, y0, x1, y1 = 60, 170, W - 60, 1060
    d.rounded_rectangle([x0, y0, x1, y1], radius=36, fill=(32, 39, 50), outline=(90, 100, 118), width=4)
    d.text((W // 2, y0 + 70), "CENA PARA FILMAR", font=fonte("Bold", 40), fill=(140, 200, 255), anchor="mm")
    f = fonte("Medium", 52)
    linhas = textwrap.wrap(beat_cena, 28)
    yy = (y0 + y1) // 2 - len(linhas) * 34
    for ln in linhas:
        d.text((W // 2, yy), ln, font=f, fill=(225, 230, 238), anchor="mm"); yy += 68
    # texto na tela (o que vai por cima do vídeo de verdade)
    if tela:
        ft = fonte("ExtraBold", 74)
        ls = textwrap.wrap(tela, 20)
        yy = 1150
        for ln in ls:
            bx = d.textbbox((W // 2, yy), ln, font=ft, anchor="mt")
            d.rounded_rectangle([bx[0] - 28, bx[1] - 16, bx[2] + 28, bx[3] + 20], radius=18, fill=(255, 214, 10))
            d.text((W // 2, yy), ln, font=ft, fill=(20, 20, 20), anchor="mt"); yy += 112
    im.save(saida)


def ass_legenda(blocos, saida):
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,Inter,60,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,5,0,2,70,70,260,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    def ts(x):
        h, r = divmod(x, 3600); m, s = divmod(r, 60)
        return f"{int(h)}:{int(m):02}:{s:05.2f}"
    with open(saida, "w", encoding="utf-8") as f:
        f.write(cab)
        for a, b, t in blocos:
            f.write(f"Dialogue: 0,{ts(a)},{ts(b)},L,,0,0,0,,{t}\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ep")
    ap.add_argument("--canal")
    ap.add_argument("--voz", default="alex", choices=sorted(VOZES))
    ap.add_argument("--velocidade", type=float, default=1.0)
    a = ap.parse_args()
    c = canais.resolver(a.canal)
    base = os.path.join(canais.caminho(c, "episodios"), a.ep.upper())
    r = json.load(open(os.path.join(base, "roteiro.json"), encoding="utf-8"))
    falas = [f[2] if isinstance(f, list) else f["texto"] for f in r["frases"]]
    tela = r.get("texto_tela") or [""] * len(falas)
    cenas = [b.get("cena") or b.get("imagem") or "" for b in r.get("beats", [])] or [""] * len(falas)
    tempos = r.get("tempos") or [None] * len(falas)
    out = os.path.join(base, "teste"); os.makedirs(os.path.join(out, "quadros"), exist_ok=True)

    print("gerando voz (Kokoro, grátis)…", flush=True)
    audios, sr = falar(falas, a.voz, a.velocidade)
    pedacos, linhas, blocos, t = [], [], [], 0.25
    pedacos.append(np.zeros(int(sr * 0.25), np.float32))
    for i, (au, txt) in enumerate(zip(audios, falas)):
        dur = len(au) / sr
        ini, fim = seg(tempos[i])
        plan = (fim - ini) if ini is not None else None
        slot = max(plan or 0, dur + 0.35)
        pedacos += [au, np.zeros(int(sr * (slot - dur)), np.float32)]
        # legenda: pedaços de até 4 palavras, distribuídos pela duração da fala
        partes = []  # quebra na pontuação, depois em pedaços de até 4 palavras
        for frase in re.split(r"(?<=[.,:;!?])\s+", txt):
            ws = frase.split()
            partes += [" ".join(ws[k:k + 4]) for k in range(0, len(ws), 4)]
        total = sum(len(x) for x in partes) or 1
        tt = t
        for x in partes:  # tempo proporcional ao tamanho do pedaço
            d = dur * len(x) / total
            blocos.append((tt, tt + d, x)); tt += d
        linhas.append({"fala": i + 1, "planejado_s": plan, "voz_s": round(dur, 2), "slot_s": round(slot, 2),
                       "estourou": bool(plan and dur > plan), "inicio_s": round(t, 2)})
        quadro(cenas[i] if i < len(cenas) else "", tela[i] if i < len(tela) else "",
               f"CANAL {c['numero']} · {a.ep.upper()} · {i + 1}/{len(falas)}", os.path.join(out, "quadros", f"q{i + 1:02d}.png"))
        t += slot
    audio = np.concatenate(pedacos); audio = audio / max(1e-6, float(np.abs(audio).max())) * 0.89
    wav = os.path.join(out, "narracao.wav"); sf.write(wav, audio, sr)
    ass_legenda(blocos, os.path.join(out, "legenda.ass"))

    lista = os.path.join(out, "quadros.txt")
    with open(lista, "w") as f:
        for ln in linhas:
            f.write(f"file 'quadros/q{ln['fala']:02d}.png'\nduration {ln['slot_s'] + (0.25 if ln['fala'] == 1 else 0):.3f}\n")
        f.write(f"file 'quadros/q{linhas[-1]['fala']:02d}.png'\n")
    mp4 = os.path.join(out, "video_teste.mp4")
    print("montando vídeo…", flush=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "quadros.txt", "-i", "narracao.wav",
                    "-vf", f"fps={FPS},format=yuv420p,ass=legenda.ass", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-shortest",
                    "video_teste.mp4"], check=True, cwd=out)
    dur_total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4],
                                     capture_output=True, text=True).stdout.strip())

    print("conferindo a fala (Parakeet, grátis)…", flush=True)
    ouvido = transcrever(wav)
    esperado, achado = norm(" ".join(falas)), set(norm(ouvido))
    faltando = [w for w in esperado if w not in achado and not w.isdigit()]
    rel = [f"# Vídeo teste — {c['nome']} · {a.ep.upper()} ({r.get('titulo', '')})", "",
           f"- Arquivo: `video_teste.mp4` · {dur_total:.1f} s · {W}×{H} · voz Kokoro `{a.voz}` (grátis) · velocidade {a.velocidade}",
           f"- Duração máxima do canal: {c['regua'].get('duracao_max_s') or c['formato'].get('duracao_max_s') or '-'} s",
           "- O quadro de cada cena é só o lugar do vídeo filmado: o teste avalia voz, ritmo, texto na tela e legenda.",
           f"- Revisão: {(r.get('revisao') or {}).get('status', '-')}", "",
           "| Fala | Planejado (s) | Voz (s) | Cabe? |", "|---|---|---|---|"]
    for ln in linhas:
        rel.append(f"| {ln['fala']} | {ln['planejado_s'] if ln['planejado_s'] is not None else '-'} | {ln['voz_s']} | "
                   f"{'NÃO: a cena precisa de mais tempo' if ln['estourou'] else 'sim'} |")
    rel += ["", f"Conferência da fala (transcrição automática): {len(faltando)} palavra(s) do roteiro não reconhecida(s)"
            + (f": {', '.join(faltando[:20])}" if faltando else "."), "", "Transcrição:", "", "> " + ouvido]
    open(os.path.join(out, "relatorio.md"), "w", encoding="utf-8").write("\n".join(rel) + "\n")
    print("\n".join(rel))


if __name__ == "__main__":
    main()
