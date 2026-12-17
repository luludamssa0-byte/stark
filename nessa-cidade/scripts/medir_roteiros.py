"""Mede roteiros já narrados usando os tempos reais por palavra da voz (episodios/EPxx/audio/voz_elevenlabs.json).

Complementa o checar_roteiro.py (que estima pela contagem de palavras): aqui o tempo é o da voz de verdade.
Usado no diagnóstico de 2026-12-15 (relatorios/diagnostico-roteiros-2026-12-15.md).

Uso (da pasta nessa-cidade/):
  python scripts/medir_roteiros.py                 # EP02 a EP09, tabela em Markdown
  python scripts/medir_roteiros.py EP05 EP06       # só esses
  python scripts/medir_roteiros.py --json          # saída em JSON
"""
import argparse, glob, json, os, re, statistics as st, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import canal as canais  # noqa: E402
BASE = "episodios"  # pasta de episódios do canal (main troca por --canal)

NUMEROS = set("um uma dois duas três tres quatro cinco seis sete oito nove dez onze doze treze quatorze catorze quinze "
              "vinte trinta quarenta cinquenta sessenta setenta oitenta noventa cem cento mil".split())
TIQUES = ["eu sou o caio", "até que um dia", "comenta aí", "a cidade inteira", "a rua inteira", "prefeitura",
          "agora ", "aí ", "corri pra", "tinha "]


def limpa(w):
    return re.sub(r"[^\wÀ-ÿ-]", "", w).lower()


def medir(ep):
    base = os.path.join(BASE, ep)
    r = json.load(open(os.path.join(base, "roteiro.json"), encoding="utf-8"))
    v = json.load(open(os.path.join(base, "audio", "voz_elevenlabs.json"), encoding="utf-8"))
    ws = v["words"]
    # cada tag de emoção ([mysterious], [sighs]...) abre uma fala, na mesma ordem de r["frases"]
    tags = [i for i, w in enumerate(ws) if w["type"] == "word" and w["text"].startswith("[")]
    falas = []
    for k, (funcao, tag, texto) in enumerate(r["frases"]):
        ini = tags[k] + 1
        fim = tags[k + 1] if k + 1 < len(tags) else len(ws)
        pal = [w for w in ws[ini:fim] if w["type"] == "word"]
        falas.append({"funcao": funcao, "tag": tag, "texto": texto, "ini": pal[0]["start"], "fim": pal[-1]["end"],
                      "palavras": len(texto.split())})
    total = float(v["duracao_s"])
    npal = sum(f["palavras"] for f in falas)

    def primeiro(funcao):
        return next((f for f in falas if f["funcao"] == funcao), None)

    cenas = [json.load(open(p))["dur_s"] for p in sorted(glob.glob(os.path.join(base, "cenas", "c[0-9]*.json")))]
    texto = " ".join(f["texto"] for f in falas)
    toks = [limpa(w) for w in texto.split()]
    especificos = sum(1 for t in toks if t in NUMEROS or t.isdigit())
    nomes = len(set(re.findall(r"(?<![.!?]\s)(?<!^)\b(?:Seu |Dona |Tio |Tia )?[A-ZÁÉÍÓÚ][a-zà-ÿ]{2,}", texto)) - {"Nessa", "Eu", "Até", "Agora", "Aí", "Ele", "Ela", "Na", "No", "Minha", "Meu", "Os", "As", "O", "A", "E", "Ninguém", "Sem", "Desde", "Quando", "Hoje", "Pra", "Abri", "Esperei", "Corri", "Era", "Todo", "Chegaram"})
    cta = primeiro("cta")
    return {
        "ep": ep, "titulo": r.get("titulo", ""), "voz_s": round(total, 1), "falas": len(falas), "palavras": npal,
        "pal_por_s": round(npal / total, 2), "media_pal_fala": round(npal / len(falas), 1),
        "falas_acima_9": sum(1 for f in falas if f["palavras"] > 9),
        "gancho_fim_s": round(falas[0]["fim"], 1), "gancho_palavras": falas[0]["palavras"],
        "nome_caio_s": round(next((f["ini"] for f in falas if "Caio" in f["texto"]), -1), 1),
        "apresentacao_fim_s": round(max((f["fim"] for f in falas if f["funcao"] == "apresentacao"), default=0), 1),
        "virada_s": round(primeiro("virada")["ini"], 1) if primeiro("virada") else None,
        "virada_pct": round(100 * primeiro("virada")["ini"] / total) if primeiro("virada") else None,
        "climax_s": round(primeiro("climax")["ini"], 1) if primeiro("climax") else None,
        "climax_pct": round(100 * primeiro("climax")["ini"] / total) if primeiro("climax") else None,
        "cta_s": round(total - cta["ini"], 1) if cta else 0,
        "cena_media_s": round(st.mean(cenas), 1) if cenas else None,
        "cena_max_s": round(max(cenas), 1) if cenas else None,
        "numeros_falados": especificos, "nomes_proprios": nomes,
        "tags": [f["tag"] for f in falas],
        "tiques": [t.strip() for t in TIQUES if t in texto.lower()],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("eps", nargs="*")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--canal", help="c1..c4; sem ele, $CANAL ou c3")
    a = ap.parse_args()
    global BASE
    BASE = canais.caminho(canais.resolver(a.canal), "episodios", absoluto=False)
    eps = a.eps or sorted(p.split(os.sep)[-3] for p in glob.glob(os.path.join(BASE, "EP*", "audio", "voz_elevenlabs.json")))
    if not eps:
        print(f"nenhum episódio narrado em {BASE}/ (precisa de EPxx/audio/voz_elevenlabs.json)")
        return
    rs = [medir(e) for e in eps]
    if a.json:
        print(json.dumps(rs, ensure_ascii=False, indent=1))
        return
    cols = ["ep", "voz_s", "falas", "palavras", "pal_por_s", "media_pal_fala", "falas_acima_9", "gancho_palavras",
            "gancho_fim_s", "nome_caio_s", "apresentacao_fim_s", "virada_s", "virada_pct", "climax_pct", "cta_s",
            "cena_media_s", "cena_max_s", "numeros_falados", "nomes_proprios"]
    print("| " + " | ".join(cols) + " |")
    print("|" + "---|" * len(cols))
    for r in rs:
        print("| " + " | ".join(str(r[c]) for c in cols) + " |")
    num = [c for c in cols if c != "ep"]
    med = {c: round(st.mean(r[c] for r in rs if r[c] is not None), 1) for c in num}
    print("| média | " + " | ".join(str(med[c]) for c in num) + " |")
    print()
    tq = {}
    for r in rs:
        for t in r["tiques"]:
            tq[t] = tq.get(t, 0) + 1
    print("Tiques (em quantos episódios aparecem):", ", ".join(f"'{k}' {v}/{len(rs)}" for k, v in sorted(tq.items(), key=lambda x: -x[1])))
    pares = {}
    for r in rs:
        k = (r["tags"][0], r["tags"][-1])
        pares[k] = pares.get(k, 0) + 1
    print("Tag da 1ª e da última fala:", ", ".join(f"{a}→{b}: {n}" for (a, b), n in pares.items()))


if __name__ == "__main__":
    main()
