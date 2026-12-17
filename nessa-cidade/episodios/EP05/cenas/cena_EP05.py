"""EP05 · Entregador só toca no banho. Decupagem do Visual + animação da Cenas (uma cena por frase)."""
import json, math, os
from motor_ep import *  # noqa: F401,F403

R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roteiro.json")))
F = [f[2] for f in R["frases"]]
CEU = (0.5, 0.68, 0.95)
NOITE = dict(ceu=(0.03, 0.04, 0.1), forca=0.8, sol=0.5, sol_rot=(60, 0, 30))


def banheiro(curtina=(120, 200, 220)):
    comodo(parede=(200, 230, 240), piso=(230, 240, 245), janela=False, porta=False)
    for i in range(7):
        cx(f"azul{i}", (-6 + i * 2, 4.83, 1.0), (1.9, 0.02, 1.9), (150, 200, 225), bisel=0)
    cx("box", (0, 2.8, 0.1), (4.0, 3.6, 0.2), (240, 245, 250))
    cx("cano", (0, 4.6, 5.0), (0.15, 0.15, 1.2), (200, 200, 205), rough=0.2)
    cx("chuv", (0, 4.0, 4.5), (0.9, 0.9, 0.2), (210, 210, 215), rough=0.2)
    cx("braco_ch", (0, 4.3, 4.6), (0.15, 0.7, 0.15), (200, 200, 205), rough=0.2)
    cx("cortina", (0, 1.0, 1.1), (4.0, 0.06, 1.8), curtina, bisel=0.02, rough=0.4)
    cx("varao", (0, 1.0, 2.05), (4.2, 0.08, 0.08), (200, 200, 205), rough=0.2)


def vapor(ctx, centro=(0, 2.0, 3.0), n=24):
    particulas(ctx, "vap", n, (235, 240, 245), tam=0.35, area=(4, 2, 3.5), centro=centro, emit=0.0)


def vapor_subir(ctx, t):
    lst, c, area = ctx["vap"]
    for o, x, y, f, a in lst:
        k = (t * 0.35 + f) % 1.0
        o.location = (c[0] + x * (0.5 + k), c[1] + y, c[2] + k * area[2])
        s = 0.5 + k
        o.scale = (s, s, s)


def casa(nome, c, cor=(250, 220, 150)):
    x, y, z = c
    cx(nome, (x, y, z + 2.0), (5, 4, 4), cor, bisel=0.08)
    cx(nome + "t", (x, y, z + 4.25), (5.6, 4.6, 0.5), (190, 80, 60), bisel=0.08)
    cx(nome + "p", (x, y - 2.03, z + 1.2), (1.2, 0.08, 2.4), (140, 95, 60))
    return cx(nome + "cb", (x + 0.9, y - 2.06, z + 1.5), (0.18, 0.06, 0.18), (230, 60, 60), emit=0.5)


def c1():  # gancho: entregador toca a campainha, o vapor sai da janela do banheiro
    ctx = base(CEU); chao((115, 185, 85))
    cx("calc", (0, -3, 0.05), (14, 3, 0.1), (205, 205, 210), bisel=0)
    ctx["cb"] = casa("casa", (0, 0, 0))
    cx("janb", (-1.4, -2.03, 3.0), (1.2, 0.06, 0.9), (200, 230, 255), emit=0.6)
    vapor(ctx, (-1.4, -2.4, 3.0), 14)
    ctx["ad"] = boneco("ademir", (1.0, -3.4, 0.1), giro=180)
    na_mao(ctx["ad"], lambda c: pacote("pac", c, 0.9), (0, -0.2, -1.1))
    return ctx


def p1(ctx, t, u):
    camera(ctx, (3.5, -12, 2.6), (2.5, -9.5, 2.8), (0, -1.5, 2.2), u)
    vapor_subir(ctx, t)
    on = (t % 0.6) < 0.3 and u > 0.35
    ctx["cb"].data.materials[0] = B.mat((255, 80, 80) if on else (150, 40, 40), 0.5, 4.0 if on else 0.2)
    braco(ctx["ad"], -95 if u > 0.3 else -40)


def c2():  # apresentação: Seu Ademir entrega tudo no bairro
    ctx = base(CEU); rua()
    g = grupo("moto", (0, 0, 0))
    filho(cx("mt_c", (0, 0, 0.9), (0.6, 2.4, 0.6), (220, 40, 40), bisel=0.1), g)
    filho(cx("mt_b", (0, -1.0, 1.7), (1.2, 1.2, 1.0), (240, 200, 40), bisel=0.08), g)
    for sy in (-0.9, 0.9):
        filho(cilindro(f"mt_r{sy}", (0, sy, 0.45), 0.45, 0.25, (25, 25, 28), rot=(0, 90, 0)), g)
    ctx["moto"] = g
    ctx["ad"] = boneco("ademir", (0, 0.0, 0.7), giro=180)
    filho(ctx["ad"].raiz, g)
    ctx["caio"] = boneco("caio", (-3.0, -4.0, 0.3), giro=25)
    return ctx


def p2(ctx, t, u):
    camera(ctx, (-1, -12, 3.0), (-1, -10, 3.2), (-0.5, 0, 2.2), u)
    ctx["moto"].location = (1.2, 14 - 20 * u, 0.1)
    ctx["moto"].rotation_euler.z = rad(180)
    acena(ctx["caio"], t)


def c3():  # foi só a água esquentar
    ctx = base((0.55, 0.6, 0.65), forca=0.9); banheiro()
    ctx["caio"] = boneco("caio", (0, 2.6, 0.2), giro=0)
    gotas(ctx, (0, 3.6, 0.2), n=60, larg=0.9, alt=4.2)
    vapor(ctx)
    cx("camp", (-4.5, 4.8, 4.0), (0.6, 0.1, 0.6), (240, 240, 240), bisel=0.2)
    ctx["luz"] = cx("campl", (-4.5, 4.72, 4.0), (0.3, 0.05, 0.3), (230, 60, 60), emit=0.2)
    return ctx


def p3(ctx, t, u):
    camera(ctx, (1.5, -9.5, 3.6), (1.0, -8, 3.6), (0, 2, 2.4), u)
    gotas_posar(ctx, t, 2.2); vapor_subir(ctx, t)
    on = u > 0.55 and (t % 0.5) < 0.25
    ctx["luz"].data.materials[0] = B.mat((255, 80, 80) if on else (120, 40, 40), 0.5, 5.0 if on else 0.2)
    cabeca(ctx["caio"], (-35 if u > 0.55 else 0), 0)


def c4():  # toalha vale mais que dólar
    ctx = base((0.92, 0.9, 0.85)); comodo(parede=(30, 40, 60), piso=(60, 60, 70), janela=False, porta=False)
    placa("cot", (0, 4.6, 3.8), "TOALHA  R$ 999,00", 7.0, 1.0, fundo=(15, 15, 20), letra=(80, 255, 120), poste=False, tam=0.55)
    placa("cot2", (0, 4.6, 2.5), "DÓLAR  R$ 5,40", 7.0, 1.0, fundo=(15, 15, 20), letra=(255, 90, 90), poste=False, tam=0.55)
    ctx["pilha"] = []
    for i in range(9):
        k = cx(f"toa{i}", (-1.2 + (i % 3) * 1.2, 1.0, 0.25 + (i // 3) * 0.5), (1.1, 0.8, 0.45),
               [(250, 220, 80), (120, 200, 240), (250, 150, 190)][i % 3], bisel=0.12, emit=0.15)
        ctx["pilha"].append(k)
    cx("cofre", (3.6, 2.0, 1.2), (2.0, 1.8, 2.4), (90, 90, 100), bisel=0.08)
    return ctx


def p4(ctx, t, u):
    camera(ctx, (2.0, -8, 2.6), (0.5, -6.5, 3.2), (0, 2, 2.0), u)
    for i, k in enumerate(ctx["pilha"]):
        k.rotation_euler.z = 0.05 * math.sin(t * 3 + i)


def c5():  # irmã enrugada esperando celular
    ctx = base((0.55, 0.6, 0.65), forca=0.9); banheiro(curtina=(250, 170, 200))
    ctx["irma"] = boneco("irma", (0, 1.4, 0.2), giro=0, pele=(205, 165, 200), boca="o")
    p = ctx["irma"].pesc
    for k in range(4):
        B.caixa(f"ruga{k}", p.matrix_world @ Vector((0, -0.46, 0.2 + k * 0.14)), (0.6, 0.02, 0.03), (150, 110, 150), p)
    gotas(ctx, (0, 3.2, 0.2), n=40, larg=0.9, alt=4.2)
    vapor(ctx)
    ctx["bal"] = balao("bal", (0.5, 0.6, 4.4), "saiu pra\nentrega", 0.3)
    return ctx


def p5(ctx, t, u):
    camera(ctx, (1.0, -9, 3.6), (0.8, -7.5, 3.6), (0.5, 1.4, 2.6), u)
    gotas_posar(ctx, t, 2.2); vapor_subir(ctx, t)
    cabeca(ctx["irma"], 10 * math.sin(t * 1.5))


def c6():  # Black Friday, companhia de água decreta emergência
    ctx = base((0.55, 0.6, 0.75), sol=2.0); rua()
    cx("torre_p", (0, 8, 4.0), (0.8, 0.8, 8.0), (150, 150, 160))
    cilindro("torre", (0, 8, 9.0), 2.4, 3.0, (60, 130, 200), rough=0.4)
    texto("agua", (0, 5.55, 9.0), "ÁGUA", 0.8, (255, 255, 255))
    placa("emer", (0, -1.0, 3.0), "EMERGÊNCIA", 4.4, 1.2, fundo=(220, 40, 40), tam=0.55)
    ctx["sirene"] = [cx(f"sir{k}", (k * 1.6, 5.6, 10.8), (0.5, 0.5, 0.5), (255, 60, 60), emit=0.2) for k in (-1, 1)]
    texto("bf", (-4.8, 2, 7.5), "BLACK FRIDAY", 0.7, (255, 220, 60), rot=(90, 0, -60), emit=2.0)
    return ctx


def p6(ctx, t, u):
    camera(ctx, (2, -11, 2.4), (1.5, -9, 4.2), (0, 4, 6.0), u)
    for i, s in enumerate(ctx["sirene"]):
        on = ((t * 3 + i) % 2) < 1
        s.data.materials[0] = B.mat((255, 60, 60) if on else (120, 30, 30), 0.5, 8.0 if on else 0.1)


def c7():  # o chuveiro do bairro inteiro queimou
    ctx = base(**NOITE); rua()
    particulas(ctx, "fum", 40, (70, 70, 75), tam=0.6, area=(16, 30, 6), centro=(0, 10, 6), emit=0.0)
    particulas(ctx, "fai", 30, (255, 200, 60), tam=0.12, area=(16, 30, 6), centro=(0, 10, 6), emit=8.0)
    return ctx


def p7(ctx, t, u):
    camera(ctx, (0, -12, 3.0), (0, -10, 5.0), (0, 8, 4.0), u)
    particulas_cair(ctx, "fum", -t, 0.15)
    particulas_cair(ctx, "fai", t, 1.0)


def c8():  # ninguém tomava banho, ninguém recebia nada
    ctx = base((0.6, 0.62, 0.6), sol=2.2); rua()
    ctx["gente"] = [boneco("morador", (x, -1.5 + (i % 2), 0.3), giro=-x * 4, boca="o") for i, x in
                    enumerate((-3.0, -1.0, 1.0, 3.0))]
    particulas(ctx, "che", 26, (140, 200, 90), tam=0.12, area=(8, 2, 3), centro=(0, -1.0, 2.8), emit=1.0)
    cx("cx_corr", (4.6, -4.5, 1.2), (0.8, 0.6, 0.8), (40, 90, 160), bisel=0.05)
    cx("cx_poste", (4.6, -4.5, 0.4), (0.12, 0.12, 0.8), (90, 90, 95))
    return ctx


def p8(ctx, t, u):
    camera(ctx, (0, -11, 3.0), (0, -9.5, 3.0), (0, 0, 2.2), u)
    particulas_cair(ctx, "che", -t, 0.4)
    for i, b in enumerate(ctx["gente"]):
        cabeca(b, 0, 15 + 5 * math.sin(t * 2 + i))


def c9():  # Seu Ademir parado na esquina com cem caixas
    ctx = base(CEU); rua()
    import random as rr
    r = rr.Random(9)
    for i in range(60):
        pacote(f"pk{i}", (1.6 + (i % 5) * 0.95 - 1.9, -0.5 + ((i // 5) % 3) * 0.75, 0.6 + (i // 15) * 0.62), 1.0,
               cor=(190 + r.randint(-20, 20), 145, 95))
    ctx["ad"] = boneco("ademir", (-2.5, -2.2, 0.3), giro=20, boca="o")
    return ctx


def p9(ctx, t, u):
    camera(ctx, (-4, -11, 3.0), (-2.5, -9, 3.6), (0, 0, 2.0), u)
    cabeca(ctx["ad"], 40 * math.sin(t * 1.3))


def c10():  # ele mesmo foi tomar banho
    ctx = base((0.55, 0.6, 0.65), forca=0.9); banheiro(curtina=(245, 200, 40))
    ctx["ad"] = boneco("ademir", (0, 2.6, 0.2), giro=0)
    gotas(ctx, (0, 3.6, 0.2), n=60, larg=0.9, alt=4.2)
    vapor(ctx)
    return ctx


def p10(ctx, t, u):
    camera(ctx, (1.5, -9.5, 3.6), (1.0, -8, 3.6), (0, 2, 2.4), u)
    gotas_posar(ctx, t, 2.2); vapor_subir(ctx, t)
    cabeca(ctx["ad"], 0, -15 + 5 * math.sin(t * 2))


def c11():  # todas as campainhas tocaram ao mesmo tempo
    ctx = base(CEU); rua()
    ctx["luzes"] = []
    for i, y in enumerate(range(-8, 40, 6)):
        for lado in (-1, 1):
            ctx["luzes"].append(cx(f"cb{i}{lado}", (lado * 5.95, y - 1.0, 1.6), (0.1, 0.4, 0.4), (255, 80, 80), emit=0.2))
    particulas(ctx, "pac", 20, (190, 145, 95), tam=0.6, area=(10, 30, 8), centro=(0, 10, 1), emit=0.0)
    return ctx


def p11(ctx, t, u):
    camera(ctx, (0, -12, 3.5), (0, -9, 4.5), (0, 8, 2.6), u)
    on = (t % 0.4) < 0.2
    m = B.mat((255, 80, 80) if on else (140, 40, 40), 0.5, 6.0 if on else 0.2)
    for k in ctx["luzes"]:
        k.data.materials[0] = m
    particulas_cair(ctx, "pac", t, 0.6)
    tremor(ctx, 0.05, t)


def c12():  # CTA
    ctx = base(CEU); rua()
    ctx["caio"] = boneco("caio", (0, -4.0, 0.3), giro=0)
    B.caixa("toalha", ctx["caio"].raiz.matrix_world @ Vector((0, 0, 1.0)), (1.15, 0.65, 0.7), (120, 200, 240), ctx["caio"].raiz)
    ctx["bal"] = balao("bal", (1.6, -3.6, 5.0), "?", 0.9, larg=1.4)
    return ctx


def p12(ctx, t, u):
    camera(ctx, (0, -10.5, 3.0), (0, -9.0, 3.1), (0, -3, 2.6), u)
    acena(ctx["caio"], t)
    ctx["bal"].rotation_euler.z = 0.15 * math.sin(t * 3)


def CENAS():
    m = [(c1, p1), (c2, p2), (c3, p3), (c4, p4), (c5, p5), (c6, p6), (c7, p7), (c8, p8), (c9, p9), (c10, p10),
         (c11, p11), (c12, p12)]
    return [{"n": i + 1, "frase": F[i], "dur": dur(F[i]), "montar": mm, "posar": pp} for i, (mm, pp) in enumerate(m)]
