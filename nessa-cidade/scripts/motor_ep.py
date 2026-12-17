"""Motor de episódio do Nessa Cidade (agente Cenas). Blender grátis, sem GPU.

Cada episódio tem a própria decupagem em episodios/EPxx/cenas/cena_EPxx.py, com uma função CENAS() que devolve a
lista de cenas. Cada cena é um dict:
  {"n": 1, "frase": "...", "dur": 4.2, "montar": f(ctx), "posar": f(ctx, t, u)}
  montar monta cenário, personagens e objetos; posar anima (t = segundos na cena, u = 0..1).
Este arquivo guarda só peças reaproveitáveis (personagens das fichas, cenários, objetos, câmera); a cena de cada
episódio é nova.

Rodar da pasta nessa-cidade/:
  ESCALA=66 PYTHONPATH=ferramentas/blender-py python3 scripts/motor_ep.py EP02 --amostras 8
  (--so 3 renderiza só a cena 3; --quadro 3 --t 1.0 tira um quadro de teste da cena 3)
  Sempre 30 quadros por segundo DE VERDADE (padrão). --fps 15 é só rascunho: cada quadro sai repetido e o vídeo trava.
  Antes do render: python scripts/qa_cenas.py EPxx --canal <canal> (todos os quadros, sem renderizar) tem que passar.
  Depois do render: python scripts/qa_video.py --canal <canal> EPxx (quadro a quadro) tem que passar.
  Outro canal: --canal c2 (lê a cena em canais/<slug>/episodios/EPxx/cenas/). Todos os canais usam este motor 3D low poly.
Saída: episodios/EPxx/cenas/cNN.mp4 (1080x1920, 30 fps, sem som, sem legenda) + cNN.json (duração).
"""
import argparse, importlib.util, json, math, os, random, shutil, subprocess, sys, tempfile, time
import bpy
from mathutils import Vector, Euler

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import blender_cena as B  # noqa: E402

W, H = 1080, 1920
def _achar_fonte(nome):
    """Fonte da legenda/texto: variável NESSA_FONTE, depois ferramentas/fontes/ do projeto, depois as pastas do sistema."""
    if os.environ.get("NESSA_FONTE"):
        return os.environ["NESSA_FONTE"]
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for d in (os.path.join(raiz, "ferramentas", "fontes"), "/usr/share/fonts/opentype/inter",
              os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts"),
              os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "Windows", "Fonts")):
        p = os.path.join(d, nome)
        if os.path.exists(p):
            return p
    raise SystemExit(f"fonte {nome} não encontrada: baixe a Inter (grátis) em ferramentas/fontes/ ou defina NESSA_FONTE")


FONTE = None  # resolvida na primeira vez que um texto 3D é criado
rad = math.radians


# ---------------------------------------------------------------- base
def base(ceu=(0.35, 0.55, 0.85), forca=1.2, sol=3.0, sol_rot=(50, 15, -35), noite=False):
    global _FONTE
    B.limpar(); B.MATS.clear(); _FONTE = None
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
    sc.cycles.samples = int(os.environ.get("AMOSTRAS", "8")); sc.cycles.use_denoising = True
    # filtro de ruído rápido: mesma imagem no low poly, metade do tempo (medido 16/12: 8,2 s → 4,5 s por quadro)
    sc.cycles.denoising_prefilter = "FAST"; sc.cycles.denoising_quality = "FAST"
    sc.cycles.seed = 0; sc.cycles.use_animated_seed = False  # ruído igual entre quadros: sem cintilar
    sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1
    sc.cycles.transmission_bounces = 0; sc.cycles.volume_bounces = 0; sc.cycles.transparent_max_bounces = 2
    sc.render.use_persistent_data = True
    sc.render.resolution_x, sc.render.resolution_y = W, H
    sc.render.resolution_percentage = int(os.environ.get("ESCALA", "66"))
    sc.view_settings.view_transform = "Standard"
    w = bpy.data.worlds.new("ceu"); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (*ceu, 1); bg.inputs["Strength"].default_value = forca
    s = bpy.data.lights.new("sol", "SUN"); s.energy = sol; s.angle = rad(8)
    so = bpy.data.objects.new("sol", s); sc.collection.objects.link(so)
    so.rotation_euler = Euler((rad(sol_rot[0]), rad(sol_rot[1]), rad(sol_rot[2])))
    cd = bpy.data.cameras.new("cam"); cd.lens = 30; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36
    cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
    return {"cam": cam, "sol": so, "mundo": bg, "r": random.Random(7)}


def camera(ctx, de, para, alvo, u, lente=None, alvo2=None):
    c = ctx["cam"]
    e = u * u * (3 - 2 * u)  # suave
    p = Vector(de).lerp(Vector(para), e)
    a = Vector(alvo) if alvo2 is None else Vector(alvo).lerp(Vector(alvo2), e)
    c.location = p
    c.rotation_euler = (a - p).to_track_quat("-Z", "Y").to_euler()
    if lente:
        c.data.lens = lente


def tremor(ctx, forca=0.08, t=0.0):
    c = ctx["cam"]
    c.location.x += forca * math.sin(t * 37); c.location.z += forca * math.sin(t * 29 + 1)


# ---------------------------------------------------------------- personagens (fichas da Bíblia, seção 4)
FICHAS = {
    "caio": dict(camisa=(60, 130, 230), calca=(40, 50, 80), cabelo=(50, 35, 25)),
    "avo": dict(camisa=(200, 80, 140), calca=(90, 60, 110), cabelo_branco=True, oculos=True),
    "bia": dict(camisa=(250, 160, 50), calca=(60, 60, 140), cabelo=(30, 20, 15), pele=(165, 110, 75), extras=["rabo"]),
    "marquinhos": dict(camisa=(225, 55, 55), calca=(35, 35, 40), cabelo=(20, 15, 10), pele=(120, 82, 58), extras=["faixa"]),
    "valdir": dict(camisa=(160, 150, 115), calca=(95, 85, 60), cabelo=(200, 200, 200), pele=(232, 192, 155), extras=["bigode"]),
    "ademir": dict(camisa=(245, 200, 40), calca=(45, 45, 50), cabelo=(25, 20, 15), pele=(112, 76, 52), extras=["bone_amarelo"]),
    "mae": dict(camisa=(110, 190, 160), calca=(70, 70, 95), cabelo=(95, 55, 30), pele=(225, 180, 140), extras=["cabelo_longo"]),
    "cida": dict(camisa=(170, 120, 205), calca=(85, 60, 105), cabelo=(175, 175, 180), pele=(150, 100, 70), oculos=True,
                 extras=["coque_cinza"]),
    "juarez": dict(camisa=(215, 60, 50), calca=(205, 180, 140), cabelo=(40, 30, 25), pele=(215, 160, 120),
                   extras=["bigode", "avental", "barriga"]),
    "wesley": dict(camisa=(60, 170, 95), calca=(50, 60, 95), cabelo=(20, 15, 10), pele=(172, 116, 82), extras=["bone_preto"]),
    "tia": dict(camisa=(235, 125, 60), calca=(105, 60, 40), cabelo=(45, 28, 20), pele=(230, 185, 150), extras=["coque"]),
    "irma": dict(camisa=(250, 150, 195), calca=(60, 60, 105), cabelo=(45, 28, 20), extras=["rabo"]),
    "primo": dict(camisa=(250, 220, 70), calca=(50, 80, 140), cabelo=(30, 20, 10), pele=(190, 130, 90)),
    "prima": dict(camisa=(120, 210, 240), calca=(120, 70, 150), cabelo=(60, 35, 20), pele=(205, 150, 110), extras=["rabo"]),
    "tio": dict(camisa=(90, 90, 100), calca=(40, 45, 60), cabelo=(30, 25, 20), pele=(205, 150, 110), extras=["bigode"]),
    "caixa_mercado": dict(camisa=(230, 60, 60), calca=(40, 40, 50), cabelo=(60, 35, 20), extras=["rabo"]),
    "juiz": dict(camisa=(25, 25, 30), calca=(25, 25, 30), cabelo=(210, 210, 210), pele=(225, 180, 140), oculos=True),
    "taxista": dict(camisa=(250, 250, 250), calca=(40, 40, 50), cabelo=(25, 20, 15), pele=(140, 95, 65), extras=["bigode"]),
    "moco": dict(camisa=(80, 160, 90), calca=(45, 50, 70), cabelo=(30, 22, 15), pele=(190, 135, 95), extras=["colete"]),
}
MORADORES = [(240, 120, 100), (110, 170, 230), (250, 200, 90), (160, 120, 220), (110, 200, 170), (240, 150, 190),
             (120, 120, 130), (200, 90, 60)]
PELES = [(255, 205, 160), (230, 180, 140), (190, 135, 95), (150, 100, 70), (112, 76, 52)]


class Boneco:
    def __init__(self, raiz, ombro, pesc, nome):
        self.raiz, self.ombro, self.pesc, self.nome = raiz, ombro, pesc, nome
        self.base = raiz.location.copy(); self.giro = raiz.rotation_euler.z
        self.escala = 1.0
        self.extra = {}

    def mao(self, local=(0, -0.25, -0.95)):
        return self.ombro.matrix_world @ Vector(local)


_N = [0]


def boneco(chave, pos, giro=0.0, boca="sorriso", escala=1.0, nome=None, **mud):
    _N[0] += 1
    nome = nome or f"{chave}{_N[0]}"
    if chave == "morador":
        r = random.Random(hash((pos[0], pos[1])) & 0xffff)
        f = dict(camisa=r.choice(MORADORES), calca=r.choice(MORADORES[6:] + [(40, 50, 80)]),
                 cabelo=r.choice([(30, 20, 15), (90, 55, 30), (200, 200, 200), (20, 15, 10)]), pele=r.choice(PELES))
    else:
        f = dict(FICHAS[chave])
    f.update(mud)
    extras = f.pop("extras", [])
    raiz, ombro, pesc = B.personagem(nome, (pos[0], pos[1], pos[2] if len(pos) > 2 else 0.0), f["camisa"], f["calca"],
                                     pele=f.get("pele", (255, 205, 160)), cabelo=f.get("cabelo", (60, 40, 30)),
                                     giro=rad(giro), cabelo_branco=f.get("cabelo_branco", False),
                                     oculos=f.get("oculos", False), boca=boca)
    b = Boneco(raiz, ombro, pesc, nome)
    cab = f.get("cabelo", (60, 40, 30))

    def Hd(n, c, t, cor, **kw):
        return B.caixa(f"{nome}_{n}", pesc.matrix_world @ Vector(c), t, cor, pesc, **kw)

    def Tr(n, c, t, cor, **kw):
        return B.caixa(f"{nome}_{n}", raiz.matrix_world @ Vector(c), t, cor, raiz, **kw)
    for e in extras:
        if e == "rabo":
            Hd("rabo", (0, 0.55, 0.55), (0.3, 0.35, 0.6), cab)
        elif e == "cabelo_longo":
            Hd("longo", (0, 0.4, 0.25), (1.0, 0.2, 1.0), cab)
        elif e == "coque":
            Hd("coque", (0, 0.3, 1.08), (0.42, 0.42, 0.32), cab)
        elif e == "coque_cinza":
            Hd("coque", (0, 0.3, 1.08), (0.42, 0.42, 0.32), cab)
        elif e == "bigode":
            Hd("bigode", (0, -0.47, 0.36), (0.46, 0.05, 0.1), (70, 55, 45) if cab[0] < 150 else (220, 220, 220), bisel=0.01)
        elif e == "faixa":
            Hd("faixa", (0, 0, 0.78), (0.95, 0.95, 0.12), (250, 250, 250), bisel=0.01)
        elif e in ("bone_amarelo", "bone_preto"):
            c = (245, 200, 40) if e == "bone_amarelo" else (30, 30, 35)
            Hd("bone", (0, 0.02, 0.98), (0.98, 0.98, 0.22), c)
            Hd("aba", (0, -0.6, 0.9), (0.9, 0.45, 0.06), c, bisel=0.02)
        elif e == "avental":
            Tr("avental", (0, -0.27, 1.25), (0.8, 0.06, 1.3), (245, 245, 245), bisel=0.02)
        elif e == "barriga":
            Tr("barriga", (0, -0.3, 1.35), (0.85, 0.25, 0.6), f["camisa"], bisel=0.12)
        elif e == "colete":
            Tr("colete", (0, -0.27, 1.55), (1.02, 0.06, 0.9), (250, 120, 30), bisel=0.02)
    if escala != 1.0:
        raiz.scale = (escala, escala, escala); b.escala = escala
    bpy.context.view_layer.update()
    return b


def braco(b, ang=0.0, lado=0.0):
    """ang em graus: 0 = braço baixo, -90 = esticado pra frente, -170 = levantado."""
    b.ombro.rotation_euler = (rad(ang), rad(lado), 0)


def cabeca(b, giro=0.0, incl=0.0):
    b.pesc.rotation_euler = (rad(incl), 0, rad(giro))


def mover(b, x, y, z=None):
    b.raiz.location.x, b.raiz.location.y = x, y
    if z is not None:
        b.raiz.location.z = z


def andar(b, de, para, u, t, passo=7.0, altura=0.12):
    p = Vector((*de, 0)).lerp(Vector((*para, 0)), u)
    b.raiz.location = (p.x, p.y, b.base.z + abs(math.sin(t * passo)) * altura)
    b.raiz.rotation_euler.y = 0.06 * math.sin(t * passo)


def respira(b, t, f=1.0):
    b.raiz.location.z = b.base.z + 0.03 * math.sin(t * 2.2 * f)


def pula(b, t, alt=0.6, vel=6.0):
    b.raiz.location.z = b.base.z + abs(math.sin(t * vel)) * alt


def treme(b, t, f=0.05):
    b.raiz.location.x = b.base.x + f * math.sin(t * 41)


def acena(b, t):
    braco(b, -160 + 20 * math.sin(t * 9), 15 * math.sin(t * 9))


def celular(b, emit=1.5, cor=(120, 230, 150)):
    braco(b, -80)
    bpy.context.view_layer.update()
    tel = B.caixa(f"{b.nome}_tel", b.mao((0, -0.25, -0.95)), (0.36, 0.07, 0.62), (30, 30, 35), b.ombro, bisel=0.03)
    B.caixa(f"{b.nome}_tela", b.mao((0, -0.29, -0.95)), (0.3, 0.01, 0.52), cor, b.ombro, bisel=0, emit=emit)
    return tel


def na_mao(b, obj_fn, local=(0, -0.35, -1.0)):
    """Prende um objeto na mão direita (filho do ombro)."""
    bpy.context.view_layer.update()
    o = obj_fn(b.mao(local))
    pai = b.ombro
    for x in (o if isinstance(o, (list, tuple)) else [o]):
        bpy.context.view_layer.update()
        mw = x.matrix_world.copy(); x.parent = pai; x.matrix_world = mw
    return o


def dur(frase, extra=0.25):
    """Duração da cena: ritmo do take ElevenLabs do EP1 (50,24 s / 109 palavras), calculado em código."""
    import re
    return round(len(re.findall(r"[\wÀ-ú'-]+", frase)) * 50.24 / 109 + extra, 2)


def agrupar(nome, prefixos):
    g = grupo(nome)
    for o in list(bpy.data.objects):
        if o.parent is None and o != g and any(o.name.startswith(p) for p in prefixos):
            filho(o, g)
    return g


def balao(nome, c, corpo, tam=0.45, larg=None, cor=(255, 255, 255), letra=(25, 25, 30), rot=(90, 0, 0)):
    """Balão de fala/texto 3D virado para a câmera (-Y)."""
    g = grupo(nome, c)
    linhas = corpo.split("\n")
    larg = larg or max(1.6, max(len(x) for x in linhas) * tam * 0.78 + 0.9)
    alt = tam * (2.6 + 1.75 * (len(linhas) - 1))
    filho(cx(nome + "f", c, (larg, 0.15, alt), cor, bisel=0.12, emit=0.15), g)
    filho(cx(nome + "r", (c[0] - larg * 0.25, c[1], c[2] - alt / 2 - 0.05), (0.35, 0.14, 0.45), cor, bisel=0.05,
             rot=(0, rad(35), 0)), g)
    filho(texto(nome + "t", (c[0], c[1] - 0.1, c[2]), corpo, tam * 1.35, letra), g)
    return g


# ---------------------------------------------------------------- objetos simples
def cx(nome, c, t, cor, **kw):
    return B.caixa(nome, c, t, cor, **kw)


def grupo(nome, loc=(0, 0, 0), rot=(0, 0, 0)):
    return B.vazio(nome, loc, tuple(rad(a) for a in rot))


def filho(o, pai):
    bpy.context.view_layer.update()
    mw = o.matrix_world.copy(); o.parent = pai; o.matrix_world = mw
    return o


def esfera(nome, c, r, cor, emit=0.0, rough=0.5, seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=c, segments=seg, ring_count=seg // 2)
    o = bpy.context.active_object; o.name = nome
    o.data.materials.append(B.mat(cor, rough, emit))
    bpy.ops.object.shade_smooth()
    return o


def cilindro(nome, c, r, h, cor, rot=(0, 0, 0), emit=0.0, rough=0.5):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=c, rotation=tuple(rad(a) for a in rot), vertices=24)
    o = bpy.context.active_object; o.name = nome
    o.data.materials.append(B.mat(cor, rough, emit))
    return o


_FONTE = None


def texto(nome, c, corpo, tam=0.5, cor=(20, 20, 25), rot=(90, 0, 0), emit=0.0, extr=0.03):
    global _FONTE
    if _FONTE is None:
        _FONTE = bpy.data.fonts.load(FONTE or _achar_fonte("InterDisplay-Bold.otf"))
    bpy.ops.object.text_add(location=c, rotation=tuple(rad(a) for a in rot))
    o = bpy.context.active_object; o.name = nome
    o.data.body = corpo; o.data.font = _FONTE; o.data.size = tam
    o.data.align_x = "CENTER"; o.data.align_y = "CENTER"; o.data.extrude = extr
    o.data.materials.append(B.mat(cor, 0.5, emit))
    return o


def placa(nome, c, corpo, larg=3.0, alt=1.2, fundo=(30, 120, 70), letra=(250, 250, 250), poste=True, tam=0.38):
    g = grupo(nome, c)
    filho(cx(f"{nome}_f", (c[0], c[1], c[2]), (larg, 0.1, alt), fundo, bisel=0.04), g)
    filho(texto(f"{nome}_t", (c[0], c[1] - 0.07, c[2]), corpo, tam, letra), g)
    if poste:
        filho(cx(f"{nome}_p", (c[0], c[1] + 0.08, c[2] / 2 - alt / 4), (0.15, 0.15, c[2] - alt / 2), (120, 120, 125)), g)
    return g


def pacote(nome, c, s=1.0, cor=(190, 145, 95)):
    g = grupo(nome, c)
    filho(cx(nome + "a", c, (0.9 * s, 0.7 * s, 0.6 * s), cor, bisel=0.03), g)
    filho(cx(nome + "b", (c[0], c[1], c[2] + 0.001), (0.2 * s, 0.72 * s, 0.62 * s), (230, 210, 150), bisel=0.01), g)
    return g


def presente(nome, c, s=1.0, cor=(220, 50, 60), fita=(250, 215, 60)):
    g = grupo(nome, c)
    filho(cx(nome + "a", c, (s, s, s * 0.8), cor, bisel=0.04), g)
    filho(cx(nome + "b", c, (s * 0.22, s * 1.02, s * 0.82), fita, bisel=0.01), g)
    filho(cx(nome + "c", c, (s * 1.02, s * 0.22, s * 0.82), fita, bisel=0.01), g)
    filho(cx(nome + "d", (c[0], c[1], c[2] + s * 0.5), (s * 0.4, s * 0.2, s * 0.2), fita, bisel=0.05), g)
    return g


def sofa(nome, c, cor=(150, 90, 70), larg=4.0):
    g = grupo(nome, c)
    x, y, z = c
    filho(cx(nome + "a", (x, y, z + 0.45), (larg, 1.4, 0.6), cor, bisel=0.1), g)
    filho(cx(nome + "b", (x, y + 0.6, z + 1.1), (larg, 0.35, 1.2), cor, bisel=0.1), g)
    for s in (-1, 1):
        filho(cx(nome + f"c{s}", (x + s * (larg / 2 - 0.2), y, z + 0.8), (0.4, 1.4, 0.8), cor, bisel=0.1), g)
    return g


def mesa(nome, c, larg=3.0, prof=1.6, cor=(170, 120, 80), toalha=None):
    g = grupo(nome, c)
    x, y, z = c
    filho(cx(nome + "t", (x, y, z + 1.1), (larg, prof, 0.12), toalha or cor, bisel=0.03), g)
    for sx in (-1, 1):
        for sy in (-1, 1):
            filho(cx(nome + f"p{sx}{sy}", (x + sx * (larg / 2 - 0.15), y + sy * (prof / 2 - 0.15), z + 0.55),
                     (0.14, 0.14, 1.1), cor), g)
    return g


def haltere(nome, c, s=1.0, rot=(0, 0, 0)):
    g = grupo(nome, c)
    x, y, z = c
    filho(cilindro(nome + "b", c, 0.08 * s, 2.0 * s, (170, 170, 175), rot=(0, 90, 0), rough=0.3), g)
    for k in (-1, 1):
        filho(cilindro(nome + f"p{k}", (x + k * 0.85 * s, y, z), 0.45 * s, 0.25 * s, (40, 40, 45), rot=(0, 90, 0)), g)
        filho(cilindro(nome + f"q{k}", (x + k * 0.62 * s, y, z), 0.38 * s, 0.2 * s, (40, 40, 45), rot=(0, 90, 0)), g)
    g.rotation_euler = tuple(rad(a) for a in rot)
    return g


def arvore(nome, c, s=1.0, cor=(60, 150, 70)):
    g = grupo(nome, c)
    x, y, z = c
    filho(cx(nome + "t", (x, y, z + 0.6 * s), (0.4 * s, 0.4 * s, 1.2 * s), (110, 75, 45)), g)
    filho(cx(nome + "c", (x, y, z + 2.0 * s), (1.8 * s, 1.8 * s, 1.8 * s), cor, bisel=0.15), g)
    return g


def pinheiro(nome, c, s=1.0):
    g = grupo(nome, c)
    x, y, z = c
    filho(cx(nome + "t", (x, y, z + 0.3 * s), (0.4 * s, 0.4 * s, 0.6 * s), (110, 75, 45)), g)
    for i, (w_, h_) in enumerate(((2.2, 0.9), (1.7, 0.8), (1.2, 0.7), (0.7, 0.6))):
        filho(cx(nome + f"n{i}", (x, y, z + (0.9 + i * 0.75) * s), (w_ * s, w_ * s, h_ * s), (40, 130, 70), bisel=0.08), g)
    filho(cx(nome + "e", (x, y, z + 3.8 * s), (0.4 * s, 0.15 * s, 0.4 * s), (250, 215, 60), emit=1.0), g)
    r = random.Random(5)
    for i in range(10):
        a = r.uniform(0, 6.28); hh = r.uniform(0.9, 3.0); rr = (2.3 - hh * 0.55) / 2 * s
        filho(esfera(nome + f"b{i}", (x + math.cos(a) * rr, y + math.sin(a) * rr - 0.05, z + hh * s), 0.12 * s,
                     r.choice([(230, 50, 50), (250, 210, 60), (80, 140, 240)]), emit=0.6, seg=12), g)
    return g


def onibus(nome, c, cor=(240, 190, 40), giro=0.0, numero="47"):
    """Ônibus blocado; frente para -Y com giro 0."""
    g = grupo(nome, c)
    x, y, z = c
    filho(cx(nome + "c", (x, y, z + 1.9), (2.6, 10.0, 2.8), cor, bisel=0.15), g)
    for i in range(5):
        for s in (-1, 1):
            filho(cx(nome + f"j{i}{s}", (x + s * 1.31, y - 3.6 + i * 1.8, z + 2.4), (0.05, 1.4, 1.0), (40, 60, 80),
                     rough=0.1), g)
    filho(cx(nome + "pb", (x, y - 5.01, z + 2.4), (2.2, 0.05, 1.3), (40, 60, 80), rough=0.1), g)
    filho(cx(nome + "ld", (x, y - 5.02, z + 3.35), (1.6, 0.05, 0.4), (20, 20, 20)), g)
    filho(texto(nome + "n", (x, y - 5.07, z + 3.35), numero, 0.35, (255, 160, 30), emit=2.0), g)
    for sy in (-3.3, 3.3):
        for s in (-1, 1):
            filho(cilindro(nome + f"r{sy}{s}", (x + s * 1.3, y + sy, z + 0.55), 0.55, 0.4, (25, 25, 28), rot=(0, 90, 0)), g)
    g.rotation_euler.z = rad(giro)
    return g


def carro(nome, c, cor=(220, 60, 60), giro=0.0, taxi=False):
    g = grupo(nome, c)
    x, y, z = c
    filho(cx(nome + "c", (x, y, z + 0.75), (1.9, 3.8, 0.9), cor, bisel=0.12), g)
    filho(cx(nome + "t", (x, y + 0.2, z + 1.45), (1.6, 2.0, 0.6), (60, 80, 100), rough=0.1), g)
    if taxi:
        filho(cx(nome + "tx", (x, y + 0.2, z + 1.9), (0.7, 0.3, 0.3), (250, 250, 250), emit=0.8), g)
    for sy in (-1.2, 1.2):
        for s in (-1, 1):
            filho(cilindro(nome + f"r{sy}{s}", (x + s * 0.95, y + sy, z + 0.4), 0.4, 0.3, (25, 25, 28), rot=(0, 90, 0)), g)
    g.rotation_euler.z = rad(giro)
    return g


def sol_bola(nome, c, r=2.0, cor=(255, 200, 60), emit=3.0):
    return esfera(nome, c, r, cor, emit=emit, seg=32)


def gotas(ctx, centro, n=80, larg=3.0, alt=5.5, cor=(170, 200, 255)):
    lst = []
    r = random.Random(3)
    for i in range(n):
        g = cx(f"gota{i}", (0, 0, -50), (0.025, 0.025, 0.4), cor, bisel=0, rough=0.1, emit=0.6)
        g.visible_shadow = False
        lst.append((g, r.uniform(-larg, larg), r.uniform(-larg / 3, larg / 3), r.random()))
    ctx["gotas"] = (lst, centro, alt)
    return lst


def gotas_posar(ctx, t, vel=1.6):
    lst, c, alt = ctx["gotas"]
    for g, x, y, f in lst:
        z = alt - ((t * vel + f) % 1.0) * alt
        g.location = (c[0] + x, c[1] + y, c[2] + z)


def particulas(ctx, nome, n, cor, tam=0.25, area=(6, 4, 8), centro=(0, 0, 0), emit=0.5):
    lst = []
    r = random.Random(11)
    for i in range(n):
        o = cx(f"{nome}{i}", (0, 0, -50), (tam, tam, tam), cor, bisel=0.02, emit=emit)
        lst.append((o, r.uniform(-area[0] / 2, area[0] / 2), r.uniform(-area[1] / 2, area[1] / 2), r.random(),
                    r.uniform(0, 6.28)))
    ctx[nome] = (lst, centro, area)
    return lst


def particulas_cair(ctx, nome, t, vel=0.5):
    lst, c, area = ctx[nome]
    for o, x, y, f, a in lst:
        z = area[2] - ((t * vel + f) % 1.0) * area[2]
        o.location = (c[0] + x + 0.2 * math.sin(t * 2 + a), c[1] + y, c[2] + z)
        o.rotation_euler = (t * 2 + a, t * 3 + a, 0)


# ---------------------------------------------------------------- cenários
def rua():
    B.cenario()


def chao(cor=(120, 190, 90), tam=80):
    cx("chao", (0, 0, -0.05), (tam, tam, 0.1), cor, bisel=0, rough=0.9)


def comodo(parede=(240, 225, 200), piso=(190, 150, 110), larg=14, prof=10, alt=6, janela=True, porta=True,
           rodape=(150, 110, 80), luz=350):
    """Cômodo sem teto e sem parede da frente (câmera em -Y). Fundo em y = prof/2."""
    cx("piso", (0, 0, -0.05), (larg + 2, prof + 6, 0.1), piso, bisel=0, rough=0.7)
    cx("fundo", (0, prof / 2, alt / 2), (larg, 0.3, alt), parede, bisel=0, rough=0.9)
    for s in (-1, 1):
        cx(f"lado{s}", (s * larg / 2, 0, alt / 2), (0.3, prof, alt), parede, bisel=0, rough=0.9)
    cx("rodape", (0, prof / 2 - 0.16, 0.15), (larg, 0.05, 0.3), rodape, bisel=0)
    bg = bpy.context.scene.world.node_tree.nodes["Background"].inputs["Strength"]
    bg.default_value *= 0.55
    if janela:
        cx("jan", (3.2, prof / 2 - 0.17, 3.3), (2.6, 0.06, 2.0), (170, 215, 255), rough=0.1, emit=0.6)
        cx("janm", (3.2, prof / 2 - 0.2, 3.3), (2.8, 0.04, 0.12), (250, 250, 250))
        cx("janv", (3.2, prof / 2 - 0.2, 3.3), (0.12, 0.04, 2.2), (250, 250, 250))
    if porta:
        cx("porta", (-4.2, prof / 2 - 0.18, 1.6), (1.6, 0.08, 3.2), (140, 95, 60), bisel=0.03)
        cx("macaneta", (-3.65, prof / 2 - 0.25, 1.6), (0.15, 0.1, 0.15), (230, 200, 80))
    # luz de teto suave
    lz = bpy.data.lights.new("teto", "AREA"); lz.energy = luz; lz.size = 8
    o = bpy.data.objects.new("teto", lz); bpy.context.scene.collection.objects.link(o)
    o.location = (0, -1, alt + 3)


def quintal(muro=(225, 215, 195)):
    chao((115, 185, 85))
    cx("piso_q", (0, 0, 0.0), (12, 10, 0.12), (200, 170, 140), bisel=0, rough=0.8)
    cx("muro", (0, 7, 1.2), (30, 0.4, 2.4), muro, bisel=0.05)
    for i in range(-3, 4):
        arvore(f"arv{i}", (i * 4.5, 10, 0), s=1.3)


def estrada(km=None):
    chao((125, 185, 90), 400)
    cx("asfalto", (0, 60, 0.01), (6, 300, 0.1), (75, 80, 92), bisel=0, rough=0.8)
    for i in range(60):
        cx(f"fx{i}", (0, -20 + i * 5, 0.07), (0.25, 2.0, 0.02), (245, 245, 245), bisel=0)
    for i in range(8):
        for s in (-1, 1):
            arvore(f"ae{i}{s}", (s * (8 + (i * 7) % 5), 5 + i * 14, 0), s=1.2 + (i % 3) * 0.2)
    for i, x in enumerate((-60, -30, 0, 35, 70)):
        cx(f"morro{i}", (x, 200, 6), (40, 30, 24), (95, 150, 105), bisel=2.0, rough=0.9)


def ponto(numero="47"):
    rua()
    x, y = 3.4, -1.0
    cx("pt_teto", (x, y, 3.3), (1.6, 4.2, 0.15), (70, 110, 160), bisel=0.03)
    cx("pt_fundo", (x + 0.75, y, 1.8), (0.08, 4.0, 2.6), (180, 220, 240), rough=0.1)
    cx("pt_banco", (x + 0.4, y, 0.75), (0.6, 3.0, 0.12), (140, 100, 60))
    cx("pt_poste", (x - 0.7, y - 2.3, 1.8), (0.12, 0.12, 3.6), (120, 120, 125))
    cx("pt_placa", (x - 0.7, y - 2.3, 3.6), (0.1, 0.9, 0.9), (30, 110, 190))
    texto("pt_num", (x - 0.77, y - 2.3, 3.6), numero, 0.45, (255, 255, 255), rot=(90, 0, -90), emit=0.5)


# ---------------------------------------------------------------- render
EPISODIOS = "episodios"  # pasta de episódios do canal; --canal troca (padrão: Canal 3, pastas de sempre)


# ---------------------------------------------------------------- acabamento e física (qualquer canal, opcional)
def cromado(cor=(205, 210, 218), rough=0.22, nome=None):
    """Metal escovado/cromado de verdade (metálico 1): ralo, torneira, panela."""
    k = nome or f"cromo_{cor}_{rough}"
    if k in bpy.data.materials:
        return bpy.data.materials[k]
    m = bpy.data.materials.new(k); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = tuple((c / 255) ** 2.2 for c in cor) + (1,)
    b.inputs["Metallic"].default_value = 1.0
    b.inputs["Roughness"].default_value = rough
    return m


def texturizar(forca=0.07, escala=6.0, relevo=0.12, rough=0.08):
    """Textura em todos os materiais da cena: variação leve de cor e de brilho e um relevo fino (ruído procedural,
    grátis, sem imagem). Tira o aspecto de plástico liso. Rodar no fim do montar da cena."""
    for m in list(bpy.data.materials):
        if not m.use_nodes or m.get("textura"):
            continue
        nt = m.node_tree; b = nt.nodes.get("Principled BSDF")
        if b is None or b.inputs["Emission Strength"].default_value > 0 or b.inputs["Metallic"].default_value > 0.5:
            continue
        co = nt.nodes.new("ShaderNodeTexCoord")
        nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = escala
        nz.inputs["Detail"].default_value = 4.0; nz.inputs["Roughness"].default_value = 0.55
        nt.links.new(co.outputs["Object"], nz.inputs["Vector"])
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value = 0.3; mr.inputs["From Max"].default_value = 0.7
        mr.inputs["To Min"].default_value = 1 - forca; mr.inputs["To Max"].default_value = 1 + forca * 0.6
        nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
        cor = tuple(b.inputs["Base Color"].default_value)
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
        mix.inputs["Factor"].default_value = 1.0
        mix.inputs[6].default_value = cor
        cc = nt.nodes.new("ShaderNodeCombineColor")
        for i in range(3):
            nt.links.new(mr.outputs["Result"], cc.inputs[i])
        nt.links.new(cc.outputs["Color"], mix.inputs[7])
        nt.links.new(mix.outputs[2], b.inputs["Base Color"])
        r0 = b.inputs["Roughness"].default_value
        rr = nt.nodes.new("ShaderNodeMapRange")
        rr.inputs["To Min"].default_value = max(0.0, r0 - rough); rr.inputs["To Max"].default_value = min(1.0, r0 + rough)
        nt.links.new(nz.outputs["Fac"], rr.inputs["Value"]); nt.links.new(rr.outputs["Result"], b.inputs["Roughness"])
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = relevo
        bp.inputs["Distance"].default_value = 0.02
        nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
        m["textura"] = 1


class Queda:
    """Tampa com dobradiça caindo por gravidade: acelera, bate, quica cada vez menos e assenta (física de verdade,
    não curva de animação). ang0 = graus a partir de fechada; queda = segundos da queda livre até bater."""

    def __init__(self, ang0=86.0, queda=0.55, e=0.32, passo=1 / 1200):
        self.passo, self.e, self.ang0 = passo, e, ang0
        lo, hi = 1.0, 400.0                      # acha a gravidade (k) que dá esse tempo de queda
        for _ in range(40):
            k = (lo + hi) / 2
            lo, hi = (k, hi) if self._tempo_ate_bater(k) > queda else (lo, k)
        self.k = (lo + hi) / 2
        self.tab = self._simular(3.0)

    def _tempo_ate_bater(self, k):
        f, v, t = math.radians(self.ang0), 0.0, 0.0
        while f > 0 and t < 5:
            v -= k * math.cos(f) * self.passo; f += v * self.passo; t += self.passo
        return t

    def _simular(self, dur):
        f, v, out = math.radians(self.ang0), 0.0, []
        for i in range(int(dur / self.passo) + 1):
            out.append(f)
            v -= self.k * math.cos(f) * self.passo; f += v * self.passo
            if f <= 0 and v < 0:
                f = 0.0; v = -v * self.e
                if v < 0.15:
                    v = 0.0
        return out

    def __call__(self, t):
        """Ângulo (graus a partir de fechada) t segundos depois de soltar (t < 0: ainda parada aberta)."""
        if t <= 0:
            return self.ang0
        i = min(len(self.tab) - 1, int(t / self.passo))
        return math.degrees(self.tab[i])


def vida(b, t, forca=1.0):
    """Corpo vivo parado: respira, transfere o peso de um pé para o outro e gira um pouco (nada de boneco estátua)."""
    respira(b, t)
    b.raiz.rotation_euler.y = math.radians(1.6 * forca) * math.sin(t * 1.25)
    b.raiz.rotation_euler.z = b.giro + math.radians(2.0 * forca) * math.sin(t * 0.7 + 1.1)
    b.raiz.location.x = b.base.x + 0.025 * forca * math.sin(t * 1.25)


def camera_mao(ctx, t, forca=1.0):
    """Câmera na mão, bem de leve (deriva lenta, sem tremer): a imagem respira junto com a cena."""
    c = ctx["cam"]
    c.location.x += 0.035 * forca * math.sin(t * 0.83 + 0.4)
    c.location.z += 0.025 * forca * math.sin(t * 0.61 + 2.0)
    c.rotation_euler.z += math.radians(0.35 * forca) * math.sin(t * 0.52 + 1.3)


# ---------------------------------------------------------------- tempo da voz (qualquer canal)
def tempos_da_voz(pasta_ep):
    """audio/tempos_voz.json do episódio (scripts/tempos_voz.py: medido da voz gravada) ou None se ainda não há voz."""
    p = os.path.join(pasta_ep, "audio", "tempos_voz.json")
    return json.load(open(p, encoding="utf-8")) if os.path.isfile(p) else None


class Encaixe:
    """Relógio da cena -> relógio da animação, liso: marcas [(t_cena, t_anim), ...] ligadas por cúbica monótona
    (Fritsch–Carlson). A velocidade muda sem tranco, cada quadro cai num instante exato (nada de acelerar o vídeo
    pronto, que repete ou pula quadro) e dá para pôr cada ação em cima da palavra que a voz diz."""

    def __init__(self, marcas):
        self.x = [float(a) for a, _ in marcas]; self.y = [float(b) for _, b in marcas]
        n = len(self.x)
        d = [(self.y[i + 1] - self.y[i]) / (self.x[i + 1] - self.x[i]) for i in range(n - 1)]
        if any(v <= 0 for v in d):
            raise ValueError(f"marcas do encaixe precisam subir sempre: {marcas}")
        m = [d[0]] + [(d[i - 1] + d[i]) / 2 for i in range(1, n - 1)] + [d[-1]]
        for i in range(n - 1):
            a, b = m[i] / d[i], m[i + 1] / d[i]
            if a * a + b * b > 9:
                k = 3 / math.sqrt(a * a + b * b); m[i] = k * a * d[i]; m[i + 1] = k * b * d[i]
        self.m = m

    def __call__(self, t):
        x, y, m = self.x, self.y, self.m
        if t <= x[0]:
            return y[0] + m[0] * (t - x[0])
        if t >= x[-1]:
            return y[-1] + m[-1] * (t - x[-1])
        i = max(k for k in range(len(x) - 1) if x[k] <= t)
        h = x[i + 1] - x[i]; s = (t - x[i]) / h
        return ((2 * s ** 3 - 3 * s ** 2 + 1) * y[i] + (s ** 3 - 2 * s ** 2 + s) * h * m[i]
                + (-2 * s ** 3 + 3 * s ** 2) * y[i + 1] + (s ** 3 - s ** 2) * h * m[i + 1])

    def velocidades(self):
        return [round(v, 2) for v in self.m]

    def cena(self, t_anim):
        """Inverso: em que instante da cena a animação chega em t_anim."""
        a, b = self.x[0] - 60, self.x[-1] + 60
        for _ in range(60):
            c = (a + b) / 2
            a, b = (c, b) if self(c) < t_anim else (a, c)
        return (a + b) / 2


def encaixar(posar, marcas):
    """posar(ctx, t, u) rodando no relógio do Encaixe; o u (câmera) continua o da cena, que já dura o tempo da fala."""
    e = Encaixe(marcas)

    def p(ctx, t, u):
        return posar(ctx, e(t), u)
    p.encaixe = e
    return p


def pasta_episodios(nome_canal=None):
    """Pasta de episódios do canal pedido (canais/<slug>/canal.json). Sem canal: a do Canal 3, como sempre."""
    if not nome_canal:
        return "episodios"
    import canal as canais
    return canais.caminho(canais.resolver(nome_canal), "episodios")


def carregar(ep):
    p = os.path.join(EPISODIOS, ep, "cenas", f"cena_{ep}.py")
    spec = importlib.util.spec_from_file_location(f"cena_{ep}", p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def render_cena(ep, cena, fps, saida_dir, quadro_t=None):
    ctx = cena["montar"]()
    pos = cena.get("posar")
    dur = cena["dur"]
    if quadro_t is not None:
        if pos:
            pos(ctx, quadro_t, min(1.0, quadro_t / dur))
        out = os.path.abspath(os.path.join(saida_dir, f"teste_c{cena['n']:02d}.png"))
        bpy.context.scene.render.filepath = out
        bpy.ops.render.render(write_still=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out, "-vf", f"scale={W}:{H}:flags=lanczos", out + ".png"],
                       check=True)
        os.replace(out + ".png", out)
        return out
    d = tempfile.mkdtemp(prefix=f"{ep}c{cena['n']}_")
    n = max(2, int(math.ceil(dur * fps - 1e-3)))
    t0 = time.time()
    for i in range(n):
        t = i / fps
        if pos:
            pos(ctx, t, min(1.0, t / dur))
        bpy.context.scene.render.filepath = os.path.join(d, f"f_{i:05d}.png")
        bpy.ops.render.render(write_still=True)
    if fps != 30:
        print(f"  aviso: render a {fps} q/s é RASCUNHO (quadro repetido = vídeo travado); o final é --fps 30", flush=True)
    clip = os.path.join(saida_dir, f"c{cena['n']:02d}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(d, "f_%05d.png"),
                    "-vf", f"scale={W}:{H}:flags=lanczos,fps=30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                    "-movflags", "+faststart", clip], check=True)
    shutil.rmtree(d, ignore_errors=True)
    info = {"cena": cena["n"], "frase": cena["frase"], "dur_s": dur, "quadros": n, "fps_render": fps, "rascunho": fps != 30,
            "seg_por_quadro": round((time.time() - t0) / n, 2), "arquivo": os.path.relpath(clip).replace(os.sep, "/")}
    json.dump(info, open(clip.replace(".mp4", ".json"), "w"), ensure_ascii=False, indent=1)
    return clip


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("ep"); a.add_argument("--amostras", type=int, default=8); a.add_argument("--fps", type=int, default=30)
    a.add_argument("--so", type=int); a.add_argument("--quadro", type=int); a.add_argument("--t", type=float, default=1.0)
    a.add_argument("--refazer", action="store_true")
    a.add_argument("--canal", help="c1..c4 ou apelido; sem ele, Canal 3 (episodios/)")
    a = a.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else None)  # aceita "blender -b --python script.py -- args"
    os.environ["AMOSTRAS"] = str(a.amostras)
    EPISODIOS = pasta_episodios(a.canal)
    m = carregar(a.ep)
    saida = os.path.join(EPISODIOS, a.ep, "cenas")
    for c in m.CENAS():
        if a.quadro is not None:
            if c["n"] == a.quadro:
                print(render_cena(a.ep, c, a.fps, saida, quadro_t=a.t))
            continue
        if a.so is not None and c["n"] != a.so:
            continue
        alvo = os.path.join(saida, f"c{c['n']:02d}.mp4")
        if os.path.exists(alvo) and not a.refazer:
            print("já existe", alvo); continue
        print(time.strftime("%H:%M:%S"), a.ep, "cena", c["n"], "dur", c["dur"], flush=True)
        render_cena(a.ep, c, a.fps, saida)
        print(time.strftime("%H:%M:%S"), "ok", alvo, flush=True)
