import json, subprocess
R='/tmp/work/er3/ec2/'; p=R+'c/roteiro.json'; r=json.load(open(p))
A=R+'eron-v2-the-chosen/apoios/'
BR=[('apoio-01-jesus-tempestade-cenario-desfavoravel.mp4',10.75,14.41),
    ('apoio-02-cana-agua-vira-vinho-gerar.mp4',30.40,33.90),
    ('apoio-04-jesus-abraca-lazaro-promessa.mp4',60.36,64.31)]
r['broll']=[]
for i,(f,t0,t1) in enumerate(BR):
    o=R+f'c/brv{i}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-i',A+f,'-t',f'{t1-t0+0.03:.2f}','-an','-vf','fps=30,scale=1080:1920,eq=brightness=0.01:contrast=1.03','-c:v','libx264','-crf','15','-pix_fmt','yuv420p',o],check=True)
    r['broll'].append({'arq':o,'t0':t0,'t1':t1,'entra':0.5,'sai':0.5})
for pg in r['paginas']:
    for l in pg['linhas']:
        for w in l:
            if len(w)>2 and w[2]=='s': w[0]=w[0].upper()
r['fontes']={'serif9':'/home/user/editor-/05-biblioteca/fontes/Anton-Regular.ttf'}
r['serif_escala']=1.9
json.dump(r,open(p,'w'),ensure_ascii=False)
print('pos_rot ok', [(b['t0'],b['t1']) for b in r['broll']])
