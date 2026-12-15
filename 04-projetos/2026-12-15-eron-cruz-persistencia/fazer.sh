set -e
cd /tmp/work/ec
/tmp/work/hf.sh render c/proj -o c/render.mp4 > c/render.log 2>&1
python3 /home/user/editor-/scripts/video/corte_pregacao/mixar_voz_alta.py c/render.mp4 c/voz.wav /home/user/editor-/05-biblioteca/musica/drive-fundo/you-say-slowed-reverb-lauren-daigle.mp3 c/final.mp4 | tail -2
echo FIM
