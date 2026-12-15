# uso: prep_broll.sh id inicio dur xfrac saida   (xfrac = centro do assunto, fração da largura)
id=$1; ss=$2; d=$3; xf=$4; out=$5
src=/home/user/work/broll/raw/$id.mp4
read W H < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 $src | tr ',' ' ')
SW=$(python3 -c "print(int(round($W*1920/$H/2)*2))")
X=$(python3 -c "print(max(0,min($SW-1080,int($xf*$SW-540))))")
ffmpeg -v error -y -ss $ss -i $src -t $d -an -vf "fps=30,scale=$SW:1920:flags=lanczos,crop=1080:1920:$X:0,setsar=1" -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p $out
