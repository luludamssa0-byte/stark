"""Qualidade do VÍDEO renderizado, quadro a quadro (não por fotos soltas). Vale para qualquer canal.

Uso (da pasta nessa-cidade/; precisa só de Python 3 e ffmpeg):
  python scripts/qa_video.py --canal c2 EP01                  # cenas/cNN.mp4 de todas as cenas
  python scripts/qa_video.py --canal c2 EP01 --arquivo teste/EP01_3d_sem_voz.mp4   # um vídeo montado
Escreve <EPxx>/qa/: relatorio_video.md, qa_video.json e folhas de contato com TODOS os quadros de cada cena em
sequência (folha_cNN_k.png, 6 quadros por segundo de vídeo em cada folha densa e, nas faixas com problema, todos os
quadros). Sai com código 1 se reprova. Quem revisa (agente Qualidade) lê o relatório e TODAS as folhas, na ordem.

Reprova:
  QUADRO REPETIDO  quadros iguais ao anterior com a cena em movimento, em sequência (3+ em 1 s) ou acima de 3%
                   do vídeo (render a 15 q/s esticado). Isolado = nota, não reprova.
  CONGELA          trecho parado acima de 1,5 s sem a cena pedir.
  TRANCO           mudança entre quadros muito acima da vizinhança fora de um corte (pulo, objeto que aparece).
  ESCURO/VAZIO     quadro quase todo preto, branco ou de uma cor só.
  FPS              vídeo fora de 30 q/s ou de 1080x1920.
"""
import argparse, json, os, struct, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

PW, PH = 54, 96            # tamanho reduzido para medir diferença entre quadros
ANDANDO = 0.06             # diferença média (0..255) entre quadros vizinhos acima disso = cena em movimento
RAZAO_REP = 0.35           # quadro com diferença menor que isso x a dos vizinhos = repetido
DUP_MAX = 0.055            # quadro duplicado de verdade fica abaixo disso (medido: <= 0,051 nos clipes a 15 dobrado);
                           # acima é a virada de um movimento rápido (tampa que bate, sapato chacoalhado), que é real
PARADO = 0.02              # diferença abaixo disso = imagem parada
CONGELA_S = 1.5
TRANCO_X = 6.0             # vezes a mediana da vizinhança
TRANCO_MIN = 6.0


def sonda(arq):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                        "stream=width,height,r_frame_rate,nb_read_frames", "-of", "json", arq],
                       capture_output=True, text=True, check=True)
    s = json.loads(o.stdout)["streams"][0]
    a, b = s["r_frame_rate"].split("/")
    return int(s["width"]), int(s["height"]), float(a) / float(b), int(s["nb_read_frames"])


def quadros_cinza(arq):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", arq, "-vf", f"scale={PW}:{PH}:flags=area,format=gray",
                        "-f", "rawvideo", "-"], capture_output=True, check=True)
    n = PW * PH
    return [p.stdout[i:i + n] for i in range(0, len(p.stdout) - n + 1, n)]


def dif(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a)


def mediana(v):
    v = sorted(v)
    return v[len(v) // 2] if v else 0.0


def analisar(arq, cortes=()):
    w, h, fps, nq = sonda(arq)
    qs = quadros_cinza(arq)
    d = [dif(qs[i], qs[i - 1]) for i in range(1, len(qs))]
    prob = []
    if abs(fps - 30) > 0.01 or (w, h) != (1080, 1920):
        prob.append({"tipo": "FPS", "t": 0, "txt": f"{w}x{h} a {fps:.2f} q/s (precisa 1080x1920 a 30)"})
    mov = mediana(d)
    # QUADRO REPETIDO: quadro bem mais parecido com o anterior do que os vizinhos são entre si, com a cena andando
    # (assinatura do render a 15 q/s esticado: diferença 0, 2x, 0, 2x...). Câmera lenta dá diferença pequena mas
    # constante, e não conta. Medir por limite absoluto confundia as duas coisas.
    # Os DOIS vizinhos precisam mudar (o menor deles serve de régua): um pico isolado do codificador ao lado de um
    # quadro calmo não é repetição.
    rep = [i + 1 for i in range(1, len(d) - 1)
           if min(d[i - 1], d[i + 1]) > ANDANDO and d[i] < min(DUP_MAX, RAZAO_REP * min(d[i - 1], d[i + 1]))]
    # Travado de verdade vem em sequência (render esticado, quadro perdido em série): 3 ou mais repetidos dentro de
    # 1 s reprova. Um quadro isolado é a virada natural de um movimento rápido (tampa que bate, sapato chacoalhado,
    # palavra da legenda trocando de cor): vai para o relatório como nota, sem reprovar.
    notas = []
    for q in rep:
        vizinhos = sum(1 for r in rep if abs(r - q) <= fps)
        if vizinhos >= 3:
            prob.append({"tipo": "QUADRO REPETIDO", "t": round(q / fps, 2),
                         "txt": f"{vizinhos} quadros quase iguais ao anterior em 1 s com a cena em movimento (travado)"})
        else:
            notas.append(round(q / fps, 2))
    # CONGELA: imagem parada de verdade por 1,5 s ou mais
    corrida = []
    for i in range(1, len(qs) + 1):
        if i < len(qs) and d[i - 1] < PARADO:
            corrida.append(i)
        else:
            if corrida and (corrida[-1] - corrida[0] + 2) / fps >= CONGELA_S:
                prob.append({"tipo": "CONGELA", "t": round(corrida[0] / fps, 2),
                             "txt": f"parado {(corrida[-1] - corrida[0] + 2) / fps:.1f} s"})
            corrida = []
    for i, x in enumerate(d):
        q = i + 1
        if any(abs(q - c) <= 1 for c in cortes):
            continue
        viz = d[max(0, i - 7):i] + d[i + 1:i + 8]
        m = mediana(viz)
        if x > TRANCO_MIN and x > TRANCO_X * max(m, 0.5):
            prob.append({"tipo": "TRANCO", "t": round(q / fps, 2), "txt": f"mudança {x:.1f} contra {m:.1f} na vizinhança"})
    for i, q in enumerate(qs):
        hist = {}
        for v in q:
            hist[v // 16] = hist.get(v // 16, 0) + 1
        if max(hist.values()) > 0.97 * len(q):
            prob.append({"tipo": "ESCURO/VAZIO", "t": round(i / fps, 2), "txt": "quadro de uma cor só"})
    if len(rep) > 0.03 * max(1, len(d)):
        prob.append({"tipo": "QUADRO REPETIDO", "t": 0.0,
                     "txt": f"{len(rep)} de {len(d)} quadros repetidos ({100 * len(rep) / len(d):.0f}%): "
                            "render abaixo de 30 q/s esticado; renderize a 30 q/s de verdade"})
    # junta repetições do mesmo tipo em faixas
    faixas = []
    for p in sorted(prob, key=lambda x: (x["tipo"], x["t"])):
        if faixas and faixas[-1]["tipo"] == p["tipo"] and p["t"] - faixas[-1]["ate_s"] <= 0.35:
            faixas[-1]["ate_s"] = p["t"]; faixas[-1]["n"] += 1
        else:
            faixas.append({"tipo": p["tipo"], "de_s": p["t"], "ate_s": p["t"], "n": 1, "txt": p["txt"]})
    return {"arquivo": arq, "largura": w, "altura": h, "fps": round(fps, 3), "quadros": nq,
            "repetidos": len(rep), "repetidos_pct": round(100 * len(rep) / max(1, len(d)), 1),
            "movimento_mediano": round(mov, 2), "problemas": sorted(faixas, key=lambda x: x["de_s"]),
            "notas_repetido_isolado_s": notas}


def folhas(arq, pasta, nome, problemas, fps=30):
    """Folha densa: 6 quadros por segundo, 6x5 por folha, com o tempo escrito; e folha com TODOS os quadros de cada
    faixa com problema."""
    os.makedirs(pasta, exist_ok=True)
    for f in os.listdir(pasta):
        if f.startswith(f"folha_{nome}_") or f.startswith(f"perto_{nome}_"):
            os.remove(os.path.join(pasta, f))
    txt = "drawtext=text='%{pts\\:hms}':x=6:y=6:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", arq, "-vf", f"fps=6,scale=216:384,{txt},tile=6x5",
                    os.path.join(pasta, f"folha_{nome}_%02d.png")], check=True)
    for k, p in enumerate(problemas[:6]):
        ini = max(0.0, p["de_s"] - 0.2)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ini:.2f}", "-i", arq, "-frames:v", "1", "-vf",
                        f"scale=216:384,{txt},tile=6x3", os.path.join(pasta, f"perto_{nome}_{k + 1}.png")], check=True)
    return sorted(f for f in os.listdir(pasta) if f.startswith((f"folha_{nome}_", f"perto_{nome}_")))


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("ep"); a.add_argument("--canal"); a.add_argument("--arquivo")
    a.add_argument("--sem-folhas", action="store_true")
    a = a.parse_args()
    if a.canal:
        import canal as canais
        eps = canais.caminho(canais.resolver(a.canal), "episodios")
    else:
        eps = "episodios"
    base = os.path.join(eps, a.ep)
    qa = os.path.join(base, "qa")
    if a.arquivo:
        alvos = [(os.path.splitext(os.path.basename(a.arquivo))[0], os.path.join(base, a.arquivo))]
    else:
        cen = os.path.join(base, "cenas")
        alvos = [(f[:-4], os.path.join(cen, f)) for f in sorted(os.listdir(cen)) if f.endswith(".mp4") and f[0] == "c"]
    if not alvos:
        raise SystemExit("nenhum vídeo para checar")
    rel = {"ep": a.ep, "canal": a.canal, "videos": []}
    reprova = False
    linhas = [f"# QA do vídeo · {a.ep}" + (f" · {a.canal}" if a.canal else ""), "",
              "Medido em todos os quadros (código). Depois do código, quem revisa olha TODAS as folhas, na ordem.", ""]
    cortes = []
    if a.arquivo:  # vídeo montado: os cortes entre cenas (pela duração de cada cNN.json) não são tranco
        cen = os.path.join(base, "cenas"); acc = 0.0
        for f in sorted(x for x in os.listdir(cen) if x.endswith(".json") and x[0] == "c") if os.path.isdir(cen) else []:
            acc += json.load(open(os.path.join(cen, f), encoding="utf-8")).get("dur_s", 0)
            cortes.append(round(acc * 30))
    for nome, arq in alvos:
        r = analisar(arq, cortes)
        if not a.sem_folhas:
            r["folhas"] = folhas(arq, qa, nome, r["problemas"])
        ok = not r["problemas"]
        reprova |= not ok
        rel["videos"].append(r)
        print(f"{nome}: {r['quadros']} q · {r['fps']} q/s · repetidos {r['repetidos_pct']}% · "
              f"{'OK' if ok else str(len(r['problemas'])) + ' problema(s)'}")
        linhas.append(f"## {nome} · {'OK' if ok else 'REPROVA'}")
        linhas.append(f"{r['largura']}x{r['altura']} · {r['fps']} q/s · {r['quadros']} quadros · "
                      f"repetidos {r['repetidos']} ({r['repetidos_pct']}%)")
        for p in r["problemas"]:
            s = f"- {p['tipo']} {p['de_s']:.2f}–{p['ate_s']:.2f} s ({p['n']}x): {p['txt']}"
            print("  ", s); linhas.append(s)
        if r["notas_repetido_isolado_s"]:
            linhas.append("Nota (não reprova; confira na folha que é virada de movimento): quadro isolado quase igual ao "
                          "anterior em " + ", ".join(f"{x:.2f}" for x in r["notas_repetido_isolado_s"]) + " s")
        if r.get("folhas"):
            linhas.append("Folhas: " + ", ".join(r["folhas"]))
        linhas.append("")
    os.makedirs(qa, exist_ok=True)
    sufixo = "" if not a.arquivo else "_" + alvos[0][0]
    json.dump(rel, open(os.path.join(qa, f"qa_video{sufixo}.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(qa, f"relatorio_video{sufixo}.md"), "w").write("\n".join(linhas) + "\n")
    print("REPROVA" if reprova else "PASSA")
    sys.exit(1 if reprova else 0)
