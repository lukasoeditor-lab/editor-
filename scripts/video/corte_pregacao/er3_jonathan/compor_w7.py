"""uso: compor_w7.py v1 cfg.json  (precisa de vN/c/render.mp4) -> vN/c/final.mp4
cfg: fx [[arq, t, tipo]], riser t, n0 (notificação), cta [frase]"""
import subprocess, re, sys, json, os
V_ = sys.argv[1]; R = f'/tmp/work/er3/{V_}/'; cfg = json.load(open(sys.argv[2])); os.chdir(R)
os.makedirs('ov', exist_ok=True)
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *[str(x) for x in a]], check=True)
def L(f):
    o = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
D0 = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'c/render.mp4']))
WS = json.load(open('c/ws.json')); POS = {w[3]: k for k, w in enumerate(WS)}
def TW(i):   # tempo de saída da palavra de índice original i
    i = int(i)
    while i not in POS: i += 1
    return WS[POS[i]][1]
FXD = '/tmp/work/fx/'; FX = [[a, round(TW(i) - 0.15, 2), t] for a, i, t in cfg['fx']]
RISER = round(TW(cfg['riser']) - 1.7, 2) if cfg.get('riser') is not None else None
if cfg.get('n0') is not None: cfg['n0'] = round(TW(cfg['n0']) - 0.3, 2)
CT = cfg.get('ct', 2.0); D = D0 + CT; N0 = cfg.get('n0', round(D0 / 2, 2)); N1 = N0 + 3.4

# cartões (cta + notificação)
FON = 'file:///home/user/editor-/05-biblioteca/fontes/'
cta = f'''<html><head><style>@font-face{{font-family:bb;src:url({FON}BebasNeue-Regular.ttf)}}@font-face{{font-family:pj;src:url({FON}PlusJakartaSans-800.ttf)}}@font-face{{font-family:pj7;src:url({FON}PlusJakartaSans-700.ttf)}}
html,body{{margin:0;width:1080px;height:1920px;background:transparent;color:#fff;text-align:center}}.w{{position:absolute;top:50%;transform:translateY(-50%);width:100%}}
.a{{font-family:pj;font-size:60px;padding:0 80px;line-height:1.22}}.p{{font-family:bb;font-size:150px;line-height:1;margin-top:50px}}.s{{font-family:pj;font-size:46px;margin-top:20px;padding:0 90px}}</style></head>
<body><div class="w"><div class="a">{cfg["cta"]}</div><div class="s" style="margin-top:46px;font-family:pj7;opacity:.85">@sergioalbuquerqueejonathan</div></div></body></html>'''
open('ov/cta.html', 'w').write(cta)
nt = open('/tmp/work/ep2/ov/notif.html').read().replace('../foto.jpg', 'file:///tmp/work/er3/jt/foto_perfil.jpg').replace('Pr. Eron Cruz', 'Sérgio Albuquerque e Jonathan')
open('ov/notif.html', 'w').write(nt)
subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
for(const n of ['cta','notif']){{await p.goto('file://{R}ov/'+n+'.html');await p.waitForTimeout(700);await p.screenshot({{path:'{R}ov/'+n+'.png',omitBackground:true}});}}await b.close();}})();"""], check=True)
if cfg.get('sem_notif'):
    from PIL import Image as _I; _im = _I.open('ov/notif.png'); _I.new('RGBA', _im.size, (0, 0, 0, 0)).save('ov/notif.png')
subprocess.run(['python3', '/tmp/work/er3/scr/notif_atras.py', 'c/render.mp4', 'ov/notif.png', str(N0), str(N1), 'ov/notif_atras.mov'], check=True, capture_output=True)
ff('-f', 'lavfi', '-i', f'color=black:s=1080x1920:r=30:d={CT}', '-loop', '1', '-t', CT, '-i', 'ov/cta.png', '-filter_complex',
   '[1:v]format=rgba,fade=t=in:st=0.1:d=0.4:alpha=1[t];[0:v][t]overlay=0:0,format=yuv420p[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', 16, '-r', 30, 'c/cta.mp4')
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
tv1, tv2, tm = f'/tmp/{V_}_v1.wav', f'/tmp/{V_}_v2.wav', f'/tmp/{V_}_m1.wav'
ff('-i', 'c/voz.wav', '-af', 'aresample=48000,highpass=f=70,acompressor=threshold=-40dB:ratio=8:attack=3:release=100:makeup=1', '-ac', '2', '-c:a', 'pcm_f32le', tv1)
g = -10.0 - L(tv1)
for _ in range(5):
    ff('-i', tv1, '-af', f'volume={g:.2f}dB,alimiter=limit=0.93:attack=1:release=40:level=false,afade=t=in:d=0.2,apad=whole_dur={D:.3f}', '-c:a', 'pcm_f32le', tv2)
    v = L(tv2)
    if abs(v + 11.5) < 0.3: break
    g += (-10.0 - v)
ff('-stream_loop', '-1', '-i', 'trilha.mp3', '-t', f'{D:.3f}', '-af', 'aresample=48000', '-ac', '2', '-c:a', 'pcm_f32le', tm)
gm = cfg.get('musica_lufs', -25.5) - L(tm)
S = '/home/user/editor-/05-biblioteca/som/sfx/'
sfx_in = []; sf_ = []
for k, (arq, t, tipo) in enumerate(FX):
    sfx_in += ['-i', FXD + arq]
    sf_.append(f"[{k + 5}:a]aresample=48000,aformat=channel_layouts=stereo,volume={-1 if tipo == 'tela' else -6}dB,adelay={int(t * 1000)}|{int(t * 1000)}[x{k}]")
xs = ''.join(f'[x{k}]' for k in range(len(FX))); n_in = 4 + len(FX)
if RISER:
    sfx_in += ['-i', FXD + 'riser.mp3']; nr = 5 + len(FX)
    sf_.append(f"[{nr}:a]aresample=48000,aformat=channel_layouts=stereo,volume=-12dB,afade=t=in:d=0.8,adelay={int(RISER * 1000)}|{int(RISER * 1000)}[xr]"); xs += '[xr]'; n_in += 1
ff('-i', tv2, '-i', tm, '-i', S + 'notificacao/notificacao-1.wav', '-i', S + 'pop/pop-1.wav', '-i', 'c/video_full.mp4', *sfx_in, '-filter_complex',
   f"[1:a]volume={gm:.2f}dB,volume='1+0.5*min(max((t-{D0 - 9:.2f})/8,0),1)':eval=frame,volume=enable='gte(t,{D0})':volume=1.6,afade=t=in:d=1,afade=t=out:st={D - 1.6:.2f}:d=1.6[m];"
   f'[2:a]aresample=48000,aformat=channel_layouts=stereo,volume={'0' if cfg.get('sem_notif') else '-4dB'},adelay={int(N0 * 1000 - 40)}|{int(N0 * 1000 - 40)}[n];'
   f'[3:a]aresample=48000,aformat=channel_layouts=stereo,volume=-6dB,adelay={int(D0 * 1000 + 100)}|{int(D0 * 1000 + 100)}[p];'
   + ';'.join(sf_) + ';' +
   f'[0:a][m][n][p]{xs}amix=inputs={n_in}:normalize=0:duration=first,volume=-0.8dB,alimiter=limit=0.84:attack=3:release=60:level=false[a]',
   '-map', '4:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', 'c/final.mp4')
print(V_, 'voz', v, 'final', L('c/final.mp4'), 'dur', round(D, 2), 'notif', N0)
