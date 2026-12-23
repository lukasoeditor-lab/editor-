# monta 9:16 tela cheia: transmissão (recorte vertical seguindo o pregador) até SW, celular depois
import cv2, numpy as np, subprocess, sys, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
d = sys.argv[1]; OFF = 6.64; SW = 71.0
tr = cv2.VideoCapture(d + '/f1.mkv'); tr.set(cv2.CAP_PROP_POS_MSEC, OFF * 1000)
ce = cv2.VideoCapture(d + '/src.mp4')
lm = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/pose.task'), running_mode=vision.RunningMode.IMAGE, num_poses=5))
NS = int(SW * 30); dbg = []; fr_t = []; xs = []; last = 0.5
for i in range(NS):
    ok, f = tr.read()
    if not ok: f = fr_t[-1]
    fr_t.append(f)
    if i % 3 == 0:
        sub = cv2.resize(f[:, 256:1024], (1536, 1440)); r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(sub, cv2.COLOR_BGR2RGB)))
        # em pé: cabeça mais alta (menor y)
        c = [(0.2 + 0.6 * p[0].x, p[0].y) for p in (r.pose_landmarks or []) if p[0].visibility > 0.3 and p[0].y < 0.38]
        if c: last = min(c, key=lambda q: q[1])[0]
        dbg.append((i, [tuple(round(v,2) for v in q) for q in c]))
    xs.append(last)
print(dbg[::20], flush=True)
xs = np.array(xs); k = 20
xs = np.convolve(np.pad(xs, k, mode='edge'), np.ones(2*k+1)/(2*k+1), 'valid')
pp = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',d+'/src.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-c:a','copy','-shortest',d+'/src9.mp4'], stdin=subprocess.PIPE)
i = 0
while True:
    ok, fc = ce.read()
    if not ok: break
    if i < NS:
        cw = 405; x0 = int(np.clip(xs[i]*1280 - cw/2, 0, 1280 - cw))
        out = cv2.resize(fr_t[i][:, x0:x0+cw], (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
    else:
        out = fc
    try: pp.stdin.write(np.ascontiguousarray(out).tobytes())
    except BrokenPipeError: break
    i += 1
pp.stdin.close(); pp.wait(); print('ok', i)
