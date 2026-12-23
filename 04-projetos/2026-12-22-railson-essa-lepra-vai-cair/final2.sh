set -e
cd /tmp/work/rl
rm -rf c/proj c/render.mp4
python3 /home/user/editor-/scripts/video/corte_pregacao/gerar_r9.py c/roteiro.json c/proj | tail -1
/tmp/work/hf.sh render c/proj -o c/render.mp4 >/dev/null 2>&1
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 c/render.mp4)
OFF=$(python3 -c "print(round($D-0.4,3))")
ffmpeg -v error -y -i c/render.mp4 -i /tmp/work/lc/c/cta.mp4 -filter_complex "[0:v]fps=30,settb=AVTB[a];[1:v]fps=30,settb=AVTB[b];[a][b]xfade=transition=fade:duration=0.4:offset=$OFF,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 17 c/com_cta.mp4
echo VIDEOOK
