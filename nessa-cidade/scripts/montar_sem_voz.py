#!/usr/bin/env python3
"""montar_sem_voz.py — monta o episódio 3D low poly de qualquer canal, sem voz ou com a voz já gravada (agente Edição).

Junta as cenas renderizadas pelo motor 3D (scripts/motor_ep.py --canal ...: <episodios>/EPxx/cenas/cNN.mp4),
põe o texto na tela de cada fala (texto_tela do roteiro), a legenda karaokê da fala distribuída no tempo da cena
e a trilha + efeitos gerados por código (scripts/som_sintetico.py: grátis, sem licença). -14 LUFS.
Não gasta crédito, não posta, não mexe no Quadro.

Com --voz: usa a voz que a Lulu gravou (audio/voz.* + audio/tempos_voz.json, feitos por scripts/tempos_voz.py). As
cenas já têm de ter sido renderizadas no tempo da voz (o motor lê tempos_voz.json); a legenda karaokê acende cada
palavra no instante em que a voz a diz; a trilha abaixa sozinha quando a voz fala. Saída EPxx_3d_com_voz.mp4.

Uso (da pasta nessa-cidade/):
  python scripts/montar_sem_voz.py --canal c2 EP01
  python scripts/montar_sem_voz.py --canal c2 EP01 --sem-legenda --semente 3 --bpm 100
  python scripts/montar_sem_voz.py --canal c2 EP01 --voz
Saída: <episodios do canal>/EPxx/teste/EPxx_3d_sem_voz.mp4 (marcado TESTE · SEM VOZ) ou EPxx_3d_com_voz.mp4 (TESTE)
"""
import argparse, json, math, os, re, shutil, subprocess, sys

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


def dividir(pal, n):
    """Divide as palavras em n partes seguidas com a maior parte o menor possível (linhas parecidas)."""
    if n <= 1 or len(pal) <= 1:
        return [pal]
    melhor = None
    for i in range(1, len(pal)):
        resto = dividir(pal[i:], n - 1)
        partes = [pal[:i]] + resto
        maior = max(len(" ".join(x)) for x in partes)
        if melhor is None or maior < melhor[0]:
            melhor = (maior, partes)
    return melhor[1]


def blocos_legenda(pal, max_letras=28, alvo=20):
    """Quebra a fala em blocos de uma linha: cada trecho entre pontuações vira um bloco; trecho longo é dividido
    em partes de tamanho parecido (nada de "atendimento." sozinho, nem bloco que começa no fim da frase anterior)."""
    trechos, atual = [], []
    for w in pal:
        atual.append(w)
        if w.endswith((".", ",", "?", "!", ":", ";")):
            trechos.append(atual); atual = []
    if atual:
        trechos.append(atual)
    blocos = []
    for tr in trechos:
        tam = len(" ".join(tr))
        if tam <= max_letras:
            blocos.append(tr); continue
        blocos += dividir(tr, math.ceil(tam / alvo))
    # junta pedaço curto (vírgula de uma palavra) ao vizinho quando cabe numa linha
    out = []
    for b in blocos:
        if out and len(" ".join(out[-1] + b)) <= max_letras and (len(b) == 1 or len(out[-1]) == 1):
            out[-1] = out[-1] + b
        else:
            out.append(b)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ep"); ap.add_argument("--canal")
    ap.add_argument("--sem-legenda", action="store_true", help="só o texto na tela, sem a fala escrita")
    ap.add_argument("--semente", type=int, default=2); ap.add_argument("--bpm", type=float, default=104)
    ap.add_argument("--rascunho", action="store_true", help="aceita cenas abaixo de 30 q/s (só prévia, nunca para postar)")
    ap.add_argument("--voz", action="store_true", help="põe a voz gravada (audio/tempos_voz.json de scripts/tempos_voz.py)")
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
    voz = None
    if a.voz:
        tv = os.path.join(base, "audio", "tempos_voz.json")
        if not os.path.isfile(tv):
            sys.exit(f"sem {tv}\nrode antes: python scripts/tempos_voz.py --canal {c['id']} {ep} caminho/da/voz.mp3")
        voz = json.load(open(tv, encoding="utf-8"))
        errados = [f"c{i:02d} {d:.2f}s (voz {v:.2f}s)" for i, (d, v) in enumerate(zip(durs, voz["duracoes"]), 1)
                   if abs(d - v) > 1.5 / 30]
        if errados:
            sys.exit("cenas fora do tempo da voz: " + ", ".join(errados)
                     + f"\nrenderize de novo: python scripts/motor_ep.py {ep} --canal {c['id']} --refazer")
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
           f"Dialogue: 0,{ts(0)},{ts(total)},W,,0,0,0,,{'TESTE · NÃO POSTAR' if voz else 'TESTE · SEM VOZ · NÃO POSTAR'}"]
    # altura da legenda por cena: o qa_cenas escolheu a faixa que não cobre o foco (sem ele, embaixo como sempre)
    leg = {}
    qa_c = os.path.join(base, "qa", "qa_cenas.json")
    if os.path.exists(qa_c):
        leg = {c["n"]: c.get("legenda") for c in json.load(open(qa_c, encoding="utf-8")).get("cenas", [])}
    for n_cena, (fala, t_tela, ini, d) in enumerate(zip(falas, tela, inis, durs), 1):
        lg = leg.get(n_cena) or {"alinhamento": 2, "margem_v": 430}
        pos_leg = ("{\\an8}" if lg["alinhamento"] == 8 else "")
        mv = lg["margem_v"]
        if t_tela:
            # o texto entra junto com o corte (entrar 3 quadros depois cria um degrau logo após o corte)
            ass.append(f"Dialogue: 2,{ts(ini)},{ts(ini + d)},T,,0,0,0,,{esc(t_tela)}")
        if a.sem_legenda:
            continue
        pal = fala.split()
        blocos = blocos_legenda(pal)
        if voz:
            # com voz: cada palavra acende quando a voz a diz e fica até a próxima; a 1ª entra no corte, a última
            # fica até o fim da cena
            vp = voz["falas"][n_cena - 1]["palavras"]
            if len(vp) != len(pal):
                sys.exit(f"cena {n_cena}: o roteiro mudou depois da medição da voz; rode scripts/tempos_voz.py de novo")
            tempo_pal = [ini] + [w["ini"] for w in vp[1:]] + [ini + d]
        else:
            # sem voz: cada palavra ganha um tempo proporcional ao número de letras, dentro da cena
            pesos = [len(re.sub(r"\W", "", w)) + 2 for w in pal]
            passo = d / sum(pesos)
            tempo_pal = [ini]
            for p_ in pesos:
                tempo_pal.append(tempo_pal[-1] + p_ * passo)
        t = ini; k = 0
        for b in blocos:
            for j in range(len(b)):
                t1 = tempo_pal[k + 1]
                txt = " ".join(("{\\c&H28DEFF&}" + esc(x) + "{\\c&HFFFFFF&}") if q == j else esc(x) for q, x in enumerate(b))
                ass.append(f"Dialogue: 1,{ts(t)},{ts(t1)},K,,0,0,{mv},,{pos_leg}{txt}")
                t = t1; k += 1
    nome_saida = f"{ep}_3d_com_voz" if voz else f"{ep}_3d_sem_voz"
    ass_p = os.path.join(out, nome_saida + ".ass")
    open(ass_p, "w", encoding="utf-8").write("\n".join(ass) + "\n")

    # ---- trilha e efeitos gerados por código (grátis)
    aud = os.path.join(out, "audio"); os.makedirs(aud, exist_ok=True)
    trilha = os.path.join(aud, "trilha.wav")
    py = sys.executable
    subprocess.run([py, os.path.join(AQUI, "som_sintetico.py"), "trilha", "--semente", str(a.semente), "--bpm", str(a.bpm),
                    "--dur", f"{total + 1:.1f}", "-o", trilha], check=True)
    fx = os.path.join(aud, "efeitos")
    subprocess.run([py, os.path.join(AQUI, "som_sintetico.py"), "efeitos", "-o", fx + os.sep], check=True)
    marcas = ([] if voz else [("ding", 0.02)]) + [("whoosh", max(0.0, i - 0.25)) for i in inis[1:]] + [("pop", inis[-1] + 0.15)]

    lst = os.path.join(out, "_lista.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(p).replace(os.sep, '/')}'\n" for p in clips))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", trilha]
    filtros = []
    for k, (nome, t) in enumerate(marcas):
        cmd += ["-i", os.path.join(fx, nome + ".wav")]
        ms = int(t * 1000)
        filtros.append(f"[{2 + k}:a]adelay={ms}|{ms},volume=0.8[f{k}]")
    if voz:
        # voz por cima; a trilha abaixa quando ela fala (sidechain) e os efeitos ficam discretos
        cmd += ["-i", os.path.join(base, "audio", voz["audio"])]
        iv = 2 + len(marcas)
        # efeitos bem baixos e abafados (sem chiado agudo): só marcam o corte, não brigam com a voz (Lulu, 17/12)
        filtros = [f.replace("volume=0.8", "lowpass=f=2200,volume=0.10") for f in filtros]
        filtros.append(f"[{iv}:a]aresample=48000,apad,atrim=0:{total:.2f},volume=1.0,asplit=2[vz][vk]")
        # trilha macia: sem grave embolado nem agudo áspero, mais baixa, e abaixa mais quando a voz fala
        filtros.append(f"[1:a]atrim=0:{total:.2f},highpass=f=90,lowpass=f=4200,volume=0.22[tr0]")
        filtros.append("[tr0][vk]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=400[tr]")
        filtros.append("[vz][tr]" + "".join(f"[f{k}]" for k in range(len(marcas)))
                       + f"amix=inputs={2 + len(marcas)}:normalize=0[pre]")
    else:
        filtros.append(f"[1:a]atrim=0:{total:.2f},volume=0.6[tr]")
        filtros.append("[tr]" + "".join(f"[f{k}]" for k in range(len(marcas))) + f"amix=inputs={1 + len(marcas)}:normalize=0[pre]")
    filtros.append("[pre]loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false[a]")
    fd = os.path.join(canais.RAIZ, "ferramentas", "fontes")
    fd = f":fontsdir={fd.replace(os.sep, '/')}" if os.path.isdir(fd) else ""
    ass_f = ass_p.replace(os.sep, "/").replace(":", "\\:")  # caminho do Windows (C:) precisa escapar o ":" no filtro
    filtros.append(f"[0:v]ass={ass_f}{fd}[v]")
    saida = os.path.join(out, nome_saida + ".mp4")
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
