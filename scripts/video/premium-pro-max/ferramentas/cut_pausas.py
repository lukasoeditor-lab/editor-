import sys,json,subprocess,os,numpy as np,soundfile as sf
from scipy.ndimage import uniform_filter1d
d,T0,T1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);MAXG=float(sys.argv[4]) if len(sys.argv)>4 else 1.0
os.chdir(d);V='sep/'+os.listdir('sep')[0]
a,sr=sf.read(V);a=a.mean(1) if a.ndim>1 else a
H=int(0.01*sr);e=10*np.log10(uniform_filter1d(a**2,int(0.02*sr))[::H]+1e-12)
thr=np.percentile(e,95)-35;v=e>thr
i0,i1=int(T0*100),int(T1*100);gaps=[];i=i0
while i<i1:
  if not v[i]:
    j=i
    while j<i1 and not v[j]: j+=1
    if (j-i)*0.01>MAXG and i>i0 and j<i1: gaps.append((i*0.01,j*0.01))
    i=j
  else: i+=1
keep=[];t=T0
for g0,g1 in gaps: keep.append((round(t,3),round(g0+0.33,3)));t=g1-0.3
keep.append((round(t,3),T1));json.dump(keep,open('keep.json','w'))
n=len(keep);fv=fa=''
for k,(x,y) in enumerate(keep):
  fv+=f'[0:v]trim={x}:{y},setpts=PTS-STARTPTS,fps=30[v{k}];'
  fa+=f'[1:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={y-x-0.012:.3f}:d=0.012[a{k}];'
f=fv+fa+''.join(f'[v{k}]' for k in range(n))+f'concat=n={n}:v=1:a=0[v];'+''.join(f'[a{k}]' for k in range(n))+f'concat=n={n}:v=0:a=1[a]'
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','src.mp4','-i',V,'-filter_complex',f,'-map','[v]','-c:v','libx264','-crf','14','-preset','fast','corte.mkv','-map','[a]','-ac','1','-ar','48000','vozraw.wav'],check=True)
c=[0];t=0
for x,y in keep: t+=y-x;c.append(round(t,3))
json.dump(c[:-1],open('cortes.json','w'));print('gaps',[(round(a,2),round(b,2)) for a,b in gaps]);print('dur',c[-1])
# check edges
for x in c[1:-1]:
  pass
