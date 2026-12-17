/tmp/work/hf.sh render c1/proj -o c1/render.mp4 > c1/render.log 2>&1
echo C1FIM > c1/ok
/tmp/work/hf.sh render c2/proj -o c2/render.mp4 > c2/render.log 2>&1
echo C2FIM > c2/ok
