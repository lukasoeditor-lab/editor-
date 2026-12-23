import cv2, numpy as np, subprocess, sys, torch, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
from spandrel import ModelLoader
R='/tmp/work/rl/'; W,H=368,208; CW=118
dec=lambda: subprocess.Popen(['ffmpeg','-v','error','-i',R+'dl/src.mp4','-vf','fps=30,crop=368:208:0:128','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
# 1) rastreio
lm=vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/pose.task'),running_mode=vision.RunningMode.IMAGE,num_poses=4))
p=dec(); xs=[]; last=None; i=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    if i%2==0:
        f=np.frombuffer(b,np.uint8).reshape(H,W,3)
        r=lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(cv2.resize(f,(W*3,H*3),interpolation=cv2.INTER_CUBIC))))
        c=[]
        for q in (r.pose_landmarks or []):
            if q[11].visibility<0.3 and q[0].visibility<0.3: continue
            x=(q[11].x+q[12].x)/2*W; s=abs(q[11].x-q[12].x)*W; c.append((x,s))
        if c:
            if last is not None:
                near=[k for k in c if abs(k[0]-last)<45]
                k=min(near,key=lambda k:abs(k[0]-last)) if near else max(c,key=lambda k:k[1])
            else: k=max(c,key=lambda k:k[1])
            last=k[0]
    xs.append(last if last is not None else W/2); i+=1
xs=np.array(xs,float); k=21; xs=np.convolve(np.pad(xs,k,mode='edge'),np.ones(k)/k,mode='same')[k:-k]
np.save(R+'xs.npy',xs); print('rastreio',len(xs))
# 2) limpeza + recorte + IA
mask=np.zeros((H,W),np.uint8)
for x0,y0,x1,y1 in [(0,56,84,208),(80,176,146,207),(0,0,64,28),(328,0,368,42)]: mask[y0:y1,x0:x1]=255
m=ModelLoader().load_from_file('/tmp/work/models/realesr-general-x4v3.pth').eval(); torch.set_num_threads(4)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','unsharp=5:5:0.5','-c:v','libx264','-crf','15','-preset','medium','-pix_fmt','yuv420p',R+'vert.mp4'],stdin=subprocess.PIPE)
p=dec(); i=0
with torch.no_grad():
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
        x0=int(round(min(max(xs[min(i,len(xs)-1)]-CW/2,0),W-CW)))
        sub=f[:,x0:x0+CW]; mk=mask[:,x0:x0+CW]
        if mk.any(): sub=cv2.inpaint(sub,mk,4,cv2.INPAINT_TELEA)
        t=torch.from_numpy(sub).permute(2,0,1)[None].float()/255
        o=(m(t)[0].clamp(0,1).permute(1,2,0).numpy()*255).astype(np.uint8)
        enc.stdin.write(cv2.resize(o,(1080,1920),interpolation=cv2.INTER_LANCZOS4).tobytes()); i+=1
        if i%600==0: print(i,flush=True)
enc.stdin.close(); enc.wait(); print('ok',i)
