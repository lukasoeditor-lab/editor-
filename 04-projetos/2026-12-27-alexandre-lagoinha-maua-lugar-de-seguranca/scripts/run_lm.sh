set -e
c=$1; cd /tmp/work/er3
python3 scr_lm/base_w8.py $c $c/cfg.json > $c/base.log 2>&1
python3 scr_lm/rot_w7.py $c $c/cfg.json > $c/rot.log 2>&1
rm -rf $c/c/proj; python3 /home/user/editor-/scripts/video/corte_pregacao/gerar_r9.py $c/c/roteiro.json $c/c/proj > $c/gen.log 2>&1
/tmp/work/hf.sh render $c/c/proj -o $c/c/render.mp4 > $c/render.log 2>&1
python3 scr_lm/compor_w7.py $c $c/cfg.json > $c/compor.log 2>&1
echo "$c FEITO"
