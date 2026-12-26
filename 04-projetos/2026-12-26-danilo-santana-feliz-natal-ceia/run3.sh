cd /tmp/work/dn
c=v3
python3 scr3/base_w7.py $c $c/cfg.json 2>&1 | tail -1
python3 scr3/rot_w7.py $c $c/cfg.json > $c/rot.txt; tail -1 $c/rot.txt
rm -rf $c/c/proj; python3 /home/user/editor-/scripts/video/corte_pregacao/gerar_r9.py $c/c/roteiro.json $c/c/proj | tail -1
/tmp/work/hf.sh render $c/c/proj -o $c/c/render.mp4 > $c/render.log 2>&1 || echo "RENDER FAIL"
python3 scr3/compor_w7.py $c /tmp/work/dn/$c/cfg.json 2>&1 | tail -2
echo FIMRUN
