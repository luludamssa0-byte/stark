"""Régua do roteiro em código (Nessa Cidade, régua v2 de 2026-12-15).

Confere o que dá para medir sem opinião: tamanho, tempo do gancho na voz real, muletas repetidas,
loop entre a primeira e a última fala, CTA. O julgamento de graça e lógica fica com o Enredo e a
Qualidade, pela régua escrita em agentes/regua-roteiro.md.

Uso (da pasta nessa-cidade/):
  python scripts/checar_roteiro.py episodios/EP10/roteiro.json
  python scripts/checar_roteiro.py episodios/EP0*/roteiro.json      (vários, com tabela)
  python scripts/checar_roteiro.py --json arquivo.json             (saída em JSON, para a automação)
Sai com código 0 se passou em tudo que é eliminatório, 1 se reprovou.
"""
import argparse, glob, json, os, re, sys, unicodedata

# Ritmo real medido nas vozes do ElevenLabs (Fabio, eleven_v3, com tags) de EP02 a EP09:
# 918 palavras em 438,6 s = 2,09 palavras por segundo. O EP1 (2,9) era outra voz e serve só de histórico.
PALAVRAS_POR_S = 2.1
GANCHO_MAX_PALAVRAS = 10          # ~4,8 s no máximo; meta é a regra entendida em ~3,5 s
TOTAL_MIN, TOTAL_MAX = 55, 80     # ~26 a 38 s de fala
TOTAL_TETO = 95                   # só se a referência escolhida (gestor-de-conteudo) for maior; acima disso reprova
FALAS_MAX = 10
MEDIA_PAL_FALA = 9                # content-principles: frase curta (< ~9 palavras) segura mais; o lote antigo teve 10,3
FALA_LONGA = 14                   # acima disso a fala vira plano longo na edição
# falas de reação/transição que o diagnóstico de 2026-12-15 achou em quase todos os antigos (explicam, não mostram)
REACOES = ["pararam pra ver", "foi aplaudir", "silencio total", "ninguem conseguia", "ninguem tomava",
           "todo mundo anda", "entrou em panico", "sem carne, sem", "corri pra"]
MULETAS = {
    "eu sou o caio": "apresentação falada gasta os segundos 4 a 10; nome vai na tela",
    "até que um dia": "virada de molde, repetida em todos os episódios antigos",
    "comenta aí": "CTA de molde falado no fim; pergunta vai na tela e na legenda do post",
    "a cidade inteira": "tique já apontado pelo Enredo",
    "prefeitura": "muleta de escalada (3 dos 8 episódios antigos)",
    "profissão mais rica": "tique já apontado pelo Enredo",
    "marque": "isca de engajamento que a Meta rebaixa",
}


def normal(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def palavras(s):
    return re.findall(r"[\wÀ-ÿ]+", s)


RADICAIS_VAZIOS = set("nessa cidade quem que pra para com uma esse essa isso todo toda tudo minha meu".split())


def chaves(s):
    return {normal(w)[:5] for w in palavras(s) if len(w) > 3 and normal(w) not in RADICAIS_VAZIOS}


def checar(caminho):
    r = json.load(open(caminho, encoding="utf-8"))
    falas = [f[2] for f in r["frases"]]
    tags = [f[1] for f in r["frases"]]
    total = sum(len(palavras(t)) for t in falas)
    g = falas[0]
    gw = len(palavras(g))
    res = {"id": r.get("id", os.path.basename(caminho)), "falas": len(falas), "palavras": total,
           "fala_estimada_s": round(total / PALAVRAS_POR_S, 1), "gancho_palavras": gw,
           "gancho_estimado_s": round(gw / PALAVRAS_POR_S, 1), "erros": [], "avisos": []}
    E, A = res["erros"], res["avisos"]

    if not normal(g).startswith("nessa cidade"):
        E.append("a primeira fala não abre com 'Nessa cidade,'")
    if gw > GANCHO_MAX_PALAVRAS:
        E.append(f"gancho com {gw} palavras (máx. {GANCHO_MAX_PALAVRAS}): a regra leva {res['gancho_estimado_s']} s para ser entendida")
    if total > TOTAL_TETO:
        E.append(f"{total} palavras = ~{res['fala_estimada_s']} s de fala (teto {TOTAL_TETO}; meta até {TOTAL_MAX}, ~38 s)")
    elif total > TOTAL_MAX:
        A.append(f"{total} palavras = ~{res['fala_estimada_s']} s: só vale se a referência escolhida for desse tamanho")
    elif total < TOTAL_MIN:
        A.append(f"só {total} palavras: confira se a história fecha")
    if len(falas) > FALAS_MAX:
        E.append(f"{len(falas)} falas (máx. {FALAS_MAX})")

    texto = normal(" ".join(falas))
    for m, motivo in MULETAS.items():
        if normal(m) in texto:
            E.append(f"muleta '{m}': {motivo}")

    media = total / max(len(falas), 1)
    res["media_pal_fala"] = round(media, 1)
    if media > MEDIA_PAL_FALA:
        A.append(f"média de {media:.1f} palavras por fala (meta até {MEDIA_PAL_FALA}): frase curta segura mais")
    for i, t in enumerate(falas, 1):
        if len(palavras(t)) > FALA_LONGA:
            A.append(f"fala {i} com {len(palavras(t))} palavras: vira plano longo; quebre ou corte")
    for i, t in enumerate(falas, 1):
        for rx in REACOES:
            if rx in normal(t):
                A.append(f"fala {i} é reação/transição ('{rx}'): mostre na imagem ou corte")
    if len(falas) > 2 and re.match(r"(agora|ai)\b", normal(falas[-1])):
        A.append("o desfecho abre com 'Agora'/'Aí', o mesmo jeito dos antigos")

    # conflito cedo: a 2ª fala precisa existir e caber em ~4 s
    if len(falas) > 1 and len(palavras(falas[1])) > 12:
        A.append("2ª fala longa: o conflito precisa chegar até ~8 s")

    # loop: a última fala retoma alguma palavra das duas primeiras
    if not (chaves(falas[-1]) & (chaves(falas[0]) | chaves(falas[1] if len(falas) > 1 else ""))):
        A.append("sem loop: a última fala não retoma nada das duas primeiras")

    # CTA falado no fim é proibido na v2; pergunta vai em cta_tela
    if falas[-1].strip().endswith("?"):
        E.append("a última fala é pergunta (CTA falado); o fim falado é o loop, a pergunta vai em 'cta_tela'")
    if not r.get("cta_tela"):
        A.append("falta 'cta_tela' (pergunta de opinião na tela e na legenda do post)")
    if "texto_tela" not in r:
        A.append("falta 'texto_tela' (trilha muda: o vídeo precisa se entender sem som)")
    elif len(r["texto_tela"]) != len(falas):
        E.append("'texto_tela' não tem um item por fala")
    elif r["texto_tela"][0] and normal(r["texto_tela"][0]) == normal(g):
        A.append("texto na tela do gancho repete a fala; ele deve completar a imagem")

    # tags de emoção em molde
    if tags and tags[0] == "mysterious" and tags[-1] in ("friendly", "laughs"):
        A.append("mapa de tags igual ao dos antigos (mysterious no começo, laughs/friendly no fim)")
    ganchos = r.get("ganchos_candidatos", [])
    if ganchos and len(ganchos) < 5:
        A.append(f"só {len(ganchos)} ganchos candidatos (régua pede 5)")
    if not ganchos:
        A.append("sem 'ganchos_candidatos' pontuados")
    refs = r.get("referencias")
    if refs and "[FALTA" in json.dumps(refs, ensure_ascii=False):
        A.append("referências incompletas ([FALTA] em 'referencias'): o método pede views, média do perfil e transcrição")
    if not refs:
        A.append("sem 'referencias' (gestor-de-conteudo: 3 a 5 virais do nicho + 2 a 4 de fora, com views e média do perfil)")
    res["passou"] = not E
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("arquivos", nargs="+")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    arqs = [p for x in a.arquivos for p in (sorted(glob.glob(x)) or [x])]
    rs = [checar(p) for p in arqs]
    if a.json:
        print(json.dumps(rs, ensure_ascii=False, indent=2))
    else:
        for r in rs:
            print(f"\n{r['id']}: {'PASSOU' if r['passou'] else 'REPROVOU'} | {r['falas']} falas | {r['palavras']} palavras "
                  f"(~{r['fala_estimada_s']} s) | gancho {r['gancho_palavras']} palavras (~{r['gancho_estimado_s']} s)")
            for e in r["erros"]:
                print("  ERRO  ", e)
            for w in r["avisos"]:
                print("  aviso ", w)
    sys.exit(0 if all(r["passou"] for r in rs) else 1)


if __name__ == "__main__":
    main()
