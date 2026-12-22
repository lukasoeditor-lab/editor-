import cv2, numpy as np, subprocess, sys, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
d = sys.argv[1]
tr = cv2.VideoCapture(d + '/dl/trans.mp4'); ce = cv2.VideoCapture(d + '/dl/src.mp4')
lm = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/pose.task'), running_mode=vision.RunningMode.IMAGE, num_poses=4))
N = 1500; segT = lambda i: i < 360 or i >= 1140
# 1) rastreio do pregador na transmissão
xs = []; last = 0.58; frames_t = []
for i in range(N):
    ok, f = tr.read()
    if not ok: break
    if segT(i) and i % 3 == 0:
        r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)))
        c = [p[0].x for p in (r.pose_landmarks or []) if p[0].visibility > 0.3 and 0.3 < p[0].x < 0.85 and p[0].y < 0.6]
        if c: last = min(c, key=lambda x: abs(x - last))
    xs.append(last)
xs = np.array(xs); k = 20
xs = np.convolve(np.pad(xs, k, mode='edge'), np.ones(2*k+1)/(2*k+1), 'valid')
tr = cv2.VideoCapture(d + '/dl/trans.mp4')
pp = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',d+'/dl/src.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-c:a','copy','-shortest',d+'/dl/src9.mp4'], stdin=subprocess.PIPE)
for i in range(len(xs)):
    ok1, ft = tr.read(); ok2, fc = ce.read()
    if not (ok1 and ok2): break
    if segT(i):
        cw = 405; x0 = int(np.clip(xs[i]*1280 - cw/2, 0, 1280 - cw))
        out = cv2.resize(ft[:, x0:x0+cw], (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
    else:
        out = cv2.resize(fc, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
    pp.stdin.write(out.tobytes())
pp.stdin.close(); pp.wait(); print('ok', len(xs))
