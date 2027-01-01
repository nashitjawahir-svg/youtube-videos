"""Pictures + timeline -> moving film. comp.py <part 0-5> [only-shot-prefix] -> build/p<part>.mp4. Depth map drives a real camera move; torch, flicker, grain and edits are done here."""
import sys,json,os,subprocess,math,glob
import numpy as np,cv2
cv2.setNumThreads(1);B=os.path.dirname(os.path.abspath(__file__))+'/';I=B+'img/'+('draft/' if os.environ.get('Q')=='draft' else '');W,H,FPS=1920,1080,24
K=dict(
# img: picture or [(picture, from second / fraction of shot)]; mv=(x,y,zoom) camera move over the shot; hh=handheld; t=torch (x0,y0,x1,y1,size); fl=flicker; g=gain; cut list times <0 count from the end
o1=dict(img='o1',mv=(.25,0,.05),hh=.3),o2=dict(img='o1',mv=(.1,0,.10),hh=.3,z=1.06),o3=dict(img='black'),o4=dict(img='o4',mv=(0,0,.10),hh=.3),
a1=dict(seq='loop',cam=1),a2=dict(seq='pass',sp=(0,.62),cam=1),a3=dict(g=1.8,img='a6',mv=(.3,0,.05),hh=.5),a4=dict(seq='pass',sp=(.55,1),cam=1,then='loop'),a5=dict(img='a5',mv=(0,0,.22),hh=.9,cam=1),a6=dict(g=1.8,img='a6',mv=(-.35,0,.09),hh=.5),a7=dict(seq='loop',cam=1),
a8=dict(seq='brake',sp=(0,1),end=1,cam=1),a9=dict(g=1.4,img=[('a9',0),('a9b',.5)],mv=(.08,0,.05),hh=.5),a10=dict(img='a9',mv=(0,0,.03),hh=.35,cam=1),a11=dict(img=[('a9',0),('black',.55)],mv=(0,0,.02),hh=.3,cam=1),a12=dict(img='a12',mv=(0,0,.03),hh=.35,cam=1,on=1),a13=dict(seq='loop',rate=1.9,cam=1),
a14=dict(g=1.5,img='a14',mv=(.35,0,.06),hh=.4),a15=dict(img='k_empty',mv=(0,0,0),hh=.5,cam=2,clock='01:29:04'),a16=dict(img=[('k_empty',0),('noise',-1.8),('black',-.35)],hh=.5,cam=2,clock='01:41:17'),a17=dict(img=[('noise',0),('k_man',.45)],mv=(0,0,.14),hh=.5,cam=2,clock='01:41:20'),a18=dict(img='k_after',mv=(0,0,.16),hh=.05,cam=2,clock='02:10:55'),
a19=dict(g=1.5,img='a14',mv=(-.3,0,.12),hh=.4,z=1.15),a20=dict(img=[('a20',0),('k_mum',-2.5)],mv=(0,0,.10),hh=.35,cut=1),
b1=dict(img='b1',mv=(.1,0,.16),hh=.9,t=(.48,.5,.52,.46,.5),g=1.9),b2=dict(img='b2',mv=(.35,0,.12),hh=.9,t=(.4,.55,.62,.6,.6),g=1.5),b3=dict(img='b3',mv=(.3,0,.05),hh=.6,g=1.25),b4=dict(img='b4',mv=(0,0,.14),hh=.9,t=(.2,.6,.8,.55,.55),g=1.6),
b5=dict(img='b5',mv=(.3,0,.08),hh=.8,pulse=1,g=1.15),b6=dict(img=[('b6',0),('b6',-1.15)],mv=(0,0,.13),hh=.7,pulse=1,off=-1.2),b7=dict(img='b7',mv=(-.35,0,.08),hh=1,pulse=1),b8=dict(img=[('b7',0),('b8a',1.9),('b8b',4.2)],mv=(.1,0,.08),hh=1.3,pulse=1),b9=dict(img='b3',mv=(0,0,.02),hh=.4,g=.55),
b10=dict(img='b10',mv=(0,0,.12),hh=.7,t=(.25,.6,.78,.55,.55),g=1.45),b11=dict(img='b11',mv=(.25,0,.07),hh=.5,breathe=(.50,.72,.16)),b12=dict(img='b12',mv=(.1,0,.12),hh=.4),b13=dict(img='b13',mv=(.3,0,.06),hh=.5,g=1.5),b14=dict(img=[('b13',0),('b14',.12),('b14b',1.15)],mv=(0,0,.2),hh=1.7,shake=1.2,g=1.35),
b15=dict(img=[('b15',0),('b15b',1.9)],mv=(0,0,.5),hh=4,t=(.5,.5,.5,.45,.7),g=1.7),b16=dict(img='b16',mv=(0,0,.05),hh=.12,photo=1),b17=dict(img='b16',mv=(0,0,.12),hh=.12,photo=1,z=1.15,c=(.53,.35)),b18=dict(img='b18',mv=(0,0,.12),hh=.12,photo=1),b19=dict(img='b16',mv=(0,0,-.1),hh=.1,photo=1,z=1.9,c=(.55,.30)),
c1=dict(img='c3',mv=(.35,0,.06),hh=.4),c2=dict(img='c2',mv=(-.25,0,.08),hh=.4),c3=dict(img='o1',mv=(0,0,.06),hh=.5),c4=dict(img=[('c3',0),('dark:o1',-1.5)],mv=(.2,0,.04),hh=.5),c5=dict(img=[('dark:o1',0),('c5',-1.1)],mv=(.1,0,.03),hh=.6,on=-1.1),c6=dict(img='c6',mv=(.2,0,.14),hh=.5),c7=dict(img=[('dark:c6',0)],mv=(0,0,.03),hh=.7),c8=dict(img=[('dark:c6',0),('c9',-.9)],mv=(0,0,.03),hh=.8,on=-.9),c9=dict(img='c9',mv=(0,0,.15),hh=.6),
c10=dict(img='dark:c9',hh=.8),c11=dict(img='c12',mv=(-.3,0,.06),hh=.7,on=0),c12=dict(img='c12',mv=(.15,0,.10),hh=.3),c13=dict(img='dark:o1',mv=(0,0,.03),hh=.4),c14=dict(img=[('dark:o1',0),('c14',.1)],mv=(0,0,.06),hh=.4,on=.1),c15=dict(img=[('c14',0),('c15',-1.5)],mv=(0,0,.08),hh=.4),c16=dict(img=[('c16a',0),('c16b',1.1),('c16c',2.2)],mv=(0,0,.10),hh=.8),c17=dict(img='dark:c16c',mv=(0,0,.03),hh=.5),
c18=dict(img='c18',mv=(0,0,.22),hh=5,shake=3),c19=dict(img='black'),c20=dict(img='c20',mv=(0,0,.02),hh=.02,cam=3),c21=dict(img='c21',mv=(-.15,0,.16),hh=.25),
d1=dict(img='d1',mv=(.3,0,.05),hh=.25),d2=dict(img=[('d2',0),('flip:d2',.52)],mv=(.1,0,.10),hh=.2),d3=dict(img='flip:d3',mv=(0,.1,.08),hh=.2),d4=dict(img='flip:d4',mv=(.3,0,.06),hh=.2),d5=dict(img='flip:d5',mv=(0,0,.14),hh=.2),d6=dict(img='flip:d6',mv=(.2,0,.08),hh=.25),d7=dict(img='flip:d7',mv=(0,0,.45),hh=.6),d8=dict(img='flip:d8',mv=(0,0,.6),hh=.8,warp=.5),d9=dict(img='flip:d9',mv=(0,0,.16),hh=.15,warp=.35),d10=dict(img='d10',mv=(.12,0,.06),hh=.2),d11=dict(img=[('d10',0),('d11',.62)],mv=(0,0,.05),hh=.2),d12=dict(img='flip:d12',mv=(.1,0,.04),hh=.15),d13=dict(img=[('d10',0),('d11',.4),('d13',-2.2)],mv=(0,0,.09),hh=.2,warp=.4),
d14=dict(img=[('d10',0),('d14',2.0),('black',-.9)],mv=(0,0,.05),hh=.15),d15=dict(img=[('d15',0),('d15b',.46)],mv=(.08,0,.09),hh=.15,g=1.5),d16=dict(img='flip:d16',mv=(.15,0,.06),hh=.2),d17=dict(img='d11',mv=(0,0,.05),hh=.2),d18=dict(img=[('d18',0),('d17',.33)],mv=(0,0,.13),hh=.12),
e1=dict(img=[('e1d',0)],mv=(.25,0,.07),hh=.5,bolt='e1',bt=(.2,4.4),g=1.9),e2=dict(img=[('e2',0),('e2b',.55)],mv=(0,0,.10),hh=.7,g=1.7),e3=dict(img='e3',mv=(0,0,.12),hh=.7,t=(.5,.4,.5,.55,.6),g=2.1),e4=dict(img='e4',mv=(0,0,.10),hh=.5,g=1.9),e5=dict(img='e5',mv=(.1,0,.10),hh=.6,g=2.1),e6=dict(img='e4',mv=(0,0,.06),hh=.4,g=1.3,z=1.2,bolt='e4',bt=(-1.3,),bg=4),e7=dict(img=[('e2b',0),('e7',.36)],mv=(.05,0,.05),hh=.9,g=1.05),
e8=dict(img=[('e4',0),('e8',.5)],mv=(0,0,.14),hh=.6,g=1.9),e9=dict(img=[('dark:e7',0),('e9',.3),('dark:e9',.75),('e9b',1.5),('dark:e9b',1.95),('e9b',2.1),('dark:e9b',2.3)],hh=.6,mv=(0,0,.03)),e10=dict(img='e10',mv=(.05,0,.06),hh=.5,g=.9),e11=dict(img='e11',mv=(.06,0,.10),hh=.35,g=1.2),e12=dict(img='e12',mv=(.06,0,.09),hh=.4,g=.95),e13=dict(img=[('dark:e12',0),('e13',1.0)],mv=(0,0,.08),hh=.5,buzz=1),e14=dict(img='e13',mv=(0,0,.25),hh=.35),e15=dict(img='e15',mv=(.08,0,.10),hh=.5,g=.9),
e16=dict(img=[('e15',0),('e16',.35)],mv=(0,0,.14),hh=.7),e17=dict(img='e17',mv=(0,0,.14),hh=.3,g=1.4),e18=dict(img='e18',mv=(0,0,.22),hh=5,shake=3),e19=dict(img='black'),e20=dict(img='e20',mv=(0,0,.10),hh=.3,g=1.5),e21=dict(img='e21',mv=(0,0,.17),hh=.25,g=1.3),
)
GR=[ # grade per part: shadow tint, highlight tint, contrast, saturation, grain
((1,1.02,.98),(.97,1.03,.98),1.08,.75,5),((.94,1,1.10),(1.06,1,.90),1.10,.95,8),((.88,1,1.14),(1,1,1),1.12,.8,8),((.95,1.04,.99),(.96,1.03,.97),1.10,.72,5),((1.03,1,.97),(1.05,1.01,.92),.98,1.05,4),((.84,.97,1.2),(.95,1,1.05),1.15,.72,9)]
C={}
def pic(n):
    if n in C:return C[n]
    if n=='black':r=(np.zeros((H//4,W//4,3),np.uint8),np.zeros((H//4,W//4),np.float32))
    elif n.startswith('flip:'):
        a,d=pic(n[5:]);r=(a[:,::-1].copy(),d[:,::-1].copy())
    elif n.startswith('dark:'):
        a,d=pic(n[5:]);r=((np.power(a/255.,1.25)*255*.055*np.array([1.2,1.05,.85])).astype(np.uint8),d)
    else:
        a=cv2.imread(I+n+'.png');assert a is not None,n
        e=cv2.imread(I+n+'_d.png',cv2.IMREAD_UNCHANGED);e=(e if e.ndim==2 else e[...,0]).astype(np.float32);hi=np.percentile(e,97)+1e-6;e=np.clip(e/hi,0,1);e=cv2.dilate(e,np.ones((5,5)));e=cv2.GaussianBlur(e,(0,0),2.2);r=(a,e)
    if len(C)>14:C.pop(next(iter(C)))
    C[n]=r;return r
def sm(u):return u*u*(3-2*u)
def noise(t,s,f=1.):return sum(math.sin(t*f*q+s*p)*a for q,p,a in((1.1,1.7,.5),(2.3,2.9,.3),(4.1,.7,.14),(7.3,3.3,.06)))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);ux=xx/W-.5;uy=yy/H-.5
vig=(1-.95*np.clip(ux**2*1.1+uy**2*1.5,0,1))[...,None].astype(np.float32);rng=np.random.default_rng(1);G=[cv2.resize(rng.normal(size=(H//2+40,W//2+40)).astype(np.float32),(W+80,H+80)) for _ in range(8)]
def view(n,mx,my,z,rot,warp=0,t=0,c=(.5,.5),flat=None):
    a,d=pic(n);h,w=a.shape[:2];dd=cv2.resize(d,(W,H)) if flat is None else np.full((H,W),.25,np.float32);m=1.07;k=1/(m*(z+0*dd));cx,cy=c[0]-.5,c[1]-.5
    near=.35+.9*dd;zz=m*(1+(z-1)*near) if z>=1 else m*z*np.ones_like(dd);cr,sr=math.cos(rot),math.sin(rot);X=ux*cr-uy*sr*.5625;Y=uy*cr+ux*sr/.5625
    px=cx+(X-cx*0)/zz-mx*(dd-.25);py=cy+(Y-cy*0)/zz-my*(dd-.25)
    if c!=(.5,.5):lim=.5-.5/zz;px=px-cx+np.clip(cx,-float(lim.min()),float(lim.min()));py=py-cy+np.clip(cy,-float(lim.min()),float(lim.min()))
    if warp:px=px+warp*.012*np.sin(uy*9+t*1.3);py=py+warp*.012*np.sin(ux*7+t*1.7)
    return cv2.remap(a,((px+.5)*w).astype(np.float32),((py+.5)*h).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
F=cv2.FONT_HERSHEY_DUPLEX
def txt(f,s,x,y,sc,col=(235,235,235),al=0):
    (w,_),_=cv2.getTextSize(s,F,sc,2);x=x-w//2 if al else x;cv2.putText(f,s,(x+2,y+2),F,sc,(0,0,0),4,cv2.LINE_AA);cv2.putText(f,s,(x,y),F,sc,col,2,cv2.LINE_AA)
from PIL import Image,ImageDraw,ImageFont
def cap(s):
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf' if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf') else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',46);m=Image.new('L',(W,110));d=ImageDraw.Draw(m);d.text((W/2,50),s,font=f,fill=255,anchor='mm');a=np.asarray(m,np.float32)/255;return a[...,None],cv2.GaussianBlur(cv2.dilate(a,np.ones((7,7))),(0,0),4)[...,None]
capc={}
def frame(part,sh,t,gi):
    k=K[sh['id']];D=sh['b']-sh['a'];u=min(1,t/D);tt=sh['a']+t;rs=lambda v:(v*D if 0<v<1 and not isinstance(v,int) and v!=.1 and v!=.2 and v!=.12 and v!=.3 and v!=.45 and v!=.75 else v) if v>=0 else D+v
    sd=sum(map(ord,sh['id']));hh=k.get('hh',.3);f=1.5+(.9 if hh>1.5 else 0);mv=k.get('mv',(0,0,.04));s=u
    mx=mv[0]*.10*(s-.5)+hh*.0035*noise(tt,sd,f);my=mv[1]*.1*(s-.5)+hh*.0035*noise(tt,sd+9,f);z=k.get('z',1)*(1+(mv[2]*s if mv[2]>=0 else 0)) if mv[2]>=0 else k['z']*(1+mv[2]*4.5*sm(s)/k['z']*1.0);rot=hh*.0022*noise(tt,sd+4,f)
    q=k.get('shake',0)*math.exp(-t*2.2);mx+=q*.02*math.sin(t*71);my+=q*.02*math.sin(t*57+1);rot+=q*.02*math.sin(t*49);gx=.006*hh*noise(tt,sd+2,f*.8);gy=.006*hh*noise(tt,sd+5,f*.8)
    name=None;t0=0
    if 'seq' in k:
        L=sorted(glob.glob(I+k['seq']+'/*.png'));n=len(L)
        if 'sp' in k:
            a,b=k['sp'];dur=D-(1.9*1 if k['seq']=='brake' else 0);N=(b-a)*(80 if k['seq']=='pass' else 42)/24*1.0
            if k['seq']=='brake':
                st=D-1.9-.15;i=(0 if t<st else min(1,(t-st)/1.75));dr=t<st
            else:
                if 'then' in k:i=a+(b-a)*min(1,t/N);dr=t>N
                else:i=b-(D-t)/(80/24)*1.0;dr=i<0
            if dr:L=sorted(glob.glob(I+'loop/*.png'));n=len(L);j=(t*24/(44/n))%n
            else:j=min(n-1,i*n)
        else:j=(t*24*k.get('rate',1)/(44/n))%n
        p=L[int(j)]
        if p not in C:
            if len(C)>100:C.pop(next(iter(C)))
            C[p]=cv2.imread(p)
        a=C[p];h,w=a.shape[:2];bx=.004*noise(tt*3,1);by=.006*noise(tt*3.3,5)*(1.0);M=np.float32([[W/w*1.04,0,-W*.02+bx*W],[0,H/h*1.04,-H*.02+by*H]]);v=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    else:
        L=k['img'] if isinstance(k['img'],list) else [(k['img'],0)]
        for n,at in L:
            if t>=rs(at)-1e-6:name=n;t0=rs(at)
        if name=='noise':
            v=(np.clip(cv2.resize(np.random.default_rng(gi).normal(70,70,(H//4,W//4)).astype(np.float32),(W,H),interpolation=cv2.INTER_NEAREST),0,255))[...,None].repeat(3,2).astype(np.uint8)
        else:v=view(name,mx+gx*.3,my+gy*.3,z,rot,k.get('warp',0)*u,tt,k.get('c',(.5,.5)),k.get('photo'))
        if k.get('breathe') and name=='b11':
            bx,by,br=k['breathe'];b=.5-.5*math.cos(tt*2*math.pi/2.6);w=np.exp(-((ux+.5-bx)**2/(2*br**2)+(uy+.5-by)**2/(2*(br*.9)**2)));v=cv2.remap(v,xx,(yy+w*26*b).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    if gx and 'seq' not in k and name!='noise':v=cv2.warpAffine(v,np.float32([[1,0,gx*W*.8],[0,1,gy*H*.8]]),(W,H),borderMode=cv2.BORDER_REFLECT_101)
    x=v.astype(np.float32)/255;g=k.get('g',1.7 if k.get('cam')==1 else 1)
    if 'bolt' in k:
        for bt in k['bt']:
            q=t-rs(bt)
            if 0<=q<.75:
                e=max(0,(1 if q<.08 or .16<q<.3 else .25)*math.exp(-max(0,q-.3)*7));y=view(k['bolt'],mx,my,z,rot).astype(np.float32)/255*k.get('bg',2.2);x=x*(1-e)+y*e
    if g!=1:x=1-np.power(np.clip(1-x,0,1),g) if g>1 else x*g
    if 't' in k:
        a=k['t'];cx=a[0]+(a[2]-a[0])*sm(u)+.03*noise(tt,sd,1.3);cy=a[1]+(a[3]-a[1])*sm(u)+.03*noise(tt,sd+3,1.3);r=np.sqrt((ux+.5-cx)**2+((uy+.5-cy)*.5625)**2)/(a[4]*.5);x=x*(.20+.95*np.exp(-r**2.6))[...,None]
    if k.get('pulse'):
        on=(tt%.48)<.3
        if 'off' in k and t>D+k['off']:on=False
        if not on:x=x*np.array([.95,.8,.42],np.float32)
    if 'on' in k:
        q=t-rs(k['on'])
        if 0<=q<.34 and not(q<.05 or .12<q<.17):x=x*.07
    if k.get('buzz') and name=='e13' and (t-t0)%.55<.38:x=np.roll(x,int(3*math.sin(tt*190)),1)
    sh_,hl,co,sa,gr=GR[part];l=x@np.array([.114,.587,.299],np.float32);l=l[...,None];x=l+(x-l)*sa;x=x*(np.array(sh_[::-1],np.float32)*(1-l)+np.array(hl[::-1],np.float32)*l);x=np.clip(x,0,1.3);x=x/(1+.12*x)*1.08;x=np.where(x<.5,.5*np.power(np.maximum(x*2,0),co),1-.5*np.power(np.maximum(2-2*x,0),co))
    if k.get('photo'):
        l=(x@np.array([.114,.587,.299],np.float32))[...,None];x=l*.82+.12;x=x*np.array([.74,.93,1.08],np.float32);pg=cv2.warpAffine(G[1],np.float32([[2.2,0,0],[0,2.2,0]]),(W,H))[...,None];x=x+.018*pg;b=np.clip((np.maximum(np.abs(ux)*1.02,np.abs(uy))-.455)*90,0,1)[...,None] if 'z' not in k and sh['id']=='b16' else 0;x=x*(1-b)+b*np.array([.72,.82,.86],np.float32)
    if k.get('cam')==2:
        l=(x@np.array([.114,.587,.299],np.float32))[...,None];l=np.round(cv2.resize(cv2.resize(l,(640,360),interpolation=cv2.INTER_AREA),(W,H)),3)[...,None]*1.25;x=l*np.array([.92,1.06,.94],np.float32);x=x*(1-.16*((yy%4)<2))[...,None].astype(np.float32);gr=17
    if k.get('cam')==3:
        l=(x@np.array([.114,.587,.299],np.float32))[...,None];x=l.repeat(3,2)*1.1*(1-.12*((yy%4)<2))[...,None].astype(np.float32);gr=13
    if k.get('cam')==1:gr=11
    bl=cv2.resize(cv2.GaussianBlur(cv2.resize(np.maximum(x-.62,0),(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),9),(W,H));x=(x+.5*bl)*vig
    o=gi*37%80;gy_=gi*53%80;x=x*255+G[gi%8][gy_:gy_+H,o:o+W,None]*gr*(.55+.6*(1-np.clip(x,0,1)))
    f_=np.clip(x,0,255).astype(np.uint8).copy()
    if k.get('cam')==1:
        s=5344+tt*1.0+(1320 if sh['id']>'a4' and len(sh['id'])>2 or sh['id'] in('a5','a6','a7','a8','a9') else 0)*.25;txt(f_,'FRONT  %02d:%02d:%02d'%(s//3600,s//60%60,s%60),60,H-60,1.0)
        if int(t*2)%2==0:cv2.circle(f_,(W-80,72),11,(40,40,225),-1,cv2.LINE_AA)
    if k.get('cam')==2:
        a,b,c=map(int,k['clock'].split(':'));s=a*3600+b*60+c+int(t);txt(f_,'CABIN  %02d:%02d:%02d'%(s//3600,s//60%60,s%60),60,H-60,1.0)
    if k.get('cam')==3:txt(f_,'CAM 2   08:57:%02d'%(11+int(t)),60,90,1.0)
    if name=='k_mum':txt(f_,'CABIN  08:31:%02d   LIVE'%(40+int(t)%20),60,H-60,1.0)
    for a,b,s in sh['caps']:
        if a<=t<=b:
            if s not in capc:capc[s]=cap(s)
            m,bg=capc[s];al=min(1,(t-a)/.12,(b-t)/.12);y=H-190;r=f_[y:y+110].astype(np.float32);r=r*(1-.75*bg*al);f_[y:y+110]=(r*(1-m*al)+m*al*np.array([225,238,245])).astype(np.uint8)
    return f_
def main():
    part=int(sys.argv[1]);only=sys.argv[2] if len(sys.argv)>2 else None;d=json.load(open(f'{B}out/{part}.json'));os.makedirs(B+'build',exist_ok=True)
    if only=='stills':  # one frame per picture change, for checking
        for sh in d['shots']:
            D=sh['b']-sh['a']
            for j,f in enumerate((.12,.55,.93)):cv2.imwrite(f'{B}build/c_{part}_{sh["id"]}_{j}.jpg',cv2.resize(frame(part,sh,D*f,int(f*99)),(480,270)))
        return
    a0,a1=(float(sys.argv[2]),float(sys.argv[3])) if only else (0,d['dur']);N0,N1=round(a0*FPS),round(a1*FPS);out=f'{B}build/p{part}_{N0:05d}.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','1',out],stdin=subprocess.PIPE)
    for i in range(N0,N1):
        t=i/FPS;sh=next((s for s in d['shots'] if s['a']<=t<s['b']),d['shots'][-1]);f=frame(part,sh,min(t-sh['a'],sh['b']-sh['a']-1e-3),i)
        e=min(1,t/.7 if part not in(0,) else 1,(d['dur']-t)/.35 if part not in(0,) else 1)
        if e<1:f=(f*max(0,e)).astype(np.uint8)
        p.stdin.write(f.tobytes())
    p.stdin.close();p.wait();print(out)
if __name__=='__main__':main()
