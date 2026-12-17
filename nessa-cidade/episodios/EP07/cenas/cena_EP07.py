"""EP07 · O ônibus só vem quando você desiste. Decupagem do Visual + animação da Cenas (uma cena por frase)."""
import json, math, os
from motor_ep import *  # noqa: F401,F403

R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roteiro.json")))
F = [f[2] for f in R["frases"]]
CEU = (0.5, 0.68, 0.95)


def telao(nome, c, linhas, tela=(40, 170, 110), letra=(255, 255, 255), s=1.0):
    """Celular gigante com texto na tela (interface inventada, sem marca)."""
    g = grupo(nome, c)
    filho(cx(nome + "c", c, (2.4 * s, 0.3 * s, 4.4 * s), (25, 25, 30), bisel=0.25 * s), g)
    filho(cx(nome + "t", (c[0], c[1] - 0.16 * s, c[2]), (2.1 * s, 0.05, 3.9 * s), tela, bisel=0.05, emit=1.2), g)
    filho(texto(nome + "x", (c[0], c[1] - 0.22 * s, c[2] + 0.3 * s), linhas, 0.32 * s, letra, emit=1.5, extr=0.01), g)
    return g


def c1():  # gancho: ela desiste, pede carro, o ônibus aparece
    ctx = base(CEU); ponto()
    ctx["cida"] = boneco("cida", (2.8, -1.6, 0.3), giro=-70)
    celular(ctx["cida"])
    ctx["bus"] = onibus("bus", (1.3, 60, 0.1), giro=0)
    return ctx


def p1(ctx, t, u):
    camera(ctx, (-0.5, -11, 2.6), (0.0, -9.5, 2.8), (2.3, 1, 2.0), u)
    k = max(0, (u - 0.45) / 0.55)
    ctx["bus"].location.y = 60 - 55 * (1 - (1 - k) ** 2)
    cabeca(ctx["cida"], 50 * k, -10 * (1 - k))
    braco(ctx["cida"], -80 + 70 * k)


def c2():  # apresentação: Dona Cida espera o 47 desde que o ponto era de madeira
    ctx = base(CEU); ponto()
    for k in range(5):
        cx(f"teia{k}", (3.85, -1.0 + 0.3 * k, 3.0 - 0.25 * k), (0.02, 1.2, 0.02), (240, 240, 240), bisel=0,
           rot=(rad(30 * k), 0, 0))
    ctx["cida"] = boneco("cida", (3.6, -1.0, 0.3), giro=-90)
    ctx["cida"].raiz.location.z = -0.1
    ctx["caio"] = boneco("caio", (0.2, -2.6, 0.3), giro=-20)
    return ctx


def p2(ctx, t, u):
    camera(ctx, (0.0, -10, 2.8), (0.4, -8.5, 2.8), (1.8, -1.5, 2.0), u)
    acena(ctx["caio"], t)
    cabeca(ctx["cida"], 0, 20 + 8 * math.sin(t * 0.8))


def c3():  # o aplicativo cobra taxa pra fazer o ônibus aparecer
    ctx = base((0.85, 0.9, 0.95)); chao((230, 235, 240))
    ctx["tel"] = telao("tel", (0, 0, 3.0), "PEDIR CARRO\n\nTAXA ÔNIBUS\nAPARECER\nR$ 4,90")
    ctx["cida"] = boneco("cida", (-1.9, -1.8, 0), giro=-30, boca="o")
    return ctx


def p3(ctx, t, u):
    camera(ctx, (1.5, -9, 3.2), (0.5, -7.5, 3.0), (-0.3, 0, 2.6), u)
    ctx["tel"].rotation_euler.z = 0.06 * math.sin(t * 1.5)


def c4():  # o tio pede carro só pra cancelar e pegar o busão
    ctx = base(CEU); ponto()
    ctx["tio"] = boneco("tio", (2.6, -2.2, 0.3), giro=-80)
    celular(ctx["tio"])
    ctx["car"] = carro("car", (1.3, 30, 0.1), (60, 60, 70))
    ctx["bus"] = onibus("bus", (1.3, 80, 0.1))
    return ctx


def p4(ctx, t, u):
    camera(ctx, (-3, -10, 3.0), (-2.5, -8.5, 3.0), (1.5, 0, 2.0), u)
    k1 = min(1, u / 0.4)
    ctx["car"].location.y = 30 - 30 * (1 - (1 - k1) ** 2) - (40 * max(0, u - 0.55) ** 1.5)
    k2 = max(0, (u - 0.55) / 0.45)
    ctx["bus"].location.y = 80 - 78 * (1 - (1 - k2) ** 2)
    if u > 0.45:
        braco(ctx["tio"], -150 + 20 * math.sin(t * 10))


def c5():  # a prefeitura contratou um moço só pra abrir o aplicativo
    ctx = base(CEU); ponto()
    ctx["moco"] = boneco("moco", (1.3, -2.2, 0.3), giro=-20)
    celular(ctx["moco"])
    p = ctx["moco"].raiz
    B.caixa("cracha", p.matrix_world @ Vector((0.25, -0.3, 1.75)), (0.3, 0.04, 0.4), (250, 250, 250), p)
    placa("pref", (-0.9, -1.0, 3.4), "PREFEITURA", 3.0, 0.9, fundo=(40, 80, 160), tam=0.42)
    return ctx


def p5(ctx, t, u):
    camera(ctx, (0.3, -10.5, 2.8), (0.3, -9.0, 2.8), (0.3, -1.5, 2.4), u)
    braco(ctx["moco"], -150)
    respira(ctx["moco"], t)


def c6():  # o aplicativo saiu do ar
    ctx = base((0.6, 0.55, 0.55), sol=2.0); chao((60, 60, 65))
    ctx["tel"] = telao("tel", (0, 0, 3.0), "FORA\nDO AR", tela=(200, 40, 40))
    particulas(ctx, "fai", 20, (255, 210, 80), tam=0.1, area=(3, 1, 5), centro=(0, -0.4, 0.6), emit=8.0)
    return ctx


def p6(ctx, t, u):
    camera(ctx, (0, -8, 3.0), (0, -6.5, 3.0), (0, 0, 3.0), u)
    particulas_cair(ctx, "fai", t, 1.2)
    ctx["tel"].location.x = 0.05 * math.sin(t * 40) if (t % 1.0) < 0.2 else 0


def c7():  # a cidade inteira no ponto, olhando pro nada
    ctx = base((0.8, 0.78, 0.7), sol=2.4); ponto()
    ctx["gente"] = [boneco("morador", (2.0 + (i % 3) * 0.9, -4.5 + i * 0.9, 0.3), giro=-150) for i in range(8)]
    ctx["bola"] = esfera("feno", (-0.5, 8, 0.6), 0.6, (180, 140, 80), rough=0.9, seg=10)
    return ctx


def p7(ctx, t, u):
    camera(ctx, (5.5, -12, 2.4), (5.0, -10.5, 2.6), (0.5, 8, 1.8), u)
    ctx["bola"].location = (-3 + 5 * u, 8 - 2 * u, 0.6 + 0.2 * abs(math.sin(t * 5)))
    ctx["bola"].rotation_euler.y = t * 4


def c8():  # Dona Cida tirou da bolsa um orelhão
    ctx = base(CEU); ponto()
    ctx["cida"] = boneco("cida", (1.6, -2.4, 0.3), giro=-15, boca="o")
    ctx["bolsa"] = cx("bolsa", (2.6, -2.6, 1.1), (0.8, 0.4, 0.7), (150, 60, 120), bisel=0.08)
    g = grupo("orelhao", (2.6, -2.6, 1.4))
    filho(esfera("or_c", (2.6, -2.6, 2.8), 1.0, (245, 130, 30), rough=0.3), g)
    filho(cx("or_tel", (2.6, -3.3, 2.6), (0.5, 0.2, 0.7), (60, 60, 65), bisel=0.05), g)
    filho(cx("or_p", (2.6, -2.4, 1.3), (0.14, 0.14, 1.6), (120, 120, 125)), g)
    ctx["or"] = g
    return ctx


def p8(ctx, t, u):
    camera(ctx, (-0.5, -10, 2.8), (0.0, -8.5, 3.0), (1.8, -2.2, 2.2), u)
    k = min(1, u * 1.6)
    ctx["or"].location.z = 1.4 - 2.2 * (1 - k)
    ctx["or"].scale = (0.2 + 0.8 * k,) * 3
    braco(ctx["cida"], -60 - 40 * k)


def c9():  # chegaram trinta ônibus, nenhum parou
    ctx = base(CEU); ponto()
    ctx["buses"] = [onibus(f"b{i}", (-1.6, 30 + i * 12, 0.1), MORADORES[i % 6], numero=str(40 + i)) for i in range(7)]
    ctx["gente"] = [boneco("morador", (3.0 + (i % 2) * 0.8, -3.8 + i * 1.1, 0.3), giro=-110, boca="o") for i in range(5)]
    ctx["cida"] = boneco("cida", (2.4, -4.6, 0.3), giro=-60, boca="o")
    return ctx


def p9(ctx, t, u):
    camera(ctx, (5.5, -13, 3.2), (5.0, -11.5, 3.2), (0.5, 2, 2.0), u)
    for i, b in enumerate(ctx["buses"]):
        b.location.y = 30 + i * 12 - 26 * t
    for i, b in enumerate(ctx["gente"] + [ctx["cida"]]):
        acena(b, t + i * 0.2)


def c10():  # CTA
    ctx = base(CEU); ponto()
    ctx["caio"] = boneco("caio", (1.6, -3.4, 0.3), giro=-10)
    ctx["bal"] = balao("bal", (2.4, -3.0, 5.0), "?", 0.9, larg=1.4)
    return ctx


def p10(ctx, t, u):
    camera(ctx, (1.0, -11, 3.0), (1.2, -9.5, 3.0), (1.6, -2.5, 2.6), u)
    acena(ctx["caio"], t)
    ctx["bal"].rotation_euler.z = 0.15 * math.sin(t * 3)


def CENAS():
    m = [(c1, p1), (c2, p2), (c3, p3), (c4, p4), (c5, p5), (c6, p6), (c7, p7), (c8, p8), (c9, p9), (c10, p10)]
    return [{"n": i + 1, "frase": F[i], "dur": dur(F[i]), "montar": mm, "posar": pp} for i, (mm, pp) in enumerate(m)]
