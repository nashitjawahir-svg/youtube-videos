import json,re,subprocess,textwrap
from PIL import Image,ImageDraw,ImageFont
from full import L,W
H='/home/user/youtube-videos/';F=lambda n:ImageFont.truetype(H+'blocky/poppins-800.ttf',n);f1,f2,f3,f4,f5=F(26),F(110),F(50),F(40),F(34)
J=json.load(open(W+'times.json'));sec={};n=0;cur=''
for l in open(H+'longform/scripts/zero.md'):
    if l.startswith('## '):cur=l[3:].strip()
    elif re.match(r'\*\*[A-Z ]+:\*\* ',l):sec[n]=cur;n+=1
COL=dict(YOU='#5ee6ff',DAD='#ffb13d',BEE='#ff7ac8',OLLIE='#7dea7a',GRAN='#d6a8ff');num={'JUDGE':'3,000','TEACHER':'2,140','OLLIE':'212','DENTIST':'9,870','GRAN':'5,300','REFEREE':'1,960','HOST':'8,400','WOMAN':'1,210','SINGING MAN':'640','ASTRONAUT':'310','PRIME MINISTER':'19,000','CUSTOMER':'1,105','CHEESE MAN':'902'}
def dad(i):return '40,310' if i<52 else '40,311' if i<58 else '41,000' if i<97 else '41,203' if i<99 else '41,204' if i<122 else '41,207' if i<161 else '41,212' if i<171 else '6' if i<191 else '7'
E=[]
for i,s,e in J['lines']:E.append((s,i,''))
for p,i,k in J['fx']:
    if k==57330:E.append((p,i,'DING!'))
    elif i==155:E.append((p,i,'AWWWW!'))
    elif i==170:E.append((p,i,'DING DING DING!'))
E.sort();o=[]
for k,(s,i,d) in enumerate(E):
    who,t=L[i];c=COL.get(who,'#ff8f6b');x='41,206' if who=='YOU' and i>171 else '0' if who=='YOU' else dad(i) if who=='DAD' else ('5' if i>226 else '4') if who=='BEE' else num[who]
    if i<20:x='?' if who in('YOU','JUDGE','TEACHER') else x
    im=Image.new('RGB',(1280,720),'#1b1440');D=ImageDraw.Draw(im);D.text((30,36),sec[i],font=f1,fill='#9d92d6',anchor='lm');D.ellipse((530,90,750,310),fill='#2a2063',outline=c,width=8);D.text((640,200),x,font=f2 if len(x)<2 else f3,fill=c,anchor='mm');D.text((640,360),who,font=f4,fill=c,anchor='mm')
    for j,l in enumerate(textwrap.wrap(t,54)[:7]):D.text((640,420+j*42),l,font=f5,fill='white',anchor='mm')
    if d:w=D.textlength(d,font=f3)/2+28;q=1230-w;D.rounded_rectangle((q-w,140,q+w,240),24,fill='#ffd23f');D.text((q,190),d,font=f3,fill='#1b1440',anchor='mm')
    f=f'{W}p/{k:03d}.jpg';im.save(f,quality=90);a=0 if k==0 else s;b=E[k+1][0] if k+1<len(E) else J['length'];o.append(f"file '{f}'\nduration {max(.04,b-a):.3f}\n")
open(W+'p.txt','w').write(''.join(o)+f"file '{f}'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+'p.txt','-i',W+'master.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=20','-r','10','-c:v','libx264','-preset','veryfast','-tune','stillimage','-crf','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-t',str(J['length']),'-movflags','+faststart',H+'longform/voices/zero-full.mp4'],check=True)
