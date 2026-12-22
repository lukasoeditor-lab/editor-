set -e
v=$1; cd /tmp/work/pm/$v
REUSAR_BASE=${RB:-0} HF_BIN=/tmp/work/hf.sh SEG_MODEL=/tmp/work/models/selfie_multiclass.tflite python3 /home/user/editor-/scripts/video/premium-pro-max/estilo-premium-pro-max/gerar_premium.py roteiro.json out/ > gen.log 2>&1
echo GEROU
