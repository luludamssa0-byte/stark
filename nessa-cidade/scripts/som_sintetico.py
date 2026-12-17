"""Trilha e efeitos gerados por código (agente Áudio). Sem amostra de terceiros, então sem licença a registrar:
o som nasce aqui, em numpy. Saída WAV 48 kHz.

Uso (da pasta nessa-cidade/):
  python3 scripts/som_sintetico.py trilha --semente 2 --bpm 108 --tom 0 --dur 60 -o episodios/EP02/audio/trilha.wav
  python3 scripts/som_sintetico.py efeitos -o episodios/EP02/audio/efeitos/
"""
import argparse, os, wave
import numpy as np

SR = 48000


def salvar(path, x):
    x = np.clip(x, -1, 1)
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)


def pluck(f, dur, brilho=0.5, rng=None):
    """Corda dedilhada (Karplus-Strong)."""
    rng = rng or np.random.default_rng(0)
    n = int(dur * SR); p = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, p)
    out = np.empty(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = (0.5 + 0.49 * brilho) * buf[i % p] + (0.5 - 0.49 * brilho) * buf[(i + 1) % p]
        buf[i % p] *= 0.996
    return out * env(n, 0.002, dur * 0.6)


def seno(f, dur, d=0.4, harm=(1, 0.3, 0.1)):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * f * (k + 1) * t) for k, a in enumerate(harm))
    return s * env(n, 0.005, d)


def kick(dur=0.3):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 50 + 90 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.12)


def ruido(dur, d=0.05, seed=1):
    n = int(dur * SR)
    return np.random.default_rng(seed).uniform(-1, 1, n) * env(n, 0.001, d)


def passa_alta(x, k=0.9):
    y = np.empty_like(x); prev = 0; px = 0
    for i, v in enumerate(x):
        prev = k * (prev + v - px); px = v; y[i] = prev
    return y


def nota(semitom, oitava=4):
    return 440.0 * 2 ** ((semitom - 9) / 12 + (oitava - 4))


def trilha(semente=1, bpm=108, tom=0, dur=60.0):
    rng = np.random.default_rng(semente)
    beat = 60 / bpm
    n = int(dur * SR)
    mix = np.zeros(n)
    progs = [[0, 9, 5, 7], [0, 7, 9, 5], [0, 5, 7, 5], [9, 5, 0, 7]]
    prog = progs[semente % len(progs)]
    maior = lambda r: [r, r + 4, r + 7] if r in (0, 5, 7) else [r, r + 3, r + 7]
    padrao = [[0, 1, 2, 1, 0, 2, 1, 2], [0, 2, 1, 2, 0, 1, 2, 1], [0, 1, 2, 0, 1, 2, 0, 2]][semente % 3]
    hat_hh = cache_hat = passa_alta(ruido(0.08, 0.02, 3))
    snare = passa_alta(ruido(0.25, 0.08, 4), 0.7) * 0.6
    snare[: int(0.2 * SR)] += seno(190, 0.2, 0.06) * 0.3
    k = kick()
    t = 0.0; compasso = 0
    while t < dur:
        raiz = prog[compasso % 4] + tom
        acorde = maior(prog[compasso % 4])
        for i in range(8):
            ts = t + i * beat / 2
            s = int(ts * SR)
            if s >= n:
                break
            sem = acorde[padrao[i]] + tom
            x = pluck(nota(sem, 4 + (i % 4 == 3)), beat * 1.5, 0.35, rng) * 0.22
            mix[s:s + len(x)] += x[: n - s]
            h = hat_hh * (0.06 if i % 2 else 0.09)
            mix[s:s + len(h)] += h[: n - s]
        for b in range(4):
            s = int((t + b * beat) * SR)
            if s >= n:
                break
            if b in (0, 2):
                mix[s:s + len(k)] += (k * 0.5)[: n - s]
                bx = seno(nota(raiz, 2), beat * 0.9, 0.35, (1, 0.5, 0.2)) * 0.28
                mix[s:s + len(bx)] += bx[: n - s]
            else:
                mix[s:s + len(snare)] += (snare * 0.35)[: n - s]
        t += 4 * beat; compasso += 1
    fade = int(1.5 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)
    mix /= np.max(np.abs(mix)) + 1e-9
    return mix * 0.8


def efeitos():
    out = {}
    n = int(0.6 * SR); t = np.arange(n) / SR
    w = np.random.default_rng(5).uniform(-1, 1, n)
    f = np.convolve(w, np.ones(40) / 40, "same") * np.sin(np.pi * t / 0.6) ** 2
    out["whoosh"] = f / np.max(np.abs(f)) * 0.7
    out["pop"] = seno(900, 0.12, 0.03, (1, 0.4)) * np.linspace(1.4, 0.6, int(0.12 * SR)) * 0.8
    out["ding"] = seno(1318.5, 1.2, 0.5, (1, 0.25, 0.1)) * 0.6
    out["campainha"] = np.concatenate([seno(988, 0.35, 0.3), seno(784, 0.6, 0.4)]) * 0.6
    out["tum"] = kick(0.5) * 0.9
    n = int(1.2 * SR); t = np.arange(n) / SR
    out["sirene"] = np.sin(2 * np.pi * np.cumsum(700 + 250 * np.sin(2 * np.pi * 2 * t)) / SR) * 0.35 * env(n, 0.05, 1.0)
    n = int(1.5 * SR)
    r = np.convolve(np.random.default_rng(6).uniform(-1, 1, n), np.ones(300) / 300, "same")
    out["tremor"] = r / np.max(np.abs(r)) * env(n, 0.05, 0.8) * 0.8
    out["vitoria"] = np.concatenate([seno(nota(s, 5), 0.18, 0.15) for s in (0, 4, 7)] + [seno(nota(12, 5), 0.6, 0.4)]) * 0.5
    out["suspense"] = seno(nota(0, 2), 2.0, 1.5, (1, 0.6, 0.3, 0.2)) * 0.5
    out["risada_corneta"] = np.concatenate([seno(nota(s, 4), 0.14, 0.08, (1, 0.8, 0.5)) for s in (7, 5, 4, 0)]) * 0.5
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("modo", choices=["trilha", "efeitos"])
    a.add_argument("--semente", type=int, default=1); a.add_argument("--bpm", type=float, default=108)
    a.add_argument("--tom", type=int, default=0); a.add_argument("--dur", type=float, default=60)
    a.add_argument("-o", required=True)
    a = a.parse_args()
    if a.modo == "trilha":
        salvar(a.o, trilha(a.semente, a.bpm, a.tom, a.dur)); print(a.o)
    else:
        for k, v in efeitos().items():
            salvar(os.path.join(a.o, k + ".wav"), v); print(k)
