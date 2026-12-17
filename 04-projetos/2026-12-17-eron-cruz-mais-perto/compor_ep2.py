import subprocess, re
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *[str(x) for x in a]], check=True)
def L(f):
    o = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
D0 = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'c/render.mp4']))
CT = 4.6; D = D0 + CT; N0 = round(D0 / 2 + 1.5, 2); N1 = N0 + 3.4   # notificação atrás do pregador: notif_atras.py gera ov/notif_atras.mov
FXD = '/tmp/work/fx/'
# efeitos da pasta do Lukas (cada um com o som original dele): (arquivo, início, tipo)
FX = [('pr2.mov', 2.12, 'alfa'), ('burn01.mp4', 16.15, 'tela'), ('burn01.mp4', 34.95, 'tela'), ('pr2.mov', 63.0, 'alfa')]
RISER = 53.2   # sobe até o clímax 'Aí Deus disse'
# CTA: último quadro desfocado e escuro + texto
ff('-sseof', '-0.1', '-i', 'c/render.mp4', '-frames:v', '1', '-update', '1', 'ov/last.png')
ff('-loop', '1', '-t', CT, '-i', 'ov/last.png', '-loop', '1', '-t', CT, '-i', 'ov/cta.png', '-filter_complex',
   '[0:v]drawbox=c=black:t=fill,fps=30[b];[1:v]format=rgba,fade=t=in:st=0.1:d=0.3:alpha=1[t];[b][t]overlay=0:0,format=yuv420p[v]',
   '-map', '[v]', '-c:v', 'libx264', '-crf', 16, '-r', 30, 'c/cta.mp4')
# notificação estilo iPhone descendo do topo + vazamentos de luz em modo screen
yexp = f"if(lt(t-{N0},0.35),-320*(1-(t-{N0})/0.35)*(1-(t-{N0})/0.35),if(gt(t,{N1}-0.3),-320*((t-({N1}-0.3))/0.3)*((t-({N1}-0.3))/0.3),0))"
fx_in = []; fl = []; chain = '[0:v]format=gbrp[g0];[g0]'
for k, (arq, t, tipo) in enumerate(FX):
    fx_in += ['-i', FXD + arq]
    pre = f"[{k + 2}:v]scale=-2:1920,crop=1080:1920,fps=30,"
    if tipo == 'tela':
        fl.append(pre + f"tpad=start_duration={t:.2f}:color=black,setpts=PTS-STARTPTS,format=gbrp[l{k}]")
        fl.append(f"{chain}[l{k}]blend=all_mode=screen:eof_action=pass:repeatlast=0:enable='between(t,{t:.2f},{t + 1.32:.2f})'[b{k}]")
    else:
        fl.append(pre + f"format=yuva444p,setpts=PTS-STARTPTS+{t:.2f}/TB[l{k}]")
        fl.append(f"{chain}[l{k}]overlay=0:0:eof_action=pass:repeatlast=0:format=gbrp[b{k}]")
    chain = f'[b{k}]'
ff('-i', 'c/render.mp4', '-i', 'ov/notif_atras.mov', *fx_in, '-filter_complex',
   ';'.join(fl) + f";[1:v]format=rgba,setpts=PTS-STARTPTS+{N0}/TB[n];{chain}[n]overlay=0:0:eof_action=pass:repeatlast=0:format=gbrp[v]",
   '-map', '[v]', '-c:v', 'libx264', '-crf', 16, '-pix_fmt', 'yuv420p', 'c/comnotif.mp4')
ff('-i', 'c/comnotif.mp4', '-i', 'c/cta.mp4', '-filter_complex', '[0:v][1:v]concat=n=2:v=1:a=0[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', 16, '-pix_fmt', 'yuv420p', 'c/video_full.mp4')
# áudio: voz forte, música 14,5 dB abaixo, plim e pop
ff('-i', 'c/voz.wav', '-af', 'aresample=48000,highpass=f=70,acompressor=threshold=-40dB:ratio=8:attack=3:release=100:makeup=1', '-ac', '2', '-c:a', 'pcm_f32le', '/tmp/e_v1.wav')
g = -10.0 - L('/tmp/e_v1.wav')
for _ in range(5):
    ff('-i', '/tmp/e_v1.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.93:attack=1:release=40:level=false,afade=t=in:d=0.2,apad=whole_dur={D:.3f}', '-c:a', 'pcm_f32le', '/tmp/e_v2.wav')
    v = L('/tmp/e_v2.wav')
    if abs(v + 11.5) < 0.3: break
    g += (-10.0 - v)
mus = 'dl/trilha.mp3'
ff('-stream_loop', '-1', '-i', mus, '-t', f'{D:.3f}', '-af', 'aresample=48000', '-ac', '2', '-c:a', 'pcm_f32le', '/tmp/e_m1.wav')
gm = -25.5 - L('/tmp/e_m1.wav')
S = '/home/user/editor-/05-biblioteca/som/sfx/'
sfx_in = []; sf_ = []
for k, (arq, t, tipo) in enumerate(FX):
    sfx_in += ['-i', FXD + arq]
    sf_.append(f"[{k + 5}:a]aresample=48000,aformat=channel_layouts=stereo,volume={-1 if tipo == "tela" else -6}dB,adelay={int(t * 1000)}|{int(t * 1000)}[x{k}]")
sfx_in += ['-i', FXD + 'riser.mp3']; nr = 5 + len(FX)
sf_.append(f"[{nr}:a]aresample=48000,aformat=channel_layouts=stereo,volume=-12dB,afade=t=in:d=0.8,adelay={int(RISER * 1000)}|{int(RISER * 1000)}[xr]")
xs = ''.join(f'[x{k}]' for k in range(len(FX))) + '[xr]'
ff('-i', '/tmp/e_v2.wav', '-i', '/tmp/e_m1.wav', '-i', S + 'notificacao/notificacao-1.wav', '-i', S + 'pop/pop-1.wav', '-i', 'c/video_full.mp4', *sfx_in, '-filter_complex',
   f'[1:a]volume={gm:.2f}dB,volume=enable=\'gte(t,{D0})\':volume=2.2,afade=t=in:d=1,afade=t=out:st={D - 1.6:.2f}:d=1.6[m];'
   f'[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=-4dB,adelay={int(N0 * 1000 - 40)}|{int(N0 * 1000 - 40)}[n];'
   f'[3:a]aresample=48000,aformat=channel_layouts=stereo,volume=-6dB,adelay={int(D0 * 1000 + 100)}|{int(D0 * 1000 + 100)}[p];'
   + ';'.join(sf_) + ';' +
   f'[0:a][m][n][p]{xs}amix=inputs={4 + len(FX) + 1}:normalize=0:duration=first,alimiter=limit=0.89:attack=3:release=60:level=false[a]',
   '-map', '4:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', 'c/final.mp4')
print('voz', v, 'final', L('c/final.mp4'), 'dur', D)
