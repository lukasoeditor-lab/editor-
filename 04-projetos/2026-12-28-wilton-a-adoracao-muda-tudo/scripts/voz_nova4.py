# uso: voz_nova.py v vocals.flac  -> reescreve v/c/voz.wav com a mesma montagem (subs + lo-fi) e limpeza mais forte
import json, subprocess, sys, numpy as np, soundfile as sf
V_ = sys.argv[1]; R = f'/tmp/work/er3/{V_}/'; c = R + 'c/'
cfg = json.load(open(R + 'cfg.json')); subs = json.load(open(c + 'info.json'))['subs']
def run(*a): subprocess.run([str(x) for x in a], check=True, capture_output=True)
# limpeza do stem antes da montagem: gate suave + denoise
run('ffmpeg', '-v', 'error', '-y', '-i', sys.argv[2], '-af', 'highpass=f=80,lowpass=f=15000,afftdn=nf=-45:nr=5:tn=1,deesser=i=0.35:m=0.5:f=0.5', '-ar', 44100, R + 'stem_limpo.wav')
V, sr = sf.read(R + 'stem_limpo.wav', dtype='float32'); V = V if V.ndim > 1 else V[:, None].repeat(2, 1)
Wd = [w for s_ in json.load(open(R + 't1.json')) for w in s_['w']]
mk = np.full(len(V), 0.10, np.float32)
for w in Wd:
    i0 = max(0, int((w[1] - 0.08) * sr)); i1 = min(len(V), int((w[2] + 0.22) * sr)); mk[i0:i1] = 1.0
k = int(0.05 * sr); mk = np.convolve(mk, np.ones(k) / k, mode='same').astype(np.float32)
V = V * mk[:, None]
LOFI = [tuple(x) for x in cfg.get('lofi', [])]
Vc = V.copy()
if LOFI:
    run('ffmpeg', '-v', 'error', '-y', '-i', R + 'stem_limpo.wav', '-af', 'highpass=f=450,lowpass=f=2800,highpass=f=450,lowpass=f=2800,asoftclip=type=tanh:param=1.6,volume=5dB', R + 'lofi2.wav')
    Lf, _ = sf.read(R + 'lofi2.wav', dtype='float32'); Lf = Lf if Lf.ndim > 1 else Lf[:, None].repeat(2, 1); Lf = Lf[:len(V)]
    for a_, b_ in LOFI:
        i0, i1 = int(a_ * sr), int(b_ * sr); r_ = int(0.03 * sr)
        w = np.ones(i1 - i0, np.float32); w[:r_] = np.linspace(0, 1, r_); w[-r_:] = np.linspace(1, 0, r_)
        Vc[i0:i1] = V[i0:i1] * (1 - w[:, None]) + Lf[i0:i1] * w[:, None]
f = int(0.012 * sr); parts = []
for a, b in subs:
    p = Vc[int(a * sr):int(b * sr)].copy(); r = np.linspace(0, 1, f)[:, None]; p[:f] *= r; p[-f:] *= r[::-1]; parts.append(p)
sf.write(c + 'voz_raw.wav', np.concatenate(parts), sr)
run('ffmpeg', '-v', 'error', '-y', '-i', c + 'voz_raw.wav', '-af', 'highpass=f=75,equalizer=f=220:t=q:w=1.2:g=-2.5,equalizer=f=3400:t=q:w=1.4:g=2.5,highshelf=f=9000:g=1.5', '-ar', 48000, c + 'voz.wav')
print('ok voz', V_)
