"""Cena de teste do Nessa Cidade no Blender (grátis), sem GPU: luz de sol, sombra, materiais e blocos com borda arredondada.
Rodar da pasta nessa-cidade/, com o Blender guardado na pasta do canal:
  PYTHONPATH=ferramentas/blender-py python3 scripts/blender_cena.py --frame 1.0 --out q.png
  ESCALA=66 PYTHONPATH=ferramentas/blender-py python3 scripts/blender_cena.py --clip 3 --out clip.mp4 --amostras 8   (modo rápido)
Personagens, cenário e nuvem são funções reaproveitáveis; a cena de cada episódio é nova.
Coordenadas: Blender usa Z para cima. Unidade: 1 bloco ~ 0,5 m.
"""
import argparse, math, os, shutil, subprocess, sys, tempfile
import bpy
from mathutils import Vector, Euler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W, H = 1080, 1920


def limpar():
    bpy.ops.wm.read_factory_settings(use_empty=True)


MATS = {}


def mat(cor, rough=0.55, emit=0.0):
    k = (tuple(cor), rough, emit)
    if k in MATS:
        return MATS[k]
    m = bpy.data.materials.new(f"m{len(MATS)}")
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    lin = tuple(((c / 255) ** 2.2) for c in cor) + (1,)
    b.inputs["Base Color"].default_value = lin
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = lin
        b.inputs["Emission Strength"].default_value = emit
    MATS[k] = m
    return m


def caixa(nome, centro, tam, cor, pai=None, bisel=0.06, rough=0.55, emit=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=centro, rotation=rot)
    o = bpy.context.active_object
    o.name = nome
    o.scale = tam
    bpy.ops.object.transform_apply(scale=True)
    if bisel:
        md = o.modifiers.new("b", "BEVEL"); md.width = bisel; md.segments = 3
    o.data.materials.append(mat(cor, rough, emit))
    for p in o.data.polygons:
        p.use_smooth = False
    if pai:
        bpy.context.view_layer.update()
        o.parent = pai
        o.matrix_parent_inverse = pai.matrix_world.inverted()
    return o


def vazio(nome, loc, rot=(0, 0, 0)):
    o = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    bpy.context.view_layer.update()
    return o


def personagem(nome, base, camisa, calca, pele=(255, 205, 160), cabelo=(60, 40, 30), giro=0.0,
               cabelo_branco=False, oculos=False, boca="sorriso"):
    """Boneco blocado original. Frente olhando para -Y (para a câmera)."""
    raiz = vazio(nome, base, (0, 0, giro))
    def C(n, c, t, cor, pai=raiz, **kw):
        return caixa(f"{nome}_{n}", raiz.matrix_world @ Vector(c), t, cor, pai, **kw)
    for i, lx in enumerate((-0.25, 0.25)):
        C(f"perna{i}", (lx, 0, 0.5), (0.48, 0.5, 1.0), calca)
    C("tronco", (0, 0, 1.5), (1.0, 0.5, 1.0), camisa)
    C("bracoE", (-0.75, 0, 1.5), (0.48, 0.5, 1.0), pele)
    ombro = vazio(f"{nome}_ombroD", raiz.matrix_world @ Vector((0.75, 0, 1.95)))
    ombro.parent = raiz; ombro.matrix_parent_inverse = raiz.matrix_world.inverted(); bpy.context.view_layer.update()
    braco = caixa(f"{nome}_bracoD", ombro.matrix_world @ Vector((0, 0, -0.45)), (0.48, 0.5, 1.0), pele, ombro)
    pesc = vazio(f"{nome}_pescoco", raiz.matrix_world @ Vector((0, 0, 2.0)))
    pesc.parent = raiz; pesc.matrix_parent_inverse = raiz.matrix_world.inverted(); bpy.context.view_layer.update()
    def Hd(n, c, t, cor, **kw):
        return caixa(f"{nome}_{n}", pesc.matrix_world @ Vector(c), t, cor, pesc, **kw)
    Hd("cabeca", (0, 0, 0.45), (0.9, 0.9, 0.9), pele, bisel=0.1)
    cab = (235, 235, 235) if cabelo_branco else cabelo
    Hd("cabelo", (0, 0.03, 0.88), (0.96, 0.96, 0.2), cab)
    Hd("nuca", (0, 0.42, 0.6), (0.96, 0.14, 0.55), cab)
    if cabelo_branco:
        Hd("coque", (0, 0.25, 1.08), (0.4, 0.4, 0.3), cab)
    fy = -0.455
    for i, ex in enumerate((-0.2, 0.2)):
        Hd(f"olho{i}", (ex, fy, 0.53), (0.12, 0.03, 0.17), (25, 25, 35), bisel=0.01, rough=0.2)
        Hd(f"brilho{i}", (ex + 0.025, fy - 0.017, 0.57), (0.04, 0.01, 0.04), (255, 255, 255), bisel=0, emit=1.0)
        if oculos:
            Hd(f"lente{i}", (ex, fy - 0.02, 0.53), (0.27, 0.015, 0.25), (110, 70, 40), bisel=0.01, rough=0.3)
    if boca == "sorriso":
        Hd("boca", (0, fy, 0.26), (0.32, 0.03, 0.06), (120, 40, 40), bisel=0.01)
        for i, ex in enumerate((-0.18, 0.18)):
            Hd(f"canto{i}", (ex, fy, 0.3), (0.06, 0.03, 0.07), (120, 40, 40), bisel=0.01)
    else:
        Hd("boca", (0, fy, 0.26), (0.17, 0.03, 0.17), (90, 25, 30), bisel=0.02)
    return raiz, ombro, pesc


def cenario():
    caixa("chao", (0, 0, -0.05), (60, 80, 0.1), (120, 190, 90), bisel=0, rough=0.9)
    caixa("rua", (0, 0, 0.01), (7, 80, 0.1), (75, 80, 92), bisel=0, rough=0.8)
    for i, y in enumerate(range(-30, 40, 4)):
        caixa(f"faixa{i}", (0, y, 0.07), (0.3, 1.6, 0.02), (240, 220, 90), bisel=0)
    for lado in (-1, 1):
        caixa(f"calcada{lado}", (lado * 4.6, 0, 0.15), (2.2, 80, 0.3), (205, 205, 210), bisel=0.03, rough=0.8)
    cores = [(240, 120, 100), (110, 170, 230), (250, 200, 90), (160, 120, 220), (110, 200, 170), (240, 150, 190)]
    for i, y in enumerate(range(-8, 40, 6)):
        for lado in (-1, 1):
            hgt = 5 + (i * 7 + (lado + 1) * 3) % 9
            cor = cores[(i * 2 + (lado + 1) // 2) % len(cores)]
            x = lado * 8.5
            caixa(f"predio{i}{lado}", (x, y, hgt / 2), (5, 5.4, hgt), cor, bisel=0.08, rough=0.7)
            for jz in range(1, int(hgt) - 1, 2):
                for jy in (-1.4, 0, 1.4):
                    caixa(f"jan{i}{lado}{jz}{jy}", (x - lado * 2.52, y + jy, jz + 0.6), (0.06, 0.8, 0.9),
                          (200, 225, 255), bisel=0.01, rough=0.1)
            caixa(f"teto{i}{lado}", (x, y, hgt + 0.1), (5.2, 5.6, 0.2), tuple(int(c * 0.8) for c in cor), bisel=0.03)


def nuvem(centro):
    raiz = vazio("nuvem", centro)
    bolhas = [(0, 0, 0, 2.2), (-1.6, 0.3, -0.2, 1.6), (1.7, -0.2, -0.1, 1.7), (0.4, 0, 0.9, 1.6), (-0.8, -0.4, 0.6, 1.3)]
    for i, (dx, dy, dz, s) in enumerate(bolhas):
        caixa(f"nuvem{i}", (centro[0] + dx, centro[1] + dy, centro[2] + dz), (s, s, s * 0.75), (95, 100, 115),
              raiz, bisel=0.25, rough=0.9)
    return raiz


def montar():
    limpar()
    sc = bpy.context.scene
    sc.render.engine = os.environ.get("MOTOR", "CYCLES")
    sc.cycles.device = "CPU"
    sc.cycles.samples = 24
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1
    sc.cycles.transmission_bounces = 0; sc.cycles.volume_bounces = 0; sc.cycles.transparent_max_bounces = 2
    sc.render.use_persistent_data = True
    sc.render.resolution_x, sc.render.resolution_y = W, H
    sc.render.resolution_percentage = int(os.environ.get("ESCALA", "100"))
    sc.render.fps = 30
    sc.view_settings.view_transform = "Standard"
    w = bpy.data.worlds.new("ceu"); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.22, 0.27, 0.38, 1); bg.inputs["Strength"].default_value = 1.1
    sol = bpy.data.lights.new("sol", "SUN"); sol.energy = 2.6; sol.angle = math.radians(8)
    so = bpy.data.objects.new("sol", sol); sc.collection.objects.link(so)
    so.rotation_euler = Euler((math.radians(50), math.radians(15), math.radians(-35)))
    cenario()
    caio = personagem("caio", (-1.3, -2.0, 0.2), (60, 130, 230), (40, 50, 80), giro=math.radians(-12), boca="o",
                      cabelo=(50, 35, 25))
    avo = personagem("avo", (1.3, -1.6, 0.2), (200, 80, 140), (90, 60, 110), giro=math.radians(14),
                     cabelo_branco=True, oculos=True)
    _, ombro, _ = avo
    ombro.rotation_euler = (math.radians(-80), 0, 0)
    bpy.context.view_layer.update()
    # celular na mão da avó
    tel = caixa("tel", ombro.matrix_world @ Vector((0, -0.25, -0.95)), (0.36, 0.07, 0.62), (30, 30, 35), ombro, bisel=0.03)
    caixa("tela", ombro.matrix_world @ Vector((0, -0.29, -0.95)), (0.3, 0.01, 0.52), (120, 230, 150), ombro,
          bisel=0, emit=1.5)
    nv = nuvem((1.2, -1.0, 6.6))
    luz_nuvem = bpy.data.lights.new("relampago", "POINT"); luz_nuvem.energy = 0
    cam_d = bpy.data.cameras.new("cam"); cam_d.lens = 30; cam_d.sensor_fit = "VERTICAL"; cam_d.sensor_height = 36
    cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
    gotas = []
    import random
    r = random.Random(3)
    for i in range(110):
        g = caixa(f"gota{i}", (0, 0, 0), (0.025, 0.025, 0.45), (170, 200, 255), bisel=0, rough=0.1, emit=0.6)
        g.visible_shadow = False
        gotas.append((g, r.uniform(-3.2, 3.2), r.uniform(-1.2, 1.2), r.random()))
    return {"cam": cam, "caio": caio, "avo": avo, "nuvem": nv, "gotas": gotas}


def posar(c, t):
    cam = c["cam"]
    cam.location = (0.0, -9.5 + 0.35 * t, 3.4)
    alvo = Vector((0.0, 0.0, 3.0))
    cam.rotation_euler = (alvo - cam.location).to_track_quat("-Z", "Y").to_euler()
    _, _, pesc = c["caio"]
    pesc.rotation_euler = (0, 0, math.radians(-14) + 0.08 * math.sin(t * 3))
    c["nuvem"].location.z = 6.6 + 0.08 * math.sin(t * 2)
    for g, x, y, f in c["gotas"]:
        z = 5.8 - ((t * 1.6 + f) % 1.0) * 5.8
        g.location = (1.2 + x * 0.8, -1.0 + y, z + 0.2)


def render_quadro(c, t, out):
    posar(c, t)
    bpy.context.scene.render.filepath = out
    bpy.ops.render.render(write_still=True)


def legenda_png(png, t):
    if os.environ.get("ESCALA", "100") != "100":
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", png, "-vf", f"scale={W}:{H}:flags=lanczos", png + ".tmp.png"], check=True)
        os.replace(png + ".tmp.png", png)
    aqui = os.path.dirname(os.path.abspath(__file__))
    py = os.environ.get("NESSA_PYTHON") or (shutil.which("python") or shutil.which("python3") if "blender" in os.path.basename(sys.executable).lower() else sys.executable)
    subprocess.run([py, os.path.join(aqui, "legenda_quadro.py"), png, str(t)], check=True, cwd=aqui,
                   env={k: v for k, v in os.environ.items() if k != "PYTHONPATH"})


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--frame", type=float); a.add_argument("--clip", type=float)
    a.add_argument("--out", required=True); a.add_argument("--amostras", type=int, default=24)
    a = a.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else None)  # aceita "blender -b --python script.py -- args"
    c = montar()
    bpy.context.scene.cycles.samples = a.amostras
    if a.frame is not None:
        render_quadro(c, a.frame, os.path.abspath(a.out)); legenda_png(a.out, a.frame)
    else:
        d = tempfile.mkdtemp()
        n = int(a.clip * 30)
        for i in range(n):
            p = os.path.join(d, f"f_{i:05d}.png")
            render_quadro(c, i / 30, p); legenda_png(p, i / 30)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", os.path.join(d, "f_%05d.png"),
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", a.out], check=True)
