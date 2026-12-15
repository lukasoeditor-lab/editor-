import subprocess,json,sys,numpy as np,mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
k=sys.argv[1];D='/home/user/work/laz/c/'
det=vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/home/user/work/models/pose_landmarker_lite.task'),num_poses=4))
W,H=960,540
rd=subprocess.Popen(['ffmpeg','-v','error','-i',D+'corte.mp4','-vf','fps=6,scale=960:540','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
out=[]
while True:
    b=rd.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    fr=np.frombuffer(b,np.uint8).reshape(H,W,3)
    res=det.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(fr)))
    c=[]
    for p in res.pose_landmarks:
        xs=[p[i].x for i in (0,11,12,23,24)];sy=(p[11].y+p[12].y)/2;hy=(p[23].y+p[24].y)/2
        c.append([round(float(np.median(xs)),3),round(p[0].y,3),round(abs(hy-sy),3),round(abs(p[11].x-p[12].x),3)])
    out.append(c)
json.dump(out,open(D+'pose.json','w'))
print(k,len(out))
