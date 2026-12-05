"""Mistura voz alta (padrão Pr. Wilton) + fundo SEM loudnorm dinâmico (que estalava e engolia o fim do trecho).
Voz: passa-alta, compressor, ganho linear medido até o alvo, limitador suave. Fundo: ganho linear até o alvo.
Uso: python3 mixar_voz_alta.py render.mp4 voz.wav musica.wav saida.mp4 [alvo_voz=-12.5] [alvo_fundo=-22.5]"""
import sys, subprocess, re, numpy as np
vid, voz, mus, saida = sys.argv[1:5]
AV = float(sys.argv[5]) if len(sys.argv) > 5 else -12.5
AM = float(sys.argv[6]) if len(sys.argv) > 6 else -22.5
D = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vid]))
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def lufs(f):
    o = subprocess.run(['ffmpeg', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
ff('-i', voz, '-af', 'aresample=48000,highpass=f=70,acompressor=threshold=-24dB:ratio=4:attack=5:release=150', '-ac', '2', '-c:a', 'pcm_f32le', '/tmp/_v1.wav')
g = AV - lufs('/tmp/_v1.wav')
ff('-i', '/tmp/_v1.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=false,afade=t=in:d=0.2,afade=t=out:st={D - 0.5:.2f}:d=0.5',
   '-c:a', 'pcm_f32le', '/tmp/_v2.wav')
ff('-stream_loop', '-1', '-i', mus, '-t', f'{D:.3f}', '-af', 'aresample=48000', '-ac', '2', '-c:a', 'pcm_f32le', '/tmp/_m1.wav')
gm = AM - lufs('/tmp/_m1.wav')
ff('-i', '/tmp/_v2.wav', '-i', '/tmp/_m1.wav', '-filter_complex',
   f'[1:a]volume={gm:.2f}dB,afade=t=in:d=1,afade=t=out:st={D - 1.8:.2f}:d=1.8[m];[0:a][m]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89:attack=3:release=60:level=false[a]',
   '-map', '[a]', '-c:a', 'pcm_f32le', '/tmp/_mix.wav')
a = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', '/tmp/_mix.wav', '-ac', '1', '-f', 'f32le', '-']), np.float32)
sr = 48000; r = [20 * np.log10(np.sqrt(np.mean(a[i:i + sr // 2] ** 2)) + 1e-9) for i in range(0, len(a), sr // 2)]
print('pico', round(float(np.abs(a).max()), 3), 'fim RMS', [round(x) for x in r[-6:]])
ff('-i', vid, '-i', '/tmp/_mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', f'{D:.3f}', '-movflags', '+faststart', saida)
print('LUFS final', lufs(saida))
