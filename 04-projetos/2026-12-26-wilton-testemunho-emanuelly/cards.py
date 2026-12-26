# gera overlays RGBA (mov qtrle) com fotos em card que entram pequenas e crescem
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFilter
D='/tmp/work/em/dl/'; OUT=sys.argv[1]; FPS=30; W,H=1080,1920
def card(name):
    im=Image.open(D+name+'.jpg').convert('RGB')
    if name=='f11':  # remove "Hemanuelly"/"1 comentário" do rodapé
        w,h=im.size; im=im.crop((0,0,w,int(h*0.895)))
    w,h=im.size; B=14
    c=Image.new('RGBA',(w+2*B,h+2*B),(255,255,255,255)); c.paste(im,(B,B))
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.size[0]-1,c.size[1]-1),radius=34,fill=255)
    c.putalpha(m); return c
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def seq(items, total, path):
    # items: [(nome, t0, t1, s0, s1)] em segundos relativos; s = altura alvo em px
    cards={n:card(n) for n,*_ in items}
    N=int(round(total*FPS))
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','qtrle',path],stdin=subprocess.PIPE)
    for f in range(N):
        t=f/FPS; fr=Image.new('RGBA',(W,H),(0,0,0,0))
        for n,t0,t1,s0,s1 in items:
            if not (t0<=t<t1): continue
            u=(t-t0)/(t1-t0); hh=s0+(s1-s0)*ease(u*1.15)
            fin=min(1,(t-t0)/0.16); fout=min(1,(t1-t)/0.14); a=min(fin,fout)
            c=cards[n]; sc=hh/c.size[1]; cw=int(c.size[0]*sc); ch=int(hh)
            if cw>560: cw=560; ch=int(c.size[1]*cw/c.size[0])
            ci=c.resize((cw,ch),Image.LANCZOS)
            sh=Image.new('RGBA',(cw+80,ch+80),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((40,52,cw+40,ch+52),radius=34,fill=(0,0,0,150))
            sh=sh.filter(ImageFilter.GaussianBlur(18))
            cx,cy=772,560  # à direita do rosto do pregador, acima da legenda
            x,y=cx-cw//2,cy-ch//2
            if a<1:
                ci=ci.copy(); ci.putalpha(ci.getchannel('A').point(lambda v:int(v*a))); sh.putalpha(sh.getchannel('A').point(lambda v:int(v*a)))
            fr.alpha_composite(sh,(x-40,y-40)); fr.alpha_composite(ci,(x,y))
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
which=sys.argv[2]
if which=='A':   # 1a citação: recém-nascida no hospital
    seq([('f11',0.0,3.75,600,800)],3.75,OUT)
elif which=='B':            # crescendo: 6 meses -> 10 anos
    order=['f05','f06','f03','f04','f08','f12','f09','f10']; T=0.0; it=[]
    durs=[0.55,0.55,0.55,0.55,0.6,0.6,0.6,1.0]
    for n,d in zip(order,durs):
        it.append((n,T,T+d+0.08,540,720)); T+=d
    seq(it,T+0.08,OUT)
if which=='C':   # fechamento: "Deus cuidou da Emanuelly" -> 10 anos
    seq([('f10',0.0,2.0,580,760)],2.0,OUT)
