set -e
cd /tmp/work/jo
for f in c1 c2 c3; do
  mkdir -p $f/sep
  ffmpeg -v error -y -i $f/dl/src.mp4 -vn -ac 2 -ar 44100 $f/a44.wav
  audio-separator $f/a44.wav -m UVR-MDX-NET-Voc_FT.onnx --model_file_dir /tmp/work/models --output_dir $f/sep > $f/sep.log 2>&1
  python3 -I /tmp/work/jo/scr/tr.py $f
  echo "OK $f"
done
