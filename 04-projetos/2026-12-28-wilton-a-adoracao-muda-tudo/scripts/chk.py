import sys, soundfile as sf, numpy as np, scipy.signal as ss
from faster_whisper import WhisperModel
m = WhisperModel('/tmp/work/fw-turbo', device='cpu', compute_type='int8', cpu_threads=4)
for arg in sys.argv[1:]:
    f, a, b = arg.split(':'); a, b = float(a), float(b)
    v, sr = sf.read(f'/tmp/work/er3/{f}/a44.wav', dtype='float32', start=int(a*44100), stop=int(b*44100)); v = v.mean(1)
    x = ss.resample_poly(v, 160, 441).astype(np.float32)
    S, _ = m.transcribe(x, language='pt', beam_size=5)
    print(arg, '|', ' '.join(s.text for s in S))
