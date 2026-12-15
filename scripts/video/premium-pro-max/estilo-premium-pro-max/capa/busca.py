import subprocess, numpy as np, cv2, json
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
det = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(
    base_options=BaseOptions(model_asset_path='/home/user/work/models/pose_landmarker_lite.task'), num_poses=2))
W,H=960,540; T0=5280
p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(T0),'-t','1230','-i','/home/user/work/culto/culto.mp4','-vf','fps=2,scale=960:540','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
res=[];i=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3); t=T0+i/2; i+=1
    r=det.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(f)))
    for L in r.pose_landmarks:
        ed=abs(L[2].x-L[5].x)*W
        if ed<6: continue
        front=1-abs(L[0].x-(L[2].x+L[5].x)/2)/(abs(L[2].x-L[5].x)+1e-6)
        sw=abs(L[11].x-L[12].x); cx=(L[11].x+L[12].x)/2
        braco=max(abs(L[15].x-cx),abs(L[16].x-cx))/(sw+1e-6)
        fx,fy=int(L[0].x*W),int(L[0].y*H); rr=int(ed*2.5)
        g=cv2.cvtColor(f[max(fy-rr,0):fy+rr,max(fx-rr,0):fx+rr],cv2.COLOR_RGB2GRAY)
        sh=cv2.Laplacian(g,cv2.CV_64F).var() if g.size else 0
        res.append((float(ed),float(front),float(braco),float(sh),t))
json.dump(res,open('busca.json','w'))
print(len(res))
