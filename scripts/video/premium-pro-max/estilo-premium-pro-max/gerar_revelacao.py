# Substituto leve: o kit "leve" veio sem o gerar_revelacao.py original.
# swoosh(sr) -> (som, pico em s)
import numpy as np
from gerar_brasa import _ler, SFX
def swoosh(sr=48000):
    x = _ler(SFX / "whoosh" / "whoosh-2.wav"); x = x / (np.abs(x).max() + 1e-9) * 0.9
    return x, float(np.abs(x).max(1).argmax()) / sr
