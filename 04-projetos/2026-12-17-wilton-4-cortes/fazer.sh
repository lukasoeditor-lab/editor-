# uso: fazer.sh c1 "EU RECEBO"
set -e
cd /tmp/work/w6/$1
cp /tmp/work/wsx/wm/marca.png marca.png
REUSAR=${REUSAR:-0} HF_BIN=/tmp/work/hf.sh SEG_MODEL=/tmp/work/models/selfie_multiclass.tflite python3 /home/user/editor-/scripts/video/premium-pro-max/estilo-premium-pro-max/gerar_premium.py roteiro.json out/ > gen.log 2>&1
mv out/final.mp4 out/final_sem_marca.mp4
ffmpeg -v error -y -i out/final_sem_marca.mp4 -i marca.png -filter_complex "[0:v][1:v]overlay=310:1335:format=auto[v]" -map "[v]" -map 0:a -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p -c:a copy out/final.mp4
python3 /home/user/editor-/scripts/video/premium-pro-max/ferramentas/finish_cta_preto.py /tmp/work/w6/$1 "{\"fonte1\":\"/home/user/editor-/scripts/video/premium-pro-max/fontes/Archivo-700.ttf\",\"fonte2\":\"/home/user/editor-/scripts/video/premium-pro-max/fontes/Archivo-Condensado-720.ttf\",\"l1\":\"COMENTE\",\"l2\":\"$2\",\"h\":\"@prwiltonsantos\",\"cor\":\"#F2D49B\",\"s2\":170,\"tail\":3.4,\"lufs\":-11}" > fin.log 2>&1
echo FEITO $1
