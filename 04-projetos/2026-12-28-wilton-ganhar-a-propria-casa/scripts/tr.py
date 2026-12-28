import sys, glob, json, soundfile as sf, numpy as np, scipy.signal as ss
from faster_whisper import WhisperModel
f = sys.argv[1]; R = '/tmp/work/er3/' + f + '/'
v, sr = sf.read(glob.glob(R + 'sep/*Vocals*')[0], dtype='float32'); v = v.mean(1)
a = ss.resample_poly(v, 160, 441).astype(np.float32)
m = WhisperModel('/tmp/work/fw-turbo', device='cpu', compute_type='int8', cpu_threads=8)
S, _ = m.transcribe(a, language='pt', word_timestamps=True, vad_filter=False, initial_prompt='Pregação evangélica. Deus, Jesus, Espírito Santo.')
out = [{'s': round(x.start, 2), 'e': round(x.end, 2), 't': x.text, 'w': [[w.word, round(w.start, 3), round(w.end, 3)] for w in x.words]} for x in S]
json.dump(out, open(R + 't1.json', 'w'), ensure_ascii=False)
