import json, subprocess, numpy as np, soundfile as sf, glob, sys
R='/tmp/work/rl/'; c=R+'c/'
segs=json.load(open(c+'info.json'))['segs']
v,sr=sf.read([f for f in glob.glob(R+'dere/*No Reverb*') if 1][0],dtype='float32'); v=v.mean(1) if v.ndim>1 else v
f=int(0.02*sr); parts=[]
for x,y in segs:
    p=v[int(x*sr):int(y*sr)].copy(); r=np.linspace(0,1,f); p[:f]*=r; p[-f:]*=r[::-1]; parts.append(p)
sf.write(c+'voz2_raw.wav',np.concatenate(parts),sr)
# só limpeza leve: sem afftdn forte (que deixa a voz metálica)
subprocess.run(['ffmpeg','-v','error','-y','-i',c+'voz2_raw.wav','-af','highpass=f=90,lowpass=f=12000,agate=threshold=0.012:ratio=2:attack=5:release=200,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1.2:g=1.5','-ar','48000',c+'voz2.wav'],check=True)
T=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',c+'com_cta.mp4']))
subprocess.run(['ffmpeg','-v','error','-y','-i',c+'voz2.wav','-af',f'apad=whole_dur={T}',c+'voz2_pad.wav'],check=True)
print('ok',T)
