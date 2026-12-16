import sys
from PIL import Image
import bloco3d as bloco
png, t = sys.argv[1], float(sys.argv[2])
img = Image.open(png).convert("RGB")
frase = ["Quando", "ela", "aperta", "o", "microfone,"]
bloco.legenda(img, frase, min(len(frase) - 1, int(t / 0.35)), y=1380)
img.save(png)
