set -e
c=ec; cd /tmp/work/er3
python3 scr_ec/rot_w7.py $c $c/cfg.json > $c/rot.log 2>&1
python3 /home/user/editor-/scripts/video/corte_pregacao/gerar_r9.py $c/c/roteiro.json $c/c/proj > $c/gen.log 2>&1
/tmp/work/hf.sh render $c/c/proj -o $c/c/render.mp4 > $c/c/render.log 2>&1
python3 scr_ec/compor_w7.py $c $c/cfg.json > $c/compor.log 2>&1
echo FEITO
