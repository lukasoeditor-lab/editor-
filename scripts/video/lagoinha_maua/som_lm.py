"""Estilo Lagoinha Mauá, passo 3: voz na frente + trilha baixa + impacto grave nas palavras laranja,
whoosh nos flashes, riser antes da tela preta. uso: som_lm.py <pasta>  -> final.mp4"""
import json, sys, subprocess, re
D = sys.argv[1].rstrip('/') + '/'
sp = json.load(open(D + 'spec.json')); mp = json.load(open(D + 'mapa.json')); ev = json.load(open(D + 'eventos.json'))
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *[str(x) for x in a]], check=True)
def L(f):
    o = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
DUR = mp['dur']; TOT = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', D + 'video.mp4']))
SFX = '/home/user/editor-/05-biblioteca/som/sfx/'
ff('-i', D + 'voz_raw.wav', '-af', 'aresample=48000,highpass=f=80,afftdn=nf=-30:nr=8,acompressor=threshold=-24dB:ratio=3:attack=5:release=120:makeup=2', '-ac', 2, '-c:a', 'pcm_f32le', D + 'v1.wav')
g = -11.5 - L(D + 'v1.wav')
ff('-i', D + 'v1.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.9:level=false,apad=whole_dur={TOT:.3f}', '-c:a', 'pcm_f32le', D + 'v2.wav')
ff('-ss', sp.get('musica_ss', 0), '-stream_loop', '-1', '-i', sp['musica'], '-t', f'{TOT:.3f}', '-af', 'aresample=48000', '-ac', 2, '-c:a', 'pcm_f32le', D + 'm1.wav')
gm = sp.get('musica_lufs', -24.5) - L(D + 'm1.wav')
ins, fl = ['-i', D + 'v2.wav', '-i', D + 'm1.wav'], []
fl.append(f"[1:a]volume={gm:.2f}dB,afade=t=in:d=0.6,afade=t=out:st={TOT - 1.8:.2f}:d=1.8[m]")
k = 2; mix = '[0:a][m]'
def add(arq, t, vol):
    global k, mix
    ins.extend(['-i', SFX + arq]); ms = max(0, int(t * 1000))
    fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol}dB,adelay={ms}|{ms}[s{k}]"); mix += f'[s{k}]'; k += 1
for t in ev['imp']: add('impacto/impacto-2.wav', t, -7)
for t in ev['flash']: add('whoosh/whoosh-2.wav', t - 0.12, -12)
for t in ev['riser']: add('riser/riser-2.wav', t - 1.85, -16)
for a, b in ev['preta']: add('impacto/impacto-1.wav', a + 0.03, -9)
fl.append(f"{mix}amix=inputs={k}:normalize=0:duration=first,alimiter=limit=0.85:attack=2:release=60:level=false[a]")
ff(*ins, '-filter_complex', ';'.join(fl), '-map', '[a]', '-c:a', 'pcm_f32le', D + 'mix.wav')
ff('-i', D + 'video.mp4', '-i', D + 'mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'aresample=192000,alimiter=limit=0.8:level=false,aresample=48000',
   '-c:a', 'aac', '-b:a', '256k', '-shortest', D + 'final.mp4')
print('voz', round(L(D + 'v2.wav'), 1), 'final', L(D + 'final.mp4'), 'dur', round(TOT, 2))
