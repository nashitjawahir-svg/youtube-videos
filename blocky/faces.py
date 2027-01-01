"""Draws the cast's faces -> faces/<name>.png (1024, transparent). Simple, readable eyes, brows and mouths."""
from PIL import Image,ImageDraw,ImageFilter
import os
os.makedirs('faces',exist_ok=True);K=(22,20,28,255);W=(255,255,255,255)
def face(n,eye='dot',brow=(0,0),mouth='smile',look=(0,0),blush=0,frk=0,col=K,lash=0,big=1):
    S=Image.new('RGBA',(2048,2048),(0,0,0,0));d=ImageDraw.Draw(S);c=lambda x,y,rx,ry,f:d.ellipse((x-rx,y-ry,x+rx,y+ry),fill=f)
    for s in(-1,1):
        x=1024+s*330;y=900
        if eye=='dot':c(x,y,92*big,140*big,K);c(x+28+look[0]*.4,y-52,34,40,W)
        if eye=='wide':c(x,y,175,195,K);c(x,y,150,170,W);c(x+look[0],y+look[1],52,58,K);c(x+look[0]+16,y+look[1]-20,16,18,W)
        if eye=='half':c(x,y,120,130,K);d.rectangle((x-140,y-150,x+140,y-20),fill=(0,0,0,0));d.rounded_rectangle((x-145,y-42,x+145,y-8),17,fill=K);c(x+30,y+40,24,24,W)
        if eye=='closed':d.arc((x-125,y-110,x+125,y+90),15,165,fill=K,width=38)
        if eye=='tiny':c(x,y,150,150,(245,240,225,255));c(x,y,22,24,K)
        if lash:
            for a in(0,1):d.line((x+s*85,y-90+a*55,x+s*165,y-140+a*60),fill=K,width=26)
        if brow is not None:
            i,o=brow;d.line((x-s*130,y-205-i,x+s*150,y-205-o),fill=col,width=62);[c(x+q,y-205-h,31,31,col) for q,h in((-s*130,i),(s*150,o))]
        if blush:c(x+s*130,y+230,105,62,(255,120,110,120))
        if frk:[c(x+s*60+q,y+215+r,15,15,(150,80,50,200)) for q,r in((-50,0),(0,28),(50,-4))]
    y=1380
    if mouth=='smile':d.arc((1024-190,y-170,1024+190,y+70),20,160,fill=K,width=40)
    if mouth=='side':d.line([(890,y+14),(1040,y+20),(1130,y-8),(1180,y-52)],fill=K,width=40,joint='curve')
    if mouth=='grin':d.chord((1024-260,y-250,1024+260,y+130),0,180,fill=K);d.chord((1024-225,y-215,1024+225,y-5),0,180,fill=W);d.rectangle((1024-262,y-62,1024+262,y-58),fill=K)
    if mouth=='flat':d.rounded_rectangle((900,y-16,1148,y+22),18,fill=K)
    if mouth in('o1','o2'):
        h=70 if mouth=='o1' else 135;w=130 if mouth=='o1' else 155;d.rounded_rectangle((1024-w,y-h,1024+w,y+h),h*.9,fill=K);d.chord((1024-w*.66,y+h*.15,1024+w*.66,y+h*1.5),180,360,fill=(214,84,84,255)) if h>100 else None
    if mouth=='wob':
        p=[(840+i*46,y+(26 if i%2 else -14)) for i in range(9)];d.line(p,fill=K,width=38,joint='curve')
    if mouth=='long':
        M=Image.new('L',S.size,0);q=ImageDraw.Draw(M);q.chord((1024-420,y-520,1024+420,y+150),0,180,fill=255);q.ellipse((1024-430,y-420,1024+430,y-30),fill=0)
        T=Image.new('RGBA',S.size,(240,234,216,255));t=ImageDraw.Draw(T)
        for i in range(-8,9):t.line((1024+i*56,y-300,1024+i*50,y+200),fill=K,width=13)
        t.arc((1024-420,y-470,1024+420,y+62),0,180,fill=K,width=13);S.paste(Image.new('RGBA',S.size,K),(0,0),M.filter(ImageFilter.MaxFilter(41)));S.paste(T,(0,0),M);d=ImageDraw.Draw(S)
    S.resize((1024,1024),Image.LANCZOS).save(f'faces/{n}.png')
face('milo','wide',(70,10),'side',look=(40,0),col=(30,24,30,255))
face('jaz','dot',(20,70),'grin',col=(60,30,20,255))
face('pip','dot',None,'flat',blush=1,frk=1,lash=1,big=1.15)
face('mum','closed',(10,0),'smile',blush=1,lash=1,col=(70,40,30,255))
face('crumb','tiny',None,'long')
face('milogrin','wide',(40,70),'grin',look=(-10,10),col=(30,24,30,255))
face('thing','tiny',None,'none')
# talking and blinking versions for animation: <who>_<r|a|b|k> (rest, half open, open, blink)
for w,eye,brow,o in(('milo','wide',(70,10),dict(look=(10,0),col=(30,24,30,255))),('pip','dot',None,dict(blush=1,frk=1,lash=1,big=1.15)),('mum','dot',(20,0),dict(blush=1,lash=1,col=(70,40,30,255)))):
    rest=dict(milo='side',pip='flat',mum='smile')[w]
    for k,e,m in(('r',eye,rest),('a',eye,'o1'),('b',eye,'o2'),('k','closed',rest)):face(f'{w}_{k}',e,brow,m,**o)
face('milo_s','wide',(35,15),'flat',look=(60,-55),col=(30,24,30,255))
