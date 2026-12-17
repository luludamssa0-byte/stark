"""Motor 3D mínimo para o estilo blocado do Nessa Cidade, só Python + numpy + Pillow (grátis, sem GPU).
Cenas feitas de caixas (personagens, prédios, objetos), luz de sol, contorno de desenho, supersample 2x.
Uso de teste: python3 scripts/bloco3d.py --frame 0 --out quadro.png   |   --clip 3 --out clip.mp4
"""
import argparse, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, SS = 1080, 1920, 2
def _achar_fonte(nome):
    """Fonte da legenda/texto: variável NESSA_FONTE, depois ferramentas/fontes/ do projeto, depois as pastas do sistema."""
    if os.environ.get("NESSA_FONTE"):
        return os.environ["NESSA_FONTE"]
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for d in (os.path.join(raiz, "ferramentas", "fontes"), "/usr/share/fonts/opentype/inter",
              os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts"),
              os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "Windows", "Fonts")):
        p = os.path.join(d, nome)
        if os.path.exists(p):
            return p
    raise SystemExit(f"fonte {nome} não encontrada: baixe a Inter (grátis) em ferramentas/fontes/ ou defina NESSA_FONTE")


FONTE = None
rng = np.random.default_rng(7)


def rot_y(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def rot_x(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


class Cena:
    def __init__(self):
        self.faces = []  # (pts3d[4], cor, contorno)

    def caixa(self, centro, tam, cor, rot=None, piv=None, contorno=True, vies=0.0):
        cx, cy, cz = centro; sx, sy, sz = [t / 2 for t in tam]
        v = np.array([[x, y, z] for x in (-sx, sx) for y in (-sy, sy) for z in (-sz, sz)], float)
        v = v + np.array(centro, float)
        if rot is not None:
            p = np.array(piv if piv is not None else centro, float)
            v = (v - p) @ rot.T + p
        idx = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        for f in idx:
            self.faces.append((v[list(f)], np.array(cor, float), contorno, vies))


class Camera:
    def __init__(self, pos, alvo, fov=38):
        self.pos = np.array(pos, float)
        f = np.array(alvo, float) - self.pos; f /= np.linalg.norm(f)
        r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r)
        u = np.cross(r, f)
        self.R = np.stack([r, u, f])
        self.foco = (H * SS / 2) / math.tan(math.radians(fov) / 2)

    def proj(self, p):
        c = (p - self.pos) @ self.R.T
        z = np.maximum(c[:, 2], 0.05)
        x = W * SS / 2 + c[:, 0] / z * self.foco
        y = H * SS / 2 - c[:, 1] / z * self.foco
        return np.stack([x, y], 1), c[:, 2]


SOL = np.array([-0.5, 0.85, -0.45]); SOL /= np.linalg.norm(SOL)


def render(cena, cam, ceu=((92, 170, 255), (190, 225, 255)), luz=1.0):
    img = Image.new("RGB", (W * SS, H * SS))
    g = np.linspace(0, 1, H * SS)[:, None]
    top, bot = np.array(ceu[0]), np.array(ceu[1])
    grad = (top * (1 - g) + bot * g).astype(np.uint8)
    img.paste(Image.fromarray(np.repeat(grad[:, None, :], W * SS, 1).reshape(H * SS, W * SS, 3)))
    d = ImageDraw.Draw(img)
    itens = []
    for pts, cor, cont, vies in cena.faces:
        n = np.cross(pts[1] - pts[0], pts[3] - pts[0]); nn = np.linalg.norm(n)
        if nn == 0:
            continue
        n /= nn
        centro = pts.mean(0)
        if np.dot(n, cam.pos - centro) <= 0:
            continue  # face de costas
        p2, z = cam.proj(pts)
        if (z < 0.1).any():
            continue
        lamb = max(0.0, float(np.dot(n, SOL)))
        k = (0.58 + 0.42 * lamb) * luz
        if n[1] < -0.5:
            k *= 0.8
        c = tuple(int(v) for v in np.clip(cor * k, 0, 255))
        itens.append((float(np.linalg.norm(centro - cam.pos)) - vies, p2, c, cont))
    itens.sort(key=lambda t: -t[0])
    for _, p2, c, cont in itens:
        poly = [tuple(map(float, q)) for q in p2]
        d.polygon(poly, fill=c)
        if cont:
            d.line(poly + [poly[0]], fill=tuple(int(v * 0.45) for v in c), width=3 * SS // 2, joint="curve")
    return img


def personagem(cena, base, cor_camisa, cor_calca, pele=(255, 205, 160), cabelo=(60, 40, 30), rot=0.0,
               braco=0.0, cabeca=0.0, oculos=False, cabelo_branco=False, boca="sorriso", olho_fechado=False):
    """Boneco blocado original (não é personagem nem marca de terceiros). Unidade ~ 1 bloco = 0,5 m."""
    bx, by, bz = base
    R = rot_y(rot)
    P = lambda dx, dy, dz: np.array([bx, by, bz]) + R @ np.array([dx, dy, dz])
    for lado in (-0.25, 0.25):
        cena.caixa(P(lado, 0.5, 0), (0.48, 1.0, 0.5), cor_calca, rot=R)
    cena.caixa(P(0, 1.5, 0), (1.0, 1.0, 0.5), cor_camisa, rot=R)
    # bracos (o direito pode levantar)
    cena.caixa(P(-0.75, 1.5, 0), (0.48, 1.0, 0.5), pele, rot=R)
    Rb = R @ rot_x(-braco)
    cena.caixa(P(0.75, 1.5, 0), (0.48, 1.0, 0.5), pele, rot=Rb, piv=P(0.75, 1.95, 0))
    Rc = R @ rot_y(cabeca)
    hc = P(0, 2.45, 0)
    cena.caixa(hc, (0.9, 0.9, 0.9), pele, rot=Rc)
    cab = (235, 235, 235) if cabelo_branco else cabelo
    cena.caixa(hc + Rc @ np.array([0, 0.42, -0.05]), (0.96, 0.22, 0.96), cab, rot=Rc)
    cena.caixa(hc + Rc @ np.array([0, 0.15, -0.42]), (0.96, 0.55, 0.14), cab, rot=Rc)
    if cabelo_branco:
        cena.caixa(hc + Rc @ np.array([0, 0.62, -0.25]), (0.4, 0.3, 0.4), cab, rot=Rc)
    # rosto (decalques na frente, +z)
    fz = 0.455
    for ex in (-0.2, 0.2):
        h = 0.05 if olho_fechado else 0.16
        cena.caixa(hc + Rc @ np.array([ex, 0.08, fz]), (0.12, h, 0.02), (25, 25, 35), rot=Rc, contorno=False, vies=0.7)
    if oculos:
        for ex in (-0.2, 0.2):
            cena.caixa(hc + Rc @ np.array([ex, 0.08, fz + 0.015]), (0.26, 0.24, 0.01), (90, 60, 40), rot=Rc, contorno=True, vies=0.6)
    if boca == "sorriso":
        cena.caixa(hc + Rc @ np.array([0, -0.2, fz]), (0.34, 0.06, 0.02), (120, 40, 40), rot=Rc, contorno=False, vies=0.7)
        for ex in (-0.19, 0.19):
            cena.caixa(hc + Rc @ np.array([ex, -0.16, fz]), (0.06, 0.06, 0.02), (120, 40, 40), rot=Rc, contorno=False, vies=0.7)
    elif boca == "o":
        cena.caixa(hc + Rc @ np.array([0, -0.2, fz]), (0.16, 0.16, 0.02), (90, 25, 30), rot=Rc, contorno=False, vies=0.7)
    return P, Rb


def cenario(cena, t):
    # chao e rua
    for z in range(-30, 30, 2):  # chao em ladrilhos: o que fica atras da camera some sozinho
        for x in range(-20, 20, 2):
            if abs(x + 1) > 4.5:
                cena.caixa((x + 1, -0.05, z + 1), (2, 0.1, 2), (120, 190, 90), contorno=False)
        cena.caixa((0, 0.01, z + 1), (7, 0.1, 2), (80, 85, 95), contorno=False)
    for z in range(-28, 30, 4):
        cena.caixa((0, 0.07, z), (0.3, 0.02, 1.6), (240, 220, 90), contorno=False)
    for lado in (-1, 1):
        for z in range(-30, 30, 2):
            cena.caixa((lado * 4.6, 0.15, z + 1), (2.2, 0.3, 2), (200, 200, 205), contorno=False)
    # predios
    cores = [(240, 120, 100), (110, 170, 230), (250, 200, 90), (160, 120, 220), (110, 200, 170), (240, 150, 190)]
    for i, z in enumerate(range(-30, 8, 6)):
        for lado in (-1, 1):
            hgt = 5 + (i * 7 + (lado + 1) * 3) % 9
            cor = cores[(i * 2 + (lado + 1) // 2) % len(cores)]
            x = lado * 8.5
            cena.caixa((x, hgt / 2, z), (5, hgt, 5.4), cor)
            for jy in range(1, int(hgt) - 1, 2):
                for jz in (-1.4, 0, 1.4):
                    cena.caixa((x - lado * 2.52, jy + 0.6, z + jz), (0.05, 0.9, 0.8), (60, 80, 120), contorno=False)


def nuvem_de_chuva(cena, centro, t, tam=1.0):
    cx, cy, cz = centro
    bolhas = [(0, 0, 0, 2.2), (-1.6, -0.2, 0.3, 1.6), (1.7, -0.1, -0.2, 1.7), (0.4, 0.9, 0, 1.6), (-0.8, 0.6, -0.4, 1.3)]
    for dx, dy, dz, s in bolhas:
        bob = 0.08 * math.sin(t * 2 + dx)
        cena.caixa((cx + dx * tam, cy + (dy + bob) * tam, cz + dz * tam), (s * tam, s * 0.75 * tam, s * tam), (95, 100, 115))


def chuva_2d(img, t, cam, centro, largura=3.2, seed=3):
    """Gotas como riscos, caindo da nuvem ate o chao (projetadas)."""
    d = ImageDraw.Draw(img)
    r = np.random.default_rng(seed)
    n = 90
    xs = r.uniform(-largura, largura, n); zs = r.uniform(-1.2, 1.2, n); fase = r.uniform(0, 1, n)
    topo = centro[1] - 0.8
    for x, z, f in zip(xs, zs, fase):
        y = topo - ((t * 1.6 + f) % 1.0) * topo
        p = np.array([[centro[0] + x, y, centro[2] + z], [centro[0] + x, y - 0.45, centro[2] + z]])
        p2, zz = cam.proj(p)
        if (zz > 0.1).all():
            d.line([tuple(p2[0]), tuple(p2[1])], fill=(150, 190, 255), width=4)


def legenda(img, palavras, ativa, y=1340):
    """Legenda estilo karaokê: bloco curto, palavra ativa destacada (padrão do EP1)."""
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONTE or _achar_fonte("Inter-ExtraBold.otf"), 76)
    linhas, atual = [], []
    for i, p in enumerate(palavras):
        teste = " ".join(palavras[j] for j in atual + [i])
        if atual and d.textlength(teste, font=f) > 880:
            linhas.append(atual); atual = []
        atual.append(i)
    linhas.append(atual)
    for k, linha in enumerate(linhas):
        larg = [d.textlength(palavras[i] + " ", font=f) for i in linha]
        x = (W - sum(larg) + d.textlength(" ", font=f)) / 2
        for i, l in zip(linha, larg):
            cor = (255, 222, 40) if i == ativa else (255, 255, 255)
            d.text((x, y + k * 96), palavras[i], font=f, fill=cor, stroke_width=9, stroke_fill=(15, 15, 20))
            x += l


def quadro(t):
    cena = Cena()
    cenario(cena, t)
    # Caio (narrador) e a avo com o celular gravando audio
    personagem(cena, (-1.3, 0.2, 2.0), (60, 130, 230), (40, 50, 80), rot=0.2, cabeca=0.2 + 0.05 * math.sin(t * 3),
               boca="o", cabelo=(50, 35, 25))
    P, Rb = personagem(cena, (1.3, 0.2, 1.6), (200, 80, 140), (90, 60, 110), rot=-0.25, braco=1.35,
                        cabelo_branco=True, oculos=True, boca="sorriso")
    # celular na mao da avo
    mao = P(0.75, 1.95, 0) + Rb @ np.array([0, -1.0, 0.1])
    cena.caixa(mao + Rb @ np.array([0, 0.0, 0.32]), (0.42, 0.08, 0.7), (30, 30, 35), rot=Rb, vies=0.3)
    cena.caixa(mao + Rb @ np.array([0, 0.05, 0.32]), (0.34, 0.02, 0.58), (120, 230, 150), rot=Rb, contorno=False, vies=0.5)
    nuvem_de_chuva(cena, (1.0, 7.2, 1.2), t)
    cam = Camera((0.0, 4.2, 13.5 - 0.3 * t), (0.0, 3.4, 0.0), fov=48)
    img = render(cena, cam, ceu=((70, 90, 130), (150, 170, 200)), luz=0.92)
    chuva_2d(img, t, cam, (1.0, 7.2, 1.2))
    img = img.resize((W, H), Image.LANCZOS)
    frase = ["Quando", "ela", "aperta", "o", "microfone,"]
    legenda(img, frase, min(len(frase) - 1, int(t / 0.35)), y=1380)
    return img


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--frame", type=float); a.add_argument("--clip", type=float)
    a.add_argument("--out", required=True); a.add_argument("--fps", type=int, default=30)
    a = a.parse_args()
    if a.frame is not None:
        quadro(a.frame).save(a.out)
    else:
        n = int(a.clip * a.fps)
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(a.fps), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                              "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write(quadro(i / a.fps).tobytes())
        p.stdin.close(); p.wait()
