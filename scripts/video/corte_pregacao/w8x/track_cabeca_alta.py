import cv2, numpy as np, sys, subprocess, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
d = sys.argv[1]
subprocess.run(['ffmpeg','-v','error','-y','-i',d+'/dl/src.mp4','-vf','fps=30','-c:v','libx264','-crf','12','-preset','fast','-an',d+'/cfr.mp4'],check=True)
cap = cv2.VideoCapture(d+'/cfr.mp4'); W=int(cap.get(3)); H=int(cap.get(4))
lm = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/pose.task'), running_mode=vision.RunningMode.IMAGE, num_poses=5))
xs=[]; last=None; prev=None; cuts=[]; i=0
while True:
    ok,f=cap.read()
    if not ok: break
    sm=cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(64,36)).astype(float)
    if prev is not None and np.abs(sm-prev).mean()>14: cuts.append(i); last=None
    prev=sm
    if i%3==0 or last is None:
        r=lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(cv2.resize(f,(960,540)),cv2.COLOR_BGR2RGB)))
        ps=[p for p in (r.pose_landmarks or []) if p[0].visibility>0.3]
        if ps:
            # pregador = cabeça mais alta (em pé); com continuidade
            if last is not None:
                ps2=[p for p in ps if abs(p[0].x*W-last[0])<W*0.12]
                p=min(ps2 or ps,key=lambda p:p[0].y)
            else: p=min(ps,key=lambda p:p[0].y)
            last=(p[0].x*W,p[0].y*H,abs(p[11].x-p[12].x)*W,1)
    xs.append(last or (W/2,H*0.3,0,1)); i+=1
np.save(d+'/face.npy',np.array(xs)); np.save(d+'/cuts.npy',np.array(cuts)); print(d,len(xs),'cuts',cuts)
