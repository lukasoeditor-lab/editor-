"""Posição x do pregador ao longo do vídeo (4 por segundo), pelo corpo (MediaPipe Pose), para o quadro vertical seguir ele.

Melhor que detector de rosto: acha a pessoa de perfil e de costas. Entre várias pessoas, fica com as maiores (mais perto da câmera)
e, entre elas, com a mais perto de onde o pregador estava. Sem ninguém no quadro, mantém a última posição.
Precisa: pip install mediapipe; apt-get install libegl1 libgles2; modelo pose_landmarker_lite.task em /tmp/work/models
(storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/latest/pose_landmarker_lite.task).
Uso: python3 rastrear_pessoa.py video.mp4 xs.npy
"""
import re, subprocess, sys
import numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
src, saida = sys.argv[1], sys.argv[2]
opt = vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/models/pose_landmarker_lite.task', delegate=BaseOptions.Delegate.CPU),
                                   running_mode=vision.RunningMode.IMAGE, num_poses=3, min_pose_detection_confidence=0.4)
det = vision.PoseLandmarker.create_from_options(opt)
w0, h0 = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src],
                                 capture_output=True, text=True).stdout.strip().split(',')[:2])
rot = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream_side_data=rotation', '-of', 'csv=p=0', src],
                     capture_output=True, text=True).stdout.strip()
if any(abs(int(float(x))) == 90 for x in re.findall(r'-?\d+(?:\.\d+)?', rot)): w0, h0 = h0, w0   # vídeo de celular gravado em pé
Wd = 360; Hd = int(h0 * Wd / w0) // 2 * 2
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'fps=4,scale={Wd}:{Hd}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8)[: len(raw) // (Wd * Hd * 3) * Wd * Hd * 3].reshape(-1, Hd, Wd, 3)
xs, last = [], 0.5
for f in F:
    r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f)))
    c = [(abs(l[11].x - l[12].x), (l[0].x + l[11].x + l[12].x) / 3) for l in r.pose_landmarks]
    if c:
        big = max(k[0] for k in c); c = [k for k in c if k[0] >= 0.6 * big]
        last = min(c, key=lambda k: abs(k[1] - last))[1]
    xs.append(min(max(last, 0.0), 1.0))
np.save(saida, np.array(xs)); print(len(xs), 'posições')
