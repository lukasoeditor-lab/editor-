"""Estilo Lagoinha Mauá (cópia Levak + Mac Anderson), passo 2: camada de texto.
- legenda pequena (Inter 800, branca ou âmbar) palavra a palavra, linhas escalonadas e coladas;
- serifada itálica grande (Playfair) entrando com desfoque forte, misturada às palavras pequenas;
- impacto vermelho gigante (Anton) com tremida; palavra repetida vermelha ATRÁS do pregador (rep);
- tela branca com palavra preta (branca); tela preta (preta); flash laranja; assinatura no fim.
uso: overlay_lm.py <pasta_do_corte>  -> video.mp4, eventos.json"""
import json, sys, subprocess, os, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
D = os.path.abspath(sys.argv[1]) + '/'
sp = json.load(open(D + 'spec.json')); mp_ = json.load(open(D + 'mapa.json')); M = mp_['w']
FON = 'file:///home/user/editor-/05-biblioteca/fontes/'
LAR = sp.get('laranja', '#FF4D00'); VER = sp.get('vermelho', '#E3161B'); AMB = sp.get('ambar', '#F5A524')
SIG = 2.2
DUR = mp_['dur']; TOT = DUR + SIG

def txt(i):
    t = M[str(i)][2].lower()
    return t.rstrip('.,;:!') if not t.endswith('?') else t

pags, ev = [], {'imp': [], 'flash': [], 'riser': [], 'preta': [], 'rep': [], 'branca': [], 'serif': [], 'pag': [], 'fx': []}
P = sp['paginas']
for n, pg in enumerate(P):
    ids = [i for ln, _ in pg['linhas'] for i in ln]
    t0 = M[str(ids[0])][0] - 0.03
    fim_fala = M[str(ids[-1])][1]
    prox = M[str(P[n + 1]['linhas'][0][0][0])][0] - 0.03 if n + 1 < len(P) else DUR
    t1 = min(prox, max(fim_fala + 0.5, t0 + 0.6)) if n + 1 < len(P) else DUR
    linhas = [{'st': st, 'w': [[txt(i), round(M[str(i)][0], 3)] for i in ln]} for ln, st in pg['linhas']]
    tipo = pg['linhas'][0][1]
    pags.append({'t0': round(t0, 3), 't1': round(t1, 3), 'linhas': linhas, 'tipo': tipo, 'cor': AMB if pg.get('cor') == 'a' else '#fff'})
    for ln, st in pg['linhas']:
        if st == 'imp': ev['imp'].append(M[str(ln[0])][0])
        if st == 'serif': ev['serif'].append(M[str(ln[0])][0])
        if st == 'preta': ev['preta'].append([t0, t1])
        if st == 'rep': ev['rep'].append([t0, t1])
        if st == 'branca': ev['branca'].append([t0, t1])
    ev['pag'].append(t0)
    if pg.get('flash'): ev['flash'].append(t0)
    if pg.get('riser'): ev['riser'].append(t0)
    if pg.get('fx'): ev['fx'].append([pg['fx'], t0])
json.dump(ev, open(D + 'eventos.json', 'w'))
REP = ev['rep']

html = f'''<html><head><meta charset="utf-8"><style>
@font-face{{font-family:in;src:url({FON}Inter-800.ttf)}}@font-face{{font-family:pf;src:url({FON}PlayfairDisplay-BoldItalic.ttf)}}
@font-face{{font-family:an;src:url({FON}Anton-Regular.ttf)}}@font-face{{font-family:ag;src:url({FON}AguafinaScript.ttf)}}
html,body{{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}}
.pg,.bk{{position:absolute;left:0;top:0;width:1080px;height:1920px;display:none}}
.bl{{position:absolute;left:60px;right:60px;top:{int(1920*0.565)}px;transform:translateY(-50%);text-align:center}}
.ln{{display:block;white-space:nowrap;line-height:.9}}
.w{{display:inline-block;margin:0 .09em;will-change:transform,filter,opacity}}
.sm{{font-family:in;font-size:66px;letter-spacing:-.055em;text-shadow:0 2px 14px rgba(0,0,0,.55)}}
.serif{{font-family:pf;font-size:176px;line-height:.78;letter-spacing:-.02em;text-shadow:0 4px 26px rgba(0,0,0,.4)}}
.ln.lserif{{margin:-.08em 0 .02em}}
.imp{{font-family:an;color:{VER};text-transform:uppercase;line-height:.9;letter-spacing:.01em;text-shadow:0 8px 40px rgba(0,0,0,.45)}}
.repf{{font-family:in;font-size:92px;letter-spacing:-.05em;color:#fff;text-shadow:0 3px 20px rgba(0,0,0,.6)}}
.rb{{position:absolute;left:-200px;right:-200px;top:-60px;text-align:center}}
.rl{{display:block;white-space:nowrap;font-family:an;font-size:300px;line-height:.86;color:{VER};text-transform:lowercase}}
.branca{{position:absolute;inset:0;background:#fff}}
.bw{{position:absolute;left:0;right:0;top:{int(1920*0.5)}px;transform:translateY(-50%);text-align:center;font-family:in;font-size:104px;color:#111;letter-spacing:-.055em}}
.preta{{position:absolute;inset:0;background:#000}}
.pw{{position:absolute;left:0;right:0;top:{int(1920*0.52)}px;transform:translateY(-50%);text-align:center;font-family:in;font-size:104px;color:#fff;letter-spacing:-.05em}}
#fl{{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%, #FFB07A 0%, {LAR} 45%, #C83200 100%);opacity:0;mix-blend-mode:normal}}
#sg{{position:absolute;inset:0;background:#000;display:none}}
#sgn{{position:absolute;left:0;right:0;top:820px;text-align:center;font-family:ag;font-size:190px;color:#fff}}
#sga{{position:absolute;left:0;right:0;top:1075px;text-align:center;font-family:in;font-size:38px;color:#fff;letter-spacing:.01em;opacity:0}}
</style></head><body><div id="back"></div><div id="root"></div><div id="fl"></div>
<div id="sg"><div id="sgn">{sp["assinatura"]}</div><div id="sga">{sp["arroba"]}</div></div>
<script>
const P={json.dumps(pags, ensure_ascii=False)}, FL={json.dumps(ev["flash"])}, DUR={DUR}, SIGD={SIG};
const OFF=[-38,46,-14,30,-46,20];
const root=document.getElementById('root'), back=document.getElementById('back'); const els=[];
function hexmix(c,k){{ if(c==='#fff') c='#ffffff'; const a=[1,3,5].map(i=>parseInt(c.substr(i,2),16)); const g=[150,150,150];
  return 'rgb('+a.map((v,i)=>Math.round(g[i]+(v-g[i])*k)).join(',')+')'; }}
for(const p of P){{
  const d=document.createElement('div'); d.className='pg'; root.appendChild(d);
  const ws=[]; let bk=null;
  if(p.tipo==='preta'||p.tipo==='branca'){{ const b=document.createElement('div'); b.className=p.tipo; d.appendChild(b);
     const t=document.createElement('div'); t.className=p.tipo==='preta'?'pw':'bw'; d.appendChild(t);
     for(const l of p.linhas) for(const [w,tt] of l.w){{ const s=document.createElement('span'); s.className='w'; s.textContent=w; t.appendChild(s); ws.push({{el:s,t:tt,st:'pop'}}); }} }}
  else if(p.tipo==='rep'){{ const w=p.linhas[0].w[0]; bk=document.createElement('div'); bk.className='bk'; back.appendChild(bk);
     const rb=document.createElement('div'); rb.className='rb'; bk.appendChild(rb); const rl=[];
     for(let k=0;k<9;k++){{ const l=document.createElement('div'); l.className='rl'; l.textContent=(w[0]+'\u00a0\u00a0').repeat(3); rb.appendChild(l); rl.push(l); }}
     bk._rl=rl; bk._t=w[1];
     const b=document.createElement('div'); b.className='bl'; d.appendChild(b);
     const s=document.createElement('span'); s.className='w repf'; s.textContent=w[0]; b.appendChild(s); ws.push({{el:s,t:w[1],st:'sm'}}); }}
  else {{ const b=document.createElement('div'); b.className='bl'; d.appendChild(b); let k=0;
    for(const l of p.linhas){{ const ln=document.createElement('div'); ln.className='ln'+(l.st==='serif'?' lserif':''); b.appendChild(ln);
      ln.style.transform='translateX('+(l.st==='imp'?0:OFF[(k++)%OFF.length])+'px)';
      for(const [w,t] of l.w){{ const s=document.createElement('span'); s.className='w '+l.st; s.textContent=w; if(l.st!=='imp') s.style.color=p.cor; ln.appendChild(s); ws.push({{el:s,t:t,st:l.st}}); }} }} }}
  els.push({{d,ws,p,bk}});
}}
function fit(){{ for(const e of els){{ e.d.style.display='block';
  for(const w of e.ws) if(w.st==='imp'){{ w.el.style.fontSize='300px'; const ww=w.el.getBoundingClientRect().width; w.el.style.fontSize=Math.min(420,300*880/ww)+'px'; }}
  for(const ln of e.d.querySelectorAll('.ln')){{ const sp_=[...ln.children]; const ww=sp_[sp_.length-1].getBoundingClientRect().right-sp_[0].getBoundingClientRect().left;
    if(ww>880) for(const x of sp_){{ const fs=parseFloat(getComputedStyle(x).fontSize); x.style.fontSize=(fs*880/ww)+'px'; }} }}
  e.d.style.display='none'; }} }}
const eo=x=>1-Math.pow(1-x,3);
function back_(x){{ const c1=1.9,c3=c1+1; return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2); }}
window.render=function(t,layer){{
  if(layer==='back'){{ back.style.display='block'; root.style.display='none'; document.getElementById('fl').style.display='none'; document.getElementById('sg').style.display='none';
    for(const e of els){{ if(!e.bk) continue; const on=t>=e.p.t0 && t<e.p.t1; e.bk.style.display=on?'block':'none'; if(!on) continue;
      const dt=t-e.bk._t; e.bk._rl.forEach((l,k)=>{{ const x=Math.min(Math.max((dt-k*0.035)/0.32,0),1); const dir=k%2?1:-1;
        l.style.transform='translateX('+(dir*(1-eo(x))*900 + dir*dt*40 + (k%2?-120:60))+'px)'; l.style.opacity=x>0?1:0; l.style.filter='blur('+(1-x)*10+'px)'; }}); }}
    return; }}
  root.style.display='block'; back.style.display='none'; document.getElementById('fl').style.display='block';
  for(const e of els){{ const on=t>=e.p.t0 && t<e.p.t1; e.d.style.display=on?'block':'none'; if(!on) continue;
    for(const w of e.ws){{ const dt=t-w.t; const s=w.el.style;
      if(dt<0){{ s.opacity=0; continue; }}
      if(w.st==='imp'){{ const x=Math.min(dt/0.26,1); const sc=x<1?0.5+0.5*back_(x):1; const sh=dt<0.3?(1-dt/0.3)*16:0;
        s.opacity=Math.min(dt/0.05,1); s.transform='translate('+(Math.sin(dt*90)*sh)+'px,'+(Math.cos(dt*77)*sh)+'px) scale('+sc+')'; s.filter='blur('+(1-Math.min(dt/0.14,1))*18+'px)'; }}
      else if(w.st==='serif'){{ const x=Math.min(dt/0.42,1); s.opacity=Math.min(0.25+dt/0.12,1); s.transform='scale('+(1.16-0.16*eo(x))+')';
        s.filter='blur('+(1-eo(x))*26+'px)'; s.color=hexmix(e.p.cor,eo(x)); }}
      else if(w.st==='pop'){{ const x=Math.min(dt/0.16,1); s.opacity=Math.min(dt/0.05,1); s.transform='scale('+(x<1?0.7+0.3*back_(x):1)+')'; s.filter='blur('+(1-x)*6+'px)'; }}
      else {{ const x=Math.min(dt/0.12,1); s.opacity=Math.min(dt/0.06,1); s.transform='translateY('+(1-eo(x))*16+'px) scale('+(0.88+0.12*eo(x))+')'; s.filter='blur('+(1-eo(x))*8+'px)'; }}
    }} }}
  let fo=0; for(const f of FL){{ const dt=t-f; if(dt>=-0.08 && dt<0.42){{ const x=(dt+0.08)/0.5; fo=Math.max(fo, x<0.3? x/0.3*0.85 : 0.85*(1-(x-0.3)/0.7)); }} }}
  document.getElementById('fl').style.opacity=fo;
  const sg=document.getElementById('sg'); const ds=t-DUR;
  if(ds>=0){{ sg.style.display='block'; const x=Math.min(ds/1.05,1);
    document.getElementById('sgn').style.clipPath='inset(0 '+(100-100*eo(x))+'% 0 0)';
    document.getElementById('sga').style.opacity=Math.max(0,Math.min((ds-0.75)/0.35,1)); }} else sg.style.display='none';
}};
Promise.all(['80px in','80px pf','80px an','80px ag'].map(f=>document.fonts.load(f))).then(()=>document.fonts.ready).then(()=>{{fit(); window.pronto=true;}});
</script></body></html>'''
open(D + 'overlay.html', 'w').write(html)
if os.environ.get('SO_HTML'): sys.exit(0)

NF = int(round(TOT * 30))
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
await p.goto('file://{D}overlay.html');await p.waitForFunction('window.pronto===true');await p.waitForTimeout(300);
const REP={json.dumps(REP)};const out=(buf)=>{{const n=Buffer.alloc(4);n.writeUInt32BE(buf?buf.length:0);process.stdout.write(n);if(buf)process.stdout.write(buf);}};
for(let k=0;k<{NF};k++){{const t=k/30;
 if(REP.some(r=>t>=r[0]&&t<r[1])){{await p.evaluate(t=>window.render(t,'back'),t);out(await p.screenshot({{omitBackground:true,type:'png'}}));}} else out(null);
 await p.evaluate(t=>window.render(t,'front'),t);out(await p.screenshot({{omitBackground:true,type:'png'}}));}}
await b.close();}})();"""
open(D + 'cap.js', 'w').write(js)

seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path='/tmp/work/models/selfie_multiclass.tflite'), output_confidence_masks=True))
def pessoa(fr):
    small = cv2.resize(fr, (540, 960))
    r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(small, cv2.COLOR_BGR2RGB)))
    m = 1.0 - r.confidence_masks[0].numpy_view()
    m = cv2.GaussianBlur(cv2.resize(m, (1080, 1920)), (0, 0), 2.0)
    return np.clip((m - 0.35) / 0.3, 0, 1)[..., None]
def over(dst, png):
    if png.ndim == 2: png = cv2.cvtColor(png, cv2.COLOR_GRAY2BGR)
    if png.shape[2] == 3: return png.astype(np.float32)
    a = png[..., 3:4].astype(np.float32) / 255
    return dst * (1 - a) + png[..., :3].astype(np.float32) * a

def rd(f):
    h = f.read(4)
    if len(h) < 4: return False, None
    n = int.from_bytes(h, 'big')
    return True, (cv2.imdecode(np.frombuffer(f.read(n), np.uint8), cv2.IMREAD_UNCHANGED) if n else None)

node = subprocess.Popen(['node', D + 'cap.js'], stdout=subprocess.PIPE)
cap = cv2.VideoCapture(D + 'base.mp4')
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-',
                       '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', D + 'video.mp4'], stdin=subprocess.PIPE)
preto = np.zeros((1920, 1080, 3), np.uint8)
k = 0
while True:
    ok, bk = rd(node.stdout)
    if not ok: break
    ok, fr = rd(node.stdout)
    if not ok: break
    okb, base = cap.read()
    if not okb: base = preto
    out = base.astype(np.float32)
    if bk is not None:
        out = over(out, bk); m = pessoa(base); out = out * (1 - m) + base.astype(np.float32) * m
    out = over(out, fr)
    ff.stdin.write(np.ascontiguousarray(out.clip(0, 255).astype(np.uint8)).tobytes()); k += 1
ff.stdin.close(); ff.wait(); node.wait()
print('ok quadros', k, 'dur', round(TOT, 2))
