cd /tmp/work/al
for c in "$@"; do
  python3 scr/rot_w7.py $c $c/cfg.json > $c/rot.txt; tail -1 $c/rot.txt
  rm -rf $c/c/proj; python3 /home/user/editor-/scripts/video/corte_pregacao/gerar_r9.py $c/c/roteiro.json $c/c/proj | tail -1
  /tmp/work/hf.sh render $c/c/proj -o $c/c/render.mp4 > $c/render.log 2>&1 || echo "RENDER FAIL $c"
  python3 scr/compor_w7.py $c /tmp/work/al/$c/cfg.json 2>&1 | tail -2
  echo "FEITO $c"
done
