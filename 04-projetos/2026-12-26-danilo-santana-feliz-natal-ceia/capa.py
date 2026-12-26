from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F='/home/user/editor-/05-biblioteca/fontes/'
fr=Image.open('fr.png').convert('RGB'); W,H=fr.size
# zoom 1.35x no pastor (centro x~620/1080 no quadro, cabeça ~y 470)
z=1.35; cw,ch=int(W/z),int(H/z); cx=470; x0=max(0,min(W-cw,cx-cw//2)); y0=170
bg=fr.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.LANCZOS)
bg=ImageEnhance.Contrast(bg).enhance(1.06); bg=ImageEnhance.Color(bg).enhance(1.06).convert('RGBA')
g=Image.new('L',(1,H))
for y in range(H): g.putpixel((0,y), int(240*max(0,(y-1050)/(H-1050))**1.1) if y>1050 else int(60*max(0,(240-y)/240)))
bg.alpha_composite(Image.merge('RGBA',[Image.new('L',(W,H),0)]*3+[g.resize((W,H))]))
im=Image.open('/tmp/work/dz/dl/b1.jpg').convert('RGB'); cwid=290; im=im.resize((cwid,int(im.size[1]*cwid/im.size[0])),Image.LANCZOS); B=12
c=Image.new('RGBA',(im.size[0]+2*B,im.size[1]+2*B),(255,255,255,255)); c.paste(im,(B,B))
m=Image.new('L',c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.size[0]-1,c.size[1]-1),radius=30,fill=255); c.putalpha(m)
c=c.rotate(4,resample=Image.BICUBIC,expand=True)
sh=Image.new('RGBA',(c.size[0]+80,c.size[1]+80),(0,0,0,0)); sh.paste((0,0,0,170),(40,55),c.getchannel('A')); sh=sh.filter(ImageFilter.GaussianBlur(20))
x,y=W-c.size[0]-26,64; bg.alpha_composite(sh,(x-40,y-40)); bg.alpha_composite(c,(x,y))
d=ImageDraw.Draw(bg)
def ct(t,f,y,fill):
    bb=d.textbbox((0,0),t,font=f); d.text(((W-(bb[2]-bb[0]))//2-bb[0],y),t,font=f,fill=fill)
ct('FELIZ NATAL!',ImageFont.truetype(F+'Anton-Regular.ttf',190),1300,(242,212,155))
ct('Eu quero agradecer',ImageFont.truetype(F+'InstrumentSerif-Italic.ttf',96),1505,(255,255,255)); ct('a Deus por você',ImageFont.truetype(F+'InstrumentSerif-Italic.ttf',96),1600,(255,255,255))
ct('NATAL COM JESUS',ImageFont.truetype(F+'PlusJakartaSans-700.ttf',46),1735,(255,255,255))
ct('@danilo.santana.1min.de.gloria',ImageFont.truetype(F+'PlusJakartaSans-700.ttf',34),1835,(230,230,230))
bg.convert('RGB').save('capa.png')
