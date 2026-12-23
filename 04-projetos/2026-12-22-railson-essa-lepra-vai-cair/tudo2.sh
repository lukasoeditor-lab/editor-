set -e
cd /tmp/work/rl
python3 kwai.py | tail -1
mv c/base_k.mp4 c/base.mp4
ffmpeg -v error -y -i c/base.mp4 -vf tpad=stop_mode=clone:stop_duration=3 -c:v libx264 -crf 16 -pix_fmt yuv420p c/base_pad.mp4
echo BASEOK
rm -rf dere && mkdir dere
audio-separator "sep/a44_(Vocals)_UVR-MDX-NET-Voc_FT.flac" -m UVR-DeEcho-DeReverb.pth --model_file_dir /tmp/work/models --output_dir dere --output_format WAV > dere.log 2>&1
ls dere
echo DEREOK
bash final2.sh
