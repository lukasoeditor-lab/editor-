# notificação ATRÁS do pregador: recorta a pessoa em cada quadro e tira ela do alfa da notificação
import cv2, numpy as np, subprocess, sys, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
VID, PNG, N0, N1, OUT = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path='/tmp/work/models/selfie_multiclass.tflite'), output_confidence_masks=True))
nt = cv2.imread(PNG, cv2.IMREAD_UNCHANGED).astype(np.float32)   # 1080x1920 BGRA
cap = cv2.VideoCapture(VID); cap.set(cv2.CAP_PROP_POS_MSEC, N0 * 1000)
n = int(round((N1 - N0) * 30))
pp = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '1080x1920', '-r', '30', '-i', '-',
                       '-c:v', 'qtrle', OUT], stdin=subprocess.PIPE)
for i in range(n):
    ok, fr = cap.read()
    if not ok: break
    t = i / 30
    small = cv2.resize(fr, (540, 960))
    r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(small, cv2.COLOR_BGR2RGB)))
    pessoa = 1.0 - r.confidence_masks[0].numpy_view()           # classe 0 = fundo
    pessoa = cv2.GaussianBlur(cv2.resize(pessoa, (1080, 1920)), (0, 0), 2.0)
    pessoa = np.clip((pessoa - 0.35) / 0.3, 0, 1)
    # desce do topo e sobe no fim, com fade
    d = N1 - N0
    if t < 0.35: dy = -320 * (1 - t / 0.35) ** 2
    elif t > d - 0.3: dy = -320 * ((t - (d - 0.3)) / 0.3) ** 2
    else: dy = 0
    a_glob = min(1, t / 0.25) * min(1, max(0, (d - t) / 0.3))
    M = np.float32([[1, 0, 0], [0, 1, dy]])
    lay = cv2.warpAffine(nt, M, (1080, 1920), borderValue=(0, 0, 0, 0))
    lay[..., 3] *= a_glob * (1 - pessoa)
    pp.stdin.write(np.ascontiguousarray(lay.clip(0, 255).astype(np.uint8)).tobytes())
pp.stdin.close(); pp.wait(); print('ok', n)
