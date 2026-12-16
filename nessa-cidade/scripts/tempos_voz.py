#!/usr/bin/env python3
"""tempos_voz.py — mede a voz gravada de um episódio e grava o tempo de cada fala e de cada palavra (qualquer canal).

A voz vem pronta (a Lulu gera na conta dela). Este script NÃO gera voz e NÃO gasta crédito: só transcreve de graça e
offline (kit grátis: ~/kit-livre/transcrever.py, Parakeet) e alinha a transcrição às falas do roteiro.

Uso (da pasta nessa-cidade/):
  python scripts/tempos_voz.py --canal c2 EP01 caminho/da/voz.mp3
  python scripts/tempos_voz.py --canal c2 EP01 voz.mp3 --palavras palavras.json   # transcrição já feita
Saída:
  <episodios>/EPxx/audio/voz.mp3 (cópia) e audio/tempos_voz.json:
    falas[n]: ini/fim da fala e as palavras DO ROTEIRO com o tempo em que a voz as diz (para a legenda karaokê);
    cortes: onde cada cena começa no vídeo (um pouco antes da fala, em quadro inteiro de 30 q/s), e "fim".
As cenas leem tempos_voz.json (motor_ep.tempos_da_voz) e passam a durar o tempo da fala; o montar_sem_voz.py --voz
põe a voz por baixo. Palavra que a transcrição não reconheceu ganha tempo interpolado (e fica marcada "estimada").
"""
import argparse, difflib, json, os, re, shutil, subprocess, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import canal as canais  # noqa: E402

FPS = 30
ANTES = 0.10     # a cena começa 0,1 s antes da fala (o olho chega antes do ouvido)
CAUDA = 0.80     # depois da última palavra, a última cena segue mais um pouco


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(ch for ch in w if unicodedata.category(ch) != "Mn"))


def fichas(palavras):
    """Quebra no hífen ("veda-porta" -> veda, porta) e devolve [(ficha, índice da palavra)]."""
    out = []
    for i, w in enumerate(palavras):
        for p in re.split(r"[-–]", w):
            if norm(p):
                out.append((norm(p), i))
    return out


def quadro(t):
    return round(t * FPS) / FPS


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ep"); ap.add_argument("audio"); ap.add_argument("--canal")
    ap.add_argument("--palavras", help="json do transcrever.py (pula a transcrição)")
    a = ap.parse_args()
    c = canais.resolver(a.canal)
    ep = a.ep.upper()
    base = os.path.join(canais.caminho(c, "episodios"), ep)
    r = json.load(open(os.path.join(base, "roteiro.json"), encoding="utf-8"))
    falas = [f[2] if isinstance(f, list) else f["texto"] for f in r["frases"]]

    aud = os.path.join(base, "audio"); os.makedirs(aud, exist_ok=True)
    ext = os.path.splitext(a.audio)[1].lower() or ".mp3"
    voz = os.path.join(aud, "voz" + ext)
    if os.path.abspath(a.audio) != os.path.abspath(voz):
        shutil.copyfile(a.audio, voz)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                         voz]).decode())
    if a.palavras:
        trans = json.load(open(a.palavras, encoding="utf-8"))
    else:
        kit = os.path.join(os.environ.get("KIT_LIVRE") or os.path.expanduser("~/kit-livre"), "transcrever.py")
        tmp = os.path.join(aud, "_palavras.json")
        subprocess.run([sys.executable, kit, voz, "--json", tmp], check=True, stdout=subprocess.DEVNULL)
        trans = json.load(open(tmp, encoding="utf-8")); os.remove(tmp)

    # roteiro (palavra a palavra, com a fala de cada uma) x transcrição
    rot = [(w, n) for n, f in enumerate(falas) for w in f.split()]
    fr = fichas([w for w, _ in rot])
    # transcrição em fichas com tempo próprio: "pronto-atendimento" vira pronto + atendimento, o tempo dividido pelas letras
    ft = []
    for p in trans:
        partes = [norm(x) for x in re.split(r"[-–]", p["palavra"]) if norm(x)]
        soma = sum(len(x) for x in partes) or 1; t = p["ini"]
        for x in partes:
            t1 = t + (p["fim"] - p["ini"]) * len(x) / soma
            ft.append((x, t, t1)); t = t1
    tf = {}      # índice da ficha do roteiro -> (ini, fim)
    sm = difflib.SequenceMatcher(a=[x for x, _ in fr], b=[x for x, _, _ in ft], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                tf[i1 + k] = ft[j1 + k][1:]
        elif op == "replace":   # "veda" x "vé da": o trecho da voz é dividido entre as fichas do roteiro pelas letras
            t0, t1 = ft[j1][1], ft[j2 - 1][2]
            soma = sum(len(fr[k][0]) for k in range(i1, i2)); t = t0
            for k in range(i1, i2):
                d = (t1 - t0) * len(fr[k][0]) / soma
                tf[k] = (t, t + d); t += d
    tempo = {}   # índice da palavra do roteiro -> (ini, fim)
    for k, (x, ir) in enumerate(fr):
        if k in tf:
            i0, f0 = tempo.get(ir, tf[k])
            tempo[ir] = (round(min(i0, tf[k][0]), 2), round(max(f0, tf[k][1]), 2))
    achadas = len(tempo)
    # palavras sem par: tempo interpolado entre as vizinhas que têm
    conhecidos = sorted(tempo)
    pal = []
    for i, (w, n) in enumerate(rot):
        if i in tempo:
            pal.append({"palavra": w, "fala": n, "ini": tempo[i][0], "fim": tempo[i][1]}); continue
        antes = max([k for k in conhecidos if k < i], default=None)
        depois = min([k for k in conhecidos if k > i], default=None)
        t0 = tempo[antes][1] if antes is not None else 0.0
        t1 = tempo[depois][0] if depois is not None else dur
        na = (antes if antes is not None else -1); nd = (depois if depois is not None else len(rot))
        passo = (t1 - t0) / (nd - na)
        pal.append({"palavra": w, "fala": n, "ini": round(t0 + passo * (i - na - 1), 2),
                    "fim": round(t0 + passo * (i - na), 2), "estimada": True})

    saida_falas, cortes = [], [0.0]
    for n, f in enumerate(falas):
        ws = [p for p in pal if p["fala"] == n]
        ini, fim = ws[0]["ini"], ws[-1]["fim"]
        saida_falas.append({"n": n + 1, "texto": f, "ini": ini, "fim": fim,
                            "palavras": [{k: v for k, v in p.items() if k != "fala"} for p in ws]})
        if n:
            cortes.append(max(quadro(ini - ANTES), quadro(saida_falas[n - 1]["fim"])))
    fim = quadro(max(dur, saida_falas[-1]["fim"]) + CAUDA)
    dados = {"audio": os.path.basename(voz), "dur_audio": round(dur, 3), "fps": FPS, "cortes": cortes, "fim": fim,
             "duracoes": [round(b - a, 6) for a, b in zip(cortes, cortes[1:] + [fim])],
             "palavras_reconhecidas": f"{achadas}/{len(rot)}", "falas": saida_falas,
             "nota": "medido da voz gravada pela Lulu; transcrição grátis (kit-livre). Não gasta crédito."}
    out = os.path.join(aud, "tempos_voz.json")
    json.dump(dados, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(out)
    print("palavras do roteiro achadas na voz:", dados["palavras_reconhecidas"])
    for f, a0, d in zip(saida_falas, cortes, dados["duracoes"]):
        print(f"  cena {f['n']}: corte {a0:6.2f} s  dura {d:5.2f} s  fala {f['ini']:6.2f}–{f['fim']:6.2f}  {f['texto'][:50]}")
    print(f"  fim do vídeo {fim:.2f} s (voz {dur:.2f} s)")


if __name__ == "__main__":
    main()
