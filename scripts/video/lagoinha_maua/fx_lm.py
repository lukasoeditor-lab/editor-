"""Estilo Lagoinha Mauá, passo 2b: transições do pacote de efeitos (/tmp/work/fx) nas trocas de página.
pr2/pr3/pr9 = transição com alfa (PunchRole), burn = queima de filme (tela), f8a = vazamento de luz 8mm (tela).
uso: fx_lm.py <pasta>  -> video_fx.mp4 ; grava em eventos.json a lista 'fxaud' (arquivo, início) para o som"""
import json, sys, subprocess, os
D = os.path.abspath(sys.argv[1]) + '/'
FX = '/tmp/work/fx/'
ev = json.load(open(D + 'eventos.json'))
DUR = {'pr2': 0.417, 'pr3': 0.458, 'pr9': 0.333, 'pr1': 0.625, 'burn': 1.32, 'f8a': 0.9}
ARQ = {'pr2': 'pr2.mov', 'pr3': 'pr3.mov', 'pr9': 'pr9.mov', 'pr1': 'pr1.mov', 'burn': 'burn01.mp4', 'f8a': 'f8a.mp4'}
ins, fl, aud = ['-i', D + 'video.mp4'], [], []
chain = '[0:v]format=gbrp[g0];[g0]'
f8off = 2.0
for k, (nome, t0) in enumerate(ev['fx']):
    d = DUR[nome]
    if nome.startswith('pr'):
        t = max(0, t0 - d * 0.5)
        ins += ['-i', FX + ARQ[nome]]
        fl.append(f"[{k + 1}:v]scale=-2:1920,crop=1080:1920,fps=30,format=yuva444p,setpts=PTS-STARTPTS+{t:.3f}/TB[l{k}]")
        fl.append(f"{chain}[l{k}]overlay=0:0:eof_action=pass:repeatlast=0:format=gbrp[b{k}]")
        aud.append([FX + ARQ[nome], t, 0])
    else:
        t = max(0, t0 - (0.30 if nome == 'burn' else 0.35))
        ss = 0 if nome == 'burn' else f8off
        if nome == 'f8a': f8off += 3.1
        ins += ['-ss', str(ss), '-t', str(d), '-i', FX + ARQ[nome]]
        fl.append(f"[{k + 1}:v]scale=-2:1920,crop=1080:1920,fps=30,fade=t=in:d=0.12,colorchannelmixer=rr=.62:gg=.62:bb=.62,fade=t=out:st={d - 0.35:.2f}:d=0.35,"
                  f"tpad=start_duration={t:.3f}:color=black,setpts=PTS-STARTPTS,format=gbrp[l{k}]")
        fl.append(f"{chain}[l{k}]blend=all_mode=screen:eof_action=pass:repeatlast=0:enable='between(t,{t:.3f},{t + d:.3f})'[b{k}]")
        if nome == 'burn': aud.append([FX + ARQ[nome], t, 0])
    chain = f'[b{k}]'
fl[-1] = fl[-1].rsplit('[', 1)[0] + '[v]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[v]', '-c:v', 'libx264', '-crf', '15',
                '-preset', 'fast', '-pix_fmt', 'yuv420p', D + 'video_fx.mp4'], check=True)
ev['fxaud'] = aud
json.dump(ev, open(D + 'eventos.json', 'w'))
print('ok', len(ev['fx']), 'transições')
