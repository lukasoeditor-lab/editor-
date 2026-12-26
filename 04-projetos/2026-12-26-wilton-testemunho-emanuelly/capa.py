from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F='/home/user/editor-/05-biblioteca/fontes/'
bg=Image.open('fr.png').convert('RGB'); bg=ImageEnhance.Contrast(bg).enhance(1.08); bg=ImageEnhance.Color(bg).enhance(1.05)
W,H=bg.size; bg=bg.convert('RGBA')
g=Image.new('L',(1,H)); 
for y in range(H): g.putpixel((0,y), int(235*max(0,(y-1050)/(H-1050))**1.1) if y>1050 else int(70*max(0,(260-y)/260)))
bg.alpha_composite(Image.merge('RGBA',[Image.new('L',(W,H),0)]*3+[g.resize((W,H))]))
# card da recém-nascida
im=Image.open('/tmp/work/em/dl/f11.jpg').convert('RGB'); w,h=im.size; im=im.crop((0,0,w,int(h*0.895)))
cw=360; ch=int(im.size[1]*cw/im.size[0]); im=im.resize((cw,ch),Image.LANCZOS); B=12
c=Image.new('RGBA',(cw+2*B,ch+2*B),(255,255,255,255)); c.paste(im,(B,B))
m=Image.new('L',c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.size[0]-1,c.size[1]-1),radius=30,fill=255); c.putalpha(m)
c=c.rotate(4,resample=Image.BICUBIC,expand=True)
sh=Image.new('RGBA',(c.size[0]+80,c.size[1]+80),(0,0,0,0)); sh.paste((0,0,0,170),(40,55),c.getchannel('A')); sh=sh.filter(ImageFilter.GaussianBlur(20))
x,y=W-c.size[0]-40,150; bg.alpha_composite(sh,(x-40,y-40)); bg.alpha_composite(c,(x,y))
d=ImageDraw.Draw(bg)
def ctext(t,f,y,fill,sp=0):
    bb=d.textbbox((0,0),t,font=f); d.text(((W-(bb[2]-bb[0]))//2-bb[0],y),t,font=f,fill=fill)
f1=ImageFont.truetype(F+'Anton-Regular.ttf',150); f2=ImageFont.truetype(F+'InstrumentSerif-Italic.ttf',150)
f3=ImageFont.truetype(F+'PlusJakartaSans-700.ttf',48); f4=ImageFont.truetype(F+'PlusJakartaSans-700.ttf',36)
ctext('MEU PEQUENO',f1,1290,(255,255,255))
ctext('milagre',f2,1450,(242,212,155))
ctext('O TESTEMUNHO DA EMANUELLY',f3,1660,(255,255,255))
ctext('@prwiltonsantos',f4,1830,(230,230,230))
bg.convert('RGB').save('capa.png')
