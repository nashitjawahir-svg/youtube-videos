# thumbnail words: python thumb.py in.jpg out.jpg "LINE ONE" "LINE TWO"
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
i,o,*L=sys.argv[1:];im=Image.open(i).convert('RGB').resize((1920,1080));im=ImageEnhance.Color(im).enhance(1.18);im=ImageEnhance.Contrast(im).enhance(1.05)
F=lambda n:ImageFont.truetype('/home/user/youtube-videos/blocky/poppins-800.ttf',n)
la=Image.new('RGBA',(1920,1080));d=ImageDraw.Draw(la);y=50
for k,(t,s,c) in enumerate(zip(L,(270,112),('#ffffff','#ffe14a'))):
    while d.textlength(t,font=F(s))>725:s-=4
    d.text((60,y),t,font=F(s),fill=c,stroke_width=s//9,stroke_fill='#160a24');y+=int(s*1.06)
la=la.rotate(3,center=(60,200),resample=Image.BICUBIC);sh=Image.new('RGBA',la.size,(20,5,30,255));sh.putalpha(la.getchannel('A').filter(ImageFilter.GaussianBlur(14)));im.paste(sh,(8,16),sh);im.paste(la,(0,0),la);im.resize((1280,720),Image.LANCZOS).save(o,quality=93)
