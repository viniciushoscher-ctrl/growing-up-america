from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
src=Image.open('/tmp/tv2/65.jpg').convert('RGB')
W,H=1280,720
s=src.resize((1280,720)) if src.size!=(1280,720) else src
ruth=s.crop((0,0,630,720))
# background: warm blurred kitchen from ruth's own bg, stretched
bg=s.crop((0,0,630,720)).resize((W,H)).filter(ImageFilter.GaussianBlur(40))
bg=ImageEnhance.Brightness(bg).enhance(0.9)
warm=Image.new('RGB',(W,H),(150,95,55)); bg=Image.blend(bg,warm,0.35)
# Ruth bigger, slightly left of center like the original close-up
k=1.25; r=ruth.resize((int(630*k),int(720*k)),Image.LANCZOS)
r=r.crop((0,40,r.width,40+H))
mask=Image.new('L',r.size,255); md=ImageDraw.Draw(mask)
for x in range(120): md.line([(r.width-120+x,0),(r.width-120+x,H)],fill=int(255*(1-x/120)))
bg.paste(r,(-40,0),mask)
d=ImageDraw.Draw(bg)
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',118)
gold=(232,170,40)
for i,t in enumerate(['Depression','Breakfast']):
    bb=d.textbbox((0,0),t,font=F); w=bb[2]-bb[0]
    x=W-w-40; y=40+i*135
    sh=Image.new('L',(W,H)); ImageDraw.Draw(sh).text((x+6,y+8),t,font=F,fill=200)
    bg.paste((40,20,5),(0,0),sh.filter(ImageFilter.GaussianBlur(6)))
    d.text((x,y),t,font=F,fill=gold,stroke_width=3,stroke_fill=(120,70,10))
bg.save('parasita01-depression-breakfast.jpg',quality=92)
