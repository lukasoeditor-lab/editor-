import cv2, numpy as np, sys, subprocess, mediapipe as mp
from rembg import new_session, remove
from mediapipe.tasks.python import vision, BaseOptions
src, out, modo = sys.argv[1], sys.argv[2], sys.argv[3]
cap = cv2.VideoCapture(src); n = int(cap.get(7)); W, H = int(cap.get(3)), int(cap.get(4))
ses = new_session('u2net_human_seg')
lm = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/pose.task'),
     running_mode=vision.RunningMode.IMAGE, output_segmentation_masks=True, num_poses=1))
zona = np.zeros((H, W), np.float32); zona[:455] = 1; zona[430:495, 365:] = 1
TOP = 470
def mascara(f):
    rb = remove(f[:TOP], session=ses, only_mask=True) > 127
    r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)))
    pm = (r.segmentation_masks[0].numpy_view()[..., 0] > 0.5)[:TOP] if r.segmentation_masks else np.zeros((TOP, W), bool)
    pmd = cv2.dilate(pm.astype(np.uint8), np.ones((25, 25), np.uint8)) > 0
    k, lab, st, cen = cv2.connectedComponentsWithStats(rb.astype(np.uint8))
    keep = pm.copy()
    for i in range(1, k):
        comp = lab == i
        if st[i, 4] < 300: continue
        if pm.any():
            if (comp & pmd).any(): keep |= comp & pmd          # só o que encosta no corpo
        else:
            x0, y0 = st[i, 0], st[i, 1]
            if x0 < 120 and not (y0 < 150 and cen[i][0] > 150): keep |= comp   # pessoa saindo pela esquerda
    m = np.zeros((H, W), np.float32); m[:TOP] = keep
    return m
CLEAN = cv2.imread('/tmp/work/lc/plate_clean.png').astype(np.float32)
PLATE = cv2.imread('/tmp/work/lc/plate.png').astype(np.float32)
Z = np.load('/tmp/work/lc/zona_txt.npy').astype(np.float32)
REF = np.zeros((H, W), bool); REF[150:330, 200:] = True; REF[392:430, 200:] = True
def compoe(f, m):
    m = cv2.GaussianBlur(cv2.dilate(m, np.ones((7, 7), np.uint8)), (0, 0), 1.5)
    ff = f.astype(np.float32)
    ok = REF & (m < 0.05)
    g = (np.median(ff[ok], axis=0) + 1) / (np.median(PLATE[ok], axis=0) + 1) if ok.sum() > 500 else np.ones(3)
    d = np.abs(ff - PLATE * g).max(axis=2)
    md = ((d > 45) & (Z > 0.01)).astype(np.uint8)
    md = cv2.morphologyEx(md, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    near = cv2.dilate((m > 0.3).astype(np.uint8), np.ones((21, 21), np.uint8)) > 0
    k, lab, st, _ = cv2.connectedComponentsWithStats(md)
    keepc = np.zeros(k, bool)
    for i in range(1, k): keepc[i] = st[i, 4] > 30 and near[lab == i].any()
    md = keepc[lab].astype(np.uint8)
    md = cv2.dilate(md, np.ones((5, 5), np.uint8))
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    claro = ((hsv[..., 2] > 135) & (hsv[..., 1] < 75)).astype(np.uint8)
    claro = cv2.dilate(claro, np.ones((5, 5), np.uint8))
    md = (md * (1 - claro)).astype(np.float32)
    md = np.maximum(md, (m > 0.9) * 0)  # só a diferença manda dentro da zona
    md = cv2.GaussianBlur(md, (0, 0), 1.2)
    a = (Z * (1 - np.clip(md * 1.5, 0, 1)))[..., None]
    return np.clip(ff * (1 - a) + CLEAN * g * a, 0, 255).astype(np.uint8)
if modo == 'preview':
    outs = []
    for t in [float(x) for x in sys.argv[4].split(',')]:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read(); outs.append(compoe(f, mascara(f))[0:440, 150:])
    cv2.imwrite(out, np.hstack(outs))
else:
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', src,
                          '-map', '0:v', '-map', '1:a', '-vf', 'eq=brightness=0.04:gamma=1.15:saturation=1.06',
                          '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], stdin=subprocess.PIPE)
    i = 0; m = None
    while True:
        ok, f = cap.read()
        if not ok: break
        if i % 2 == 0: m = mascara(f)
        p.stdin.write(compoe(f, m).tobytes()); i += 1
        if i % 300 == 0: print(i, flush=True)
    p.stdin.close(); p.wait(); print('quadros', i)
