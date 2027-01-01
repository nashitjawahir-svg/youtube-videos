"""Captions + sound -> out/snip/clip.mp4 (1080x1920)"""
import json,subprocess,glob,re
from PIL import Image,ImageDraw,ImageFont
J=json.load(open('out/snip/t.json'));N=int(J['end']*24);F=ImageFont.truetype('poppins-800.ttf',86)
COL=dict(hero='#ffffff',mum='#a8f0b4',girl='#ffd84a');G=[];g=[]
for w in J['words']:
    if g and (g[-1][3]!=w[3] or len(g)==3 or sum(len(q[0]) for q in g)+len(w[0])>15 or g[-1][0][-1] in '.?!'):G.append(g);g=[]
    g.append(w)
G.append(g)
p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -i out/snip/audio.wav -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -vf eq=contrast=1.1:gamma=.86:saturation=1.28,scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart out/snip/clip.mp4'.split(),stdin=subprocess.PIPE)
for f in range(N):
    t=f/24+.02;I=Image.open(f'out/snip/f/{f:04d}.png').convert('RGB').resize((1080,1920),Image.LANCZOS);d=ImageDraw.Draw(I)
    for k,g in enumerate(G):
        e=min(g[-1][2]+.25,G[k+1][0][1] if k+1<len(G) else 99)
        if g[0][1]<=t<e:
            T=[w[0].upper().rstrip('.,') for w in g];sp=24;W=[d.textlength(x,font=F) for x in T];x=540-(sum(W)+sp*(len(T)-1))/2;y=1400
            for q,w,c in zip(T,W,g):on=c[1]<=t<c[2];d.text((x,y-(8 if on else 0)),q,font=F,fill=COL[c[3]] if c[3]!='hero' or not on else '#ffe14a',stroke_width=10,stroke_fill='#14121c');x+=w+sp
    p.stdin.write(I.tobytes())
p.stdin.close();print(p.wait(),N)
