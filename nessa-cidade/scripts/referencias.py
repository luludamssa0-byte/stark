"""Junta os dados de uma referência viral SEM inventar nada (agentes Enredo e Qualidade·Comparação).

Para cada link (YouTube Shorts, TikTok ou Instagram Reels, o que o yt-dlp abrir) busca, na fonte:
  - views, data, duração, perfil;
  - média de views dos últimos vídeos do mesmo perfil e a razão views ÷ média (referência boa = 3x ou mais);
  - a transcrição, pela legenda do próprio vídeo (manual ou automática), quando existir.
O que a fonte não devolver fica como "[FALTA: ...]". Nunca estima.

Requer: yt-dlp (grátis):  pip install -U yt-dlp
Uso (da pasta nessa-cidade/):
  python scripts/referencias.py URL [URL ...] -o episodios/EP11/referencias.json
  python scripts/referencias.py URL --perfil-n 30          (quantos vídeos do perfil entram na média; padrão 20)
  python scripts/referencias.py URL --baixar refs/          (também baixa o vídeo, para a folha de quadros ou a rea-video)
  python scripts/referencias.py URL --cookies-from-browser edge   (se o YouTube pedir "confirme que não é um robô")
Folha de quadros de um vídeo baixado (gestor-de-conteudo, etapa 2, plano B):
  ffmpeg -i refs/ID.mp4 -vf "fps=2,scale=216:-1" refs/ID_q/%03d.jpg
  ffmpeg -pattern_type glob -i "refs/ID_q/*.jpg" -vf tile=10x4 refs/ID_folha_%02d.jpg   (no Windows, sem glob: -i refs/ID_q/%03d.jpg)
"""
import argparse, datetime as dt, glob, json, os, re, shutil, statistics as st, subprocess, sys, tempfile

FALTA = "[FALTA: {}]"


def ytdlp():
    exe = shutil.which("yt-dlp")
    if exe:
        return [exe]
    try:
        import yt_dlp  # noqa: F401
        return [sys.executable, "-m", "yt_dlp"]
    except ImportError:
        sys.exit("yt-dlp não encontrado. Instale com:  pip install -U yt-dlp")


EXTRA = []  # ex.: ["--cookies-from-browser", "chrome"] quando o YouTube pede "confirme que não é um robô"


def rodar(args, timeout=180):
    r = subprocess.run(ytdlp() + EXTRA + args, capture_output=True, text=True, encoding="utf-8", timeout=timeout)
    return r.returncode, r.stdout, r.stderr


def info(url):
    c, out, err = rodar(["--dump-single-json", "--no-warnings", "--skip-download", url])
    if c != 0:
        return None, err.strip().splitlines()[-1] if err.strip() else "yt-dlp falhou"
    return json.loads(out), None


def media_perfil(perfil_url, n, excluir_id):
    if not perfil_url:
        return None, "perfil sem link"
    c, out, err = rodar(["--dump-single-json", "--flat-playlist", "--playlist-end", str(n + 1), "--no-warnings", perfil_url], 300)
    if c != 0:
        return None, "não abriu o perfil"
    d = json.loads(out)
    es = [e for e in d.get("entries") or [] if e.get("id") and e.get("id") != excluir_id][:n]
    vs = [e.get("view_count") for e in es if isinstance(e.get("view_count"), int)]
    if len(vs) < 3 and es:
        # a aba Shorts não traz views na listagem rápida: busca vídeo a vídeo (1 chamada, uma linha JSON por vídeo)
        urls = [e.get("url") or f"https://www.youtube.com/watch?v={e['id']}" for e in es]
        c, out, err = rodar(["--dump-json", "--skip-download", "--no-warnings", "--ignore-errors"] + urls, 900)
        vs = []
        for linha in out.splitlines():
            try:
                v = json.loads(linha).get("view_count")
            except ValueError:
                continue
            if isinstance(v, int):
                vs.append(v)
    if len(vs) < 3:
        return None, f"só {len(vs)} vídeos do perfil com views visíveis"
    return {"n_videos": len(vs), "media": round(st.mean(vs)), "mediana": round(st.median(vs))}, None


def transcricao(url, pasta):
    c, out, err = rodar(["--skip-download", "--write-subs", "--write-auto-subs", "--sub-langs", "pt.*,en.*",
                         "--sub-format", "vtt", "--convert-subs", "srt", "-o", os.path.join(pasta, "%(id)s.%(ext)s"),
                         "--no-warnings", url])
    arqs = sorted(glob.glob(os.path.join(pasta, "*.srt")))
    if not arqs:
        return None, None
    arq = next((a for a in arqs if ".pt" in a), arqs[0])
    linhas, ult = [], None
    for l in open(arq, encoding="utf-8", errors="replace"):
        l = re.sub(r"<[^>]+>", "", l).strip()
        if not l or l.isdigit() or "-->" in l or l == ult:
            continue
        linhas.append(l); ult = l
    idioma = re.search(r"\.([a-zA-Z-]+)\.srt$", arq)
    return " ".join(linhas), idioma.group(1) if idioma else None


def uma(url, n, baixar):
    d, erro = info(url)
    if not d:
        return {"link": url, "erro": erro, "views": FALTA.format("yt-dlp não abriu o link")}
    data = d.get("upload_date")
    data_iso = f"{data[:4]}-{data[4:6]}-{data[6:]}" if data else None
    dias = (dt.date.today() - dt.date.fromisoformat(data_iso)).days if data_iso else None
    perfil = d.get("channel_url") or d.get("uploader_url")
    if perfil and "youtube.com" in perfil and not perfil.rstrip("/").endswith("/shorts"):
        perfil = perfil.rstrip("/") + "/shorts"
    med, erro_med = media_perfil(perfil, n, d.get("id"))
    views = d.get("view_count")
    with tempfile.TemporaryDirectory() as tmp:
        texto, lang = transcricao(url, tmp)
    ref = {
        "link": d.get("webpage_url") or url,
        "titulo": d.get("title"),
        "perfil": d.get("uploader") or d.get("channel"),
        "perfil_link": perfil,
        "views": views if isinstance(views, int) else FALTA.format("a fonte não mostrou views"),
        "curtidas": d.get("like_count"),
        "comentarios": d.get("comment_count"),
        "data": data_iso or FALTA.format("sem data"),
        "dias_desde_postagem": dias,
        "duracao_s": d.get("duration"),
        "idioma": d.get("language") or lang,
        "media_perfil": med or FALTA.format(erro_med),
        "razao_views_media": round(views / med["media"], 1) if med and isinstance(views, int) and med["media"] else None,
        "transcricao": texto or FALTA.format("o vídeo não tem legenda; transcreva o áudio (kit-gratis) ou peça o texto"),
        "transcricao_fonte": f"legenda do vídeo ({lang})" if texto else None,
        "coletado_em": dt.datetime.now().isoformat(timespec="seconds"),
    }
    ref["boa_referencia"] = (ref["razao_views_media"] or 0) >= 3 and (dias is None or dias <= 90)
    if baixar:
        os.makedirs(baixar, exist_ok=True)
        rodar(["-f", "mp4/best", "-o", os.path.join(baixar, "%(id)s.%(ext)s"), "--no-warnings", url], 600)
        ref["arquivo"] = next(iter(glob.glob(os.path.join(baixar, f"{d.get('id')}.*"))), None)
    return ref


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="+")
    ap.add_argument("-o", "--saida")
    ap.add_argument("--perfil-n", type=int, default=20)
    ap.add_argument("--baixar")
    ap.add_argument("--cookies-from-browser", metavar="NAVEGADOR",
                    help="chrome, edge ou firefox: usa o login do navegador se o YouTube pedir verificação de robô")
    a = ap.parse_args()
    if a.cookies_from_browser:
        EXTRA[:] = ["--cookies-from-browser", a.cookies_from_browser]
    refs = [uma(u, a.perfil_n, a.baixar) for u in a.urls]
    txt = json.dumps(refs, ensure_ascii=False, indent=1)
    if a.saida:
        os.makedirs(os.path.dirname(a.saida) or ".", exist_ok=True)
        open(a.saida, "w", encoding="utf-8").write(txt + "\n")
    print(txt)
    for r in refs:
        print(f"# {r.get('perfil')}: views {r.get('views')} | média {r.get('media_perfil', {}).get('media') if isinstance(r.get('media_perfil'), dict) else '-'} "
              f"| razão {r.get('razao_views_media')} | {'BOA' if r.get('boa_referencia') else 'fraca ou incompleta'}", file=sys.stderr)


if __name__ == "__main__":
    main()
