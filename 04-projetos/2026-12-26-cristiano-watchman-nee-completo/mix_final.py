import numpy as np, soundfile as sf, pyloudnorm as pyln, subprocess
from scipy.ndimage import uniform_filter1d, maximum_filter1d
SR=48000; L=int(round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','fin.mp4'],capture_output=True,text=True).stdout)*SR))
v,sr=sf.read('out/audio.wav',always_2d=True); assert sr==SR
met=pyln.Meter(SR)
v=v*10**((-16-met.integrated_loudness(v))/20)        # voz+efeitos a -16 LUFS
m,_=sf.read('/tmp/work/w8/wn/trilha_interstellar.wav',always_2d=True); m=m[:L]
D=len(v); m=m*10**((-31-met.integrated_loudness(m[:D]))/20)  # sem ducking: 15 dB abaixo
hop=SR//100; e=np.sqrt(np.maximum(uniform_filter1d(np.abs(v).mean(1)**2,hop),0))[::hop]
act=maximum_filter1d((e>np.percentile(e,95)*0.06).astype(float),35)
g=-5*uniform_filter1d(act,30); g=np.interp(np.arange(L)/SR,np.arange(len(g))/100,g,right=0)
m=m*10**(g[:,None]/20)                                 # ducking -5 dB sob a voz -> ~20 dB abaixo
fi=int(1.0*SR); m[:fi]*=np.linspace(0,1,fi)[:,None]; fo=int(3.0*SR); m[-fo:]*=(np.linspace(1,0,fo)**1.5)[:,None]
out=np.zeros((L,2)); out[:D]+=v; out+=m
sf.write('mix_pre.wav',out.astype(np.float32),SR,subtype='FLOAT')
# relatório de níveis
vv=np.zeros((L,2)); vv[:D]=v
mask=np.repeat(act>0.5,hop)[:D]
print('voz LUFS',round(met.integrated_loudness(v),2),'musica LUFS (total)',round(met.integrated_loudness(m),2),
      'musica sob a voz',round(met.integrated_loudness(m[:D][mask[:D]]),2),'musica nas pausas',round(met.integrated_loudness(m[:D][~mask[:D]]) if (~mask).sum()>SR*0.5 else 0,2),
      'mix',round(met.integrated_loudness(out),2))
