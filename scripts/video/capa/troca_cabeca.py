"""Cola o rosto REAL (foto de perfil) numa foto gerada por IA. Uso: troca_rosto.py rosto_real.png foto_ia.png saida.png"""
import cv2, numpy as np, sys, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
src_p, dst_p, out_p = sys.argv[1:4]
fl = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/models/face/face_landmarker.task'), num_faces=1))
def lms(img):
    r = fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)))
    L = r.face_landmarks[0]; return np.array([[p.x * img.shape[1], p.y * img.shape[0]] for p in L], np.float32)
S = cv2.imread(src_p); D = cv2.imread(dst_p)
D = cv2.resize(D, None, fx=2, fy=2, interpolation=cv2.INTER_LANCZOS4)
ls, ld = lms(S), lms(D)
est = [33, 133, 362, 263, 168, 6, 197, 195, 5, 4, 70, 300]   # olhos, nariz e sobrancelhas (não mudam com a boca)
M, _ = cv2.estimateAffinePartial2D(ls[est], ld[est])
Sw = cv2.warpAffine(S, M, (D.shape[1], D.shape[0]), flags=cv2.INTER_LINEAR)
lw = cv2.transform(ls[None], M)[0]
from rembg import remove, new_session
al = np.array(remove(cv2.cvtColor(S, cv2.COLOR_BGR2RGB), session=new_session('u2net_human_seg')))[..., 3]
alw = cv2.warpAffine(al, M, (D.shape[1], D.shape[0]))
fw = int(np.ptp(lw[:, 0]))
y0r, y1r = lw[152, 1] - fw * 0.06, lw[152, 1] + fw * 0.20
rampa = np.clip((y1r - np.arange(D.shape[0])) / (y1r - y0r), 0, 1)[:, None]
alw = (alw * rampa).astype(np.uint8)
hsv = cv2.cvtColor(Sw, cv2.COLOR_BGR2HSV)
branco = (hsv[..., 2] > 150) & (hsv[..., 1] < 45) & (np.arange(D.shape[0])[:, None] > lw[152, 1] - fw * 0.15)
branco = cv2.dilate(branco.astype(np.uint8) * 255, np.ones((15, 15), np.uint8)) > 0
alw[branco] = 0
mask = cv2.erode(alw, np.ones((5, 5), np.uint8))
g = cv2.cvtColor(D, cv2.COLOR_BGR2GRAY); low = (g < 45) & (np.arange(D.shape[0])[:, None] > lw[13, 1]) & (np.arange(D.shape[1])[None] > 0)
OVAL = [10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288, 397, 365, 379, 378, 400, 377, 152, 148, 176, 149, 150, 136, 172, 58, 132, 93, 234, 127, 162, 21, 54, 103, 67, 109]
face = np.zeros(D.shape[:2], np.uint8); cv2.fillConvexPoly(face, cv2.convexHull(lw[OVAL].astype(np.int32)), 255)
ma = face > 0
Sl = cv2.cvtColor(Sw, cv2.COLOR_BGR2LAB).astype(np.float32); Dl = cv2.cvtColor(D, cv2.COLOR_BGR2LAB).astype(np.float32)
for c in range(3):
    s_m, s_s = Sl[..., c][ma].mean(), Sl[..., c][ma].std() + 1e-6; d_m, d_s = Dl[..., c][ma].mean(), Dl[..., c][ma].std() + 1e-6
    k = 0.85
    Sl[..., c] = (Sl[..., c] - s_m) * (1 + (d_s / s_s - 1) * k) + s_m + (d_m - s_m) * k
Sw = cv2.cvtColor(np.clip(Sl, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
Sw = cv2.addWeighted(Sw, 1.35, cv2.GaussianBlur(Sw, (0, 0), 2.2), -0.35, 0)
Sw = np.clip(Sw.astype(np.float32) + np.random.default_rng(3).normal(0, 3.2, Sw.shape), 0, 255).astype(np.uint8)
soft = cv2.GaussianBlur(mask, (0, 0), 5).astype(np.float32)[..., None] / 255
out = (Sw * soft + D * (1 - soft)).astype(np.uint8)
cv2.imwrite(out_p, out); print('ok', out.shape, 'largura do rosto', fw, 'escala', round(float(np.hypot(M[0, 0], M[0, 1])), 3))
