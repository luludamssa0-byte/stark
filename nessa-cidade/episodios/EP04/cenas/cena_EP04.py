"""EP04 · Fura-fila encolhe. Decupagem do Visual + animação da Cenas (uma cena por frase)."""
import json, math, os
from motor_ep import *  # noqa: F401,F403

R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roteiro.json")))
F = [f[2] for f in R["frases"]]
CEU = (0.5, 0.68, 0.95)


def formiga(nome, c, s=1.0, giro=0.0, cor=(45, 30, 25), coroa=False):
    g = grupo(nome, c)
    x, y, z = c
    for k, (dy, r) in enumerate(((-0.55, 0.22), (0.0, 0.18), (0.6, 0.32))):
        filho(esfera(f"{nome}b{k}", (x, y + dy * s, z + 0.35 * s), r * s, cor, rough=0.3, seg=16), g)
    for k, dy in enumerate((-0.15, 0.0, 0.15)):
        for sd in (-1, 1):
            filho(cx(f"{nome}l{k}{sd}", (x + sd * 0.3 * s, y + dy * s, z + 0.18 * s), (0.5 * s, 0.05 * s, 0.05 * s), cor,
                     bisel=0, rot=(0, rad(-sd * 35), 0)), g)
    for sd in (-1, 1):
        filho(cx(f"{nome}a{sd}", (x + sd * 0.12 * s, y - 0.85 * s, z + 0.6 * s), (0.04 * s, 0.4 * s, 0.04 * s), cor,
                 bisel=0, rot=(rad(40), 0, rad(sd * 20))), g)
        filho(esfera(f"{nome}o{sd}", (x + sd * 0.1 * s, y - 0.74 * s, z + 0.42 * s), 0.05 * s, (250, 250, 250), seg=8), g)
    if coroa:
        filho(cx(f"{nome}cr", (x, y - 0.55 * s, z + 0.62 * s), (0.35 * s, 0.35 * s, 0.15 * s), (250, 210, 60), emit=0.5), g)
    g.rotation_euler.z = rad(giro)
    return g


def coroa(b):
    return B.caixa(f"{b.nome}_coroa", b.pesc.matrix_world @ Vector((0, 0, 1.05)),
                   (0.9 * b.escala, 0.9 * b.escala, 0.3 * b.escala), (250, 210, 60), b.pesc, emit=0.6)


def c1():  # gancho: Valdir passa a fila e encolhe a cada pessoa
    ctx = base(CEU); rua()
    cx("padaria", (5.5, 4, 2.0), (4, 6, 4), (240, 180, 120), bisel=0.08)
    texto("padt", (3.45, 4, 3.4), "PADARIA", 0.6, (120, 50, 30), rot=(90, 0, -90))
    ctx["fila"] = [boneco("morador", (2.4, -6 + i * 1.5, 0.3), giro=180) for i in range(6)]
    ctx["v"] = boneco("valdir", (1.0, -9.0, 0.3), giro=180)
    return ctx


def p1(ctx, t, u):
    camera(ctx, (-5, -12, 4.0), (-4, -9, 3.6), (1.5, -2, 1.8), u)
    y = -9 + 10.5 * u
    passou = sum(1 for b in ctx["fila"] if b.base.y < y)
    s = 1 - 0.09 * passou
    andar(ctx["v"], (1.0, -9.0), (1.0, 1.5), u, t)
    ctx["v"].raiz.scale = (s, s, s)


def c2():  # apresentação: Caio na fila, Valdir pequeno passando na frente
    ctx = base(CEU); rua()
    ctx["caio"] = boneco("caio", (0, -3.0, 0.3), giro=0)
    for i in range(3):
        boneco("morador", (0.2, -0.8 + i * 1.6, 0.3), giro=0)
    ctx["v"] = boneco("valdir", (2.5, -4.2, 0.3), giro=90, escala=0.45)
    return ctx


def p2(ctx, t, u):
    camera(ctx, (2.0, -10, 3.0), (1.5, -8.5, 2.6), (0.3, -2.5, 1.8), u)
    andar(ctx["v"], (2.5, -4.2), (-0.2, -4.2), u, t, passo=9, altura=0.08)
    cabeca(ctx["caio"], -10 - 25 * u, 25 * u)


def c3():  # o mais alto do bairro, hoje toma café num dedal
    ctx = base((0.9, 0.85, 0.8)); comodo(parede=(240, 220, 190), piso=(170, 120, 80))
    mesa("mesa", (0, 1.0, 0), 4.0, 2.4, toalha=(230, 80, 80))
    cilindro("caneca", (1.0, 1.2, 1.75), 0.35, 0.9, (250, 250, 250))
    ctx["v"] = boneco("valdir", (-0.4, 0.9, 1.17), giro=10, escala=0.3)
    na_mao(ctx["v"], lambda c: cilindro("dedal", c, 0.04, 0.07, (200, 200, 210), rough=0.2), (0, -0.4, -1.0))
    g = grupo("quadro", (-3.5, 4.8, 3.6))
    filho(cx("qf", (-3.5, 4.8, 3.6), (1.8, 0.1, 2.4), (140, 95, 60)), g)
    filho(cx("qi", (-3.5, 4.74, 3.6), (1.5, 0.05, 2.1), (200, 230, 250)), g)
    for k, cor in enumerate(((160, 150, 115), (232, 192, 155))):
        filho(cx(f"qv{k}", (-3.5, 4.7, 3.0 + k * 1.0), (0.5, 0.04, 0.9 if k == 0 else 0.45), cor), g)
    return ctx


def p3(ctx, t, u):
    camera(ctx, (-3.0, -6, 3.6), (0.8, -3.2, 2.0), (-1.5, 3, 2.6), u, alvo2=(-0.4, 0.9, 1.4))
    braco(ctx["v"], -110 + 10 * math.sin(t * 2))


def c4():  # fila do banco, todo mundo olhando pro chão
    ctx = base((0.9, 0.9, 0.95)); comodo(parede=(215, 225, 235), piso=(200, 200, 205), janela=False)
    texto("banco", (0, 4.8, 4.6), "BANCO", 0.8, (40, 80, 160))
    cx("balc", (0, 3.4, 0.9), (8, 1.2, 1.8), (120, 140, 170), bisel=0.05)
    for i in range(5):
        cilindro(f"post{i}", (-1.6, -2 + i * 1.3, 0.6), 0.08, 1.2, (200, 180, 60), rough=0.2)
    ctx["fila"] = [boneco("morador", (-0.6, -2.5 + i * 1.3, 0), giro=180) for i in range(5)]
    return ctx


def p4(ctx, t, u):
    camera(ctx, (3.5, -9, 3.4), (2.8, -7.5, 3.0), (-0.5, 0, 1.6), u)
    for i, b in enumerate(ctx["fila"]):
        cabeca(b, 15 * math.sin(t * 1.5 + i), 35)


def c5():  # no Natal, furou a fila do pavê e caiu na travessa
    ctx = base((0.9, 0.8, 0.75)); comodo(parede=(240, 225, 200), piso=(170, 120, 80))
    pinheiro("pin", (4.6, 3.6, 0), 1.2)
    mesa("mesa", (0, 1.0, 0), 5.0, 2.4, toalha=(250, 250, 250))
    for k, cor in enumerate(((245, 225, 170), (120, 70, 40), (250, 240, 210))):
        cx(f"pave{k}", (0, 1.0, 1.25 + k * 0.18), (1.8, 1.0, 0.18), cor, bisel=0.02)
    cx("vidro", (0, 1.0, 1.45), (1.9, 1.1, 0.6), (200, 230, 255), rough=0.05)
    ctx["fam"] = [boneco("tia", (-2.0, 2.4, 0), giro=200, boca="o"), boneco("primo", (2.0, 2.4, 0), giro=160, boca="o")]
    ctx["v"] = boneco("valdir", (0, 1.0, 3.0), giro=0, escala=0.25)
    return ctx


def p5(ctx, t, u):
    camera(ctx, (0, -7, 3.6), (0, -5, 3.0), (0, 1, 1.6), u)
    k = min(1, u * 1.4)
    ctx["v"].raiz.location.z = 3.0 - 1.55 * k * k
    ctx["v"].raiz.rotation_euler.x = rad(60 * k)
    for b in ctx["fam"]:
        braco(b, -60 * k)


def c6():  # posto de saúde com lupa
    ctx = base((0.9, 0.95, 0.95)); comodo(parede=(245, 250, 250), piso=(220, 230, 230), janela=False)
    cx("cruz1", (0, 4.8, 4.4), (0.4, 0.1, 1.2), (230, 50, 50)); cx("cruz2", (0, 4.8, 4.4), (1.2, 0.1, 0.4), (230, 50, 50))
    cx("maca", (0.6, 1.6, 0.6), (3.0, 1.4, 1.2), (180, 220, 230), bisel=0.08)
    ctx["v"] = boneco("valdir", (0.9, 1.3, 1.22), giro=-20, escala=0.2)
    ctx["med"] = boneco("moco", (-1.8, 1.0, 0), giro=30, camisa=(250, 250, 250))
    ctx["lupa"] = na_mao(ctx["med"], lambda c: [
        cilindro("lupa_a", c, 0.55, 0.08, (60, 60, 65), rot=(90, 0, 0)),
        cilindro("lupa_v", (c[0], c[1] - 0.02, c[2]), 0.48, 0.1, (210, 235, 255), rot=(90, 0, 0), rough=0.02),
        cx("lupa_c", (c[0], c[1], c[2] - 0.85), (0.15, 0.15, 0.8), (120, 70, 40))], (0, -0.6, -1.4))
    return ctx


def p6(ctx, t, u):
    camera(ctx, (2.5, -6, 2.6), (1.8, -4.8, 2.2), (0.4, 1.3, 1.6), u)
    braco(ctx["med"], -75 + 6 * math.sin(t * 2), 18)
    acena(ctx["v"], t)


def c7():  # ficou do tamanho de uma formiga
    ctx = base((0.55, 0.75, 1.0), sol=3.4)
    chao((110, 170, 80))
    r = __import__("random").Random(4)
    for i in range(40):
        cx(f"grama{i}", (r.uniform(-3, 3), r.uniform(0.5, 4), 0.5), (0.06, 0.06, r.uniform(0.6, 1.6)), (70, 150, 60), bisel=0)
    ctx["v"] = boneco("valdir", (-0.35, 0, 0), giro=15, escala=0.18, boca="o")
    ctx["f"] = formiga("form", (0.45, 0.1, 0), 0.45, giro=-110)
    return ctx


def p7(ctx, t, u):
    camera(ctx, (0.1, -3.2, 0.5), (0.05, -2.2, 0.45), (0.05, 0.2, 0.25), u, lente=40)
    ctx["f"].location.x = 0.45 + 0.05 * math.sin(t * 3)
    cabeca(ctx["v"], -30)


def c8():  # entrou no formigueiro e furou a fila da rainha
    ctx = base((0.25, 0.15, 0.1), forca=0.6, sol=1.6)
    comodo(parede=(140, 95, 60), piso=(120, 80, 50), janela=False, porta=False, rodape=(110, 70, 40))
    ctx["rainha"] = formiga("rainha", (0, 3.0, 0), 2.6, coroa=True, cor=(80, 40, 30))
    ctx["fila"] = [formiga(f"f{i}", (1.4, -3.5 + i * 1.3, 0), 1.0, giro=180) for i in range(5)]
    ctx["v"] = boneco("valdir", (-1.0, -4.0, 0), giro=180, escala=0.8)
    return ctx


def p8(ctx, t, u):
    camera(ctx, (-3.5, -10, 3.4), (-2.5, -8, 2.8), (0, 0, 1.0), u)
    andar(ctx["v"], (-1.0, -4.0), (-0.2, 1.0), u, t, passo=8)
    for i, f in enumerate(ctx["fila"]):
        f.rotation_euler.z = rad(180 + 25 * u * (1 if i % 2 else -1))


def c9():  # agora ele é rei, e formiga nenhuma respeita fila
    ctx = base((0.25, 0.15, 0.1), forca=0.6, sol=1.6)
    comodo(parede=(140, 95, 60), piso=(120, 80, 50), janela=False, porta=False, rodape=(110, 70, 40))
    cx("trono", (0, 3.2, 1.0), (2.2, 1.6, 2.0), (200, 40, 60), bisel=0.1)
    cx("tronoc", (0, 3.9, 2.6), (2.2, 0.3, 2.0), (200, 40, 60), bisel=0.1)
    ctx["v"] = boneco("valdir", (0, 3.0, 2.0), giro=0, escala=0.8)
    coroa(ctx["v"])
    ctx["fs"] = [formiga(f"fz{i}", (0, 0, 0), 0.9) for i in range(9)]
    return ctx


def p9(ctx, t, u):
    camera(ctx, (0, -9, 3.6), (0, -7.5, 3.2), (0, 1.5, 1.8), u)
    for i, f in enumerate(ctx["fs"]):
        a = t * (0.9 + 0.15 * i) + i * 0.7
        f.location = (3.2 * math.cos(a), -0.2 + 1.6 * math.sin(a * 1.3), 0)
        f.rotation_euler.z = a + 1.57
    acena(ctx["v"], t)


def c10():  # CTA
    ctx = base((0.9, 0.9, 0.95)); comodo(parede=(215, 225, 235), piso=(200, 200, 205), janela=False)
    texto("banco", (0, 4.8, 4.6), "BANCO", 0.8, (40, 80, 160))
    for i in range(3):
        boneco("morador", (-1.6 + i * 0.4, 1.0 + i * 1.3, 0), giro=180)
    ctx["caio"] = boneco("caio", (1.0, -1.5, 0), giro=-5)
    ctx["v"] = boneco("valdir", (2.3, -2.2, 0), giro=-10, escala=0.12)
    ctx["bal"] = balao("bal", (2.1, -1.2, 4.6), "?", 0.9, larg=1.4)
    return ctx


def p10(ctx, t, u):
    camera(ctx, (0.6, -9.5, 3.0), (0.8, -8, 3.0), (1.2, -1, 2.0), u)
    acena(ctx["caio"], t); acena(ctx["v"], t + 0.3)
    ctx["bal"].rotation_euler.z = 0.15 * math.sin(t * 3)


def CENAS():
    m = [(c1, p1), (c2, p2), (c3, p3), (c4, p4), (c5, p5), (c6, p6), (c7, p7), (c8, p8), (c9, p9), (c10, p10)]
    return [{"n": i + 1, "frase": F[i], "dur": dur(F[i]), "montar": mm, "posar": pp} for i, (mm, pp) in enumerate(m)]
