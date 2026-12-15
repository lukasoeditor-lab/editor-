# Substituto leve: o kit "leve" veio sem o gerar_brasa.py original.
# som_impacto(): impacto grave com pico em 0 s; som_tom(): tom suave com pico em 0,6 s.
import numpy as np, subprocess
from pathlib import Path
SR = 48000
SFX = Path(__file__).resolve().parent.parent / "sfx"
def _ler(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
def som_impacto():
    x = _ler(SFX / "impacto" / "impacto-1.wav"); i = int(np.abs(x).max(1).argmax())
    x = x[i:]; return x / (np.abs(x).max() + 1e-9) * 0.9
def som_tom():
    t = np.arange(int(1.6 * SR)) / SR
    env = np.where(t < 0.6, (t / 0.6) ** 2, np.exp(-(t - 0.6) * 3.0))
    s = (np.sin(2 * np.pi * 523.25 * t) + 0.4 * np.sin(2 * np.pi * 1046.5 * t)) * env
    s = s / np.abs(s).max() * 0.9; return np.stack([s, s], 1)
