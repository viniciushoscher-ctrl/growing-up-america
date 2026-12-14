import sys,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
T='/home/user/growing-up-america/grandma/thumbs-v2/'
F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
specs=json.load(open(sys.argv[1]))
for s in specs:
    W,H=1280,720
    out=Image.new('RGB',(W,H))
    ruth=Image.open(T+s['ruth']+'.jpg').convert('RGB')
    cut=s.get('cut',660)
    # food panel
    f=Image.open('/tmp/food/'+s['food']+'.jpg').convert('RGB')
    pw=W-cut+20
    sc=max(pw/f.width,H/f.height)*s.get('zoom',1.0)
    f=f.resize((int(f.width*sc),int(f.height*sc)),Image.LANCZOS)
    fx=int((f.width-pw)*s.get('fx',0.5)); fy=int((f.height-H)*s.get('fy',0.5))
    f=f.crop((fx,fy,fx+pw,fy+H))
    if s.get('fit'):
        src=Image.open('/tmp/food/'+s['food']+'.jpg').convert('RGB')
        bg=f.filter(ImageFilter.GaussianBlur(30)); bg=ImageEnhance.Brightness(bg).enhance(0.55)
        k=pw*s.get('fit')/src.width; c=src.resize((int(src.width*k),int(src.height*k)),Image.LANCZOS)
        if c.height>H-250: k2=(H-250)/c.height; c=c.resize((int(c.width*k2),int(c.height*k2)),Image.LANCZOS)
        bg.paste(c,((pw-c.width)//2+10,H-c.height-10)); f=bg
    f=ImageEnhance.Contrast(ImageEnhance.Color(f).enhance(1.25)).enhance(1.12)
    out.paste(f,(cut-20,0))
    # top gradient for text
    g=Image.new('L',(pw,H)); gd=ImageDraw.Draw(g)
    for y in range(330): gd.line([(0,y),(pw,y)],fill=int(170*(1-y/330)))
    out.paste(Image.new('RGB',(pw,H),(0,0,0)),(cut-20,0),g)
    # ruth panel
    r=ruth.crop((0,0,cut,H)); out.paste(r,(0,0))
    d=ImageDraw.Draw(out)
    d.rectangle([cut-6,0,cut+6,H],fill=(235,230,222))
    # text
    lines=s['text']; cols=[(255,255,255),(255,226,0)]
    cx=cut+(W-cut)//2; y=18
    for i,t in enumerate(lines):
        size=150
        while True:
            fo=ImageFont.truetype(F,size); bb=d.textbbox((0,0),t,font=fo,stroke_width=10)
            if bb[2]-bb[0]<=W-cut-50: break
            size-=4
        h=bb[3]-bb[1]
        d.text((cx-(bb[2]-bb[0])//2-bb[0],y-bb[1]),t,font=fo,fill=cols[i%2],stroke_width=10,stroke_fill=(0,0,0))
        y+=h+8
    # mark
    if s['mark']=='x':
        x0,y0,sz=W-200,H-200,160
        for col,wd in [((255,255,255),58),((225,20,20),38)]:
            d.line([(x0,y0),(x0+sz,y0+sz)],fill=col,width=wd); d.line([(x0+sz,y0),(x0,y0+sz)],fill=col,width=wd)
    else:
        pts=[(W-210,H-110),(W-150,H-50),(W-40,H-200)]
        d.line(pts,fill=(255,255,255),width=60,joint='curve'); d.line(pts,fill=(30,200,40),width=40,joint='curve')
    out.save('/tmp/th/'+s['id']+'.jpg',quality=92)
    print(s['id'])
