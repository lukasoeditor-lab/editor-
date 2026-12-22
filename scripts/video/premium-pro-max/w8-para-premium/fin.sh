set -e
v=$1; L2=$2; DIPS=$3; cd /tmp/work/pm/$v
mv -f out/final.mp4 out/final_sem_marca.mp4
ffmpeg -v error -y -i out/final_sem_marca.mp4 -i ../marca.png -filter_complex "[0:v][1:v]overlay=310:1300:format=auto[v]" -map "[v]" -map 0:a -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p -c:a copy out/final.mp4
F=/home/user/editor-/scripts/video/premium-pro-max/fontes
python3 /home/user/editor-/scripts/video/premium-pro-max/ferramentas/finish_cta_preto.py /tmp/work/pm/$v "{\"fonte1\":\"$F/Archivo-700.ttf\",\"fonte2\":\"$F/Archivo-Condensado-720.ttf\",\"l1\":\"COMENTE\",\"l2\":\"$L2\",\"h\":\"@_cristianojanuario\",\"cor\":\"#F2D49B\",\"s2\":170,\"tail\":3.4,\"lufs\":-10.8,\"dips\":$DIPS}" > fin.log 2>&1
tail -1 fin.log; echo FIM $v
