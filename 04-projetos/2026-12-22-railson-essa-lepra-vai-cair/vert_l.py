import cv2, numpy as np, subprocess, sys, torch, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
from spandrel import ModelLoader
R='/tmp/work/rl/'; W,H=368,208; CW=118
dec=lambda: subprocess.Popen(['ffmpeg','-v','error','-i',R+'dl/src.mp4','-vf','fps=30,crop=368:208:0:128','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
xs=np.load(R+'xs.npy')
# 2) limpeza + recorte + IA
mask=np.zeros((H,W),np.uint8)
for x0,y0,x1,y1 in [(0,56,84,208),(80,176,146,207),(0,0,64,28),(328,0,368,42)]: mask[y0:y1,x0:x1]=255
pass
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','unsharp=5:5:0.7','-c:v','libx264','-crf','15','-preset','medium','-pix_fmt','yuv420p',R+'vert_l.mp4'],stdin=subprocess.PIPE)
p=dec(); i=0
if True:
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
        x0=int(round(min(max(xs[min(i,len(xs)-1)]-CW/2,0),W-CW)))
        sub=f[:,x0:x0+CW]; mk=mask[:,x0:x0+CW]
        if mk.any(): sub=cv2.inpaint(sub,mk,4,cv2.INPAINT_TELEA)

        o=sub
        enc.stdin.write(cv2.resize(o,(1080,1920),interpolation=cv2.INTER_LANCZOS4).tobytes()); i+=1
        if i%600==0: print(i,flush=True)
enc.stdin.close(); enc.wait(); print('ok',i)
