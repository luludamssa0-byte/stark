"""EP06 · Na volta a gente conversa. Decupagem do Visual + animação da Cenas (uma cena por frase)."""
import json, math, os
from motor_ep import *  # noqa: F401,F403

R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roteiro.json")))
F = [f[2] for f in R["frases"]]
CEU = (0.5, 0.68, 0.95)


def marco(nome, c, km):
    g = grupo(nome, c)
    filho(cx(nome + "a", (c[0], c[1], c[2] + 0.7), (0.9, 0.3, 1.4), (250, 250, 250), bisel=0.08), g)
    filho(cx(nome + "b", (c[0], c[1] - 0.01, c[2] + 1.15), (0.9, 0.3, 0.5), (230, 180, 40), bisel=0.05), g)
    filho(texto(nome + "t", (c[0], c[1] - 0.17, c[2] + 0.65), f"KM\n{km}", 0.26, (20, 20, 25), extr=0.01), g)
    return g


def sala():
    comodo(parede=(245, 225, 205), piso=(170, 120, 80))
    sofa("sofa", (0, 3.4, 0), (200, 110, 90), 4.0)


def c1():  # gancho: o caminho de casa estica
    ctx = base(CEU); estrada()
    ctx["casa"] = grupo("casa", (0, 20, 0))
    filho(cx("casa_c", (3.5, 20, 2.0), (4, 4, 4), (250, 220, 150), bisel=0.08), ctx["casa"])
    filho(cx("casa_t", (3.5, 20, 4.25), (4.6, 4.6, 0.5), (190, 80, 60), bisel=0.08), ctx["casa"])
    ctx["mae"] = boneco("mae", (-0.5, -1.0, 0.1), giro=-10)
    ctx["caio"] = boneco("caio", (1.0, -1.5, 0.1), giro=10, boca="o", escala=0.85)
    ctx["bal"] = balao("bal", (0.2, -1.2, 4.7), "na volta a\ngente conversa", 0.3)
    return ctx


def p1(ctx, t, u):
    camera(ctx, (0.5, -9, 2.6), (0.3, -7.5, 3.0), (0.3, 8, 2.0), u)
    ctx["casa"].location.y = 20 + 120 * u * u
    braco(ctx["mae"], -80)


def c2():  # apresentação: a mãe falou isso no mercado
    ctx = base((0.9, 0.9, 0.9)); comodo(parede=(240, 240, 230), piso=(210, 210, 200), janela=False, porta=False)
    for k in range(2):
        for j in range(4):
            cx(f"prat{k}{j}", (-3.5 + k * 7, 3.6, 0.6 + j * 1.1), (3.6, 1.2, 0.12), (180, 180, 185))
            for i in range(6):
                cx(f"prod{k}{j}{i}", (-5 + k * 7 + i * 0.6, 3.5, 0.95 + j * 1.1), (0.45, 0.5, 0.6),
                   MORADORES[(i + j + k) % 8], bisel=0.04)
    cx("caixa", (2.6, 0.6, 0.8), (2.4, 1.2, 1.6), (200, 60, 60), bisel=0.05)
    boneco("caixa_mercado", (2.6, 1.8, 0), giro=200)
    ctx["mae"] = boneco("mae", (-0.6, -0.5, 0), giro=-40)
    ctx["caio"] = boneco("caio", (0.9, -1.2, 0), giro=30, boca="o", escala=0.85)
    na_mao(ctx["caio"], lambda c: cx("choc", c, (0.5, 0.15, 0.3), (120, 60, 30)), (0, -0.2, -1.0))
    return ctx


def p2(ctx, t, u):
    camera(ctx, (0, -8.5, 3.2), (0.2, -7, 3.0), (0.2, 0.5, 2.0), u)
    braco(ctx["mae"], -90 + 5 * math.sin(t * 8), 10)
    braco(ctx["caio"], -60)


def c3():  # cinco minutos de caminho, durou três dias
    ctx = base(CEU); estrada()
    placa("casa5", (3.6, 6, 3.0), "CASA  5 min", 3.2, 1.0, tam=0.45)
    ctx["mae"] = boneco("mae", (-0.7, 0, 0.1), giro=180)
    ctx["caio"] = boneco("caio", (0.7, 0.3, 0.1), giro=180, escala=0.85)
    ctx["sol"] = sol_bola("sol3", (0, 120, 20), 6.0)
    return ctx


def p3(ctx, t, u):
    camera(ctx, (2.0, -8, 2.6), (1.5, -7, 2.8), (0, 10, 3.5), u)
    a = u * 3 * 6.283
    dia = 0.5 + 0.5 * math.cos(a)
    ctx["mundo"].inputs["Color"].default_value = (0.05 + 0.45 * dia, 0.06 + 0.62 * dia, 0.15 + 0.8 * dia, 1)
    ctx["sol"].location = (40 * math.sin(a), 120, 25 * math.cos(a))
    andar(ctx["mae"], (-0.7, 0), (-0.7, 2.5), u, t, passo=5)
    andar(ctx["caio"], (0.7, 0.3), (0.7, 2.8), u, t + 0.2, passo=5)


def c4():  # pousada pra filho que fez arte
    ctx = base(CEU); rua()
    cx("pous", (5.4, 2.0, 2.5), (4.6, 7, 5), (230, 160, 110), bisel=0.08)
    texto("pous_t", (3.05, 2.0, 3.8), "POUSADA\nDO CASTIGO", 0.5, (90, 40, 20), rot=(90, 0, -90))
    ctx["kids"] = [boneco("morador", (1.6 + (i % 2) * 0.6, -3.5 + i * 1.3, 0.3), giro=-90, escala=0.75) for i in range(5)]
    for i, b in enumerate(ctx["kids"]):
        B.caixa(f"moch{i}", b.raiz.matrix_world @ Vector((0, 0.4, 1.5)), (0.6, 0.3, 0.7), (60, 90, 200), b.raiz)
    return ctx


def p4(ctx, t, u):
    camera(ctx, (-3, -10, 3.0), (-2.5, -8.5, 3.2), (2.5, 0, 2.2), u)
    for i, b in enumerate(ctx["kids"]):
        cabeca(b, 0, 15)
        respira(b, t + i)


def c5():  # placa: próxima saída em 400 km
    ctx = base(CEU); estrada()
    g = grupo("pl", (0, 10, 0))
    filho(cx("pl_f", (0, 10, 6.2), (6.4, 0.2, 2.4), (30, 120, 70), bisel=0.05), g)
    filho(texto("pl_t", (0, 9.88, 6.2), "PRÓXIMA SAÍDA\n400 km", 0.6, (250, 250, 250)), g)
    for s in (-1, 1):
        filho(cx(f"pl_p{s}", (s * 3.4, 10, 3.0), (0.25, 0.25, 6.0), (130, 130, 135)), g)
    return ctx


def p5(ctx, t, u):
    camera(ctx, (0.5, -4, 2.2), (0.3, 4, 3.0), (0, 10, 6.0), u)


def c6():  # primo chegou de barba
    ctx = base((0.9, 0.85, 0.85)); sala()
    for i in range(8):
        esfera(f"bx{i}", (-4 + i * 1.15, 4.6, 4.6 + 0.3 * math.sin(i)), 0.45, MORADORES[i % 6], rough=0.3)
    texto("parab", (0, 4.8, 5.4), "PARABÉNS", 0.6, (230, 60, 120))
    ctx["pr"] = boneco("primo", (0, 0, 0), giro=0, boca="o")
    p = ctx["pr"].pesc
    B.caixa("barba", p.matrix_world @ Vector((0, -0.45, -0.15)), (0.9, 0.25, 1.3), (60, 40, 25), p, bisel=0.1)
    return ctx


def p6(ctx, t, u):
    camera(ctx, (0, -8.5, 3.0), (0, -6.5, 3.0), (0, 0.5, 2.0), u)
    andar(ctx["pr"], (0, 2.5), (0, 0), u, t, passo=5)


def c7():  # quebrei o vaso preferido dela
    ctx = base((0.9, 0.85, 0.85)); sala()
    cx("mesinha", (0, 1.2, 0.5), (1.4, 1.0, 1.0), (140, 95, 60), bisel=0.05)
    ctx["vaso"] = cilindro("vaso", (0, 1.2, 1.6), 0.35, 1.2, (60, 120, 200), rough=0.2)
    ctx["cacos"] = [cx(f"caco{i}", (0, 1.2, 1.6), (0.25, 0.25, 0.12), (60, 120, 200)) for i in range(10)]
    ctx["caio"] = boneco("caio", (-1.6, -0.4, 0), giro=-20, boca="o", escala=0.85)
    return ctx


def p7(ctx, t, u):
    camera(ctx, (1.2, -7.5, 2.8), (0.8, -6, 2.6), (-0.4, 0.8, 1.4), u)
    k = min(1, max(0, (u - 0.25) / 0.35))
    ctx["vaso"].hide_render = k > 0
    for i, c in enumerate(ctx["cacos"]):
        a = i * 0.63
        c.location = (math.cos(a) * 1.4 * k, 1.2 + math.sin(a) * 1.0 * k - 0.5 * k, max(0.07, 1.6 - 1.6 * k * k))
        c.hide_render = k == 0
    cabeca(ctx["caio"], 0, 25 * k)


def c8():  # esperei a frase, ela não veio
    ctx = base((0.75, 0.7, 0.7)); sala()
    ctx["mae"] = boneco("mae", (-1.0, 0.2, 0), giro=25)
    ctx["caio"] = boneco("caio", (1.0, -0.6, 0), giro=-40, boca="o", escala=0.85)
    cx("relf", (2.6, 4.8, 4.2), (1.2, 0.1, 1.2), (250, 250, 250), bisel=0.3)
    ctx["pont"] = cx("relp", (2.6, 4.72, 4.2), (0.06, 0.05, 0.5), (30, 30, 30))
    particulas(ctx, "suor", 6, (140, 200, 255), tam=0.1, area=(0.5, 0.2, 0.8), centro=(1.0, -1.1, 2.0), emit=1.0)
    return ctx


def p8(ctx, t, u):
    camera(ctx, (0, -6.5, 2.8), (0, -5.5, 2.7), (0, 0, 2.0), u, lente=34)
    ctx["pont"].rotation_euler.y = math.floor(t * 1.0) * 0.5
    treme(ctx["caio"], t, 0.02)
    lst, c, area = ctx["suor"]
    for o, x, y, f, a in lst:
        k = (t * 0.8 + f) % 1.0
        o.location = (c[0] + x, c[1], c[2] + 0.8 - k * 0.8)


def c9():  # o vizinho fechou a janela devagarinho
    ctx = base((0.75, 0.7, 0.7), sol=2.2); chao((115, 185, 85))
    for nome, c, tm in (("pv_e", (-2.6, 2.0, 3.0), (2.8, 0.6, 6)), ("pv_d", (2.6, 2.0, 3.0), (2.8, 0.6, 6)),
                        ("pv_b", (0, 2.0, 1.1), (2.4, 0.6, 2.2)), ("pv_c", (0, 2.0, 5.1), (2.4, 0.6, 1.8))):
        cx(nome, c, tm, (240, 200, 150), bisel=0.03)
    comodo_luz = bpy.data.lights.new("dentro", "POINT"); comodo_luz.energy = 300
    o = bpy.data.objects.new("dentro", comodo_luz); bpy.context.scene.collection.objects.link(o); o.location = (0, 1.0, 3.5)
    cx("fundo_q", (0, 4.5, 3.0), (3, 0.2, 4), (120, 100, 110))
    ctx["viz"] = boneco("tio", (0, 2.6, 1.3), giro=0, boca="o")
    ctx["folha"] = [cx(f"folha{k}", (k * 0.6, 1.62, 3.2), (1.2, 0.08, 2.0), (90, 150, 110), bisel=0.03) for k in (-1, 1)]
    cx("jan_bat", (0, 1.6, 4.25), (2.8, 0.15, 0.15), (250, 250, 250))
    return ctx


def p9(ctx, t, u):
    camera(ctx, (0.4, -6.5, 3.0), (0.2, -5.5, 3.1), (0, 2, 3.0), u)
    k = min(1, u * 1.15)
    for i, f in enumerate(ctx["folha"]):
        sg = -1 if i == 0 else 1
        f.location.x = sg * (1.8 - 1.2 * k)
    cabeca(ctx["viz"], 15 * math.sin(t * 2), 0)


def c10():  # ela só falou: tá bom
    ctx = base((0.2, 0.08, 0.06), forca=0.6, sol=1.2, sol_rot=(30, 0, 160)); sala()
    lz = bpy.data.lights.new("verm", "POINT"); lz.energy = 1500; lz.color = (1.0, 0.25, 0.2)
    o = bpy.data.objects.new("verm", lz); bpy.context.scene.collection.objects.link(o); o.location = (2.5, -2.5, 3.5)
    ctx["mae"] = boneco("mae", (0, 0.5, 0), giro=0)
    ctx["bal"] = balao("bal", (0.5, 0.3, 4.3), "tá bom", 0.4)
    return ctx


def p10(ctx, t, u):
    camera(ctx, (0, -6.5, 2.8), (0, -3.8, 2.9), (0, 0.5, 2.7), u, lente=34)
    s = 1.0 if u > 0.4 else 0.0
    ctx["bal"].scale = (s, s, s)


def c11():  # estou gravando do quilômetro nove mil
    ctx = base((0.95, 0.55, 0.35), forca=1.0, sol=2.2, sol_rot=(80, 0, -80)); estrada()
    sol_bola("sol11", (-30, 150, 6), 9.0, (255, 140, 60), 3.0)
    marco("km", (2.0, 1.5, 0), "9000")
    ctx["caio"] = boneco("caio", (0.4, 0.0, 0.1), giro=0, escala=0.85, cabelo=(50, 35, 25))
    p = ctx["caio"].pesc
    B.caixa("barba11", p.matrix_world @ Vector((0, -0.45, -0.1)), (0.9, 0.2, 0.5), (50, 35, 25), p, bisel=0.06)
    celular(ctx["caio"])
    return ctx


def p11(ctx, t, u):
    camera(ctx, (0.6, -5.5, 2.4), (0.6, -4.5, 2.4), (0.8, 0.5, 1.8), u)
    braco(ctx["caio"], -100)


def c12():  # CTA
    ctx = base(CEU); estrada()
    marco("km12", (2.2, 2.0, 0), "9001")
    ctx["caio"] = boneco("caio", (0, -1.0, 0.1), giro=0)
    ctx["bal"] = balao("bal", (1.6, -0.6, 4.8), "?", 0.9, larg=1.4)
    return ctx


def p12(ctx, t, u):
    camera(ctx, (0, -8.5, 3.0), (0, -7.0, 3.0), (0.3, 0, 2.4), u)
    acena(ctx["caio"], t)
    ctx["bal"].rotation_euler.z = 0.15 * math.sin(t * 3)


def CENAS():
    m = [(c1, p1), (c2, p2), (c3, p3), (c4, p4), (c5, p5), (c6, p6), (c7, p7), (c8, p8), (c9, p9), (c10, p10),
         (c11, p11), (c12, p12)]
    return [{"n": i + 1, "frase": F[i], "dur": dur(F[i]), "montar": mm, "posar": pp} for i, (mm, pp) in enumerate(m)]
