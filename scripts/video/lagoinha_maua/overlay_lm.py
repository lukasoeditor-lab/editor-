"""Estilo Lagoinha Mauá, passo 2: camada de texto (legenda branca, serifada itálica, impacto laranja, tela preta,
frase-tese laranja, flash laranja, assinatura). Renderiza quadro a quadro com Playwright e sobrepõe na base.
uso: overlay_lm.py <pasta_do_corte>  -> video.mp4 (base + texto + assinatura), eventos.json (para o som)"""
import json, sys, subprocess, os
D = os.path.abspath(sys.argv[1]) + '/'
sp = json.load(open(D + 'spec.json')); mp = json.load(open(D + 'mapa.json')); M = mp['w']
FON = 'file:///home/user/editor-/05-biblioteca/fontes/'
LAR = sp.get('laranja', '#FF4D00')
SIG = 2.2
DUR = mp['dur']; TOT = DUR + SIG

def txt(i):
    t = M[str(i)][2].lower()
    return t.rstrip('.,;:!') if not t.endswith('?') else t

pags, ev = [], {'imp': [], 'flash': [], 'riser': [], 'preta': []}
P = sp['paginas']
for n, pg in enumerate(P):
    ids = [i for ln, _ in pg['linhas'] for i in ln]
    t0 = M[str(ids[0])][0] - 0.03
    fim_fala = M[str(ids[-1])][1]
    prox = M[str(P[n + 1]['linhas'][0][0][0])][0] - 0.03 if n + 1 < len(P) else DUR
    t1 = min(prox, max(fim_fala + 0.5, t0 + 0.6)) if n + 1 < len(P) else DUR
    linhas = [{'st': st, 'w': [[txt(i), round(M[str(i)][0], 3)] for i in ln]} for ln, st in pg['linhas']]
    pags.append({'t0': round(t0, 3), 't1': round(t1, 3), 'linhas': linhas, 'tipo': pg['linhas'][0][1]})
    for ln, st in pg['linhas']:
        if st == 'imp': ev['imp'].append(M[str(ln[0])][0])
        if st == 'preta': ev['preta'].append([t0, t1])
    if pg.get('flash'): ev['flash'].append(t0)
    if pg.get('riser'): ev['riser'].append(t0)
json.dump(ev, open(D + 'eventos.json', 'w'))

html = f'''<html><head><meta charset="utf-8"><style>
@font-face{{font-family:in;src:url({FON}Inter-800.ttf)}}@font-face{{font-family:pf;src:url({FON}PlayfairDisplay-BoldItalic.ttf)}}
@font-face{{font-family:an;src:url({FON}Anton-Regular.ttf)}}@font-face{{font-family:ag;src:url({FON}AguafinaScript.ttf)}}
html,body{{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}}
.pg{{position:absolute;left:0;top:0;width:1080px;height:1920px;display:none}}
.bl{{position:absolute;left:70px;right:70px;top:{int(1920*0.565)}px;transform:translateY(-50%);text-align:center}}
.ln{{display:block;white-space:nowrap;line-height:1.0}}
.w{{display:inline-block;margin:0 .13em;will-change:transform,filter,opacity}}
.sm{{font-family:in;font-size:78px;color:#fff;letter-spacing:-.035em;text-shadow:0 2px 18px rgba(0,0,0,.45)}}
.serif{{font-family:pf;font-size:232px;color:#fff;line-height:.92;letter-spacing:-.01em;text-shadow:0 4px 30px rgba(0,0,0,.35)}}
.imp{{font-family:an;color:{LAR};text-transform:uppercase;line-height:.95;letter-spacing:.005em;text-shadow:0 6px 40px rgba(0,0,0,.35)}}
.tese{{font-family:in;font-size:104px;color:{LAR};letter-spacing:-.04em;line-height:1.02}}
.tb{{position:absolute;left:84px;top:{int(1920*0.50)}px;text-align:left}}
.preta{{position:absolute;inset:0;background:#000}}
.pw{{position:absolute;left:0;right:0;top:{int(1920*0.565)}px;transform:translateY(-50%);text-align:center;font-family:in;font-size:118px;color:#fff;letter-spacing:-.04em}}
#fl{{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%, #FFB07A 0%, {LAR} 45%, #C83200 100%);opacity:0}}
#sg{{position:absolute;inset:0;background:#000;display:none}}
#sgn{{position:absolute;left:0;right:0;top:820px;text-align:center;font-family:ag;font-size:190px;color:#fff}}
#sga{{position:absolute;left:0;right:0;top:1075px;text-align:center;font-family:in;font-size:38px;color:#fff;letter-spacing:.01em;opacity:0}}
</style></head><body><div id="root"></div><div id="fl"></div>
<div id="sg"><div id="sgn">{sp["assinatura"]}</div><div id="sga">{sp["arroba"]}</div></div>
<script>
const P={json.dumps(pags, ensure_ascii=False)}, FL={json.dumps(ev["flash"])}, DUR={DUR}, SIGD={SIG};
const root=document.getElementById('root'); const els=[];
for(const p of P){{
  const d=document.createElement('div'); d.className='pg'; root.appendChild(d);
  const ws=[];
  if(p.tipo==='preta'){{ const b=document.createElement('div'); b.className='preta'; d.appendChild(b);
     const t=document.createElement('div'); t.className='pw'; t.textContent=p.linhas.map(l=>l.w.map(x=>x[0]).join(' ')).join(' '); d.appendChild(t);
     ws.push({{el:t,t:p.linhas[0].w[0][1],st:'preta'}}); }}
  else {{ const b=document.createElement('div'); b.className=p.tipo==='tese'?'tb':'bl'; d.appendChild(b);
    for(const l of p.linhas){{ const ln=document.createElement('div'); ln.className='ln'; b.appendChild(ln);
      for(const [w,t] of l.w){{ const s=document.createElement('span'); s.className='w '+l.st; s.textContent=w; ln.appendChild(s); ws.push({{el:s,t:t,st:l.st}}); }} }}
  }}
  els.push({{d,ws,p}});
}}
function fit(){{ for(const e of els){{ e.d.style.display='block';
  for(const w of e.ws) if(w.st==='imp'){{ w.el.style.fontSize='300px'; const ww=w.el.getBoundingClientRect().width; w.el.style.fontSize=Math.min(430,300*864/ww)+'px'; }}
  const lns=[...e.d.querySelectorAll('.ln')]; let ft=1;
  for(const ln of lns){{ const sp_=[...ln.children]; const ww=sp_[sp_.length-1].getBoundingClientRect().right-sp_[0].getBoundingClientRect().left; const lim=sp_.some(x=>x.classList.contains('tese'))?900:940;
    if(sp_.some(x=>x.classList.contains('tese'))){{ ft=Math.min(ft,lim/ww); continue; }}
    if(ww>lim) for(const x of sp_){{ const fs=parseFloat(getComputedStyle(x).fontSize); x.style.fontSize=(fs*lim/ww)+'px'; }} }}
  if(ft<1) for(const x of e.d.querySelectorAll('.tese')) x.style.fontSize=(104*ft)+'px';
  e.d.style.display='none'; }} }}
const eo=x=>1-Math.pow(1-x,3);
function back(x){{ const c1=1.9,c3=c1+1; return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2); }}
window.render=function(t){{
  for(const e of els){{ const on=t>=e.p.t0 && t<e.p.t1; e.d.style.display=on?'block':'none'; if(!on) continue;
    for(const w of e.ws){{ const dt=t-w.t; const s=w.el.style;
      if(dt<0){{ s.opacity=0; continue; }}
      if(w.st==='imp'){{ const x=Math.min(dt/0.28,1); const sc=x<1?0.55+0.45*back(x):1; s.opacity=Math.min(dt/0.06,1); s.transform='scale('+sc+')'; s.filter='blur('+(1-Math.min(dt/0.12,1))*14+'px)'; }}
      else if(w.st==='serif'){{ const x=Math.min(dt/0.20,1); s.opacity=Math.min(dt/0.08,1); s.transform='scale('+(1.35-0.35*eo(x))+')'; s.filter='blur('+(1-eo(x))*16+'px)'; }}
      else if(w.st==='preta'){{ const x=Math.min(dt/0.18,1); s.opacity=x; s.transform='translateY(-50%) scale('+(1.08-0.08*eo(x))+')'; s.filter='blur('+(1-x)*10+'px)'; }}
      else {{ const x=Math.min(dt/0.14,1); s.opacity=x; s.transform='scale('+(0.86+0.14*eo(x))+')'; s.filter='blur('+(1-eo(x))*9+'px)'; }}
    }} }}
  let fo=0; for(const f of FL){{ const dt=t-f; if(dt>=-0.08 && dt<0.42){{ const x=(dt+0.08)/0.5; fo=Math.max(fo, x<0.3? x/0.3*0.82 : 0.82*(1-(x-0.3)/0.7)); }} }}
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
for(let k=0;k<{NF};k++){{await p.evaluate(t=>window.render(t),k/30);const buf=await p.screenshot({{omitBackground:true,type:'png'}});
const n=Buffer.alloc(4);n.writeUInt32BE(buf.length);process.stdout.write(n);process.stdout.write(buf);}}
await b.close();}})();"""
open(D + 'cap.js', 'w').write(js)
node = subprocess.Popen(['node', D + 'cap.js'], stdout=subprocess.PIPE)
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-i', D + 'base.mp4', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'png', '-i', '-',
                       '-filter_complex', f'[0:v]tpad=stop_mode=add:stop_duration={SIG + 0.2}:color=black[b];[b][1:v]overlay=0:0:format=auto,format=yuv420p[v]',
                       '-map', '[v]', '-t', f'{TOT:.3f}', '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', D + 'video.mp4'], stdin=subprocess.PIPE)
k = 0
while True:
    h = node.stdout.read(4)
    if len(h) < 4: break
    n = int.from_bytes(h, 'big'); ff.stdin.write(node.stdout.read(n)); k += 1
ff.stdin.close(); ff.wait(); node.wait()
print('ok quadros', k, 'dur', round(TOT, 2))
