"""EP02 · Tô chegando empurra a rua. Decupagem do Visual + animação da Cenas (uma cena por frase)."""
import json, math, os
from motor_ep import *  # noqa: F401,F403

R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roteiro.json")))
F = [f[2] for f in R["frases"]]
CEU_DIA = (0.45, 0.65, 0.95)


def c1():  # gancho: Bia digita "tô chegando" e a rua anda pra frente
    ctx = base(CEU_DIA); rua()
    ctx["cidade"] = agrupar("cidade", ["predio", "jan", "teto", "faixa"])
    ctx["bia"] = boneco("bia", (1.6, -2.5, 0.3), giro=-15); celular(ctx["bia"])
    ctx["bal"] = balao("bal", (1.6, -2.6, 4.6), "tô chegando", 0.38)
    return ctx


def p1(ctx, t, u):
    camera(ctx, (-1.5, -12, 2.0), (0.5, -9.5, 3.2), (0.8, 2, 2.6), u)
    ctx["cidade"].location.y = 6.0 * u
    respira(ctx["bia"], t)
    ctx["bal"].location.z = 4.6 + 0.1 * math.sin(t * 3)


def c2():  # apresentação: Caio acena, Bia no celular atrás
    ctx = base(CEU_DIA); rua()
    ctx["caio"] = boneco("caio", (-0.8, -3.2, 0.3), giro=8)
    ctx["bia"] = boneco("bia", (2.0, -0.5, 0.3), giro=-25); celular(ctx["bia"])
    placa("p2019", (-3.2, 0.5, 3.0), "DESDE 2019", 3.2, 1.0, fundo=(230, 70, 70), tam=0.5)
    return ctx


def p2(ctx, t, u):
    camera(ctx, (0.2, -10.5, 3.0), (0.0, -8.8, 3.0), (0.3, 0, 2.4), u)
    acena(ctx["caio"], t); respira(ctx["caio"], t)
    cabeca(ctx["bia"], 0, -10 + 4 * math.sin(t * 2))


def c3():  # a calçada vira esteira
    ctx = base(CEU_DIA); rua()
    ctx["cidade"] = agrupar("cidade", ["predio", "jan", "teto"])
    ctx["faixas"] = []
    for i in range(14):
        ctx["faixas"].append(cx(f"est{i}", (4.6, -14 + i * 2.2, 0.32), (2.0, 1.0, 0.05), (60, 60, 70), bisel=0.02))
    ctx["bia"] = boneco("bia", (4.4, -4.5, 0.3), giro=-70, boca="o"); celular(ctx["bia"])
    return ctx


def p3(ctx, t, u):
    camera(ctx, (-2.5, -11, 2.2), (-2.0, -10, 2.6), (3.6, -3.5, 1.8), u, lente=34)
    for i, f in enumerate(ctx["faixas"]):
        f.location.y = -14 + ((i * 2.2 + t * 4.0) % 30.8)
    ctx["cidade"].location.y = t * 4.0
    treme(ctx["bia"], t, 0.03)


def c4():  # o táxi até a esquina sai em doze parcelas
    ctx = base(CEU_DIA); rua()
    ctx["cidade"] = agrupar("cidade", ["predio", "jan", "teto", "faixa"])
    carro("taxi", (1.2, -1.0, 0.1), cor=(250, 205, 40), taxi=True)
    ctx["tx"] = boneco("taxista", (-0.8, -2.6, 0.3), giro=15)
    B.caixa("ocs", ctx["tx"].pesc.matrix_world @ Vector((0, -0.48, 0.53)), (0.75, 0.04, 0.2), (15, 15, 20), ctx["tx"].pesc)
    ctx["mq"] = grupo("maq", (0.6, -2.0, 4.6))
    filho(cx("maq_f", (0.6, -2.0, 4.6), (3.6, 0.15, 1.9), (25, 25, 30), bisel=0.1), ctx["mq"])
    filho(texto("maq_t", (0.6, -2.1, 4.6), "ATÉ A ESQUINA\n12x R$ 99", 0.42, (255, 80, 60), emit=2.5), ctx["mq"])
    return ctx


def p4(ctx, t, u):
    camera(ctx, (0.5, -11, 3.2), (0.3, -9.5, 3.4), (0.3, -1, 3.0), u)
    ctx["cidade"].location.y = 3.0 * u
    braco(ctx["tx"], -60 + 10 * math.sin(t * 4))
    ctx["mq"].location.z = 4.6 + 0.08 * math.sin(t * 3)


def c5():  # mãe saiu pra padaria em março
    ctx = base((0.55, 0.7, 0.95)); estrada()
    ctx["mae"] = boneco("mae", (0.9, 2, 0.1), giro=180)
    na_mao(ctx["mae"], lambda c: cx("sacola", c, (0.5, 0.3, 0.6), (240, 240, 230)))
    placa("pad", (4.5, 14, 3.4), "PADARIA  412 km", 4.0, 1.2, tam=0.45)
    placa("mar", (-4.5, 6, 3.0), "MARÇO", 2.4, 1.0, fundo=(200, 70, 60), tam=0.5)
    return ctx


def p5(ctx, t, u):
    camera(ctx, (2.5, -7, 2.6), (1.5, -3, 2.8), (0.8, 8, 2.2), u)
    andar(ctx["mae"], (0.9, 2), (0.9, 4.5), u, t, passo=5)


def c6():  # prefeitura imprime mapa novo de hora em hora
    ctx = base((0.9, 0.9, 0.95)); comodo(parede=(215, 225, 240), piso=(170, 170, 175), janela=False)
    texto("pref", (0, 4.8, 4.7), "PREFEITURA", 0.7, (40, 70, 130))
    cx("imp", (0.5, 1.8, 1.2), (2.4, 1.6, 1.3), (230, 230, 235), bisel=0.08)
    cx("impb", (0.5, 1.0, 1.4), (1.8, 0.1, 0.2), (40, 40, 45))
    ctx["pilha"] = cx("pilha", (0.5, 0.2, 0.45), (1.8, 1.4, 0.9), (250, 250, 245), bisel=0.02)
    cx("rel", (-3.5, 4.8, 4.0), (1.4, 0.1, 1.4), (250, 250, 250), bisel=0.3)
    ctx["ponteiro"] = cx("pont", (-3.5, 4.7, 4.0), (0.08, 0.05, 0.6), (30, 30, 30))
    ctx["moco"] = boneco("moco", (-2.0, 0.8, 0), giro=20, boca="o")
    ctx["mapas"] = particulas(ctx, "mapa", 18, (235, 225, 170), tam=0.6, area=(5, 2, 4), centro=(0.5, 0.2, 1.5), emit=0.1)
    for o, *_ in ctx["mapas"]:
        o.scale = (1.0, 0.05, 0.75)
    return ctx


def p6(ctx, t, u):
    camera(ctx, (2.5, -9, 4.2), (1.5, -7, 3.6), (-0.2, 1.5, 2.0), u)
    ctx["ponteiro"].rotation_euler.y = t * 3
    ctx["pilha"].scale.z = 1 + 2.5 * u; ctx["pilha"].location.z = 0.45 * (1 + 2.5 * u)
    for i, (o, x, y, f, a) in enumerate(ctx["mapas"]):
        k = (t * 0.6 + f) % 1.0
        o.location = (0.5 + x * k, 1.0 - 3 * k + y * 0.2, 1.8 + 2.5 * math.sin(k * 3.1))
        o.rotation_euler = (a + t, 0, a)
    braco(ctx["moco"], -100 + 30 * math.sin(t * 6))


def c7():  # até que um dia a Bia chegou na hora
    ctx = base((0.95, 0.65, 0.45), forca=1.0, sol=2.4, sol_rot=(70, 10, -60)); rua()
    ctx["bia"] = boneco("bia", (0.4, -1.0, 0.3), giro=0)
    ctx["caio"] = boneco("caio", (-2.2, -2.8, 0.3), giro=40, boca="o")
    g = grupo("relogio", (2.8, 0.5, 4.5))
    filho(cx("relf", (2.8, 0.5, 4.5), (2.0, 0.3, 2.0), (250, 250, 250), bisel=0.5), g)
    filho(texto("relt", (2.8, 0.3, 4.5), "19:00", 0.55, (30, 30, 30)), g)
    filho(cx("relp", (2.8, 0.6, 2.0), (0.2, 0.2, 3.8), (60, 60, 65)), g)
    return ctx


def p7(ctx, t, u):
    camera(ctx, (0.5, -11, 2.4), (0.3, -8.5, 2.2), (0.2, -1, 2.2), u, lente=32)
    andar(ctx["bia"], (0.4, 3.0), (0.4, -1.0), min(1, u * 1.6), t, passo=6)
    cabeca(ctx["caio"], -20 * u)


def c8():  # a cidade inteira parou pra ver
    ctx = base((0.95, 0.65, 0.45), forca=1.0, sol=2.4, sol_rot=(70, 10, -60)); rua()
    ctx["bia"] = boneco("bia", (0, 2.0, 0.3), giro=180)
    ctx["gente"] = []
    import random as rr
    r = rr.Random(2)
    for i in range(16):
        a = i / 16 * 6.28
        x, y = 4.2 * math.cos(a), 2.0 + 4.2 * math.sin(a)
        if y < -1.0:
            continue
        b = boneco("morador", (x, y, 0.2), giro=math.degrees(math.atan2(-(0 - x), (2.0 - y))) + 180, boca="o")
        ctx["gente"].append(b)
    return ctx


def p8(ctx, t, u):
    camera(ctx, (0, -6, 3.0), (0, -12, 9.0), (0, 2, 1.5), u)
    for i, b in enumerate(ctx["gente"]):
        cabeca(b, 0, -5 * math.sin(t * 2 + i))


def c9():  # ela tinha mandado "já cheguei" antes de sair de casa
    ctx = base((0.9, 0.85, 0.8)); comodo(parede=(250, 215, 200), piso=(180, 140, 100))
    ctx["bia"] = boneco("bia", (0.0, 1.0, 0), giro=0, camisa=(150, 120, 220), calca=(150, 120, 220))
    celular(ctx["bia"], emit=2.0)
    cx("cama", (3.6, 3.0, 0.5), (3.0, 3.6, 1.0), (240, 240, 250), bisel=0.15)
    ctx["bal"] = balao("bal", (-0.6, -0.4, 4.2), "já cheguei", 0.4, cor=(200, 245, 200))
    return ctx


def p9(ctx, t, u):
    camera(ctx, (0, -9, 3.0), (0.6, -4.2, 3.2), (0.3, 0.5, 2.6), u, lente=32)
    respira(ctx["bia"], t)
    s = min(1.0, t * 3)
    ctx["bal"].scale = (s, s, s)


def c10():  # todas as ruas da cidade chegaram na casa dela
    ctx = base((0.45, 0.6, 0.9)); rua()
    ctx["cidade"] = agrupar("cidade", ["predio", "jan", "teto", "faixa", "calcada"])
    cx("casa_bia", (0, -6, 2.0), (5, 4, 4), (250, 230, 120), bisel=0.1)
    cx("casa_bia_t", (0, -6, 4.3), (5.6, 4.6, 0.6), (200, 80, 60), bisel=0.1)
    cx("casa_bia_p", (0, -8.02, 1.2), (1.2, 0.08, 2.4), (140, 95, 60))
    return ctx


def p10(ctx, t, u):
    camera(ctx, (9, -16, 6), (8, -15, 7), (0, -2, 2.5), u, lente=28)
    ctx["cidade"].location.y = -14 * u * u
    tremor(ctx, 0.06, t)


def c11():  # agora a gente mora no quintal da Bia
    ctx = base(CEU_DIA); quintal()
    for i in range(10):
        x = -6 + (i % 5) * 3.0; y = 3.5 + (i // 5) * 2.2
        cx(f"casinha{i}", (x, y, 0.8), (2.2, 1.8, 1.6), MORADORES[i % 6], bisel=0.08)
        cx(f"casinhat{i}", (x, y, 1.75), (2.4, 2.0, 0.35), (190, 80, 60), bisel=0.05)
    ctx["bia"] = boneco("bia", (2.5, -1.0, 0.1), giro=-25)
    cx("cadeira", (2.5, -0.6, 0.6), (1.2, 1.2, 0.2), (240, 240, 240))
    ctx["caio"] = boneco("caio", (-1.8, -1.5, 0.1), giro=15)
    ctx["viz"] = [boneco("morador", (-4.0, 0.5, 0.1), giro=20), boneco("morador", (0.0, 1.0, 0.1), giro=-10)]
    return ctx


def p11(ctx, t, u):
    camera(ctx, (0, -12, 4.5), (0, -10, 3.5), (0, 1, 1.8), u)
    acena(ctx["caio"], t)
    for i, b in enumerate(ctx["viz"]):
        respira(b, t + i)
    braco(ctx["bia"], -150)


def c12():  # CTA
    ctx = base(CEU_DIA); rua()
    ctx["caio"] = boneco("caio", (0, -4.0, 0.3), giro=0)
    ctx["bal"] = balao("bal", (1.6, -3.6, 5.0), "?", 0.9, larg=1.4)
    return ctx


def p12(ctx, t, u):
    camera(ctx, (0, -10.5, 3.0), (0, -9.0, 3.1), (0, -3, 2.6), u)
    acena(ctx["caio"], t); pula(ctx["caio"], t, 0.15, 4)
    ctx["bal"].rotation_euler.z = 0.15 * math.sin(t * 3)


def CENAS():
    m = [(c1, p1), (c2, p2), (c3, p3), (c4, p4), (c5, p5), (c6, p6), (c7, p7), (c8, p8), (c9, p9), (c10, p10),
         (c11, p11), (c12, p12)]
    return [{"n": i + 1, "frase": F[i], "dur": dur(F[i]), "montar": mm, "posar": pp} for i, (mm, pp) in enumerate(m)]
