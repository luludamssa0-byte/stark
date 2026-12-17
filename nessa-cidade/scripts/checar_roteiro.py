"""Régua do roteiro em código, por canal (régua em canais/<slug>/canal.json → "regua").

Confere o que dá para medir sem opinião: tamanho, tempo do gancho, muletas, loop, CTA e, quando o
canal pede, fatos com fonte (Canal 1) e continuidade com a bíblia da série (Canal 4). Item da régua
null/false/vazio = não se aplica a esse canal (ou ainda [FALTA]). O julgamento de graça e lógica fica
com o Enredo e a Qualidade.

Canal: campo "canal" do roteiro.json, senão --canal, senão $CANAL, senão c3.
Uso (da raiz do projeto):
  python scripts/checar_roteiro.py episodios/EP10/roteiro.json
  python scripts/checar_roteiro.py --canal c1 canais/canal-1-biografias/episodios/EP01/roteiro.json
  python scripts/checar_roteiro.py --json arquivo.json             (saída em JSON, para a automação)
Sai com código 0 se passou em tudo que é eliminatório, 1 se reprovou.
"""
import argparse, glob, json, os, re, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import canal as canais  # noqa: E402


def normal(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def palavras(s):
    return re.findall(r"[\wÀ-ÿ]+", s)


RADICAIS_VAZIOS = set("nessa cidade quem que pra para com uma esse essa isso todo toda tudo minha meu".split())


def chaves(s):
    return {normal(w)[:5] for w in palavras(s) if len(w) > 3 and normal(w) not in RADICAIS_VAZIOS}


def frase(f):
    """Aceita [bloco, tag, texto], [bloco, texto] ou {"bloco", "tag", "texto"}."""
    if isinstance(f, dict):
        return f.get("bloco", ""), f.get("tag", ""), f["texto"]
    if len(f) == 2:
        return f[0], "", f[1]
    return f[0], f[1], f[2]


def checa_fatos(r, R, falas, E):
    fatos = r.get("fatos")
    if fatos is None:
        E.append("o canal exige 'fatos' (cada número ou fato do roteiro com 'fonte' lida; sem nenhum, escreva \"fatos\": [])")
        return
    texto = normal(" ".join(falas))
    for i, f in enumerate(fatos, 1):
        f = f if isinstance(f, dict) else {"texto": str(f)}
        if str(f.get("uso", "")).startswith("fora do roteiro"):  # registro guardado, não aparece na fala nem na tela
            continue
        fonte = (f.get("fonte") or "").strip()
        txt = f.get("texto", "?")
        if not fonte or "[FALTA" in fonte:
            E.append(f"fato {i} sem fonte: '{txt[:60]}' (canal exige fato com fonte, nada inventado)")
        if R.get("fatos_exigem_ano"):
            ano = str(f.get("ano") or "").strip()
            if not ano:
                E.append(f"fato {i} sem 'ano': '{txt[:60]}'")
            elif ano not in texto:
                E.append(f"fato {i}: o ano {ano} não é dito na fala (o canal pede o ano falado junto do dado)")


def fim_seg(t):
    """'42–50 s' → 50.0"""
    n = re.findall(r"\d+(?:[.,]\d+)?", str(t))
    return float(n[-1].replace(",", ".")) if n else None


def checa_continuidade(r, c, E):
    cont = r.get("continuidade")
    p = canais.caminho(c, "serie")
    if not cont:
        E.append("o canal exige 'continuidade' (personagens, níveis e poderes usados no episódio)")
        return
    if not p or not os.path.isfile(p):
        E.append("o canal exige continuidade, mas a bíblia da série (caminhos.serie) não existe")
        return
    serie = json.load(open(p, encoding="utf-8")).get("personagens", {})
    novos = cont.get("novos_poderes", {})
    for nome in cont.get("personagens", []):
        if nome not in serie:
            E.append(f"personagem '{nome}' não está na bíblia da série (serie.json); se é novo, entra lá antes")
    for nome, nivel in cont.get("niveis", {}).items():
        antes = serie.get(nome, {}).get("nivel")
        if isinstance(antes, (int, float)) and isinstance(nivel, (int, float)) and nivel < antes:
            E.append(f"'{nome}' aparece no nível {nivel}, mas a série já está no {antes}: progressão não volta")
    for nome, poderes in cont.get("poderes", {}).items():
        tem = set(serie.get(nome, {}).get("poderes", [])) | set(novos.get(nome, []))
        for pw in poderes:
            if pw not in tem:
                E.append(f"'{nome}' usa o poder '{pw}', que não está na série nem em 'novos_poderes'")


def checar(caminho, canal_pedido=None):
    r = json.load(open(caminho, encoding="utf-8"))
    c = canais.resolver(r.get("canal") or canal_pedido)
    R = c["regua"]
    fr = [frase(f) for f in r["frases"]]
    falas = [f[2] for f in fr]
    tags = [f[1] for f in fr]
    pps = R.get("palavras_por_s")
    total = sum(len(palavras(t)) for t in falas)
    g = falas[0]
    gw = len(palavras(g))
    seg = (lambda n: round(n / pps, 1)) if pps else (lambda n: None)
    res = {"id": r.get("id", os.path.basename(caminho)), "canal": c["id"], "falas": len(falas), "palavras": total,
           "fala_estimada_s": seg(total), "gancho_palavras": gw, "gancho_estimado_s": seg(gw), "erros": [], "avisos": []}
    E, A = res["erros"], res["avisos"]
    if not pps and not R.get("duracao_max_s"):
        A.append(f"canal {c['id']} sem 'palavras_por_s' na régua: segundos não estimados ([FALTA] em canal.json)")

    ab = R.get("abertura")
    if ab and not normal(g).startswith(normal(ab)):
        E.append(f"a primeira fala não abre com '{ab},'")
    gmax = R.get("gancho_max_palavras")
    if gmax and gw > gmax:
        E.append(f"gancho com {gw} palavras (máx. {gmax}): a regra leva {res['gancho_estimado_s']} s para ser entendida")
    tmin, tmax, teto = R.get("total_min"), R.get("total_max"), R.get("total_teto")
    if teto and total > teto:
        meta = f", ~{round(tmax / pps)} s" if (tmax and pps) else ""
        E.append(f"{total} palavras = ~{res['fala_estimada_s']} s de fala (teto {teto}; meta até {tmax}{meta})")
    elif tmax and total > tmax:
        A.append(f"{total} palavras = ~{res['fala_estimada_s']} s: só vale se a referência escolhida for desse tamanho")
    elif tmin and total < tmin:
        A.append(f"só {total} palavras: confira se a história fecha")
    fmax = R.get("falas_max")
    if fmax and len(falas) > fmax:
        E.append(f"{len(falas)} falas (máx. {fmax})")

    texto = normal(" ".join(falas))
    for m, motivo in (R.get("muletas") or {}).items():
        if normal(m) in texto:
            E.append(f"muleta '{m}': {motivo}")

    media = total / max(len(falas), 1)
    res["media_pal_fala"] = round(media, 1)
    mmax = R.get("media_pal_fala")
    if mmax and media > mmax:
        A.append(f"média de {media:.1f} palavras por fala (meta até {mmax}): frase curta segura mais")
    flonga = R.get("fala_longa")
    if flonga:
        for i, t in enumerate(falas, 1):
            if len(palavras(t)) > flonga:
                A.append(f"fala {i} com {len(palavras(t))} palavras: vira plano longo; quebre ou corte")
    for i, t in enumerate(falas, 1):
        for rx in R.get("reacoes") or []:
            if rx in normal(t):
                A.append(f"fala {i} é reação/transição ('{rx}'): mostre na imagem ou corte")
    # nome que não pode aparecer na fala nem no texto de tela (ex.: c2 fala da cidade só de modo indireto)
    tela_txt = [t for t in (r.get("texto_tela") or []) if t]
    for nome in R.get("nomes_proibidos") or []:
        for onde, lista in (("fala", falas), ("texto de tela", tela_txt)):
            for i, t in enumerate(lista, 1):
                if re.search(r"\b" + re.escape(normal(nome)) + r"\b", normal(t)):
                    E.append(f"{onde} {i} cita '{nome}' pelo nome: {R.get('nomes_proibidos_motivo', 'proibido no canal')}")
    proib = R.get("desfecho_proibido_inicio") or []
    if proib and len(falas) > 2 and re.match(r"(" + "|".join(map(re.escape, proib)) + r")\b", normal(falas[-1])):
        A.append("o desfecho abre com 'Agora'/'Aí', o mesmo jeito dos antigos")

    smax = R.get("segunda_fala_max")
    if smax and len(falas) > 1 and len(palavras(falas[1])) > smax:
        A.append("2ª fala longa: o conflito precisa chegar até ~8 s")

    if R.get("loop") and not (chaves(falas[-1]) & (chaves(falas[0]) | chaves(falas[1] if len(falas) > 1 else ""))):
        A.append("sem loop: a última fala não retoma nada das duas primeiras")

    if R.get("cta_falado_proibido") and falas[-1].strip().endswith("?"):
        E.append("a última fala é pergunta (CTA falado); o fim falado é o loop, a pergunta vai em 'cta_tela'")
    if R.get("cta_tela_obrigatorio") and not r.get("cta_tela"):
        A.append("falta 'cta_tela' (pergunta de opinião na tela e na legenda do post)")
    if R.get("exige_texto_tela") and "texto_tela" not in r:
        A.append("falta 'texto_tela' (trilha muda: o vídeo precisa se entender sem som)")
    elif "texto_tela" in r and len(r["texto_tela"]) != len(falas):
        E.append("'texto_tela' não tem um item por fala")
    elif "texto_tela" in r and r["texto_tela"][0] and normal(r["texto_tela"][0]) == normal(g):
        A.append("texto na tela do gancho repete a fala; ele deve completar a imagem")

    tm = R.get("tags_molde")
    if tm and tags and tags[0] in tm["primeira"] and tags[-1] in tm["ultima"]:
        A.append("mapa de tags igual ao dos antigos (mysterious no começo, laughs/friendly no fim)")
    gmin = R.get("ganchos_candidatos_min")
    ganchos = r.get("ganchos_candidatos", [])
    if gmin and ganchos and len(ganchos) < gmin:
        A.append(f"só {len(ganchos)} ganchos candidatos (régua pede {gmin})")
    if gmin and not ganchos:
        A.append("sem 'ganchos_candidatos' pontuados")
    refs = r.get("referencias")
    if R.get("exige_referencias"):
        if refs and "[FALTA" in json.dumps(refs, ensure_ascii=False):
            A.append("referências incompletas ([FALTA] em 'referencias'): o método pede views, média do perfil e transcrição")
        if not refs:
            A.append("sem 'referencias' (gestor-de-conteudo: 3 a 5 virais do nicho + 2 a 4 de fora, com views e média do perfil)")
    tempos = r.get("tempos")
    if R.get("duracao_max_s") or R.get("gancho_max_s"):
        if not tempos or len(tempos) != len(falas):
            A.append("sem 'tempos' (um por fala, ex.: '0–3 s'): duração e gancho não conferidos")
        else:
            fim, g_fim = fim_seg(tempos[-1]), fim_seg(tempos[0])
            res["duracao_planejada_s"] = fim
            if R.get("duracao_max_s") and fim and fim > R["duracao_max_s"]:
                E.append(f"vídeo planejado com {fim:g} s (máx. {R['duracao_max_s']} s)")
            if R.get("gancho_max_s") and g_fim and g_fim > R["gancho_max_s"]:
                E.append(f"o problema só aparece até {g_fim:g} s (máx. {R['gancho_max_s']} s)")
    for termo, motivo in (R.get("alertas") or {}).items():
        if normal(termo) in texto:
            A.append(f"confira '{termo}': {motivo}")
    fim_ok = R.get("fim_deve_conter")
    if fim_ok:
        ult = normal(falas[-1] + " " + (r.get("texto_tela") or [""])[-1] + " " + (r.get("cta_tela") or ""))
        if not any(normal(w) in ult for w in fim_ok):
            A.append(f"o fim não pede {' / '.join(fim_ok)} (nem na fala nem na tela)")
    rev = R.get("revisao_antes_de_gravar")
    if rev and (r.get("revisao") or {}).get("status") != "aprovado":
        A.append(f"aguardando revisão de {rev} antes de gravar")
    if R.get("exige_fatos_com_fonte"):
        checa_fatos(r, R, falas, E)
    if R.get("exige_continuidade"):
        checa_continuidade(r, c, E)
    res["passou"] = not E
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("arquivos", nargs="+")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--canal", help="c1..c4 ou apelido; vale quando o roteiro não diz o canal")
    a = ap.parse_args()
    arqs = [p for x in a.arquivos for p in (sorted(glob.glob(x)) or [x])]
    rs = [checar(p, a.canal) for p in arqs]
    if a.json:
        print(json.dumps(rs, ensure_ascii=False, indent=2))
    else:
        for r in rs:
            seg = lambda x: f" (~{x} s)" if x is not None else ""
            print(f"\n{r['id']}: {'PASSOU' if r['passou'] else 'REPROVOU'} | {r['falas']} falas | {r['palavras']} palavras"
                  f"{seg(r['fala_estimada_s'])} | gancho {r['gancho_palavras']} palavras{seg(r['gancho_estimado_s'])}")
            for e in r["erros"]:
                print("  ERRO  ", e)
            for w in r["avisos"]:
                print("  aviso ", w)
    sys.exit(0 if all(r["passou"] for r in rs) else 1)


if __name__ == "__main__":
    main()
