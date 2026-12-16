import cv2, numpy as np, json, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
lm = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/pose.task'), running_mode=vision.RunningMode.IMAGE, num_poses=6))
cap = cv2.VideoCapture('/tmp/work/wv/dl/src.mp4'); out = []; prev = (650, 230); i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    if i % 2 == 0:
        r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)))
        best = None
        for p in r.pose_landmarks:
            x, y = p[0].x * 1280, p[0].y * 720
            d = np.hypot(x - prev[0], (y - prev[1]) * 1.5)
            if d < 90 and (best is None or d < best[0]): best = (d, x, y)
        if best: prev = (best[1], best[2]); out.append([i / 30, round(best[1], 1), round(best[2], 1)])
    i += 1
json.dump(out, open('/tmp/work/wv/c/trk.json', 'w')); print(len(out), i)
