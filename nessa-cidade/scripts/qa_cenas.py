"""Qualidade das cenas 3D ANTES do render: percorre TODOS os quadros (30 por segundo) de cada cena, sem renderizar,
e mede em geometria o que o olho pega no vídeo. Vale para qualquer canal (o motor é o mesmo).

Uso (da pasta nessa-cidade/, com o Python que tem bpy ou via blender -b --python ... --):
  python scripts/qa_cenas.py EP01 --canal c2            # todas as cenas
  python scripts/qa_cenas.py EP01 --canal c2 --so 3     # só a cena 3
Sai com código 1 se alguma cena reprova. Escreve <EPxx>/qa/qa_cenas.json.

O que reprova (cada item diz cena, segundo e objeto):
  FORA DO QUADRO   o foco (atores da cena) sai do enquadramento sem a cena declarar a saída.
  PEQUENO DEMAIS   o foco ocupa menos de 7% da altura do quadro (no celular some).
  TEXTO COBRE      o texto de tela (faixa de cima, até 2 linhas) tampa o foco em mais de 5% dos quadros.
  ATRAVESSA        um ator entra em outro objeto sólido (parede, porta, ralo, personagem...).
  FURA O CHÃO      parte de um ator corta o chão fora de um buraco declarado.
  PULO             posição, giro ou tamanho de um ator ou da câmera muda de repente entre dois quadros (teleporte,
                   aparece do nada, para seco no meio do movimento).
  PEÇA SOLTA       uma peça do ator fica longe do resto (pinça, pata ou braço descolado).
  APARECE ESCONDIDO  o ator devia estar escondido ("some") e alguma peça aparece no render.
Cada cena pode declarar no dict, quando a coisa é de propósito:
  "atores": ["esc", "eq"]        chaves de ctx que são o foco (padrão: todo grupo/boneco guardado em ctx);
  "sai": {"esc": 0.85}           o ator pode sair do quadro a partir desse u (0..1);
  "some": {"esc": (0.5, 1.0)}    o ator fica invisível nesse trecho (não conta como foco);
  "buracos": [(x, y, raio)]      onde é permitido descer abaixo do chão (ralo aberto, vão);
  "contato": [("eq", "sap")]     pares que podem se tocar (mão segurando objeto; vale o prefixo do nome da peça);
  "pequeno_ok": ["tampa"]        ator que pode ser pequeno (tampa vista de cima); PEQUENO DEMAIS só conta acima de 0,5 s.
  "legenda_evita": ["esc"]        a legenda karaokê nunca fica em cima destes atores (pode passar pelos pés do personagem);
  "legenda": (2, 560)            fixa a altura da legenda (2 = embaixo, 8 = em cima; margem em px) quando nenhuma
                                 faixa automática serve (ex.: o bicho cai do alto e cruza todas).
"""
import argparse, json, math, os, re, sys
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import motor_ep as M  # noqa: E402

FPS = 30
MIN_ALTURA = 0.07      # fração da altura do quadro
MIN_DENTRO = 0.92      # fração da caixa do foco que precisa estar no quadro
PULO_POS = 4.0         # aceleração (unid/s²) acima de X vezes a mediana dos 12 quadros vizinhos e acima do piso
PULO_PISO = 60.0
TELEPORTE = 0.6        # deslocamento num quadro (unidades) que é pulo sempre
SOLTA = 0.35           # distância (unid, já na escala do ator) de uma peça ao resto do corpo


def descendentes(o):
    out = []
    for c in o.children:
        out.append(c); out += descendentes(c)
    return out


def malhas(o):
    return [x for x in [o] + descendentes(o) if x.type in ("MESH", "FONT", "CURVE")]


def atores_da_cena(cena, ctx):
    chaves = cena.get("atores")
    if chaves is None:
        chaves = [k for k, v in ctx.items() if k not in ("cam", "sol", "mundo", "r")
                  and (isinstance(v, M.Boneco) or (isinstance(v, bpy.types.Object) and v.type == "EMPTY"))]
    out = {}
    for k in chaves:
        v = ctx.get(k)
        if v is None:
            continue
        raiz = v.raiz if isinstance(v, M.Boneco) else v
        out[k] = raiz
    return out


_VERT = {}


def na_camera(objs, sc, cam):
    """Vértices das peças (low poly, poucos) projetados na câmera: lista de Vector(x, y, z) como world_to_camera_view."""
    import numpy as np
    fr = cam.data.view_frame(scene=sc)
    fx = [v.x / -v.z for v in fr]; fy = [v.y / -v.z for v in fr]
    mx0, mx1, my0, my1 = min(fx), max(fx), min(fy), max(fy)
    inv = np.array(cam.matrix_world.inverted())
    out = []
    for o in objs:
        if o.name not in _VERT:
            me = o.data
            co = np.empty(len(me.vertices) * 3, dtype=np.float64)
            me.vertices.foreach_get("co", co)
            _VERT[o.name] = np.c_[co.reshape(-1, 3), np.ones(len(me.vertices))]
        loc = _VERT[o.name]
        if not len(loc):
            continue
        cc = (inv @ np.array(o.matrix_world) @ loc.T).T
        z = -cc[:, 2]
        ok = z > 1e-6
        px = np.where(ok, cc[:, 0] / np.where(ok, z, 1), 0); py = np.where(ok, cc[:, 1] / np.where(ok, z, 1), 0)
        xs = (px - mx0) / (mx1 - mx0); ys = (py - my0) / (my1 - my0)
        out += [Vector((x, y, zz)) for x, y, zz in zip(xs, ys, z)]
    return out


def caixa_mundo(objs, dg):
    pts = []
    for o in objs:
        ev = o.evaluated_get(dg)
        mw = ev.matrix_world
        pts += [mw @ Vector(c) for c in ev.bound_box]
    return pts


def tri_bvh(o, dg):
    ev = o.evaluated_get(dg)
    try:
        me = ev.to_mesh()
    except RuntimeError:
        return None
    if me is None or not len(me.polygons):
        ev.to_mesh_clear(); return None
    mw = ev.matrix_world
    vs = [mw @ v.co for v in me.vertices]
    ps = [tuple(p.vertices) for p in me.polygons]
    ev.to_mesh_clear()
    return BVHTree.FromPolygons(vs, ps, epsilon=0.0)


def grupos_de(o):
    out = set(); p = o.parent
    while p is not None:
        if p.type == "EMPTY":
            out.add(p.name)
        p = p.parent
    return out


def visivel(o):
    """Como o Blender renderiza: esconder o PAI (hide_render) não esconde os filhos; escala vem da matriz final."""
    return not o.hide_render and min(abs(s) for s in o.matrix_world.to_scale()) >= 0.01


def checar_cena(cena):
    ctx = cena["montar"]()
    sc = bpy.context.scene
    pos = cena.get("posar")
    dur = cena["dur"]
    n = max(2, int(math.ceil(dur * FPS - 1e-3)))
    atores = atores_da_cena(cena, ctx)
    sai = cena.get("sai", {}); some = cena.get("some", {})
    buracos = cena.get("buracos", [])
    contato = {frozenset(p) for p in cena.get("contato", [])}
    cam = sc.camera
    # quem é de cada ator (para não acusar o ator batendo nele mesmo)
    dono = {}
    for k, r in atores.items():
        for o in malhas(r):
            dono[o.name] = k
    # chão: malhas grandes e baixas (piso, calçada, grama, rejunte) não contam em ATRAVESSA; contam em FURA O CHÃO
    def eh_chao(o, pts):
        zs = [p.z for p in pts]; xs = [p.x for p in pts]; ys = [p.y for p in pts]
        return max(zs) <= 0.13 and (max(xs) - min(xs) > 3 or max(ys) - min(ys) > 3)
    problemas = []
    na_tela = []   # (quadro, x0, x1, y0, y1) de cada ator na tela, 0..1 com y=0 embaixo: escolhe a altura da legenda
    # retângulo do texto de tela (em cima): algum vértice do foco dentro dele = o texto tampa o foco nesse quadro
    ft = faixa_texto(cena.get("texto_tela", ""))
    rt = None
    if ft:
        larg = min(1.0, (min(len(cena["texto_tela"]), LETRAS_LINHA) * 28 + 60) / 1080)
        rt = (0.5 - larg / 2, 0.5 + larg / 2, 1 - ft[1] / 1920, 1 - ft[0] / 1920)
    cobre_txt = set()
    hist = {k: [] for k in list(atores) + ["câmera"]}
    for i in range(n):
        t = i / FPS; u = min(1.0, t / dur)
        if pos:
            pos(ctx, t, u)
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        hist["câmera"].append((cam.matrix_world.translation.copy(), cam.matrix_world.to_euler(), 1.0, True))
        bvh_cena = None
        for k, r in atores.items():
            obs = [o for o in malhas(r) if visivel(o)]
            na_janela = k in some and some[k][0] <= u < some[k][1]
            if na_janela and obs:
                problemas.append(("APARECE ESCONDIDO", k, t, f"{k} devia estar escondido e {len(obs)} peça(s) aparecem "
                                  f"(ex.: {obs[0].name}); esconda cada peça, não só o grupo"))
            oculto = na_janela or not obs
            esc = r.matrix_world.to_scale()
            hist[k].append((r.matrix_world.translation.copy(), r.matrix_world.to_euler(), max(esc), not oculto and bool(obs)))
            if oculto or not obs:
                continue
            v = na_camera(obs, sc, cam)      # vértices de verdade: a caixa de peça inclinada exagera o tamanho
            frente = [q for q in v if q.z > 0]
            if not frente:
                fr_dentro = 0.0; alt = 0.0
            else:
                xs = [q.x for q in frente]; ys = [q.y for q in frente]
                x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
                area = max(1e-6, (x1 - x0) * (y1 - y0))
                ix = max(0.0, min(1.0, x1) - max(0.0, x0)); iy = max(0.0, min(1.0, y1) - max(0.0, y0))
                fr_dentro = ix * iy / area
                alt = max(0.0, min(1.0, y1) - max(0.0, y0))
            if rt and any(rt[0] < q.x < rt[1] and rt[2] < q.y < rt[3] for q in frente):
                cobre_txt.add(i)
            if frente and fr_dentro > 0:
                na_tela.append((i, max(0.0, x0), min(1.0, x1), max(0.0, y0), min(1.0, y1), k))
            if fr_dentro < MIN_DENTRO and not (k in sai and u >= sai[k]):
                problemas.append(("FORA DO QUADRO", k, t, f"só {fr_dentro:.0%} do {k} no quadro"))
            if alt < MIN_ALTURA and fr_dentro > 0.5 and k not in cena.get("pequeno_ok", []):
                problemas.append(("PEQUENO DEMAIS", k, t, f"{k} ocupa {alt:.1%} da altura do quadro (mín. {MIN_ALTURA:.0%})"))
            # fura o chão
            for o in obs:
                ev = o.evaluated_get(dg)
                bb = [ev.matrix_world @ Vector(c) for c in ev.bound_box]
                zmin = min(p.z for p in bb); zmax = max(p.z for p in bb)
                if zmin < -0.03 and zmax > 0.02:
                    cxy = sum((p for p in bb), Vector()) / 8
                    if not any(math.hypot(cxy.x - bx, cxy.y - by) <= br for bx, by, br in buracos):
                        problemas.append(("FURA O CHÃO", k, t, f"{o.name} corta o chão (z {zmin:.2f}..{zmax:.2f})"))
            # peça solta: centro de cada peça perto de alguma outra peça do mesmo ator
            if len(obs) > 2:
                caixas = []
                for o in obs:
                    ev = o.evaluated_get(dg)
                    bb = [ev.matrix_world @ Vector(c) for c in ev.bound_box]
                    caixas.append((o.name, Vector((min(p.x for p in bb), min(p.y for p in bb), min(p.z for p in bb))),
                                   Vector((max(p.x for p in bb), max(p.y for p in bb), max(p.z for p in bb)))))
                lim = SOLTA * max(esc)
                for nm, a0, a1 in caixas:
                    perto = False
                    for nm2, b0, b1 in caixas:
                        if nm2 == nm:
                            continue
                        d = Vector((max(0, b0.x - a1.x, a0.x - b1.x), max(0, b0.y - a1.y, a0.y - b1.y),
                                    max(0, b0.z - a1.z, a0.z - b1.z))).length
                        if d <= lim:
                            perto = True; break
                    if not perto:
                        problemas.append(("PEÇA SOLTA", k, t, f"{nm} longe do resto do {k}"))
            # atravessa: árvore de triângulos de cada peça do ator contra tudo que é sólido e não é dele
            if bvh_cena is None:
                bvh_cena = []
                for o in sc.objects:
                    if o.type != "MESH" or not visivel(o) or o.name.startswith(("rj", "rk")):
                        continue
                    ev = o.evaluated_get(dg)
                    bb = [ev.matrix_world @ Vector(c) for c in ev.bound_box]
                    if eh_chao(o, bb):
                        continue
                    tr = tri_bvh(o, dg)
                    if tr:
                        bvh_cena.append((o.name, dono.get(o.name), tr, grupos_de(o)))
            meus = [(o.name, tri_bvh(o, dg), grupos_de(o)) for o in obs if o.type == "MESH"]
            for nm, tr, gs in meus:
                if tr is None:
                    continue
                for nm2, k2, tr2, gs2 in bvh_cena:
                    if k2 == k or nm2 == nm or (gs & gs2):
                        continue
                    lado1 = {k, nm, nm.split("_")[0]}; lado2 = {k2, nm2, nm2.split("_")[0]} - {None}
                    if any(frozenset((a1, a2)) in contato for a1 in lado1 for a2 in lado2):
                        continue
                    if tr.overlap(tr2):
                        problemas.append(("ATRAVESSA", k, t, f"{nm} entra em {nm2}"))
    # pulos: aceleração, giro e escala de cada ator e da câmera
    for k, h in hist.items():
        if len(h) < 4:
            continue
        vel = [(h[i + 1][0] - h[i][0]) * FPS for i in range(len(h) - 1)]
        ac = [(vel[i + 1] - vel[i]).length * FPS for i in range(len(vel) - 1)]
        for i in range(1, len(h)):
            if not (h[i][3] and h[i - 1][3]):
                borda = k in some and any(abs(i / FPS / dur - b) * dur <= 1.5 / FPS for b in some[k])
                if h[i][3] != h[i - 1][3] and not borda:
                    problemas.append(("PULO", k, i / FPS, f"{k} {'aparece' if h[i][3] else 'some'} de um quadro para o outro"))
                continue
            d = (h[i][0] - h[i - 1][0]).length
            if d > TELEPORTE:
                problemas.append(("PULO", k, i / FPS, f"{k} anda {d:.2f} num quadro (teleporte)"))
            dr = max(abs(math.remainder(a - b, 2 * math.pi)) for a, b in zip(h[i][1], h[i - 1][1]))
            if dr > math.radians(25):
                problemas.append(("PULO", k, i / FPS, f"{k} gira {math.degrees(dr):.0f}° num quadro"))
            if h[i - 1][2] > 0 and (h[i][2] / h[i - 1][2] > 1.25 or h[i][2] / h[i - 1][2] < 0.8):
                problemas.append(("PULO", k, i / FPS, f"{k} muda de tamanho {h[i - 1][2]:.2f}→{h[i][2]:.2f} num quadro"))
        for i, a in enumerate(ac):
            viz = sorted(ac[max(0, i - 6):i] + ac[i + 1:i + 7])
            loc = viz[len(viz) // 2] if viz else 0.0
            if a > PULO_PISO and a > PULO_POS * max(loc, 1.0) and h[i][3] and h[i + 2][3]:
                problemas.append(("PULO", k, (i + 1) / FPS, f"{k} dá tranco (aceleração {a:.0f})"))
    # texto de tela em cima: não pode tampar o foco (cabeça do personagem, bicho)
    cobre = sorted(cobre_txt)
    if len(cobre) > MAX_COBRE_TEXTO * n:
        for q in cobre:
            problemas.append(("TEXTO COBRE", "texto", q / FPS, "o texto de tela (em cima) tampa o foco; abaixe o foco "
                              "no quadro (mire a câmera mais alto ou afaste)"))
    fixa = cena.get("legenda")      # (alinhamento, margem) decidido por quem fez a cena: só mede quanto cobre
    return n, problemas, escolher_legenda(na_tela, n, (ft[1] + 20) if ft else 300, cena.get("legenda_evita", []),
                                          [tuple(fixa)] if fixa else None)


# Faixas candidatas da legenda karaokê (vídeo 1080x1920, letra 72 px): (alinhamento ASS, margem vertical em px).
# 2 = embaixo (margem a partir de baixo), 8 = em cima (margem a partir de cima, logo abaixo do texto de tela).
# Nunca abaixo de 430 px de baixo: ali ficam a descrição e os botões do TikTok, Reels e Shorts.
FAIXAS_LEGENDA = [(2, 430), (2, 560), (8, None), (2, 700)]   # None = logo abaixo do texto de tela
ALT_LEGENDA = 110 / 1920
# Texto de tela (estilo T da montagem): em cima, margem 260 px, letra 70 px com caixa; ~30 letras por linha.
LETRAS_LINHA = 30


def faixa_texto(texto):
    """(topo, base) em px a partir de cima da faixa que o texto de tela ocupa; None sem texto."""
    if not texto:
        return None
    linhas = max(1, math.ceil(len(texto) / LETRAS_LINHA))
    return 240, 260 + 85 * linhas + 25
MAX_COBRE_TEXTO = 0.05     # o texto de tela pode passar por cima do foco em até 5% dos quadros


def escolher_legenda(caixas, n, abaixo_do_texto=400, evita=(), faixas=None):
    """A faixa onde a legenda cobre o foco no menor número de quadros (a primeira da lista desempata). Faixa que cobre
    um ator de `evita` em mais de 5% dos quadros só entra se nenhuma outra servir."""
    opc = []
    for ordem, (al, m) in enumerate(faixas or FAIXAS_LEGENDA):
        m = abaixo_do_texto if m is None else m
        if al == 2:
            b0 = m / 1920; b1 = b0 + ALT_LEGENDA
        else:
            b1 = 1 - m / 1920; b0 = b1 - ALT_LEGENDA
        dentro = [(q, k) for q, x0, x1, y0, y1, k in caixas if x1 > 0.2 and x0 < 0.8 and y1 > b0 and y0 < b1]
        pct = len({q for q, _ in dentro}) / max(1, n)
        ruim = len({q for q, k in dentro if k in evita}) / max(1, n) > 0.05
        opc.append((ruim, round(pct, 3), ordem, al, m))
    ruim, pct, _, al, m = min(opc)
    return {"alinhamento": al, "margem_v": m, "cobre_pct": pct}


def resumir(probs):
    """Junta repetições do mesmo problema em faixas de tempo."""
    g = {}
    for tipo, k, t, txt in probs:
        chave = (tipo, k, re.sub(r"[-\d.,%°→]+", "#", txt.split(" (")[0]))
        g.setdefault(chave, []).append((t, txt))
    out = []
    for (tipo, k, _), v in g.items():
        ts = [x[0] for x in v]
        if tipo == "PEQUENO DEMAIS" and len(set(ts)) < 15:  # menos de meio segundo (objeto de lado, de passagem)
            continue
        pior = v[len(v) // 2][1]
        out.append({"tipo": tipo, "ator": k, "de_s": round(min(ts), 2), "ate_s": round(max(ts), 2),
                    "quadros": len(set(ts)), "exemplo": pior})
    return sorted(out, key=lambda x: (x["de_s"], x["tipo"]))


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("ep"); a.add_argument("--canal"); a.add_argument("--so", type=int)
    a = a.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else None)
    M.EPISODIOS = M.pasta_episodios(a.canal)
    m = M.carregar(a.ep)
    rel = {"ep": a.ep, "canal": a.canal, "fps": FPS, "cenas": []}
    reprova = False
    rot = os.path.join(M.EPISODIOS, a.ep, "roteiro.json")
    textos = json.load(open(rot, encoding="utf-8")).get("texto_tela", []) if os.path.exists(rot) else []
    for c in m.CENAS():
        if a.so is not None and c["n"] != a.so:
            continue
        c.setdefault("texto_tela", textos[c["n"] - 1] if c["n"] - 1 < len(textos) else "")
        n, probs, leg = checar_cena(c)
        res = resumir(probs)
        reprova |= bool(res)
        rel["cenas"].append({"n": c["n"], "quadros": n, "ok": not res, "problemas": res, "legenda": leg})
        print(f"cena {c['n']}: {n} quadros · {'OK' if not res else str(len(res)) + ' problema(s)'}"
              f" · legenda {'embaixo' if leg['alinhamento'] == 2 else 'em cima'} {leg['margem_v']} px"
              + (f" (cobre o foco em {leg['cobre_pct']:.0%} dos quadros)" if leg["cobre_pct"] else ""))
        for p in res:
            print(f"   {p['tipo']:<15} {p['de_s']:5.2f}–{p['ate_s']:5.2f} s  ({p['quadros']} q)  {p['exemplo']}")
    d = os.path.join(M.EPISODIOS, a.ep, "qa"); os.makedirs(d, exist_ok=True)
    arq = os.path.join(d, "qa_cenas.json")
    if a.so is not None and os.path.exists(arq):  # uma cena só: atualiza a entrada dela no relatório do episódio
        velho = json.load(open(arq, encoding="utf-8"))
        outras = [c for c in velho.get("cenas", []) if c["n"] != a.so]
        rel["cenas"] = sorted(outras + rel["cenas"], key=lambda c: c["n"])
    json.dump(rel, open(arq, "w"), ensure_ascii=False, indent=1)
    print("REPROVA" if reprova else "PASSA")
    sys.exit(1 if reprova else 0)
