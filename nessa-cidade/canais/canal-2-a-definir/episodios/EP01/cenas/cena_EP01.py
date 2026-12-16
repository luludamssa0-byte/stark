"""Canal 2 · EP01 · Por onde o escorpião entra. Mesmo motor 3D low poly do Nessa Cidade; só o roteiro muda.
Uma cena por fala; duração = faixa de "tempos" do roteiro (vídeo sem voz por enquanto).
Rodar da pasta nessa-cidade/:  python scripts/motor_ep.py EP01 --canal c2 --amostras 8 --fps 15
"""
import json, math, os, re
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
MARROM = (120, 80, 50)
AZULEJO = (225, 235, 240)
NOITE = dict(ceu=(0.08, 0.1, 0.22), forca=0.35, sol=0.6, sol_rot=(60, 0, 30))


# ---------------------------------------------------------------- peças deste episódio
def escorpiao(nome, c, s=1.0, giro=0.0):
    """Escorpião low poly: corpo, cauda em arco com ferrão, pinças e 8 patas. Frente em -Y antes do giro."""
    g = grupo(nome, c, (0, 0, giro))
    x, y, z = c
    P = lambda n, d, t, cor=AMARELO, **kw: filho(cx(f"{nome}_{n}", (x + d[0] * s, y + d[1] * s, z + d[2] * s),
                                                  tuple(v * s for v in t), cor, **kw), g)
    P("corpo", (0, 0, 0.12), (0.34, 0.6, 0.14), bisel=0.05)
    P("cab", (0, -0.36, 0.12), (0.28, 0.2, 0.12), (200, 150, 50), bisel=0.04)
    cauda = []
    for i, (cy, cz) in enumerate(((0.4, 0.16), (0.56, 0.3), (0.63, 0.5), (0.58, 0.7), (0.45, 0.84), (0.29, 0.88))):
        cauda.append(P(f"c{i}", (0, cy, cz), (0.17 - i * 0.01, 0.2, 0.17 - i * 0.01), bisel=0.04))  # cauda enrolada
    cauda.append(P("ferrao", (0, 0.16, 0.8), (0.09, 0.2, 0.09), (70, 40, 25), bisel=0.02, rot=(0.7, 0, 0)))
    pincas = []
    for sd in (-1, 1):
        P(f"br{sd}", (sd * 0.3, -0.5, 0.12), (0.08, 0.3, 0.08), bisel=0.02)
        pincas.append(P(f"pi{sd}", (sd * 0.36, -0.72, 0.12), (0.16, 0.2, 0.12), (200, 150, 50), bisel=0.04))
        for k in range(4):
            P(f"p{sd}{k}", (sd * 0.27, -0.2 + k * 0.15, 0.06), (0.26, 0.04, 0.04), MARROM, bisel=0,
              rot=(0, 0, sd * (0.6 - k * 0.4)))
    return g


def anda_escorpiao(g, de, para, u, t, giro=None):
    p = Vector(de).lerp(Vector(para), max(0.0, min(1.0, u)))
    g.location = (p.x, p.y, p.z + 0.02 * abs(math.sin(t * 25)))
    if giro is not None:
        g.rotation_euler.z = rad(giro)


def banheiro():
    comodo(parede=AZULEJO, piso=(200, 210, 215), rodape=(170, 185, 195), janela=True, porta=False, luz=300)
    for i in range(-6, 7):  # rejunte do piso
        cx(f"rj{i}", (i * 1.1, 0, 0.005), (0.03, 16, 0.01), (160, 170, 175), bisel=0)
        cx(f"rk{i}", (0, i * 1.1, 0.005), (16, 0.03, 0.01), (160, 170, 175), bisel=0)
    cx("box", (4.5, 3.6, 2.5), (0.08, 2.6, 5.0), (190, 225, 240), rough=0.05)


def ralo(c=(0, 0, 0)):
    x, y, z = c
    cilindro("ralo_aro", (x, y, z + 0.03), 0.75, 0.06, (200, 200, 205), rough=0.25)
    cilindro("ralo_buraco", (x, y, z + 0.04), 0.62, 0.06, (15, 15, 18), rough=0.9)
    for i in range(-2, 3):
        cx(f"ralo_g{i}", (x + i * 0.22, y, z + 0.075), (0.06, 1.15, 0.03), (190, 190, 195), bisel=0, rough=0.25)


def tampa_ralo(c=(0, 0, 0)):
    """Tampa redonda com dobradiça atrás (y+); gira no X para fechar."""
    x, y, z = c
    g = grupo("tampa", (x, y + 0.78, z + 0.09))
    t = cilindro("tampa_d", (x, y, z + 0.09), 0.8, 0.08, (170, 185, 200), rough=0.3)
    filho(t, g)
    filho(cx("tampa_pega", (x, y - 0.55, z + 0.14), (0.3, 0.12, 0.05), (180, 180, 190)), g)
    return g


def sapato(nome, c, cor=(60, 60, 70)):
    g = grupo(nome, c)
    x, y, z = c
    filho(cx(nome + "_sola", (x, y, z), (0.5, 1.3, 0.12), (240, 240, 240), bisel=0.04), g)
    filho(cx(nome + "_corpo", (x, y + 0.2, z + 0.25), (0.5, 0.9, 0.4), cor, bisel=0.12), g)
    filho(cx(nome + "_bico", (x, y - 0.45, z + 0.15), (0.48, 0.4, 0.22), cor, bisel=0.1), g)
    filho(cx(nome + "_boca", (x, y + 0.35, z + 0.46), (0.36, 0.5, 0.04), (25, 25, 30), bisel=0), g)
    return g


def barata(nome, c, giro=0):
    g = grupo(nome, c, (0, 0, giro))
    x, y, z = c
    filho(cx(nome + "_c", (x, y, z + 0.08), (0.22, 0.42, 0.1), (110, 60, 30), bisel=0.05, rough=0.25), g)
    for sd in (-1, 1):
        for k in range(3):
            filho(cx(f"{nome}_p{sd}{k}", (x + sd * 0.17, y - 0.12 + k * 0.12, z + 0.03), (0.16, 0.02, 0.02), (70, 40, 20), bisel=0), g)
        filho(cx(f"{nome}_a{sd}", (x + sd * 0.06, y - 0.35, z + 0.1), (0.02, 0.3, 0.02), (70, 40, 20), bisel=0,
                 rot=(0, 0, sd * 0.4)), g)
    return g


def tubo_silicone(c):
    g = grupo("tubo", c, (0, rad(90), 0))
    x, y, z = c
    filho(cilindro("tubo_c", c, 0.16, 1.1, (240, 240, 245), rot=(0, 90, 0)), g)
    filho(cilindro("tubo_b", (x - 0.75, y, z), 0.05, 0.5, (240, 120, 40), rot=(0, 90, 0)), g)
    return g


# ---------------------------------------------------------------- cenas
def c1():  # gancho: o escorpião sai do ralo aberto
    ctx = base(ceu=(0.5, 0.6, 0.75), forca=0.9); banheiro()
    ralo((0, 0, 0))
    ctx["esc"] = escorpiao("esc", (0, 0.1, -0.35), 0.9, giro=math.radians(180))
    ctx["esc"].rotation_euler.z = rad(0)
    return ctx


def p1(ctx, t, u):
    camera(ctx, (2.6, -4.2, 3.0), (1.6, -2.8, 1.7), (0, -0.3, 0.3), u, lente=34)
    sobe = min(1.0, u * 1.6)
    anda_escorpiao(ctx["esc"], (0, 0.1, -0.35), (0, -0.9, 0.0), sobe, t)


def c2():  # ralo: tampa que fecha; à noite, fechado
    ctx = base(ceu=(0.5, 0.6, 0.75), forca=0.9); banheiro()
    ralo((0, 0, 0))
    ctx["tampa"] = tampa_ralo((0, 0, 0))
    ctx["tampa"].rotation_euler.x = rad(-110)
    ctx["esc"] = escorpiao("esc", (0, -0.2, -0.05), 0.7)
    ctx["eq"] = boneco("equipe", (1.5, 0.9, 0.06), giro=-40)
    ctx["jan"] = bpy.data.objects["jan"]
    return ctx


def p2(ctx, t, u):
    camera(ctx, (1.2, -7.2, 4.4), (0.9, -5.6, 3.4), (0.7, 0.4, 1.1), u, lente=30)
    # 0–0.35: bicho na boca do ralo e volta pra dentro; 0.35–0.55: tampa fecha; depois anoitece
    anda_escorpiao(ctx["esc"], (0, -0.2, -0.05), (0, 0.1, -0.5), (u - 0.15) / 0.2, t)
    f = max(0.0, min(1.0, (u - 0.35) / 0.2))
    ctx["tampa"].rotation_euler.x = rad(-110 + 110 * (f * f * (3 - 2 * f)))
    braco(ctx["eq"], -60 if u < 0.6 else -10)
    noite = max(0.0, min(1.0, (u - 0.65) / 0.25))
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
    planta = cilindro("vaso", (-3.0, -1.2, 0.45), 0.45, 0.9, (190, 100, 70))
    esfera("folhas", (-3.0, -1.2, 1.3), 0.7, (70, 150, 70), seg=8)
    return planta


def c3():  # vão embaixo da porta; veda-porta de borracha
    ctx = base(**NOITE); porta_cena(ctx)
    lz = bpy.data.lights.new("poste", "POINT"); lz.energy = 900
    o = bpy.data.objects.new("poste", lz); bpy.context.scene.collection.objects.link(o); o.location = (2.5, -4, 4.5)
    ctx["esc"] = escorpiao("esc", (1.8, -3.2, 0.06), 0.75, giro=math.radians(150))
    ctx["veda"] = cx("veda", (0, -0.24, 0.17), (2.2, 0.14, 0.24), (40, 40, 45), bisel=0.05, rough=0.8)
    ctx["veda"].location.x = -3.6
    return ctx


def p3(ctx, t, u):
    camera(ctx, (2.6, -6.5, 1.6), (1.4, -4.8, 1.0), (0, -0.4, 0.4), u, lente=30)
    # o bicho vai até o vão; o veda-porta desliza; ele bate e dá meia-volta
    if u < 0.55:
        anda_escorpiao(ctx["esc"], (1.8, -3.2, 0.06), (0.2, -0.9, 0.06), u / 0.55, t, giro=150)
    else:
        v = (u - 0.62) / 0.38
        anda_escorpiao(ctx["esc"], (0.2, -0.9, 0.06), (2.2, -3.6, 0.06), v, t, giro=150 if v <= 0 else -30)
    f = max(0.0, min(1.0, (u - 0.3) / 0.25))
    ctx["veda"].location.x = -3.6 + 3.6 * (f * f * (3 - 2 * f))


def c4():  # frestas no rodapé, na tomada e no batente: massa ou silicone
    ctx = base(ceu=(0.55, 0.65, 0.8), forca=1.0)
    comodo(parede=(235, 215, 185), piso=(185, 145, 105), janela=False, porta=False, luz=320)
    cx("tomada", (0.9, 4.83, 0.9), (0.6, 0.06, 0.8), (250, 250, 250), bisel=0.03)
    for sd in (-1, 1):
        cx(f"furo{sd}", (0.9 + sd * 0.12, 4.79, 0.9), (0.06, 0.02, 0.14), (40, 40, 45), bisel=0)
    ctx["fresta"] = cx("fresta", (-1.4, 4.82, 0.34), (3.0, 0.04, 0.09), (15, 15, 18), bisel=0)
    ctx["fresta_t"] = cx("fresta_t", (1.35, 4.8, 0.9), (0.04, 0.04, 0.7), (15, 15, 18), bisel=0)
    ctx["massa"] = cx("massa", (-1.4, 4.78, 0.34), (3.0, 0.07, 0.13), (250, 250, 250), bisel=0.02)
    ctx["massa_t"] = cx("massa_t", (1.35, 4.77, 0.9), (0.08, 0.06, 0.7), (250, 250, 250), bisel=0.02)
    ctx["massa"].scale.x = 0.001; ctx["massa_t"].scale.z = 0.001
    ctx["tubo"] = tubo_silicone((-2.9, 4.35, 0.6))
    ctx["esc"] = escorpiao("esc", (-1.0, 4.6, 0.06), 0.45, giro=math.radians(160))
    return ctx


def p4(ctx, t, u):
    camera(ctx, (-0.6, 1.2, 1.5), (0.2, 2.0, 1.3), (-0.6, 4.8, 0.5), u, lente=26, alvo2=(0.8, 4.8, 0.7))
    # o bicho sai da fresta e volta; o tubo passa pelo rodapé; depois fecha a fresta da tomada
    if u < 0.25:
        anda_escorpiao(ctx["esc"], (-1.0, 4.6, 0.06), (-1.0, 4.85, 0.06), u / 0.25, t, giro=160)
    else:
        ctx["esc"].scale = (0.001,) * 3
    f = max(0.0, min(1.0, (u - 0.25) / 0.45))
    ctx["massa"].scale.x = max(0.001, f)
    ctx["massa"].location.x = -2.9 * (1 - f)  # caixa tem origem em (0,0,0): escala a partir da ponta esquerda
    ctx["tubo"].location = (-2.9 + 3.0 * f, 4.35, 0.6)
    g = max(0.0, min(1.0, (u - 0.72) / 0.22))
    ctx["massa_t"].scale.z = max(0.001, g)
    ctx["massa_t"].location.z = 0.55 * (1 - g)
    if u > 0.72:
        ctx["tubo"].location = (1.35, 4.35, 0.55 + 0.7 * g)


def c5():  # lixo fechado e quintal sem entulho
    ctx = base(); quintal()
    ctx["lata"] = cilindro("lata", (2.2, 1.5, 0.75), 0.7, 1.5, (60, 140, 80))
    ctx["tampa"] = grupo("tampa_lixo", (2.2, 2.2, 1.55))
    filho(cilindro("tampa_l", (2.2, 1.5, 1.55), 0.76, 0.12, (50, 120, 70)), ctx["tampa"])
    ctx["tampa"].rotation_euler.x = rad(70)
    ctx["entulho"] = grupo("entulho", (-2.4, 2.4, 0))
    cores = [(190, 90, 60), (170, 80, 55), (150, 150, 150), (200, 110, 70)]
    for i in range(9):
        filho(cx(f"tijolo{i}", (-2.4 + (i % 3) * 0.55 - 0.5, 2.4 + (i // 3) * 0.3 - 0.3, 0.15 + (i // 3) * 0.28),
                 (0.5, 0.25, 0.25), cores[i % 4], bisel=0.03, rot=(0, 0, (i * 0.4) % 1)), ctx["entulho"])
    ctx["baratas"] = [barata(f"bar{i}", (-2.2 + i * 0.5, 1.4 - (i % 2) * 0.3, 0.05), giro=math.radians(-90 + i * 30))
                      for i in range(4)]
    ctx["eq"] = boneco("equipe", (0, 0.2, 0.06), giro=10)
    return ctx


def p5(ctx, t, u):
    camera(ctx, (0, -10.5, 4.2), (0.6, -8.5, 3.3), (0, 1.5, 1.0), u)
    f = max(0.0, min(1.0, (u - 0.15) / 0.2))
    ctx["tampa"].rotation_euler.x = rad(70 * (1 - f))
    e = max(0.0, min(1.0, (u - 0.45) / 0.3))
    ctx["entulho"].scale = (max(0.001, 1 - e),) * 3
    for i, b in enumerate(ctx["baratas"]):
        b.location.x = -2.2 + i * 0.5 - 9 * max(0.0, u - 0.4) * (1 + i * 0.2)
    braco(ctx["eq"], -90 if u < 0.4 else -40 + 15 * math.sin(t * 6))
    respira(ctx["eq"], t)


def c6():  # sacode o sapato antes de calçar
    ctx = base(ceu=(0.6, 0.7, 0.85), forca=1.0)
    comodo(parede=(215, 225, 245), piso=(170, 130, 95), janela=True, porta=True, luz=320)
    ctx["eq"] = boneco("equipe", (0, 1.0, 0.06), giro=0)
    braco(ctx["eq"], -65)
    ctx["sap"] = na_mao(ctx["eq"], lambda c: sapato("sap", c), (0, -0.45, -1.1))
    sapato("sap2", (0.9, 0.0, 0.08))
    ctx["esc"] = escorpiao("esc", (0, -0.6, 2.2), 0.5)
    ctx["esc"].scale = (0.001,) * 3
    return ctx


def p6(ctx, t, u):
    camera(ctx, (1.5, -7.5, 3.2), (0.8, -5.8, 2.8), (0, 0.2, 1.8), u)
    sacode = 25 * math.sin(t * 14) if 0.15 < u < 0.6 else 0
    braco(ctx["eq"], -65 + sacode)
    cabeca(ctx["eq"], 0, 15)
    if u > 0.35:  # cai do sapato e foge
        q = min(1.0, (u - 0.35) / 0.12)
        ctx["esc"].scale = (0.5,) * 3
        ctx["esc"].location = (0.2 + 2.5 * max(0.0, u - 0.47), -0.9, 1.6 * (1 - q * q) + 0.02)
        ctx["esc"].rotation_euler = (rad(180 * (1 - q)), 0, rad(-90))


def c7():  # picada é pronto atendimento; salva e manda
    ctx = base()
    rua()
    ctx["eq"] = boneco("equipe", (0, 0, 0.06), giro=0)
    mesa("mesa", (0, -1.4, 0), larg=3.2, prof=1.2, cor=(170, 120, 80))
    sapato("sap_k", (-1.0, -1.4, 1.12))
    cx("veda_k", (0.2, -1.5, 1.14), (1.2, 0.18, 0.16), (40, 40, 45), bisel=0.05)
    cilindro("tampa_k", (0.95, -1.3, 1.12), 0.35, 0.06, (235, 235, 240))
    tubo_silicone((0.2, -1.1, 1.25))
    placa("pa", (2.6, 1.5, 3.0), "PRONTO\nATENDIMENTO", 2.6, 1.4, fundo=(230, 50, 50), tam=0.32)
    return ctx


def p7(ctx, t, u):
    camera(ctx, (0.2, -8.5, 3.0), (0.1, -6.8, 2.7), (0.3, 0, 2.0), u)
    acena(ctx["eq"], t) if u > 0.5 else braco(ctx["eq"], -110, 10)
    respira(ctx["eq"], t)


def CENAS():
    fs = [(c1, p1), (c2, p2), (c3, p3), (c4, p4), (c5, p5), (c6, p6), (c7, p7)]
    return [{"n": i + 1, "frase": F[i], "dur": _dur(i), "montar": m, "posar": p} for i, (m, p) in enumerate(fs)]
