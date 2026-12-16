"""EP08 · O sol espera a carne do churrasco. Decupagem do Visual + animação da Cenas (uma cena por frase)."""
import json, math, os
from motor_ep import *  # noqa: F401,F403

R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roteiro.json")))
F = [f[2] for f in R["frases"]]
CEU = (0.5, 0.7, 1.0)
QUENTE = dict(ceu=(0.95, 0.68, 0.38), forca=0.7, sol=3.0, sol_rot=(35, 0, -20))


def churrasqueira(c=(1.4, 1.5, 0), comida="carne"):
    x, y, z = c
    cx("ch_base", (x, y, z + 0.9), (2.6, 1.4, 1.8), (180, 80, 60), bisel=0.05)
    cx("ch_grelha", (x, y - 0.1, z + 1.85), (2.4, 1.2, 0.08), (60, 60, 65), rough=0.3)
    cx("ch_brasa", (x, y - 0.1, z + 1.7), (2.2, 1.0, 0.1), (255, 90, 30), emit=3.0)
    cx("ch_chamine", (x + 1.05, y + 0.45, z + 3.2), (0.6, 0.5, 2.8), (180, 80, 60), bisel=0.05)
    pecas = []
    for i in range(4):
        if comida == "carne":
            pecas.append(cx(f"carne{i}", (x - 0.8 + i * 0.55, y - 0.1, z + 2.0), (0.45, 0.7, 0.18), (150, 50, 40), bisel=0.06))
        else:
            pecas.append(cilindro(f"abob{i}", (x - 0.8 + i * 0.55, y - 0.1, z + 2.05), 0.16, 0.8, (90, 160, 60),
                                  rot=(90, 0, 0)))
    return pecas


def sol_grande(c=(-6, 40, 22), r=5.0):
    return sol_bola("solzao", c, r, (255, 200, 70), 3.5)


def c1():  # gancho: sol parado esperando a carne
    ctx = base(**QUENTE); quintal()
    churrasqueira()
    ctx["sol"] = sol_grande()
    ctx["ju"] = boneco("juarez", (-0.3, 0.6, 0.06), giro=-60)
    return ctx


def p1(ctx, t, u):
    camera(ctx, (-2, -11, 2.4), (-1.2, -9, 4.0), (-1.0, 6, 6.0), u, alvo2=(0, 1, 2.2))
    ctx["sol"].location.z = 22 - 3 * min(1, u * 2) + 0.2 * math.sin(t * 2)
    braco(ctx["ju"], -90 + 20 * math.sin(t * 4))


def c2():  # apresentação: Tio Juarez nunca acha que tá no ponto
    ctx = base(**QUENTE); quintal()
    churrasqueira((1.2, 1.5, 0))
    ctx["ju"] = boneco("juarez", (-0.4, 0.4, 0.06), giro=-50)
    na_mao(ctx["ju"], lambda c: cx("faca", c, (0.08, 0.9, 0.18), (210, 210, 215), rough=0.2), (0, -0.5, -1.0))
    ctx["caio"] = boneco("caio", (-2.2, -1.6, 0.06), giro=20)
    return ctx


def p2(ctx, t, u):
    camera(ctx, (-0.5, -9.5, 3.0), (-0.3, -8, 3.0), (-0.5, 0.5, 2.2), u)
    cabeca(ctx["ju"], 30 * math.sin(t * 5))
    braco(ctx["ju"], -90)
    acena(ctx["caio"], t)


def c3():  # o último domingo durou quarenta horas
    ctx = base(**QUENTE); quintal()
    ctx["sol"] = sol_grande((4, 40, 22))
    g = grupo("rel", (0, 2.0, 4.0))
    filho(cx("rel_f", (0, 2.0, 4.0), (3.2, 0.3, 3.2), (250, 250, 250), bisel=0.8), g)
    ctx["ph"] = cx("rel_h", (0, 1.8, 4.0), (0.15, 0.08, 1.0), (30, 30, 30))
    ctx["pm"] = cx("rel_m", (0, 1.78, 4.0), (0.1, 0.08, 1.4), (200, 40, 40))
    placa("dom", (0, 2.0, 1.4), "DOMINGO", 3.4, 1.0, fundo=(230, 60, 60), poste=False, tam=0.55)
    ctx["dorm"] = [boneco("tia", (-3.0, 0.5, 0.06), giro=20), boneco("primo", (3.0, 0.5, 0.06), giro=-20)]
    return ctx


def p3(ctx, t, u):
    camera(ctx, (0, -10, 3.0), (0, -8.5, 3.2), (0, 2, 3.0), u)
    ctx["ph"].rotation_euler.y = t * 4
    ctx["pm"].rotation_euler.y = t * 18
    for b in ctx["dorm"]:
        cabeca(b, 0, 30); b.raiz.rotation_euler.x = rad(-8)


def c4():  # o açougue vende fiado: paga quando escurecer
    ctx = base(**QUENTE); chao((200, 200, 205))
    cx("acou", (0, 5, 3.0), (9, 4, 6), (245, 245, 245), bisel=0.08)
    cx("acou_l", (0, 2.95, 4.6), (9, 0.1, 0.5), (200, 40, 40))
    texto("acou_t", (0, 2.85, 5.4), "AÇOUGUE", 0.7, (200, 40, 40))
    placa("fiado", (0, 2.7, 3.9), "FIADO\nPAGA QUANDO ESCURECER", 5.6, 1.6, fundo=(250, 230, 120), letra=(40, 30, 20),
          poste=False, tam=0.42)
    cx("balc", (0, 1.6, 0.8), (6.0, 1.2, 1.6), (220, 225, 230), bisel=0.05)
    for i in range(5):
        cx(f"bife{i}", (-2.2 + i * 1.1, 1.6, 1.7), (0.8, 0.6, 0.18), (170, 50, 45), bisel=0.08)
    ctx["ac"] = boneco("tio", (1.6, 2.4, 0), giro=0, camisa=(250, 250, 250), extras=["avental"])
    ctx["sol"] = sol_grande((-8, 40, 18))
    return ctx


def p4(ctx, t, u):
    camera(ctx, (-1.0, -9, 3.0), (-0.8, -7.5, 3.4), (0, 2, 2.8), u)
    acena(ctx["ac"], t)


def c5():  # prima fez aniversário duas vezes no mesmo almoço
    ctx = base(**QUENTE); quintal()
    mesa("mesa", (0, 1.0, 0.06), 4.4, 2.0, toalha=(250, 250, 250))
    for k, x in enumerate((-1.0, 1.0)):
        cilindro(f"bolo{k}", (x, 1.0, 1.55), 0.6, 0.7, (240, 170, 200))
        cilindro(f"vela{k}", (x, 1.0, 2.1), 0.05, 0.4, (250, 250, 250))
        esfera(f"chama{k}", (x, 1.0, 2.38), 0.08, (255, 200, 60), emit=6.0, seg=8)
    ctx["prima"] = boneco("prima", (0, 2.8, 0.06), giro=180 + 180)
    p = ctx["prima"].pesc
    B.caixa("chapeu", p.matrix_world @ Vector((0, 0, 1.25)), (0.45, 0.45, 0.7), (80, 140, 240), p, bisel=0.1)
    texto("x2", (2.6, 2.0, 4.2), "x2", 1.2, (230, 60, 120), emit=1.0)
    return ctx


def p5(ctx, t, u):
    camera(ctx, (0, -8, 3.6), (0, -6.5, 3.4), (0, 1.5, 2.2), u)
    pula(ctx["prima"], t, 0.25, 5); acena(ctx["prima"], t)


def c6():  # guarda-noturno nunca viu uma noite
    ctx = base(**QUENTE); rua()
    ctx["sol"] = sol_grande((-10, 50, 25))
    ctx["g"] = boneco("moco", (0.5, -2.5, 0.3), giro=0, camisa=(40, 50, 100), calca=(30, 35, 60), extras=["bone_preto"])
    p = ctx["g"].pesc
    B.caixa("ocg", p.matrix_world @ Vector((0, -0.48, 0.53)), (0.75, 0.04, 0.2), (15, 15, 20), p)
    na_mao(ctx["g"], lambda c: [cilindro("lant", c, 0.15, 0.6, (60, 60, 65), rot=(90, 0, 0)),
                                esfera("lantl", (c[0], c[1] - 0.32, c[2]), 0.13, (255, 250, 200), emit=5.0, seg=10)],
           (0, -0.6, -1.0))
    return ctx


def p6(ctx, t, u):
    camera(ctx, (0, -9.5, 3.0), (0, -8, 3.0), (0.5, -1, 2.5), u)
    braco(ctx["g"], -80 + 15 * math.sin(t * 1.5), 10 * math.sin(t * 2))
    cabeca(ctx["g"], 20 * math.sin(t * 1.2))


def c7():  # Tio Juarez virou vegetariano
    ctx = base(**QUENTE); quintal()
    ctx["ju"] = boneco("juarez", (0, 0.2, 0.06), giro=0, camisa=(80, 170, 80))
    na_mao(ctx["ju"], lambda c: [cx("alface", c, (0.8, 0.8, 0.6), (120, 210, 90), bisel=0.25)], (0, -0.6, -1.0))
    ctx["cor"] = cx("coracao", (1.6, 0.0, 4.2), (0.7, 0.2, 0.7), (230, 70, 110), bisel=0.2, emit=0.6,
                    rot=(0, rad(45), 0))
    return ctx


def p7(ctx, t, u):
    camera(ctx, (0, -8, 3.0), (0, -6.5, 3.0), (0.2, 0, 2.4), u)
    braco(ctx["ju"], -100 + 10 * math.sin(t * 3))
    s = 1 + 0.15 * math.sin(t * 6)
    ctx["cor"].scale = (s, s, s)


def c8():  # sem carne, sem ponto, sem noite
    ctx = base(**QUENTE); rua()
    ctx["sol"] = sol_grande((0, 60, 20), 7)
    ctx["gente"] = [boneco("morador", (x, y, 0.3), giro=180 - x * 6, boca="o") for x, y in
                    ((-2.4, -1.5), (-0.8, -0.5), (0.8, -1.0), (2.4, 0.0))]
    return ctx


def p8(ctx, t, u):
    camera(ctx, (0, -10, 2.2), (0, -9, 2.8), (0, 10, 6.0), u)
    ctx["mundo"].inputs["Strength"].default_value = 1.1 + 0.4 * math.sin(t * 9)
    for i, b in enumerate(ctx["gente"]):
        treme(b, t + i, 0.04); braco(b, -150 + 20 * math.sin(t * 7 + i))


def c9():  # corri pra ver a grelha
    ctx = base(**QUENTE); quintal()
    churrasqueira((2.0, 2.5, 0), "abobrinha")
    ctx["caio"] = boneco("caio", (-2.5, -3.0, 0.06), giro=-120, boca="o")
    return ctx


def p9(ctx, t, u):
    camera(ctx, (-5, -9, 3.0), (-3.5, -7.5, 3.0), (0, 0, 2.0), u)
    andar(ctx["caio"], (-3.0, -3.5), (0.6, 0.8), u, t, passo=11, altura=0.25)


def c10():  # ele tava assando abobrinha
    ctx = base(**QUENTE); quintal()
    churrasqueira((0, 1.5, 0), "abobrinha")
    particulas(ctx, "fum", 16, (150, 150, 155), tam=0.4, area=(2, 1, 4), centro=(0, 1.4, 2.2), emit=0.0)
    ctx["ju"] = boneco("juarez", (0, 3.0, 0.06), giro=180 + 180, camisa=(80, 170, 80))
    return ctx


def p10(ctx, t, u):
    camera(ctx, (0, -4.5, 4.0), (0, -3.2, 3.6), (0, 1.4, 1.9), u, lente=34)
    particulas_cair(ctx, "fum", -t, 0.3)
    braco(ctx["ju"], -90 + 10 * math.sin(t * 4))


def c11():  # abobrinha nunca fica no ponto, três semanas de domingo
    ctx = base(**QUENTE); quintal()
    churrasqueira((2.2, 2.0, 0), "abobrinha")
    ctx["ju"] = boneco("juarez", (2.2, 3.5, 0.06), giro=0, camisa=(80, 170, 80))
    for k, y in enumerate((-1.8, -0.5, 0.8)):
        b = boneco(["tia", "primo", "prima"][k], (-1.7, y, 0.3), giro=0)
        b.raiz.rotation_euler = (0, rad(90), 0)
    placa("cal", (-3.0, 3.0, 3.5), "DOMINGO\nDOMINGO\nDOMINGO", 3.0, 2.4, fundo=(230, 60, 60), tam=0.45)
    ctx["sol"] = sol_grande((4, 40, 22))
    return ctx


def p11(ctx, t, u):
    camera(ctx, (0, -10, 4.0), (0, -8.5, 3.6), (0, 1.2, 1.6), u)
    braco(ctx["ju"], -90 + 30 * math.sin(t * 3))


def c12():  # CTA
    ctx = base(**QUENTE); quintal()
    churrasqueira((2.6, 3.0, 0), "abobrinha")
    ctx["caio"] = boneco("caio", (0, -1.0, 0.06), giro=0)
    ctx["bal"] = balao("bal", (1.6, -0.6, 4.8), "?", 0.9, larg=1.4)
    return ctx


def p12(ctx, t, u):
    camera(ctx, (0, -9, 3.0), (0, -7.5, 3.0), (0.4, 0, 2.4), u)
    acena(ctx["caio"], t)
    ctx["bal"].rotation_euler.z = 0.15 * math.sin(t * 3)


def CENAS():
    m = [(c1, p1), (c2, p2), (c3, p3), (c4, p4), (c5, p5), (c6, p6), (c7, p7), (c8, p8), (c9, p9), (c10, p10),
         (c11, p11), (c12, p12)]
    return [{"n": i + 1, "frase": F[i], "dur": dur(F[i]), "montar": mm, "posar": pp} for i, (mm, pp) in enumerate(m)]
