"""EP09 · Presente barato grita o nome. Decupagem do Visual + animação da Cenas (uma cena por frase)."""
import json, math, os
from motor_ep import *  # noqa: F401,F403

R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roteiro.json")))
F = [f[2] for f in R["frases"]]
CEU = (0.5, 0.68, 0.95)
NATAL = dict(ceu=(0.75, 0.6, 0.5), forca=0.9)


def sala_natal():
    comodo(parede=(160, 40, 50), piso=(150, 105, 70), rodape=(110, 30, 35))
    pinheiro("pin", (4.2, 3.5, 0), 1.3)
    for i in range(12):
        esfera(f"pisca{i}", (-6 + i * 1.1, 4.8, 5.4 + 0.25 * math.sin(i * 1.7)), 0.12,
               [(255, 80, 80), (255, 220, 80), (90, 200, 255), (120, 255, 120)][i % 4], emit=5.0, seg=10)


def presente_vivo(nome, c, s=1.0, cor=(220, 50, 60)):
    """Caixa de presente com tampa que abre como boca."""
    x, y, z = c
    corpo = grupo(nome, c)
    filho(cx(nome + "a", (x, y, z + 0.45 * s), (s, s, 0.9 * s), cor, bisel=0.04), corpo)
    filho(cx(nome + "f", (x, y - 0.01, z + 0.45 * s), (0.22 * s, s * 1.02, 0.92 * s), (250, 215, 60), bisel=0.01), corpo)
    filho(cx(nome + "in", (x, y, z + 0.88 * s), (0.9 * s, 0.9 * s, 0.05), (60, 15, 20)), corpo)
    tampa = grupo(nome + "_tampa", (x, y + 0.5 * s, z + 0.9 * s))
    filho(cx(nome + "t", (x, y, z + 1.0 * s), (s * 1.08, s * 1.08, 0.2 * s), cor, bisel=0.04), tampa)
    filho(cx(nome + "l", (x, y, z + 1.2 * s), (0.4 * s, 0.25 * s, 0.25 * s), (250, 215, 60), bisel=0.05), tampa)
    return corpo, tampa


def c1():  # gancho: presente barato grita o nome de quem comprou
    ctx = base(**NATAL); sala_natal()
    ctx["pr"], ctx["tampa"] = presente_vivo("pr", (0, 0.5, 0), 1.4)
    ctx["bal"] = balao("bal", (0, 0.2, 4.2), "WESLEY!", 0.6, cor=(255, 240, 120))
    ctx["wes"] = boneco("wesley", (-2.0, -0.6, 0), giro=30, boca="o")
    return ctx


def p1(ctx, t, u):
    camera(ctx, (0.5, -9, 3.0), (0.2, -7.5, 3.0), (-0.3, 0.5, 2.0), u)
    k = min(1, max(0, (u - 0.35) * 4))
    ctx["tampa"].rotation_euler.x = rad(-55 * k * (0.85 + 0.15 * math.sin(t * 20)))
    s = k
    ctx["bal"].scale = (s, s, s)
    if k > 0:
        tremor(ctx, 0.04, t)


def c2():  # apresentação: Wesley compra presente na banca da rodoviária
    ctx = base(CEU); rua()
    cx("banca", (3.2, 1.0, 1.5), (2.4, 3.0, 3.0), (40, 120, 70), bisel=0.08)
    cx("banca_t", (3.2, 1.0, 3.2), (2.8, 3.4, 0.3), (30, 90, 50), bisel=0.05)
    for i in range(6):
        cx(f"bug{i}", (2.0, -0.2 + i * 0.45, 1.6 + (i % 2) * 0.5), (0.1, 0.35, 0.4), MORADORES[i], emit=0.2)
    texto("banca_n", (1.95, 1.0, 2.7), "BANCA", 0.4, (255, 255, 255), rot=(90, 0, -90))
    onibus("bus", (-1.4, 10, 0.1), (240, 190, 40), giro=0)
    ctx["wes"] = boneco("wesley", (1.0, -0.4, 0.3), giro=-80)
    na_mao(ctx["wes"], lambda c: presente("pq", c, 0.4, (90, 140, 230)), (0, -0.3, -1.0))
    ctx["caio"] = boneco("caio", (-1.0, -2.6, 0.3), giro=10)
    return ctx


def p2(ctx, t, u):
    camera(ctx, (-0.8, -10, 2.8), (-0.3, -8.5, 2.8), (0.8, 0, 2.0), u)
    braco(ctx["wes"], -70)
    acena(ctx["caio"], t)


def c3():  # a sala da tia parece estádio
    ctx = base(**NATAL); sala_natal()
    for k in range(3):
        cx(f"arq{k}", (-0.5, 1.2 + k * 1.2, 0.3 + k * 0.6), (8, 1.2, 0.6 + k * 1.2), (200, 200, 205))
    ctx["torcida"] = []
    for k in range(3):
        for i in range(4):
            b = boneco("morador" if (i + k) % 3 else ["tia", "primo", "prima"][k], (-3.2 + i * 1.8, 1.2 + k * 1.2, 0.6 + k * 1.2),
                       giro=0, boca="o")
            ctx["torcida"].append(b)
    placa("placar", (0, 4.7, 5.6), "AMIGO SECRETO", 5.0, 1.0, fundo=(20, 20, 25), letra=(255, 200, 60), poste=False)
    particulas(ctx, "conf", 40, (250, 90, 120), tam=0.15, area=(10, 5, 7), centro=(0, 1, 0.5), emit=0.6)
    return ctx


def p3(ctx, t, u):
    camera(ctx, (0, -11, 3.6), (0, -9.5, 4.0), (0, 2, 3.0), u)
    for i, b in enumerate(ctx["torcida"]):
        braco(b, -160 + 20 * math.sin(t * 10 + i)); pula(b, t + i * 0.37, 0.25, 6)
    particulas_cair(ctx, "conf", t, 0.4)


def c4():  # lojas de 1,99 fecham em dezembro
    ctx = base(CEU); chao((205, 205, 210))
    cx("loja", (0, 3, 3.0), (8, 4, 6), (250, 220, 80), bisel=0.08)
    placa("lojap", (0, 0.9, 4.9), "TUDO R$ 1,99", 6.0, 1.2, fundo=(230, 50, 50), poste=False, tam=0.6)
    cx("vao", (0, 0.98, 1.8), (5.0, 0.05, 3.4), (40, 30, 30))
    ctx["porta"] = cx("porta", (0, 0.9, 5.0), (5.2, 0.12, 3.6), (150, 150, 160), bisel=0.02)
    for k in range(8):
        filho(cx(f"fri{k}", (0, 0.82, 3.4 + k * 0.4), (5.2, 0.05, 0.05), (110, 110, 120), bisel=0), ctx["porta"])
    texto("fech", (0, 0.75, 3.2), "FECHADO DE VERGONHA", 0.32, (250, 250, 250))
    filho(bpy.data.objects["fech"], ctx["porta"])
    return ctx


def p4(ctx, t, u):
    camera(ctx, (0, -8, 3.0), (0, -7, 3.2), (0, 2, 3.0), u)
    ctx["porta"].location.z = 5.0 - 3.2 * min(1, u * 1.4)


def c5():  # a firma colocou um juiz na confraternização
    ctx = base((0.85, 0.85, 0.9)); comodo(parede=(220, 225, 235), piso=(170, 170, 175), janela=False)
    texto("conf", (0, 4.8, 4.8), "CONFRATERNIZAÇÃO", 0.55, (40, 80, 160))
    mesa("mesa", (0, 1.2, 0), 5.0, 2.0, toalha=(250, 250, 250))
    for k in range(4):
        presente(f"pm{k}", (-1.8 + k * 1.2, 1.2, 1.5), 0.5, MORADORES[k])
    ctx["juiz"] = boneco("juiz", (0, 3.0, 0), giro=0)
    na_mao(ctx["juiz"], lambda c: [cx("mart_c", c, (0.12, 0.12, 0.8), (120, 70, 40)),
                                   cx("mart_h", (c[0], c[1], c[2] + 0.45), (0.5, 0.25, 0.25), (120, 70, 40))], (0, -0.6, -1.0))
    ctx["func"] = [boneco("morador", (-2.4, -0.3, 0), giro=20), boneco("morador", (2.4, -0.3, 0), giro=-20)]
    return ctx


def p5(ctx, t, u):
    camera(ctx, (0, -9.5, 3.6), (0, -8, 3.4), (0, 1.5, 2.4), u)
    braco(ctx["juiz"], -150 + 70 * abs(math.sin(t * 4)))


def c6():  # o fórum abre plantão no dia 24
    ctx = base((0.1, 0.12, 0.25), forca=0.8, sol=0.8, sol_rot=(60, 0, 30)); chao((90, 100, 90))
    cx("for", (0, 5, 3.0), (10, 4, 6), (220, 215, 200), bisel=0.08)
    cx("for_t", (0, 4.8, 6.6), (11, 4.6, 1.2), (200, 195, 180), bisel=0.08)
    for i in range(6):
        cilindro(f"col{i}", (-4 + i * 1.6, 2.6, 2.8), 0.35, 5.6, (240, 235, 225))
    texto("for_n", (0, 2.45, 6.6), "FÓRUM", 0.8, (60, 50, 40))
    placa("plant", (0, 1.2, 1.6), "PLANTÃO 24/12", 3.8, 0.9, fundo=(230, 50, 50), poste=False, tam=0.42)
    ctx["luzes"] = [esfera(f"lz{i}", (-5 + i * 0.8, 2.5, 7.3 + 0.2 * math.sin(i)), 0.15,
                           [(255, 80, 80), (120, 255, 120), (255, 220, 80)][i % 3], emit=6.0, seg=10) for i in range(13)]
    return ctx


def p6(ctx, t, u):
    camera(ctx, (0, -10, 2.4), (0, -8.5, 3.4), (0, 3, 4.0), u)
    for i, o in enumerate(ctx["luzes"]):
        o.hide_render = ((int(t * 4) + i) % 3) == 0


def c7():  # esse ano o Wesley me tirou
    ctx = base(**NATAL); sala_natal()
    ctx["wes"] = boneco("wesley", (-1.0, 0.6, 0), giro=20)
    ctx["papel"] = na_mao(ctx["wes"], lambda c: [cx("papel", c, (0.9, 0.05, 0.6), (250, 250, 245)),
                                                 texto("papel_t", (c[0], c[1] - 0.05, c[2]), "CAIO", 0.25, (30, 30, 30))],
                          (0, -0.6, -0.9))
    ctx["caio"] = boneco("caio", (1.4, -0.6, 0), giro=-30, boca="o")
    return ctx


def p7(ctx, t, u):
    camera(ctx, (0.2, -8, 3.0), (0.2, -6.5, 3.0), (0.2, 0, 2.3), u)
    braco(ctx["wes"], -95)
    treme(ctx["caio"], t, 0.02 * u)


def c8():  # abri o presente, silêncio total
    ctx = base(**NATAL); sala_natal()
    ctx["pr"], ctx["tampa"] = presente_vivo("pr", (0, 0.2, 0), 1.2, (90, 140, 230))
    ctx["caio"] = boneco("caio", (0, -1.4, 0), giro=180)
    ctx["fam"] = [boneco(k, (x, 1.8, 0), giro=180 + 180 + a, boca="o") for k, x, a in
                  (("tia", -2.2, 25), ("primo", 2.2, -25), ("wesley", 0.0, 0))]
    return ctx


def p8(ctx, t, u):
    camera(ctx, (2.5, -8, 4.0), (2.0, -7, 4.2), (0, 0.5, 1.6), u)
    k = min(1, u * 2)
    ctx["tampa"].rotation_euler.x = rad(-100 * k)
    braco(ctx["caio"], -60 - 60 * k)


def c9():  # era caro de verdade, comprou com o Pix que me devia
    ctx = base(**NATAL); sala_natal()
    ctx["pr"], ctx["tampa"] = presente_vivo("pr", (0, 0.5, 0), 1.2, (90, 140, 230))
    ctx["tampa"].rotation_euler.x = rad(-100)
    ctx["ouro"] = cx("ouro", (0, 0.5, 1.4), (0.9, 0.6, 0.35), (250, 200, 60), emit=1.5, rough=0.2)
    particulas(ctx, "bri", 18, (255, 240, 150), tam=0.1, area=(2, 1, 2), centro=(0, 0.3, 1.2), emit=6.0)
    ctx["wes"] = boneco("wesley", (-1.9, 1.0, 0), giro=25)
    ctx["bal"] = balao("bal", (0.3, 0.8, 4.4), "PIX DO CAIO", 0.32)
    return ctx


def p9(ctx, t, u):
    camera(ctx, (0.8, -6.5, 3.4), (0.4, -5, 3.0), (-0.3, 0.5, 2.0), u)
    ctx["ouro"].location.z = 1.4 + 0.5 * min(1, u * 2)
    ctx["ouro"].rotation_euler.z = t * 1.5
    particulas_cair(ctx, "bri", -t, 0.5)
    braco(ctx["wes"], -40); cabeca(ctx["wes"], 15 * math.sin(t * 2))


def c10():  # o presente gritou o meu nome
    ctx = base(**NATAL); sala_natal()
    ctx["pr"], ctx["tampa"] = presente_vivo("pr", (0.8, 0.8, 0), 1.4, (90, 140, 230))
    ctx["bal"] = balao("bal", (0.4, 0.4, 4.6), "CAIO!!!", 0.7, cor=(255, 240, 120))
    ctx["caio"] = boneco("caio", (-1.6, -1.4, 0), giro=-20, boca="o")
    ctx["fam"] = [boneco(k, (x, y, 0), giro=g, boca="o") for k, x, y, g in
                  (("tia", -3.0, 2.0, -40), ("primo", 2.8, 2.4, 40), ("avo", -0.8, 2.8, 0))]
    return ctx


def p10(ctx, t, u):
    camera(ctx, (0, -9.5, 3.2), (0, -8, 3.4), (0, 0.5, 2.4), u)
    ctx["tampa"].rotation_euler.x = rad(-50 - 15 * math.sin(t * 22))
    s = min(1, u * 4)
    ctx["bal"].scale = (s, s, s)
    tremor(ctx, 0.05, t)
    for i, b in enumerate(ctx["fam"]):
        braco(b, -100 + 10 * math.sin(t * 9 + i))
    treme(ctx["caio"], t, 0.03)


def c11():  # CTA
    ctx = base(**NATAL); sala_natal()
    ctx["caio"] = boneco("caio", (0, -1.0, 0), giro=0)
    presente("pcta", (-1.6, -1.2, 0.5), 0.9)
    ctx["bal"] = balao("bal", (1.6, -0.6, 4.8), "?", 0.9, larg=1.4)
    return ctx


def p11(ctx, t, u):
    camera(ctx, (0, -8.5, 3.0), (0, -7.0, 3.0), (0.3, 0, 2.4), u)
    acena(ctx["caio"], t)
    ctx["bal"].rotation_euler.z = 0.15 * math.sin(t * 3)


def CENAS():
    m = [(c1, p1), (c2, p2), (c3, p3), (c4, p4), (c5, p5), (c6, p6), (c7, p7), (c8, p8), (c9, p9), (c10, p10), (c11, p11)]
    return [{"n": i + 1, "frase": F[i], "dur": dur(F[i]), "montar": mm, "posar": pp} for i, (mm, pp) in enumerate(m)]
