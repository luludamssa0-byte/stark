"""EP03 · Promessa de Ano Novo mora na sua casa. Decupagem do Visual + animação da Cenas (uma cena por frase)."""
import json, math, os
from motor_ep import *  # noqa: F401,F403

R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roteiro.json")))
F = [f[2] for f in R["frases"]]
CEU = (0.45, 0.65, 0.95)
NOITE = dict(ceu=(0.06, 0.08, 0.2), forca=1.0, sol=1.1, sol_rot=(60, 0, 30))


def olhos(nome, c, s=1.0, pai=None):
    """Olhos de objeto vivo (promessa que ganhou corpo)."""
    out = []
    for i, dx in enumerate((-0.25, 0.25)):
        out.append(cx(f"{nome}o{i}", (c[0] + dx * s, c[1], c[2]), (0.22 * s, 0.05, 0.3 * s), (250, 250, 250), bisel=0.02))
        out.append(cx(f"{nome}p{i}", (c[0] + dx * s, c[1] - 0.04, c[2] - 0.03 * s), (0.1 * s, 0.05, 0.15 * s), (20, 20, 25),
                      bisel=0.01))
    if pai:
        for o in out:
            filho(o, pai)
    return out


def promessa(nome, c, rotulo, cor=(120, 200, 240), s=1.0):
    g = grupo(nome, c)
    filho(cx(nome + "c", (c[0], c[1], c[2] + 0.6 * s), (1.0 * s, 0.8 * s, 1.2 * s), cor, bisel=0.15), g)
    for k in (-1, 1):
        filho(cx(nome + f"l{k}", (c[0] + k * 0.25 * s, c[1], c[2] + 0.0), (0.2 * s, 0.2 * s, 0.4 * s), (40, 40, 45)), g)
    olhos(nome, (c[0], c[1] - 0.42 * s, c[2] + 0.85 * s), 0.8 * s, g)
    filho(texto(nome + "t", (c[0], c[1] - 0.43 * s, c[2] + 0.35 * s), rotulo, 0.22 * s, (20, 20, 25), extr=0.01), g)
    return g


def haltere_vivo(nome, c, s=1.0):
    g = haltere(nome, c, s)
    olhos(nome + "e", (c[0], c[1] - 0.47 * s, c[2] + 0.05 * s), 0.9 * s, g)
    return g


def fogos(ctx, n=40):
    return particulas(ctx, "fogo", n, (255, 200, 80), tam=0.55, area=(12, 4, 9), centro=(0, 8, 5), emit=6.0)


def c1():  # gancho: réveillon, a promessa ganha corpo e entra em casa
    ctx = base(**NOITE); rua()
    fogos(ctx)
    for i, o in enumerate(ctx["fogo"][0]):
        o[0].data.materials[0] = B.mat([(255, 90, 90), (255, 220, 90), (120, 200, 255), (200, 120, 255)][i % 4], 0.5, 6.0)
    cx("casa", (3.6, 1.5, 2.0), (3.6, 3.0, 4.0), (250, 220, 150), bisel=0.08)
    cx("portac", (1.78, 1.5, 1.3), (0.08, 1.2, 2.4), (255, 200, 120), emit=2.0)
    ctx["pr"] = promessa("pr", (-1.5, -1.0, 0.3), "VOU MALHAR", (230, 90, 90), 1.4)
    return ctx


def p1(ctx, t, u):
    camera(ctx, (-3, -12, 3.0), (-1.5, -10, 3.6), (0.5, 0, 2.6), u)
    particulas_cair(ctx, "fogo", -t, 0.15)
    ctx["pr"].location = (2.6 * u, 1.5 * u, abs(math.sin(t * 7)) * 0.25)
    ctx["pr"].rotation_euler.z = rad(-30 * u)


def c2():  # apresentação: Marquinhos promete na virada
    ctx = base(**NOITE); rua()
    fogos(ctx)
    ctx["caio"] = boneco("caio", (-1.6, -3.0, 0.3), giro=20)
    ctx["mq"] = boneco("marquinhos", (1.2, -2.6, 0.3), giro=-15)
    texto("ano", (0, 6, 7.5), "2027", 2.2, (255, 215, 80), emit=4.0)
    return ctx


def p2(ctx, t, u):
    camera(ctx, (0, -11, 3.2), (0, -9, 3.6), (0, 0, 3.0), u)
    particulas_cair(ctx, "fogo", -t, 0.15)
    braco(ctx["mq"], -170 + 8 * math.sin(t * 5)); pula(ctx["mq"], t, 0.25, 5)
    cabeca(ctx["caio"], -25, 5)


def c3():  # haltere de dois metros dorme no sofá
    ctx = base((0.9, 0.85, 0.8)); comodo(parede=(200, 225, 240), piso=(180, 140, 100))
    sofa("sofa", (0, 2.5, 0), (90, 120, 170), 5.0)
    ctx["h"] = haltere_vivo("hal", (0, 2.3, 1.45), 1.25)
    cx("coberta", (0.3, 2.2, 1.35), (2.4, 1.5, 0.3), (240, 190, 90), bisel=0.08)
    ctx["mq"] = boneco("marquinhos", (-1.9, 0.3, 0), giro=30, boca="o")
    return ctx


def p3(ctx, t, u):
    camera(ctx, (0.3, -7.2, 3.0), (0.1, -6.2, 2.8), (-0.4, 1.8, 1.6), u)
    ctx["h"].scale = (1, 1, 1 + 0.04 * math.sin(t * 2.5))
    braco(ctx["mq"], -40)


def c4():  # imobiliária cobra aluguel por promessa
    ctx = base((0.9, 0.9, 0.95)); comodo(parede=(240, 235, 220), piso=(160, 160, 165), janela=False)
    placa("im", (0, 4.7, 4.6), "ALUGUEL POR PROMESSA", 6.0, 1.2, fundo=(40, 70, 150), poste=False, tam=0.45)
    cx("balcao", (1.5, 1.5, 0.8), (4.0, 1.2, 1.6), (180, 130, 90), bisel=0.05)
    ctx["moco"] = boneco("moco", (1.5, 2.6, 0), giro=180 + 180, boca="sorriso")
    ctx["pr"] = [promessa("p1", (-2.2, -0.5, 0), "INGLÊS", (120, 200, 240), 1.0),
                 promessa("p2", (-0.6, 0.2, 0), "DIETA", (130, 220, 130), 1.0),
                 promessa("p3", (-1.5, 1.2, 0), "LER", (250, 200, 90), 1.0)]
    return ctx


def p4(ctx, t, u):
    camera(ctx, (-1.5, -9, 3.6), (-0.5, -8, 3.2), (-0.8, 1, 1.8), u)
    for i, g in enumerate(ctx["pr"]):
        g.location.z = abs(math.sin(t * 5 + i)) * 0.2
    acena(ctx["moco"], t)


def c5():  # a promessa da tia ocupa a cozinha
    ctx = base((0.9, 0.85, 0.8)); comodo(parede=(250, 240, 200), piso=(210, 210, 215))
    cx("pia", (-4.6, 2.8, 0.9), (2.6, 1.4, 1.8), (240, 240, 245), bisel=0.05)
    cx("gel", (4.8, 3.2, 1.8), (1.6, 1.4, 3.6), (245, 245, 250), bisel=0.1)
    g = grupo("boca", (0, 2.0, 2.4))
    filho(cx("bc", (0, 2.0, 2.4), (5.0, 3.0, 4.6), (230, 100, 110), bisel=0.4), g)
    filho(cx("zip", (0, 0.48, 2.2), (3.6, 0.08, 0.35), (200, 200, 205), bisel=0.02), g)
    for k in range(9):
        filho(cx(f"dente{k}", (-1.6 + k * 0.4, 0.42, 2.2), (0.12, 0.1, 0.5), (150, 150, 155)), g)
    olhos("bo", (0, 0.45, 3.6), 1.8, g)
    texto("bot", (0, 0.42, 1.3), "PARAR DE FOFOCAR", 0.32, (255, 255, 255), extr=0.01)
    ctx["boca"] = g
    ctx["tia"] = boneco("tia", (-2.2, -1.2, 0), giro=35, boca="o")
    return ctx


def p5(ctx, t, u):
    camera(ctx, (2.5, -9.5, 3.5), (1.5, -8, 3.2), (-0.5, 1, 2.2), u)
    ctx["boca"].scale = (1, 1, 1 + 0.03 * math.sin(t * 3))
    cabeca(ctx["tia"], 20 * math.sin(t * 2))


def c6():  # caminhão do lixo recolhe promessa vencida
    ctx = base(CEU); rua()
    g = grupo("cam", (1.0, 4.0, 0))
    filho(cx("cab", (1.0, -0.5, 1.6), (2.6, 2.2, 2.6), (240, 240, 240), bisel=0.12), g)
    filho(cx("cac", (1.0, 4.0, 2.0), (2.8, 6.0, 3.4), (60, 150, 80), bisel=0.12), g)
    filho(texto("lixo", (-0.43, 4.0, 2.2), "PROMESSA VENCIDA", 0.38, (255, 255, 255), rot=(90, 0, -90)), g)
    for sy in (-0.5, 2.5, 5.5):
        for s in (-1, 1):
            filho(cilindro(f"rl{sy}{s}", (1.0 + s * 1.35, sy, 0.55), 0.55, 0.4, (25, 25, 28), rot=(0, 90, 0)), g)
    ctx["cam_lixo"] = g
    ctx["gari"] = boneco("moco", (-1.2, 6.5, 0.3), giro=90, camisa=(250, 120, 30))
    ctx["voa"] = promessa("pv", (-1.0, 6.0, 1.5), "ACADEMIA 2026", (200, 200, 200), 0.8)
    return ctx


def p6(ctx, t, u):
    camera(ctx, (-6, -6, 3.2), (-5, -4, 3.6), (0.5, 4, 2.2), u)
    k = (t * 0.9) % 1.0
    ctx["voa"].location = (-1.0 + 2.2 * k, 0, 1.5 + 3.0 * math.sin(k * 3.14))
    ctx["voa"].rotation_euler.y = k * 6
    braco(ctx["gari"], -120 + 60 * math.sin(t * 6))


def c7():  # até que um dia o Marquinhos foi pra academia
    ctx = base(CEU); rua()
    cx("acad", (5.6, 6, 2.5), (5, 8, 5), (60, 60, 70), bisel=0.1)
    texto("act", (3.0, 6, 4.2), "ACADEMIA", 0.6, (230, 60, 60), rot=(90, 0, -90), emit=1.5)
    ctx["mq"] = boneco("marquinhos", (0.6, -2.0, 0.3), giro=-150)
    return ctx


def p7(ctx, t, u):
    camera(ctx, (-2, -10, 2.4), (-1.5, -8, 2.8), (1.5, 3, 2.2), u)
    andar(ctx["mq"], (0.6, -2.0), (2.2, 4.0), u, t)


def c8():  # o haltere fez as malas chorando
    ctx = base(CEU); rua()
    cx("casa", (-5.6, 0.0, 2.0), (4, 4, 4), (250, 220, 150), bisel=0.08)
    ctx["h"] = haltere_vivo("hal", (0, -2, 1.0), 0.9)
    ctx["mala"] = cx("mala", (1.0, -2.2, 0.55), (0.9, 0.4, 0.7), (150, 80, 40), bisel=0.05)
    particulas(ctx, "lag", 10, (120, 190, 255), tam=0.12, area=(0.6, 0.2, 1.0), centro=(0, -2.4, 0.3), emit=1.0)
    return ctx


def p8(ctx, t, u):
    camera(ctx, (0, -9, 2.2), (0.8, -7.5, 2.0), (0.9, -1, 1.0), u, lente=32)
    x = 1.6 * u
    ctx["h"].location = (x, -2, 1.0 + abs(math.sin(t * 6)) * 0.25)
    ctx["mala"].location = (x + 1.0, -2.2, 0.55 + abs(math.sin(t * 6)) * 0.25)
    lst, c, area = ctx["lag"]
    for o, xx, yy, f, a in lst:
        k = (t * 1.5 + f) % 1.0
        o.location = (x + (-0.25 if f < 0.5 else 0.25), -2.5, 1.05 - k * 1.0)


def c9():  # a rua inteira foi aplaudir
    ctx = base(CEU); rua()
    ctx["gente"] = [boneco("morador", (x, y, 0.3), giro=-10 + x * 3) for x, y in
                    ((-2.5, -1), (-0.8, 0), (0.9, -0.5), (2.6, 0.5), (-1.6, 1.8), (1.8, 2.0), (0, 2.8))]
    particulas(ctx, "conf", 50, (250, 90, 120), tam=0.15, area=(10, 6, 8), centro=(0, 0, 0.3), emit=0.6)
    for i, o in enumerate(ctx["conf"][0]):
        o[0].data.materials[0] = B.mat([(250, 90, 120), (90, 200, 250), (250, 220, 80), (120, 230, 120)][i % 4], 0.5, 0.6)
    return ctx


def p9(ctx, t, u):
    camera(ctx, (0, -11, 3.0), (0, -9.5, 3.4), (0, 1, 2.4), u)
    for i, b in enumerate(ctx["gente"]):
        braco(b, -120 + 25 * math.sin(t * 12 + i)); pula(b, t + i * 0.3, 0.3, 6)
    particulas_cair(ctx, "conf", t, 0.4)


def c10():  # foi só tirar foto no espelho
    ctx = base((0.9, 0.9, 0.95)); comodo(parede=(70, 70, 80), piso=(50, 50, 55), janela=False, porta=False)
    cx("espelho", (0, 4.75, 2.8), (6, 0.08, 4.4), (220, 230, 240), rough=0.02)
    for x in (-5, 5):
        haltere(f"hx{x}", (x, 3.5, 0.3), 0.6)
    ctx["mq"] = boneco("marquinhos", (0, 2.2, 0), giro=180)
    celular(ctx["mq"])
    ctx["flash"] = bpy.data.lights.new("flash", "POINT"); ctx["flash"].energy = 0
    fo = bpy.data.objects.new("flash", ctx["flash"]); bpy.context.scene.collection.objects.link(fo)
    fo.location = (0.5, 2.0, 2.5)
    return ctx


def p10(ctx, t, u):
    camera(ctx, (-2.5, -6, 3.2), (-1.5, -4.5, 3.0), (0, 3, 2.2), u)
    ctx["flash"].energy = 3000 if (t % 1.2) < 0.08 else 0
    braco(ctx["mq"], -80, 0)
    cabeca(ctx["mq"], 10 * math.sin(t * 2), -5)


def c11():  # o haltere voltou com a promessa nova, Marquinhos dorme no chão
    ctx = base((0.9, 0.85, 0.8)); comodo(parede=(200, 225, 240), piso=(180, 140, 100))
    sofa("sofa", (0, 2.5, 0), (90, 120, 170), 5.0)
    haltere_vivo("hal", (-0.9, 2.3, 1.45), 1.0)
    ctx["pn"] = promessa("pn", (1.2, 2.2, 0.9), "SEGUNDA\nEU COMEÇO", (250, 200, 90), 1.0)
    ctx["mq"] = boneco("marquinhos", (-1.4, 0.4, 0.3), giro=0)
    ctx["mq"].raiz.rotation_euler = (0, rad(90), 0)
    ctx["zz"] = texto("zz", (1.0, 0.2, 1.8), "zzz", 0.5, (80, 80, 160), emit=0.5)
    return ctx


def p11(ctx, t, u):
    camera(ctx, (0.3, -7.0, 3.6), (0.1, -6.0, 3.4), (0.0, 1.0, 1.0), u)
    ctx["pn"].location.z = abs(math.sin(t * 3)) * 0.15
    ctx["zz"].location.z = 1.8 + 0.15 * math.sin(t * 2)


def c12():  # CTA
    ctx = base((0.9, 0.85, 0.8)); comodo(parede=(200, 225, 240), piso=(180, 140, 100))
    sofa("sofa", (0, 3.0, 0), (90, 120, 170), 5.0)
    promessa("pz", (-1.0, 2.8, 0.9), "?", (250, 200, 90), 0.9)
    ctx["caio"] = boneco("caio", (1.5, -1.0, 0), giro=-10)
    ctx["bal"] = balao("bal", (2.0, -0.8, 4.6), "?", 0.9, larg=1.4)
    return ctx


def p12(ctx, t, u):
    camera(ctx, (0.5, -9.5, 3.2), (0.8, -8, 3.2), (0.5, 1, 2.2), u)
    acena(ctx["caio"], t)
    ctx["bal"].rotation_euler.z = 0.15 * math.sin(t * 3)


def CENAS():
    m = [(c1, p1), (c2, p2), (c3, p3), (c4, p4), (c5, p5), (c6, p6), (c7, p7), (c8, p8), (c9, p9), (c10, p10),
         (c11, p11), (c12, p12)]
    return [{"n": i + 1, "frase": F[i], "dur": dur(F[i]), "montar": mm, "posar": pp} for i, (mm, pp) in enumerate(m)]
