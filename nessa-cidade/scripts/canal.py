#!/usr/bin/env python3
"""canal.py — registro dos 4 canais da orquestra (canais/<slug>/canal.json).

Todo script e todo agente descobre "qual canal" por aqui: caminhos (bíblia, episódios, quadro,
mural, memória do papel), régua do roteiro, voz e produção. Dado que ninguém leu na fonte
fica null ou "[FALTA: ...]"; o `validar` mostra o que falta.

Uso (da raiz do projeto, a pasta que tem CLAUDE.md):
  python scripts/canal.py listar
  python scripts/canal.py resolver biografias            # -> c1 (aceita id, número, slug, apelido)
  python scripts/canal.py mostrar c3
  python scripts/canal.py caminhos c4 --papel enredo      # o que o agente lê/escreve neste canal
  python scripts/canal.py validar                         # faltas de cada canal
  python scripts/canal.py mural c3 --agente audio --texto "fato: voz do EP11 gerada, 512 créditos"
Sem canal: usa a variável de ambiente CANAL; sem ela, c3 (o único que já roda).
"""
import argparse, contextlib, datetime as dt, glob, json, os, re, sys, time, unicodedata
try:
    import fcntl
except ImportError:  # Windows
    fcntl = None
    import msvcrt

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PADRAO = "c3"
PAPEIS = ["orquestrador", "enredo", "visual", "audio", "cenas", "edicao", "qualidade", "qualidade-views",
          "qualidade-metricas", "qualidade-comparacao", "postagem", "despachante", "youtuber",
          "youtuber-views", "youtuber-metricas"]
OBRIGATORIOS = ["descricao", "formato.tipo", "formato.plataformas", "formato.idioma",
                "voz.provedor", "producao.imagem", "producao.montagem"]
# tamanho do roteiro: por palavras (voz medida) OU por segundos planejados na coluna de tempo
TAMANHO = (["regua.palavras_por_s", "regua.total_max", "regua.gancho_max_palavras"], ["regua.duracao_max_s", "regua.gancho_max_s"])


def falha(msg):
    print(f"ERRO: {msg}", file=sys.stderr)
    sys.exit(2)


def _norm(s):
    s = unicodedata.normalize("NFD", str(s).strip().lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").replace(" ", "-").replace("_", "-")


def todos():
    cs = []
    for p in sorted(glob.glob(os.path.join(RAIZ, "canais", "*", "canal.json"))):
        with open(p, encoding="utf-8") as f:
            c = json.load(f)
        c["_arquivo"] = os.path.relpath(p, RAIZ)
        cs.append(c)
    return sorted(cs, key=lambda c: c["numero"])


def resolver(nome=None):
    """Devolve o canal.json do canal pedido (id, número, slug, nome ou apelido). Sem nome: $CANAL ou c3."""
    nome = nome or os.environ.get("CANAL") or PADRAO
    n = _norm(nome)
    for c in todos():
        chaves = {_norm(c["id"]), _norm(c["numero"]), _norm(c["slug"]), _norm(c["nome"])} | {_norm(x) for x in c.get("apelidos", [])}
        if n in chaves:
            return c
    falha(f"canal '{nome}' não existe. Canais: " + ", ".join(f"{c['id']} ({c['nome']})" for c in todos()))


def caminho(c, chave, papel=None, absoluto=True):
    rel = c["caminhos"].get(chave)
    if rel is None:
        return None
    if "{papel}" in rel:
        if not papel:
            falha(f"o caminho '{chave}' precisa de --papel")
        rel = rel.replace("{papel}", papel)
    return os.path.join(RAIZ, rel) if absoluto else rel


def falta(v):
    return v is None or v == [] or (isinstance(v, str) and "[FALTA" in v)


def _pega(c, ponto):
    v = c
    for k in ponto.split("."):
        v = v.get(k) if isinstance(v, dict) else None
    return v


def faltas(c):
    fs = [k for k in OBRIGATORIOS if falta(_pega(c, k))]
    if all(any(falta(_pega(c, k)) for k in grupo) for grupo in TAMANHO):
        fs += [k for k in TAMANHO[0] if falta(_pega(c, k))] or ["regua: tamanho (palavras ou segundos)"]
    for k in ("biblia", "mural"):
        if not os.path.isfile(caminho(c, k)):
            fs.append(f"arquivo {caminho(c, k, absoluto=False)}")
    if c["regua"].get("exige_continuidade") and not os.path.isfile(caminho(c, "serie") or ""):
        fs.append("arquivo da série (caminhos.serie)")
    return fs


@contextlib.contextmanager
def trava(arquivo):
    """Trava exclusiva num arquivo vizinho (.lock), para várias sessões escreverem sem se atropelar."""
    os.makedirs(os.path.dirname(arquivo), exist_ok=True)
    with open(arquivo + ".lock", "a") as lk:
        if fcntl:
            fcntl.flock(lk, fcntl.LOCK_EX)
        else:
            lk.seek(0)
            for _ in range(600):
                try:
                    msvcrt.locking(lk.fileno(), msvcrt.LK_NBLCK, 1)
                    break
                except OSError:
                    time.sleep(0.1)
            else:
                falha(f"{arquivo} travado por outro processo há mais de 60 s")
        yield


SEGREDO = re.compile(r"(senha|password|token|api[_ -]?key|sk-[A-Za-z0-9]{10,}|c[oó]digo de verifica)", re.I)


def cmd_listar(a):
    print(f"{'id':3} {'situação':9} {'nome':26} {'faltas':6} plataformas")
    for c in todos():
        pl = c["formato"].get("plataformas") or []
        print(f"{c['id']:3} {c['situacao']:9} {c['nome'][:26]:26} {len(faltas(c)):<6} {', '.join(pl) if isinstance(pl, list) else pl}")


def cmd_resolver(a):
    print(resolver(a.canal)["id"])


def cmd_mostrar(a):
    c = resolver(a.canal)
    print(json.dumps({k: v for k, v in c.items() if not k.startswith("_")}, ensure_ascii=False, indent=2))


def cmd_caminhos(a):
    c = resolver(a.canal)
    print(f"canal: {c['id']} · {c['nome']} ({c['situacao']})  —  {c['_arquivo']}")
    for k in c["caminhos"]:
        rel = c["caminhos"][k]
        if rel and "{papel}" in rel and not a.papel:
            print(f"  {k:14} {rel}")
            continue
        r = caminho(c, k, a.papel, absoluto=False)
        existe = "" if r is None else (" (existe)" if os.path.exists(os.path.join(RAIZ, r)) else " (ainda não existe)")
        print(f"  {k:14} {r}{existe}")


def cmd_validar(a):
    ruim = False
    for c in ([resolver(a.canal)] if a.canal else todos()):
        fs = faltas(c)
        print(f"{c['id']} {c['nome']}: {'completo' if not fs else str(len(fs)) + ' faltas'}")
        for f in fs:
            print("   - " + f)
        ruim |= bool(fs) and c["situacao"] == "ativo"
    sys.exit(1 if ruim else 0)


def cmd_mural(a):
    c = resolver(a.canal)
    if a.agente not in PAPEIS + ["lulu"]:
        falha(f"agente '{a.agente}' desconhecido")
    if SEGREDO.search(a.texto):
        falha("o texto parece ter senha/token/código: não vai para o mural")
    p = caminho(c, "mural")
    hoje = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).strftime("%Y-%m-%d %H:%M")
    linha = "- " + hoje + " · " + a.agente + " · " + " ".join(a.texto.split()) + "\n"
    with trava(p):
        with open(p, "a", encoding="utf-8") as f:
            f.write(linha)
    print("ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = ap.add_subparsers(dest="cmd", required=True)
    s.add_parser("listar")
    for n in ("resolver", "mostrar"):
        s.add_parser(n).add_argument("canal", nargs="?")
    x = s.add_parser("caminhos"); x.add_argument("canal", nargs="?"); x.add_argument("--papel")
    s.add_parser("validar").add_argument("canal", nargs="?")
    x = s.add_parser("mural"); x.add_argument("canal"); x.add_argument("--agente", required=True); x.add_argument("--texto", required=True)
    a = ap.parse_args()
    globals()["cmd_" + a.cmd](a)


if __name__ == "__main__":
    main()
