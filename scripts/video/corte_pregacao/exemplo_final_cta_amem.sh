set -e
cd /tmp/work/rs
python3 roteiro_rs.py | tail -1
python3 /home/user/editor-/scripts/video/corte_pregacao/gerar_r9.py c/roteiro.json c/proj | tail -1
rm -f c/render.mp4
/tmp/work/hf.sh render c/proj -o c/render.mp4 >/dev/null 2>&1
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 c/render.mp4)
OFF=$(python3 -c "print(round($D-0.4,3))")
ffmpeg -v error -y -i c/render.mp4 -i c/cta.mp4 -filter_complex "[0:v]fps=30,settb=AVTB[a];[1:v]fps=30,settb=AVTB[b];[a][b]xfade=transition=fade:duration=0.4:offset=$OFF,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 17 c/com_cta.mp4
T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 c/com_cta.mp4)
ffmpeg -v error -y -i c/voz.wav -af "apad=whole_dur=$T" c/voz_pad.wav
python3 /home/user/editor-/scripts/video/corte_pregacao/mixar_voz_alta.py c/com_cta.mp4 c/voz_pad.wav /home/user/editor-/05-biblioteca/musica/drive-fundo/rescue-piano-cover-tonklavierstudio.mp3 c/final.mp4 2>/dev/null | tail -2
cp c/final.mp4 "/home/user/editor-/outputs/Ministro Railson Oliveira - O que voce faz em silencio v2.mp4"
echo FIM
