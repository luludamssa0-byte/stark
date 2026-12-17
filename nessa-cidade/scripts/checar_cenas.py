"""Monta cada cena de um episódio e chama posar sem renderizar, para achar erro antes do render (agente Cenas).
Uso: PYTHONPATH=ferramentas/blender-py python3 scripts/checar_cenas.py EP03"""
import sys, os, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motor_ep as M
ep = sys.argv[1]
m = M.carregar(ep)
ok = True
tot = 0
for c in m.CENAS():
    try:
        ctx = c["montar"]()
        for t in (0.0, c["dur"] / 2, c["dur"]):
            c["posar"](ctx, t, min(1, t / c["dur"]))
        tot += c["dur"]
        print(f"cena {c['n']:2d} ok  {c['dur']:5.2f} s  {c['frase'][:60]}")
    except Exception:
        ok = False; print(f"cena {c['n']} ERRO"); traceback.print_exc()
print("TOTAL %.1f s" % tot, "OK" if ok else "COM ERRO")
