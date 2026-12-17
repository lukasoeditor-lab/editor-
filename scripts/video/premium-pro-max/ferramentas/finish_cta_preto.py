# uso: finish.py dir '<json opts>'
import sys,json,subprocess,os,numpy as np,soundfile as sf
from scipy.ndimage import uniform_filter1d, minimum_filter1d
d=sys.argv[1];o=json.loads(sys.argv[2]);os.chdir(d)
r=json.load(open('roteiro.json'));D=float(r['dur']);T=float(o.get('tail',4.5));FB=0.6
# 1) CTA png
html=f"""<html><head><style>@font-face{{font-family:A;src:url('file://{o['fonte1']}')}}@font-face{{font-family:B;src:url('file://{o['fonte2']}')}}
*{{margin:0;padding:0}}body{{width:1080px;height:1920px;background:#000;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.a{{font-family:A;font-size:{o.get('s1',46)}px;letter-spacing:.35em;opacity:.85;margin-bottom:28px}}.b{{font-family:B;font-size:{o.get('s2',120)}px;line-height:1;color:{o.get('cor','#fff')};{o.get('css2','')}}}
.h{{font-family:A;font-size:30px;opacity:.6;margin-top:60px;letter-spacing:.05em}}</style></head><body><div class=a>{o['l1']}</div><div class=b>{o['l2']}</div><div class=h>{o.get('h','')}</div></body></html>"""
open('cta.html','w').write(html)
open('cta.js','w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://"+os.getcwd()+"/cta.html');await p.waitForTimeout(600);await p.screenshot({path:'"+os.getcwd()+"/cta.png'});await b.close();})();")
subprocess.run(['node','cta.js'],check=True)
# 2) audio: estende música
a,sr=sf.read('out/audio.wav',always_2d=True);m,_=sf.read('out/mus.wav',always_2d=True);s,_=sf.read(r['musica'],always_2d=True)
N=len(a);w=int(0.25*sr)
m=np.concatenate([m,np.zeros((max(0,N-len(m)),2))])[:N]   # mus.wav pode diferir de 1 amostra
gs=np.array([(a[i:i+w]*m[i:i+w]).sum()/((m[i:i+w]**2).sum()+1e-9) for i in range(0,N-w+1,w)]);G=np.median(gs)
env=np.full(N,G);k0=N-int(3*sr);ts=np.arange(len(gs))*w+w//2
env[k0:]=np.minimum(G,np.clip(np.interp(np.arange(k0,N),ts,uniform_filter1d(gs,3)),0,None))
rest=a-m*env[:,None];L=N+int(T*sr)
off=int(o.get('mus_off',0)*sr)
src=np.concatenate([s]*3)[off:off+L]
nm=src*G;f=int(3.0*sr);nm[-f:]*=(np.linspace(1,0,f)**1.5)[:,None]
out=np.zeros((L,2));out[:N]+=rest;out+=nm
g=np.minimum(1,0.85/(np.abs(out).max(1)+1e-9));out*=uniform_filter1d(minimum_filter1d(g,int(0.01*sr)),int(0.005*sr))[:,None]
sf.write('aud_tail.wav',out.astype(np.float32),sr,subtype='PCM_24')
# 3) video: post fx + dips + tail
vf=o.get('vf','null')
dips=o.get('dips',[])
al='0'
for t in dips:
    al=f"max({al},if(between(T,{t-0.35:.3f},{t-0.05:.3f}),(T-{t-0.35:.3f})/0.3,if(between(T,{t-0.05:.3f},{t+0.1:.3f}),1,if(between(T,{t+0.1:.3f},{t+0.45:.3f}),1-(T-{t+0.1:.3f})/0.35,0))))"
lb=int(o.get('letterbox',0))
fc=f"[0:v]{vf}[b0];"
lk=o.get('leak')
if lk:
    nL=len(lk['times']);segs=f"[3:v]split={nL}"+''.join(f'[s{k}]' for k in range(nL))+';' if nL>1 else "[3:v]null[s0];"
    for k,t in enumerate(lk['times']):
        dd=lk.get('dur',1.8)
        segs+=f"[s{k}]trim=0:{dd},setpts=PTS-STARTPTS+{t}/TB,fade=t=in:st={t}:d={dd/2:.2f},fade=t=out:st={t+dd/2:.2f}:d={dd/2:.2f}[l{k}];"
    base=f"color=black:s=1080x1920:r=30:d={D}[lb0];"
    chain='[lb0]'
    for k in range(len(lk['times'])):
        segs+=f"{chain}[l{k}]overlay=eof_action=pass[lb{k+1}];";chain=f"[lb{k+1}]"
    fc+=base+segs+f"[b0]format=gbrp[bb];{chain}format=gbrp[ll];[bb][ll]blend=all_mode=screen:all_opacity={lk.get("op",0.45)},format=yuv420p[b];"
else:
    fc+="[b0]null[b];"
if dips: fc+=f"color=black:s=16x16:r=30:d={D}[k];[k]format=yuva444p,geq=lum=0:cb=128:cr=128:a='255*({al})',scale=1080:1920[ka];[b][ka]overlay[b2];"
else: fc+="[b]null[b2];"
fc+=f"[b2]fade=t=out:st={D-FB:.3f}:d={FB}[b3];"
fc+=f"[1:v]format=rgba,fade=t=in:st=0.2:d=0.6:alpha=1[c];color=black:s=1080x1920:r=30:d={T}[cb];[cb][c]overlay,fade=t=out:st={T-0.6}:d=0.6[t];[b3][t]concat=n=2:v=1:a=0[v0];"
fc+=(f"[v0]drawbox=x=0:y=0:w=1080:h={lb}:c=black:t=fill,drawbox=x=0:y={1920-lb}:w=1080:h={lb}:c=black:t=fill,format=yuv420p[v]" if lb else "[v0]format=yuv420p[v]")
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','out/final.mp4','-loop','1','-t',str(T),'-framerate','30','-i','cta.png','-i','aud_tail.wav']+(['-i',o['leak']['file']] if o.get('leak') else [])+['-filter_complex',fc,'-map','[v]','-map','2:a','-c:v','libx264','-profile:v','high','-pix_fmt','yuv420p','-crf','18','-preset','medium','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','ft.mp4'],check=True)
# 4) loudness
def meas(f):
    x=subprocess.run(['ffmpeg','-nostdin','-t',str(D),'-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    I=float([l for l in x.splitlines() if l.strip().startswith('I:')][-1].split()[1]);P=float([l for l in x.splitlines() if l.strip().startswith('Peak:')][-1].split()[1]);return I,P
gain=0.0;lim=0.8;LUFS=float(o.get('lufs',-12.5))
for it in range(4):
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','ft.mp4','-c:v','copy','-af',f'volume={gain:.2f}dB,alimiter=limit={lim}:level=false','-c:a','aac','-b:a','192k','-movflags','+faststart','fin.mp4'],check=True)
    I,P=meas('fin.mp4');print('it',it,gain,I,P)
    if abs(I-LUFS)<=0.3 and P<-0.5: break
    if P>=-0.5: lim-=0.05
    gain+=(LUFS-I)
print('ok',I,P)
