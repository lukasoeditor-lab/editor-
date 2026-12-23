import numpy as np, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; F='/home/user/editor-/05-biblioteca/fontes/'
random.seed(7); np.random.seed(7)
# fundo: preto-azulado com brilho quente
y,x=np.mgrid[0:H,0:W]
base=np.zeros((H,W,3),np.float32); base[...,0]=8; base[...,1]=10; base[...,2]=22
def glow(cx,cy,r,col,a):
    d=np.exp(-(((x-cx)**2+(y-cy)**2)/(2*r*r)))[...,None]; return d*np.array(col,np.float32)*a
base+=glow(620,1250,520,(255,120,30),0.55)+glow(250,300,420,(40,70,170),0.35)+glow(900,1750,380,(255,90,20),0.35)
bg=Image.fromarray(np.clip(base,0,255).astype(np.uint8))
# brasas
emb=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(emb)
for _ in range(900):
    px,py=random.uniform(0,W),random.uniform(0,H); r=random.choice([1,1,1.5,2,2,3,4]); a=random.randint(80,255)
    c=random.choice([(255,170,60),(255,120,30),(255,210,120)]); d.ellipse([px-r,py-r,px+r,py+r],fill=c+(a,))
emb_b=emb.filter(ImageFilter.GaussianBlur(3)); bg=Image.alpha_composite(bg.convert('RGBA'),emb_b); bg=Image.alpha_composite(bg,emb)
# pregador
p=Image.open('/tmp/work/er3/wb/capa/f2_cut.png').convert('RGBA'); p=p.crop(p.getbbox()); pad=80; q=Image.new('RGBA',(p.width+2*pad,p.height+pad),(0,0,0,0)); q.paste(p,(pad,pad)); p=q
s=1170/p.height; p=p.resize((int(p.width*s),1170),Image.LANCZOS)
px,py=W//2-p.width//2-40, H-p.height
a=p.split()[3]
rim=Image.new('RGBA',p.size,(255,140,40,0)); rim.putalpha(a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*0.75)))
bg.alpha_composite(rim,(px,py)); bg.alpha_composite(p,(px,py))
# escurece base para leitura e transição
g=Image.new('RGBA',(W,H)); gd=ImageDraw.Draw(g)
for i in range(420): gd.line([(0,H-420+i),(W,H-420+i)],fill=(5,6,14,int(200*(i/420)**1.6)))
for i in range(700): gd.line([(0,i),(W,i)],fill=(5,6,14,int(150*(1-i/700))))
bg=Image.alpha_composite(bg,g)
# texto
d=ImageDraw.Draw(bg)
def fit(txt,font,maxw,start):
    s=start
    while ImageFont.truetype(F+font,s).getlength(txt)>maxw: s-=2
    return ImageFont.truetype(F+font,s)
def sh(xy,t,f,fill,anchor='mt'):
    for o in [(0,6)]: d.text((xy[0]+o[0],xy[1]+o[1]),t,font=f,fill=(0,0,0,170),anchor=anchor)
    d.text(xy,t,font=f,fill=fill,anchor=anchor)
f1=fit('A BRASA','Anton-Regular.ttf',820,230); sh((W//2,95),'A BRASA',f1,'white')
f2=ImageFont.truetype(F+'InstrumentSerif-Italic.ttf',120); sh((W//2,95+f1.size*1.13),'tinha',f2,(255,214,150))
y3=95+f1.size*1.13+138
f3=fit('ENDEREÇO CERTO!','Anton-Regular.ttf',980,200)
# texto com degradê quente
tl=Image.new('L',(W,H),0); ImageDraw.Draw(tl).text((W//2,y3),'ENDEREÇO CERTO!',font=f3,fill=255,anchor='mt')
grad=Image.new('RGBA',(W,H)); gg=ImageDraw.Draw(grad)
for i in range(int(f3.size*1.3)): 
    t=i/(f3.size*1.3); gg.line([(0,y3+i),(W,y3+i)],fill=(255,int(215-90*t),int(110-90*t),255))
shadow=Image.new('RGBA',(W,H),(0,0,0,0)); shadow.putalpha(tl.filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.8)))
bg=Image.alpha_composite(bg,shadow.transform((W,H),Image.AFFINE,(1,0,0,0,1,-6)))
gl=Image.new('RGBA',(W,H),(255,130,40,0)); gl.putalpha(tl.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*0.55)))
bg=Image.alpha_composite(bg,gl); grad.putalpha(tl); bg=Image.alpha_composite(bg,grad)
d=ImageDraw.Draw(bg)
fn=ImageFont.truetype(F+'PlusJakartaSans-800.ttf',40); sh((W//2,H-150),'PR. WILTON SANTOS',fn,'white')
fa=ImageFont.truetype(F+'PlusJakartaSans-700.ttf',30); sh((W//2,H-98),'@prwiltonsantos',fa,(220,225,240))
bg.convert('RGB').save('/home/user/editor-/outputs/capa-wilton-brasa-endereco-certo-v2.jpg',quality=94)
