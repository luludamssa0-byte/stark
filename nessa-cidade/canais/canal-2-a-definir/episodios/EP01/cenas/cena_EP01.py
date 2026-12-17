"""Canal 2 · EP01 · Por onde o escorpião entra. Mesmo motor 3D low poly de todos os canais; só o roteiro muda.
Uma cena por fala. Com voz (audio/tempos_voz.json, de scripts/tempos_voz.py): cada cena dura a fala gravada e a
animação é encaixada nas palavras (MARCAS + motor_ep.encaixar). Sem voz: duração = faixa de "tempos" do roteiro.

Rodar da pasta nessa-cidade/:
  python scripts/qa_cenas.py EP01 --canal c2          # todos os quadros, sem render: tem que dar PASSA
  python scripts/motor_ep.py EP01 --canal c2 --amostras 8   # 30 q/s de verdade
  python scripts/qa_video.py --canal c2 EP01          # quadro a quadro do vídeo: tem que dar PASSA

v2 (16/12, correção da Lulu: vídeo travado, escorpião saindo do quadro e atravessando as coisas):
  - todo movimento por pontos com tempo (posição e rumo suaves, patas andando, nada gira ou pula num quadro);
  - o escorpião anda de frente para onde vai, para antes do obstáculo e fica sempre no quadro;
  - peças que mexem têm a origem no próprio pivô (dobradiça, quadril da pata, ponta do silicone).
"""
import json, math, os, re
from mathutils import Matrix
from motor_ep import *  # noqa: F401,F403
import motor_ep as M

R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roteiro.json"), encoding="utf-8"))
F = [f[2] for f in R["frases"]]


def _dur(i):
    n = [float(x) for x in re.findall(r"\d+(?:[.,]\d+)?", R["tempos"][i].replace(",", "."))]
    return round(n[-1] - n[0], 2)


# Personagem da equipe do Canal 2 (proposta visual; a Lulu troca as cores quando quiser).
M.FICHAS["equipe"] = dict(camisa=(40, 120, 200), calca=(45, 50, 70), cabelo=(40, 28, 20), pele=(200, 145, 105),
                          extras=["bone_preto"])

AMARELO = (225, 175, 60)     # escorpião-amarelo (cor do bicho, sem nome científico na tela)
AMARELO_E = (200, 150, 50)
MARROM = (120, 80, 50)
AZULEJO = (225, 235, 240)
NOITE = dict(ceu=(0.08, 0.1, 0.22), forca=0.35, sol=0.6, sol_rot=(60, 0, 30))


# ---------------------------------------------------------------- tempo e pivô
def faixa(x, a, b):
    return max(0.0, min(1.0, (x - a) / (b - a)))


def suave(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def origem(o, p):
    """Põe a origem de uma peça recém-criada (matriz identidade) no ponto p do mundo: é em volta dela que gira/escala."""
    p = Vector(p)
    o.data.transform(Matrix.Translation(-p)); o.location = p
    return o


def rumo(a, b):
    """Giro (graus) para o escorpião, que nasce olhando para -Y, olhar de a para b."""
    return math.degrees(math.atan2(b[0] - a[0], -(b[1] - a[1])))


def _interp(pontos, t):
    """pontos = [(t, x, y, z, giro, incl), ...]: posição e ângulos suaves entre os pontos (ângulo pelo lado mais curto)."""
    if t <= pontos[0][0]:
        return list(pontos[0][1:])
    for a, b in zip(pontos, pontos[1:]):
        if t <= b[0]:
            e = suave((t - a[0]) / (b[0] - a[0]))
            out = []
            for i, (va, vb) in enumerate(zip(a[1:], b[1:])):
                d = ((vb - va + 180) % 360 - 180) if i >= 3 else (vb - va)
                out.append(va + d * e)
            return out
    return list(pontos[-1][1:])


# ---------------------------------------------------------------- escorpião
PATAS = {}


def escorpiao(nome, c, s=1.0, giro=0.0):
    """Escorpião low poly: corpo, cauda em arco com ferrão, pinças e 8 patas com quadril. Frente em -Y antes do giro.
    A origem do grupo fica no chão, embaixo do meio do corpo."""
    x, y, z = c
    g = grupo(nome, c)
    PATAS[nome] = []

    def P(n, d, t, cor=AMARELO, piv=None, **kw):
        o = cx(f"{nome}_{n}", (x + d[0] * s, y + d[1] * s, z + d[2] * s), tuple(v * s for v in t), cor, **kw)
        pv = piv if piv is not None else d
        origem(o, (x + pv[0] * s, y + pv[1] * s, z + pv[2] * s))
        return filho(o, g)

    P("corpo", (0, 0, 0.13), (0.34, 0.6, 0.14), bisel=0.05)
    P("cab", (0, -0.36, 0.13), (0.28, 0.2, 0.12), AMARELO_E, bisel=0.04)
    for i, (cy, cz) in enumerate(((0.4, 0.17), (0.56, 0.31), (0.63, 0.51), (0.58, 0.71), (0.45, 0.85), (0.29, 0.89))):
        P(f"c{i}", (0, cy, cz), (0.17 - i * 0.01, 0.2, 0.17 - i * 0.01), bisel=0.04)
    P("ferrao", (0, 0.16, 0.81), (0.09, 0.2, 0.09), (70, 40, 25), bisel=0.02, rot=(0.7, 0, 0))
    for sd in (-1, 1):
        P(f"br{sd}", (sd * 0.3, -0.5, 0.13), (0.08, 0.3, 0.08), bisel=0.02)
        P(f"pi{sd}", (sd * 0.36, -0.72, 0.13), (0.16, 0.2, 0.12), AMARELO_E, bisel=0.04)
        for k in range(4):
            a = sd * (0.6 - k * 0.4)
            cxk, cyk = sd * 0.27, -0.2 + k * 0.15
            quadril = (cxk - sd * 0.13 * math.cos(a), cyk - sd * 0.13 * math.sin(a), 0.07)
            o = P(f"p{sd}{k}", (cxk, cyk, 0.07), (0.26, 0.04, 0.04), MARROM, piv=quadril, bisel=0, rot=(0, 0, a))
            PATAS[nome].append((o, (k + (sd > 0)) % 2 * math.pi))
    return g


def mostrar(g, sim=True):
    """Esconde/mostra o grupo E cada peça (no Blender, esconder o pai não esconde os filhos)."""
    for o in [g] + list(g.children_recursive):
        o.hide_render = not sim


def pose_escorpiao(g, t, pontos):
    """Põe o escorpião no tempo t: posição/rumo/inclinação pelos pontos; patas e balanço só quando anda."""
    x, y, z, giro, incl = _interp(pontos, t)
    x0, y0, z0, _, _ = _interp(pontos, t - 1 / 30)
    vel = math.dist((x, y, z), (x0, y0, z0)) * 30
    amp = min(1.0, vel / 0.5)
    g.location = (x, y, z + 0.01 * amp * abs(math.sin(t * 16)))
    g.rotation_euler = (rad(-incl), 0, rad(giro))
    for o, fase in PATAS.get(g.name, []):
        o.rotation_euler.z = 0.3 * amp * math.sin(t * 16 + fase)


# ---------------------------------------------------------------- cenários e objetos deste episódio
def banheiro():
    comodo(parede=AZULEJO, piso=(200, 210, 215), rodape=(170, 185, 195), janela=True, porta=False, luz=300)
    for i in range(-3, 4):  # rejunte do piso: porcelanato grande, o ralo ocupa só o meio de uma peça
        cx(f"rj{i}", (i * 3.2 + 1.6, 0, 0.003), (0.035, 16, 0.006), (150, 160, 166), bisel=0)
        cx(f"rk{i}", (0, i * 3.2 + 1.6, 0.003), (16, 0.035, 0.006), (150, 160, 166), bisel=0)
    cx("box", (4.5, 3.6, 2.5), (0.08, 2.6, 5.0), (190, 225, 240), rough=0.05)


def ralo(c=(0, 0, 0), r=1.0):
    """Ralo aberto DE VERDADE: furo no piso (e no rejunte e no aro) e um cano escuro embaixo. O bicho sobe de dentro
    do cano inteiro, sem peça boiando em cima de um disco pintado."""
    x, y, z = c
    aro = cx("ralo_aro", (x, y, z + 0.006), (2 * r + 0.5, 2 * r + 0.5, 0.012), (200, 200, 205), bisel=0.004)
    aro.data.materials[0] = cromado(rough=0.34)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=1.6, location=(x, y, z - 0.8), vertices=32, end_fill_type="NOTHING")
    cano = bpy.context.active_object; cano.name = "ralo_cano"
    cano.data.materials.append(M.B.mat((22, 22, 26), 0.9))
    cilindro("ralo_fundo", (x, y, z - 1.6), r, 0.02, (10, 10, 12), rough=0.9)
    furo = cilindro("ralo_furo", (x, y, z), r - 0.002, 0.6, (0, 0, 0))
    furo.hide_render = True; furo.hide_viewport = True
    for o in [aro] + [o for o in bpy.data.objects if o.name == "piso" or o.name.startswith(("rj", "rk"))]:
        if o.type != "MESH":
            continue
        bpy.context.view_layer.update()
        mn = [o.matrix_world @ Vector(v) for v in o.bound_box]
        if min(p.x for p in mn) > x + r or max(p.x for p in mn) < x - r or min(p.y for p in mn) > y + r or max(p.y for p in mn) < y - r:
            continue
        md = o.modifiers.new("furo", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = furo; md.solver = "EXACT"


def tampa_ralo(c=(0, 0, 0)):
    """Grelha de ralo de banheiro: placa quadrada cromada com fendas e dobradiça atrás (y+); gira no X (negativo
    abre). Fechada, deita em cima da moldura sem entrar nela."""
    x, y, z = c
    L, e = 2.3, 0.05
    g = grupo("tampa", (x, y + L / 2, z + 0.017 + e / 2))
    pl = filho(cx("tampa_d", (x, y, z + 0.017 + e / 2), (L, L, e), (205, 210, 218), bisel=0.012), g)
    pl.data.materials[0] = cromado(rough=0.34)
    for i in range(7):   # fendas da grelha (a água passa; o bicho não): aparecem dos dois lados, a grelha é vazada
        for lado, zz in (("c", z + 0.017 + e + 0.002), ("b", z + 0.017 - 0.002)):
            filho(cx(f"tampa_f{lado}{i}", (x - 0.81 + i * 0.27, y, zz), (0.1, 1.55, 0.005), (25, 27, 30),
                     bisel=0, rough=0.9), g)
    filho(cx("tampa_dob", (x, y + L / 2 - 0.05, z + 0.017 + e / 2 + 0.01), (0.9, 0.1, e), (180, 185, 192), bisel=0.01), g)
    return g


def sapato(nome, c, cor=(60, 60, 70)):
    g = grupo(nome, c)
    x, y, z = c
    filho(cx(nome + "_sola", (x, y, z), (0.5, 1.3, 0.12), (240, 240, 240), bisel=0.04), g)
    filho(cx(nome + "_corpo", (x, y + 0.2, z + 0.25), (0.5, 0.9, 0.38), cor, bisel=0.12), g)
    filho(cx(nome + "_bico", (x, y - 0.45, z + 0.15), (0.48, 0.4, 0.18), cor, bisel=0.08), g)
    filho(cx(nome + "_boca", (x, y + 0.35, z + 0.445), (0.36, 0.5, 0.012), (25, 25, 30), bisel=0), g)
    return g


def barata(nome, c, giro=0):
    g = grupo(nome, c)
    x, y, z = c
    filho(cx(nome + "_c", (x, y, z + 0.08), (0.22, 0.42, 0.1), (110, 60, 30), bisel=0.05, rough=0.25), g)
    for sd in (-1, 1):
        for k in range(3):
            filho(cx(f"{nome}_p{sd}{k}", (x + sd * 0.17, y - 0.12 + k * 0.12, z + 0.03), (0.16, 0.02, 0.02),
                     (70, 40, 20), bisel=0), g)
        filho(cx(f"{nome}_a{sd}", (x + sd * 0.06, y - 0.35, z + 0.1), (0.02, 0.3, 0.02), (70, 40, 20), bisel=0,
                 rot=(0, 0, sd * 0.4)), g)
    g.rotation_euler.z = rad(giro)
    return g


def silicone(c):
    """Tubo de silicone com a origem na PONTA do bico: é a ponta que corre pela fresta.
    O corpo sai da ponta para trás, para a câmera e para cima (nunca encosta na parede)."""
    g = grupo("tubo", c)
    d = Vector((-0.25, -0.45, 0.86)).normalized()
    ponta = Vector(c)
    bico_c = ponta + d * 0.22
    corpo_c = ponta + d * (0.44 + 0.4)
    rot = d.to_track_quat("Z", "Y").to_euler()
    for nm, cc, r, h, cor in (("tubo_bico", bico_c, 0.05, 0.44, (240, 120, 40)),
                              ("tubo_corpo", corpo_c, 0.15, 0.8, (245, 245, 248)),
                              ("tubo_fundo", ponta + d * 1.28, 0.11, 0.08, (200, 60, 50))):
        o = cilindro(nm, tuple(cc), r, h, cor)
        o.rotation_euler = rot
        filho(o, g)
    return g


def massa(nome, de, ate, grossa=0.075):
    """Cordão de silicone entre dois pontos; escala de 0 a 1 a partir de 'de' (origem em 'de')."""
    de, ate = Vector(de), Vector(ate)
    meio = (de + ate) / 2; v = ate - de
    tam = (abs(v.x) + grossa, abs(v.y) + grossa, abs(v.z) + grossa)
    o = cx(nome, tuple(meio), tam, (252, 252, 250), bisel=0.03, rough=0.3)
    origem(o, de)
    return o


# ---------------------------------------------------------------- cenas
S1 = 0.85


def c1():  # gancho: o escorpião sai do ralo aberto
    ctx = base(ceu=(0.5, 0.6, 0.75), forca=0.9); banheiro()
    ralo((0, 0, 0))
    ctx["esc"] = escorpiao("esc", (0, 0.1, -1.2), S1)
    return ctx


Z1 = -0.02   # patas a 2 cm do piso: passam por cima do aro (1,2 cm) sem raspar
P1 = [(0.00, 0.0, 0.0, -0.75, 0, 62), (1.00, 0.0, -0.3, -0.1, 0, 35),
      (1.65, 0.0, -0.85, Z1, 0, 0), (2.45, 0.0, -1.4, Z1, 0, 0), (3.00, 0.0, -1.4, Z1, 0, 0)]


def p1(ctx, t, u):
    camera(ctx, (2.0, -5.0, 2.7), (1.5, -4.3, 2.2), (0, -0.6, 0.3), u, lente=32)
    pose_escorpiao(ctx["esc"], t, P1)


def c2():  # ralo: tampa que fecha; à noite, fechado
    ctx = base(ceu=(0.5, 0.6, 0.75), forca=0.9); banheiro()
    ralo((0, 0, 0))
    ctx["tampa"] = tampa_ralo((0, 0, 0))
    ctx["tampa"].rotation_euler.x = rad(-86)
    ctx["eq"] = boneco("equipe", (1.8, 1.5, 0.06), giro=-30)
    ctx["jan"] = bpy.data.objects["jan"]
    return ctx


def p2(ctx, t, u):
    camera(ctx, (1.4, -7.1, 3.8), (1.1, -6.3, 3.3), (0.7, 0.4, 1.05), u, lente=30)
    # 1,25 s a grelha cai por gravidade (bate ~1,8 s, quica e assenta); 4,0–5,4 s anoitece; à noite ela treme (o bicho
    # embaixo) e não abre
    queda = QUEDA_RALO(t - 1.25)
    treme = 0.0
    # cada batida sobe e desce suave (seno ao quadrado, 6 quadros ou mais por batida): sem quadro parado no meio
    for a, b, k in ((5.9, 6.5, 3), (6.9, 7.3, 2)):
        if a <= t <= b:
            x = (t - a) / (b - a)
            treme = 7.0 * math.sin(x * math.pi * k) ** 2 * math.sin(x * math.pi)
    ctx["tampa"].rotation_euler.x = rad(-queda - treme)
    aponta = suave(faixa(t, 0.3, 0.9)) * (1 - suave(faixa(t, 2.6, 3.2)))
    braco(ctx["eq"], -12 - 68 * aponta, -35 * aponta)
    vida(ctx["eq"], t)
    cabeca(ctx["eq"], 0, 10 * suave(faixa(t, 0.3, 0.9)))
    noite = suave(faixa(t, 4.0, 5.4))
    ctx["mundo"].inputs["Strength"].default_value = 0.9 * 0.55 * (1 - 0.75 * noite)
    ctx["sol"].data.energy = 3.0 * (1 - 0.8 * noite)
    ctx["jan"].active_material = M.B.mat((int(170 - 140 * noite), int(215 - 175 * noite), int(255 - 160 * noite)), 0.1, 0.6)


def porta_cena(ctx):
    chao((120, 185, 90))
    cx("piso_casa", (0, 3, 0.0), (14, 6, 0.12), (190, 150, 110), bisel=0)
    cx("calcada", (0, -3, 0.0), (14, 6, 0.06), (170, 170, 165), bisel=0)
    cx("parede", (0, 0, 3.2), (14, 0.4, 6.4), (240, 220, 190), bisel=0)
    cx("batente_e", (-1.2, -0.25, 1.9), (0.2, 0.12, 3.8), (250, 250, 250), bisel=0.02)
    cx("batente_d", (1.2, -0.25, 1.9), (0.2, 0.12, 3.8), (250, 250, 250), bisel=0.02)
    # porta erguida: deixa o vão de baixo à mostra
    ctx["porta"] = cx("porta", (0, -0.1, 2.1), (2.2, 0.15, 3.6), (150, 95, 55), bisel=0.03)
    cx("macan", (0.75, -0.22, 2.0), (0.14, 0.1, 0.14), (230, 200, 80))
    cx("vao", (0, 0.0, 0.17), (2.2, 0.4, 0.22), (12, 12, 15), bisel=0)
    cilindro("vaso", (-3.0, -1.2, 0.45), 0.45, 0.9, (190, 100, 70))
    esfera("folhas", (-3.0, -1.2, 1.3), 0.7, (70, 150, 70), seg=8)


S3 = 0.8
Z3 = 0.03 - 0.035 * S3            # calçada: topo em z 0,03
A3, B3, C3 = (1.55, -2.75), (0.35, -1.3), (0.75, -2.35)


def c3():  # vão embaixo da porta; veda-porta de borracha
    ctx = base(**NOITE); porta_cena(ctx)
    lz = bpy.data.lights.new("poste", "POINT"); lz.energy = 900
    o = bpy.data.objects.new("poste", lz); bpy.context.scene.collection.objects.link(o); o.location = (2.5, -4, 4.5)
    ctx["esc"] = escorpiao("esc", (*A3, Z3), S3)
    ctx["veda"] = cx("veda", (0, -0.245, 0.15), (2.2, 0.13, 0.22), (40, 40, 45), bisel=0.05, rough=0.8)
    ctx["veda"].location.x = -3.6
    return ctx


g_ida, g_volta = rumo(A3, B3), rumo(B3, C3)
P3 = [(0.0, *A3, Z3, g_ida, 0), (0.3, *A3, Z3, g_ida, 0), (3.0, *B3, Z3, g_ida, 0),
      (3.3, *B3, Z3, g_ida, 0), (3.55, B3[0] - 0.05, B3[1] + 0.12, Z3, g_ida, 0), (3.8, *B3, Z3, g_ida, 0),
      (4.05, B3[0] - 0.05, B3[1] + 0.12, Z3, g_ida, 0), (4.3, *B3, Z3, g_ida, 0),
      (4.9, *B3, Z3, g_volta, 0), (6.6, *C3, Z3, g_volta, 0), (7.0, *C3, Z3, g_volta, 0)]


def p3(ctx, t, u):
    camera(ctx, (2.2, -5.6, 1.5), (1.7, -4.9, 1.2), (0.8, -1.5, 0.4), u, lente=30)
    # o veda-porta entra antes de o bicho chegar; ele bate as pinças, dá meia-volta devagar e vai embora
    ctx["veda"].location.x = -3.6 + 3.6 * suave(faixa(t, 1.9, 2.8))
    pose_escorpiao(ctx["esc"], t, P3)


def c4():  # frestas no rodapé e ao lado da tomada: massa ou silicone
    ctx = base(ceu=(0.55, 0.65, 0.8), forca=1.0)
    comodo(parede=(235, 215, 185), piso=(185, 145, 105), janela=False, porta=False, luz=320)
    cx("tomada", (0.9, 4.82, 0.9), (0.6, 0.06, 0.8), (250, 250, 250), bisel=0.03)
    for sd in (-1, 1):
        cx(f"furo{sd}", (0.9 + sd * 0.12, 4.785, 0.9), (0.06, 0.02, 0.14), (40, 40, 45), bisel=0)
    cx("fresta", (-1.4, 4.835, 0.34), (3.0, 0.02, 0.06), (15, 15, 18), bisel=0)
    cx("fresta_t", (1.35, 4.835, 0.9), (0.04, 0.02, 0.7), (15, 15, 18), bisel=0)
    ctx["massa"] = massa("massa", (-2.9, 4.8, 0.34), (0.1, 4.8, 0.34))
    ctx["massa_t"] = massa("massa_t", (1.35, 4.8, 0.55), (1.35, 4.8, 1.25))
    ctx["tubo"] = silicone((-2.9, 4.7, 0.34))
    return ctx


Y4 = 4.7
P4 = [(0.0, -2.9, Y4, 0.34), (0.25, -2.9, Y4, 0.34), (5.4, 0.1, Y4, 0.34), (6.6, 1.35, Y4, 0.55), (7.0, 1.35, Y4, 0.55),
      (9.0, 1.35, Y4, 1.25), (10.0, 1.35, Y4, 1.25)]


def _rampa(t, a, b, e=0.45):
    """0..1 de a até b com velocidade constante no meio e arranque/freada suaves de e segundos (perfil trapézio)."""
    if t <= a:
        return 0.0
    if t >= b:
        return 1.0
    v = 1.0 / (b - a - e)                   # velocidade de cruzeiro
    if t < a + e:
        return v * (t - a) ** 2 / (2 * e)
    if t > b - e:
        return 1.0 - v * (b - t) ** 2 / (2 * e)
    return v * (e / 2 + (t - a - e))


def _ponta4(t):
    # rodapé: o bico corre em velocidade constante (o cordão aparece desde o começo); depois, o canto e a subida
    if P4[1][0] <= t <= P4[2][0]:
        k = _rampa(t, P4[1][0], P4[2][0])
        return P4[1][1] + (P4[2][1] - P4[1][1]) * k, Y4, P4[1][3]
    x, y, z, _, _ = _interp([(a, b, c, d, 0, 0) for a, b, c, d in P4], t)
    return x, y, z


def p4(ctx, t, u):
    x, y, z = _ponta4(t)
    # a câmera acompanha a ponta do bico (o caminho já é suave, então a câmera também é)
    xs, _, zs = _ponta4(t - 0.25)
    camera(ctx, (xs + 0.9, 1.7, 1.45 + 0.5 * zs), (xs + 0.9, 1.7, 1.45 + 0.5 * zs), (xs + 0.15, 4.8, 0.6 + 0.6 * zs), 0,
           lente=30)
    ctx["tubo"].location = (x, y, z)
    f = faixa(x, -2.9, 0.1) if t < 6.0 else 1.0
    g = faixa(z, 0.55, 1.25) if t >= 7.0 else 0.0
    for o, k, eixo in ((ctx["massa"], f, 0), (ctx["massa_t"], g, 2)):
        o.hide_render = k < 0.01
        sc = [1.0, 1.0, 1.0]; sc[eixo] = max(0.01, k)
        o.scale = sc


def c5():  # escorpião come barata; lixo fechado e quintal sem entulho
    ctx = base(); quintal()
    Z = 0.06
    ctx["lata"] = cilindro("lata", (1.4, 1.0, Z + 0.7), 0.62, 1.4, (60, 140, 80))
    ctx["tampa"] = grupo("tampa_lixo", (1.4, 1.66, Z + 1.41))
    filho(cilindro("tampa_l", (1.4, 1.0, Z + 1.46), 0.66, 0.1, (50, 120, 70)), ctx["tampa"])
    filho(cx("tampa_p", (1.4, 0.45, Z + 1.55), (0.3, 0.12, 0.08), (40, 100, 60)), ctx["tampa"])
    ctx["tampa"].rotation_euler.x = rad(-75)
    # saco de entulho (aberto em cima), atrás do monte
    for nm, c, t in (("saco_f", (-1.5, 2.9, Z + 0.05), (1.4, 1.2, 0.1)), ("saco_a", (-1.5, 2.33, Z + 0.55), (1.4, 0.06, 1.1)),
                     ("saco_b", (-1.5, 3.47, Z + 0.55), (1.4, 0.06, 1.1)), ("saco_e", (-2.17, 2.9, Z + 0.55), (0.06, 1.2, 1.1)),
                     ("saco_d", (-0.83, 2.9, Z + 0.55), (0.06, 1.2, 1.1))):
        cx(nm, c, t, (235, 235, 225), bisel=0.01, rough=0.9)
    cores = [(190, 90, 60), (170, 80, 55), (150, 150, 150), (200, 110, 70)]
    ctx["tijolos"] = []
    for i in range(9):
        p = (-1.9 + (i % 3) * 0.56, 1.05 + (i // 3 % 2) * 0.12, Z + 0.13 + (i // 3) * 0.26)
        o = cx(f"tijolo{i}", p, (0.5, 0.25, 0.25), cores[i % 4], bisel=0.03, rot=(0, 0, (i * 0.4) % 1 - 0.5))
        origem(o, p)
        dest = (-1.5 + ((i % 3) - 1) * 0.36, 2.9 + ((i // 3) - 1) * 0.3, Z + 0.25 + (i // 3) * 0.06)
        ctx["tijolos"].append((o, Vector(p), Vector(dest)))
        ctx.setdefault("tijolos_z", []).append(o.rotation_euler.z)
    ctx["baratas"] = [barata(f"bar{i}", p, giro=gi) for i, (p, gi) in
                      enumerate((((0.65, 0.35, Z), -60), ((0.95, 0.05, Z), 20), ((-0.85, 0.55, Z), 70), ((0.35, 0.7, Z), -20)))]
    ctx["eq"] = boneco("equipe", (0.5, 2.6, Z), giro=0)
    ctx["esc"] = escorpiao("esc", (-0.9, -1.0, Z - 0.035 * 0.75), 0.75)
    return ctx


Z5 = 0.06 - 0.035 * 0.75
E5a, E5b, E5c = (-0.9, -1.0), (-0.25, -0.45), (-0.95, 0.1)
P5 = [(0.0, *E5a, Z5, rumo(E5a, E5b), 0), (0.3, *E5a, Z5, rumo(E5a, E5b), 0), (2.6, *E5b, Z5, rumo(E5a, E5b), 0),
      (6.3, *E5b, Z5, rumo(E5a, E5b), 0), (6.9, *E5b, Z5, rumo(E5b, E5c), 0), (8.2, *E5c, Z5, rumo(E5b, E5c), 0),
      (8.6, *E5c, Z5, rumo(E5b, E5c), 0)]


def p5(ctx, t, u):
    camera(ctx, (0.3, -5.9, 2.4), (0.2, -5.3, 2.2), (0.05, 0.9, 1.0), u, lente=30)
    pose_escorpiao(ctx["esc"], t, P5)
    ctx["tampa"].rotation_euler.x = rad(-QUEDA_LIXO(t - 2.55))   # a mão empurra (2,4–2,9 s) e ela cai sozinha
    braco(ctx["eq"], -15 - 40 * suave(faixa(t, 2.4, 2.9)) + 40 * suave(faixa(t, 3.6, 4.1))
          - 60 * suave(faixa(t, 4.0, 4.4)) + 60 * suave(faixa(t, 6.0, 6.5)))
    vida(ctx["eq"], t)
    for i, (o, a, b) in enumerate(ctx["tijolos"]):
        t0 = 4.2 + i * 0.18
        k = faixa(t, t0, t0 + 0.55)
        p = a.lerp(b, k); p.z += 1.6 * 4 * k * (1 - k)          # parábola: sobe e cai como coisa jogada
        tl = t - (t0 + 0.55)                                    # depois de cair no saco: quica e assenta
        if 0 < tl < 0.5:
            p.z += 0.12 * math.exp(-7 * tl) * abs(math.sin(tl * 18))
        o.location = p
        giro = (1, -1, 1)[i % 3]
        o.rotation_euler = (k * 2 * math.pi * giro, k * math.pi * 0.5 * (i % 2 * 2 - 1), ctx["tijolos_z"][i])
    sai = suave(faixa(t, 5.7, 7.0))
    for i, b in enumerate(ctx["baratas"]):
        ang = rad((-60, 20, 70, -20)[i])
        alvo = ((4.5, 0.0), (4.5, -1.5), (-4.5, 0.2), (4.5, 1.5))[i]
        x0, y0 = ((0.65, 0.35), (0.95, 0.05), (-0.85, 0.55), (0.35, 0.7))[i]
        b.location.x = x0 + (alvo[0] - x0) * sai
        b.location.y = y0 + (alvo[1] - y0) * sai + 0.03 * math.sin(t * 9 + i)
        b.rotation_euler.z = ang + (rumo((x0, y0), alvo) * math.pi / 180 - ang) * suave(faixa(t, 5.7, 6.0))
        b.scale = (1, 1, 1)


S6 = 0.6
BOCA6 = Vector((0.75, -0.35, -0.55)).normalized()   # boca para a direita e para baixo: a câmera vê o sapato de lado


def c6():  # sacode o sapato antes de calçar
    ctx = base(ceu=(0.6, 0.7, 0.85), forca=1.0)
    comodo(parede=(215, 225, 245), piso=(170, 130, 95), janela=True, porta=True, luz=320)
    ctx["eq"] = boneco("equipe", (0, 1.0, 0.06), giro=0)
    braco(ctx["eq"], -70)
    bpy.context.view_layer.update()
    ctx["sap"] = na_mao(ctx["eq"], lambda c: sapato("sap", c), (0, -0.45, -1.1))
    # vira o sapato na mão: boca aberta para a direita e para baixo (longe do corpo), bico para cima; de perfil para a
    # câmera (sola branca à vista), senão vira um bloco preto
    bpy.context.view_layer.update()
    sp = ctx["sap"]; pos = sp.matrix_world.translation.copy()
    z = BOCA6; y = -(Vector((0, 0, 1)) - z * z.z).normalized(); x = y.cross(z)
    sp.matrix_world = Matrix.Translation(pos) @ Matrix((x, y, z)).transposed().to_4x4()
    sapato("sap2", (-1.2, 0.4, 0.06))
    ctx["esc"] = escorpiao("esc", (0, -0.6, 2.2), 0.6)
    mostrar(ctx["esc"], False)
    return ctx


FUGA6 = 3.8        # x onde o escorpião some pela direita
T_SOLTA = 2.3      # o braço já parou de sacudir (1,9–2,2 s): o bicho escorrega para fora do sapato e cai na frente


def p6(ctx, t, u):
    camera(ctx, (1.2, -5.8, 2.6), (0.9, -5.1, 2.3), (0.3, 0.2, 1.6), u, lente=30)
    env = suave(faixa(t, 0.6, 0.9)) * (1 - suave(faixa(t, 1.9, 2.2)))
    braco(ctx["eq"], -70 + 22 * math.sin((t - 0.7) * 16) * env)
    vida(ctx["eq"], t)
    esc = ctx["esc"]
    if t < T_SOLTA:
        mostrar(esc, False)
        bpy.context.view_layer.update()
        bo = bpy.data.objects["sap_boca"]  # caixa nasce com a origem no mundo: o centro vem dos vértices
        ctx["_boca"] = sum((bo.matrix_world @ v.co for v in bo.data.vertices), Vector()) / len(bo.data.vertices)
        ctx["_n"] = (bpy.data.objects["sap"].matrix_world.to_3x3() @ Vector((0, 0, 1))).normalized()  # para onde a boca abre
        cabeca(ctx["eq"], 0, 15)
        return
    mostrar(esc, True)
    b = ctx.setdefault("_solta", ctx.get("_boca", Vector((0, -0.6, 2.0))).copy())
    chao_z = -0.035 * S6
    q = faixa(t, T_SOLTA, T_SOLTA + 0.55)
    # escorrega para a frente (longe do braço), cai e gira até ficar de pé; pousa macio
    n = ctx.get("_n", Vector((0, -1, 0)))
    sai = 0.55 * suave(min(1.0, q * 2.5))          # sai pela boca do sapato, na direção em que ela abre
    x = b.x + n.x * sai; y = b.y + n.y * sai - 0.35 * suave(q)
    z0 = b.z + n.z * sai
    z = z0 + (chao_z - z0) * suave(q) * (0.25 + 0.75 * suave(q))   # chega no chão com velocidade zero: sem tranco
    d = (b.x + n.x * 0.55, b.y + n.y * 0.55 - 0.35)
    fim = (FUGA6, d[1] + 0.5)       # foge pela direita e sai do quadro (de perfil, dá para ver que é escorpião)
    g = rumo(d, fim)                # já cai virado para onde vai fugir: nada de meia-volta no chão
    if q >= 1.0:
        P = [(T_SOLTA + 0.55, *d, chao_z, g, 0), (3.05, *d, chao_z, g, 0), (5.0, *fim, chao_z, g, 0),
             (8.0, *fim, chao_z, g, 0)]
        pose_escorpiao(esc, t, P)
    else:
        esc.location = (x, y, z)
        esc.rotation_euler = (rad(160 * (1 - suave(q * 1.5))), 0, rad(g))
    # olha o bicho cair (para a direita, giro positivo), acompanha a fuga e relaxa: abaixa o braço com o sapato
    cabeca(ctx["eq"], 20 * suave(faixa(t, T_SOLTA, T_SOLTA + 0.6)) + 25 * suave(faixa(t, 3.4, 5.1))
           - 45 * suave(faixa(t, 5.8, 6.8)),
           15 + 10 * suave(faixa(t, T_SOLTA, T_SOLTA + 0.6)) - 25 * suave(faixa(t, 5.8, 6.8)))
    braco(ctx["eq"], -70 + 50 * suave(faixa(t, 6.0, 7.0)))


def c7():  # picada é pronto atendimento; salva e manda
    ctx = base()
    rua()
    ctx["eq"] = boneco("equipe", (0, 0, 0.06), giro=0)
    mesa("mesa", (0, -1.4, 0), larg=3.2, prof=1.2, cor=(170, 120, 80))
    sapato("sap_k", (-1.0, -1.4, 1.12))
    cx("veda_k", (0.2, -1.5, 1.14), (1.2, 0.18, 0.16), (40, 40, 45), bisel=0.05)
    cilindro("tampa_k", (0.95, -1.3, 1.12), 0.35, 0.06, (235, 235, 240))
    placa("pa", (2.6, 1.5, 3.0), "PRONTO\nATENDIMENTO", 2.6, 1.4, fundo=(230, 50, 50), tam=0.32)
    return ctx


def p7(ctx, t, u):
    camera(ctx, (0.6, -8.6, 3.0), (0.6, -7.6, 2.8), (0.8, 0, 2.0), u)
    if t < 2.2:
        braco(ctx["eq"], -110 * suave(faixa(t, 0.2, 0.8)), 10 * suave(faixa(t, 0.2, 0.8)))
    else:
        k = suave(faixa(t, 2.2, 2.6))
        braco(ctx["eq"], -110 + k * (-160 + 20 * math.sin(t * 9) + 110), 10 + k * (15 * math.sin(t * 9) - 10))
    vida(ctx["eq"], t)


QUEDA_RALO = Queda(ang0=86, queda=0.5, e=0.32)     # grelha do ralo: cai por gravidade, bate, quica e assenta
QUEDA_LIXO = Queda(ang0=75, queda=0.38, e=0.28)     # tampa da lixeira, empurrada pela mão


# Relógio de cada cena com voz: (t na cena, t da animação). A cena dura o tempo da fala (audio/tempos_voz.json) e a
# ação cai em cima da palavra: tampa fecha em "tampa que fecha", anoitece em "à noite", o veda-porta entra em
# "veda-porta", os tijolos vão para o saco em "sem entulho", o bicho cai do sapato em "antes de calçar", o aceno em
# "salva e manda". Velocidade entre 0,3x e 1,7x, sempre lisa (Encaixe). Vale para esta voz; voz nova = conferir.
MARCAS = {
    1: [(0, 0), (2.57, 2.75)],
    2: [(0, 0.2), (2.5, 0.9), (3.6, 2.4), (4.5, 3.9), (5.3, 5.5), (6.47, 6.6)],
    3: [(0, 0), (3.0, 1.9), (3.75, 2.8), (5.13, 4.95)],
    4: [(0, 0.2), (5.17, 9.1)],
    5: [(0, 0.2), (2.0, 2.6), (2.9, 3.6), (4.5, 6.1), (5.8, 8.3)],
    6: [(0, 0.55), (1.45, 2.3), (2.0, 2.85), (2.63, 3.85)],
    7: [(0, 0), (1.0, 0.9), (4.2, 2.2), (7.4, 5.4)],
}
VOZ = M.tempos_da_voz(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def _com_textura(montar):
    def m():
        ctx = montar(); texturizar()
        return ctx
    return m


def _com_mao(posar):
    """A câmera na mão anda no relógio da cena (não no da animação encaixada)."""
    def p(ctx, t, u):
        posar(ctx, t, u); camera_mao(ctx, t)
    return p


def CENAS():
    fs = [(c1, p1), (c2, p2), (c3, p3), (c4, p4), (c5, p5), (c6, p6), (c7, p7)]
    # acabamento: textura em todos os materiais e câmera na mão (leve) em todas as cenas
    fs = [(_com_textura(m), p) for m, p in fs]
    if VOZ:
        durs = VOZ["duracoes"]
        fs = [(m, encaixar(p, MARCAS[i + 1])) for i, (m, p) in enumerate(fs)]
        cena = lambda i, t: fs[i - 1][1].encaixe.cena(t) / durs[i - 1]   # noqa: E731  (t da animação -> u da cena)
    else:
        durs = [_dur(i) for i in range(len(fs))]
        cena = lambda i, t: t / durs[i - 1]   # noqa: E731
    extra = {
        1: {"atores": ["esc"], "buracos": [(0, 0, 1.0)]},
        2: {"atores": ["tampa", "eq"]},
        3: {"atores": ["esc"]},
        4: {"atores": ["tubo"]},
        5: {"atores": ["esc", "eq", "tampa"], "pequeno_ok": ["tampa"]},
        6: {"atores": ["eq", "esc"], "some": {"esc": (0.0, cena(6, T_SOLTA))}, "contato": [("esc", "sap")],
            "sai": {"esc": cena(6, 3.05)}, "legenda": (2, 560)},   # o bicho cai da mão e cruza todas as faixas; 560 px passa pelos pés, não pelo rosto nem pelo bicho no chão
        7: {"atores": ["eq"]},
    }
    return [{"n": i + 1, "frase": F[i], "dur": durs[i], "montar": m, "posar": _com_mao(p), **extra[i + 1]}
            for i, (m, p) in enumerate(fs)]
