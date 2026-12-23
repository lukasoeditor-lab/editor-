import json, subprocess, numpy as np, soundfile as sf, glob
R='/tmp/work/rl/'; c=R+'c/'
S=json.load(open(R+'t2.json')); W=[[w[0].strip(),w[1],w[2]] for s in S for w in s['w']]
T={0:'Já',1:'terminou?',4:'lepra',15:'seja',16:'a',17:'prostituição.',18:None,19:None,20:'Mas',21:'eu',22:'vim',23:'do',24:'Maranhão',29:'pra',30:'dizer',
   35:'tem',36:None,37:'profeta',38:'de',39:'Deus!',40:'Há',41:'profeta',42:'em',43:'Israel!',
   47:'o oposto',71:'o oposto',63:'vai',64:'morrer',65:'do jeito',66:'que está.',81:'boca',88:'libera a',102:'casa,',
   109:'derramando',110:None,111:'sabedoria.',121:'lepra',129:'Se',
   154:'geração',155:'quem',169:'Quem',170:'pode,',171:None,172:'adora!',173:'Vão',174:'ver',175:'as pessoas',
   196:'leproso.',215:'vão',267:'Entra',268:'no'}
out=[]
for i,(w,a,b) in enumerate(W):
    if i in T:
        if T[i] is None:
            if out: out[-1][2]=b
            continue
        w=T[i]
    out.append([w,a,b,i])
# junta palavras longas com espaço como uma só (ex.: 'o oposto')
segs=[]; s0=max(0,out[0][1]-0.15); prev=out[0][2]
for w,a,b,i in out[1:]:
    if a-prev>0.75: segs.append((s0,prev+0.3)); s0=a-0.2
    prev=b
segs.append((s0,prev+0.5))
ws=[]; acc=0
for x,y in segs:
    for w,a,b,i in out:
        if x<=a<y: ws.append([w,round(a-x+acc,3),round(min(b,y)-x+acc,3),i])
    acc+=y-x
json.dump(ws,open(c+'ws.json','w'),ensure_ascii=False)
json.dump({'dur':round(acc,3),'segs':segs},open(c+'info.json','w'))
print(len(segs),'trechos',round(acc,2))
v,sr=sf.read(glob.glob(R+'sep/*Vocals*')[0],dtype='float32'); v=v.mean(1)
f=int(0.015*sr); parts=[]
for x,y in segs:
    p=v[int(x*sr):int(y*sr)].copy(); r=np.linspace(0,1,f); p[:f]*=r; p[-f:]*=r[::-1]; parts.append(p)
sf.write(c+'voz_raw.wav',np.concatenate(parts),sr)
subprocess.run(['ffmpeg','-v','error','-y','-i',c+'voz_raw.wav','-af','highpass=f=80,afftdn=nf=-25,equalizer=f=3000:t=q:w=1:g=2','-ar','48000',c+'voz.wav'],check=True)
sel='+'.join(f'between(t,{x:.3f},{y:.3f})' for x,y in segs)
subprocess.run(['ffmpeg','-v','error','-y','-i',R+'vert.mp4','-vf',f"select='{sel}',setpts=N/30/TB",'-r','30','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',c+'base.mp4'],check=True)
print(' '.join(w[0] for w in ws))
