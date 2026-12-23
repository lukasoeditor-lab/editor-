import cv2, numpy as np, subprocess, json
R='/tmp/work/rl/'; W,H=368,208; CW=118
ref=cv2.imread(R+'kk/ref49.png',0)
X0,Y0,X1,Y1=320,176,367,203
tpl=ref[Y0:Y1,X0:X1].astype(np.float32)
th=lambda g: cv2.morphologyEx(g,cv2.MORPH_TOPHAT,np.ones((7,7),np.uint8))
T=th(ref[Y0-4:Y1+4,X0-4:X1+1])
p=subprocess.Popen(['ffmpeg','-v','error','-i',R+'dl/src.mp4','-vf','fps=30,crop=368:208:0:128','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
sc=[]
tt=th(ref[Y0:Y1,X0:X1])
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    g=np.frombuffer(b,np.uint8).reshape(H,W)
    r=th(g[Y0-4:Y1+4,X0-4:X1+1])
    sc.append(cv2.matchTemplate(r,tt,cv2.TM_CCOEFF_NORMED).max())
sc=np.array(sc); np.save(R+'kwai_sc.npy',sc)
on=sc>0.45
on=np.convolve(on.astype(float),np.ones(31),'same')>0
print('frames on',on.sum(),'of',len(on))
xs=np.load(R+'xs.npy'); segs=json.load(open(R+'c/info.json'))['segs']
idx=[i for i in range(len(on)) if any(x<=i/30<=y for x,y in segs)]
dec=subprocess.Popen(['ffmpeg','-v','error','-i',R+'c/base.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',R+'c/base_k.mp4'],stdin=subprocess.PIPE)
n=0; fixed=0; sx=1080/CW; sy=1920/H
while True:
    b=dec.stdout.read(1080*1920*3)
    if len(b)<1080*1920*3: break
    f=np.frombuffer(b,np.uint8).reshape(1920,1080,3).copy()
    i=idx[min(n,len(idx)-1)]
    if on[i]:
        x0=int(round(min(max(xs[min(i,len(xs)-1)]-CW/2,0),W-CW)))
        a=int((X0-2-x0)*sx); bx=int((X1+1-x0)*sx)
        if bx>0 and a<1080:
            a=max(a,0); bx=min(bx,1080); ya=int((Y0-2)*sy); yb=min(1920,int((Y1+2)*sy))
            # inpaint em resolução reduzida e cola
            pad=40; A=max(a-pad,0); B=min(bx+pad,1080); YA=max(ya-pad,0); YB=min(yb+pad,1920)
            sub=f[YA:YB,A:B]; m=np.zeros(sub.shape[:2],np.uint8); m[ya-YA:yb-YA,a-A:bx-A]=255
            s=4; sm=cv2.resize(sub,(sub.shape[1]//s,sub.shape[0]//s)); mm=cv2.resize(m,(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_NEAREST)
            ip=cv2.resize(cv2.inpaint(sm,mm,5,cv2.INPAINT_TELEA),(sub.shape[1],sub.shape[0]),interpolation=cv2.INTER_CUBIC)
            ip=cv2.GaussianBlur(ip,(0,0),3)
            mk=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),12)[...,None]
            f[YA:YB,A:B]=(sub*(1-mk)+ip*mk).astype(np.uint8); fixed+=1
    enc.stdin.write(f.tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('ok',n,'corrigidos',fixed)
