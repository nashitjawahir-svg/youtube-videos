import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as N
D='/tmp/claude-0/s/919141991373/scratchpad/'
X0,Y0,CW,CH=11,5,851,478;W,H=1920,1080
im=Image.open(D+'sh0.png').convert('RGB').crop((X0,Y0,X0+CW,Y0+CH)).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2,90,2))
sx,sy=W/CW,H/CH
pt=lambda p:[((u/4-X0)*sx,(110+v/4-Y0)*sy) for u,v in p]
SS=3
def poly(*ps,blur=1.0):
    m=Image.new('L',(W*SS,H*SS),0);d=ImageDraw.Draw(m)
    for p in ps:d.polygon([(x*SS,y*SS) for x,y in pt(p)],fill=255)
    return np.asarray(m.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur)),float)/255
def curve(p,n=14):
    p=np.array(p,float);o=[]
    for i in range(len(p)):
        a,b,c,d=p[i-1],p[i],p[(i+1)%len(p)],p[(i+2)%len(p)]
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return [tuple(q) for q in o]
A=np.asarray(im,float)
r,g,b=A[...,0],A[...,1],A[...,2]
def open_curve(p,n=16):
    q=[p[0]]+list(p)+[p[-1]];o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=[np.array(v,float) for v in q[i-1:i+3]]
        for t in np.linspace(0,1,n,endpoint=False):o.append(tuple(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3)))
    return o+[p[-1]]
earL=open_curve([(425,535),(395,512),(360,506),(328,530),(322,572),(338,612),(372,640),(405,644),(436,636)])
jaw=open_curve([(436,636),(470,676),(540,712),(620,733),(690,737),(770,718),(840,682),(888,632),(908,575),(912,545)])
earR=open_curve([(912,548),(938,542),(958,510),(966,462),(958,420),(938,404),(914,412)])
top=[(900,340),(850,280),(790,262),(700,330),(600,340),(520,360),(440,400),(405,470),(405,535)]
neck=[(668,725),(700,752),(752,782),(780,742),(790,705)]
shape=poly(earL+jaw+earR+top,neck,blur=.8)
face=poly([(470,640),(430,560),(450,480),(560,430),(700,415),(820,345),(870,400),(895,520),(890,600),(840,670),(740,715),(640,715)],blur=2)
hair=(r>b+14)&(r<150)&(r>48)&(g<112)
ok=N.binary_opening(hair,structure=N.generate_binary_structure(2,1),iterations=6);hair=hair&N.binary_dilation(ok,iterations=3);hair=N.gaussian_filter(hair.astype(float),1.2)*(1-face)
lim=poly([(395,250),(900,250),(925,470),(820,420),(560,470),(440,500),(418,560),(395,560)],blur=1)
M=(shape*(1-np.clip(hair*1.6,0,1)*lim))[...,None]
out=A*(1-M)+np.array([5,5,10.])*M
m=M[...,0]>.5
def glow(mask,col,sig,k):
    global out
    g=np.clip(N.gaussian_filter(mask,sig)*k,0,1)[...,None]*np.array(col)/255
    out=255*(1-(1-out/255)*(1-g))
def stroke(ps,w):
    I=Image.new('L',(W*SS,H*SS),0);d=ImageDraw.Draw(I)
    for p in ps:
        q=[(x*SS,y*SS) for x,y in pt(p)];d.line(q,fill=255,width=int(w*SS),joint='curve')
        for x,y in (q[0],q[-1]):d.ellipse([x-w*SS/2,y-w*SS/2,x+w*SS/2,y+w*SS/2],fill=255)
    return np.asarray(I.resize((W,H),Image.LANCZOS),float)/255
hull=earL+jaw+earR
blk=stroke([hull,neck],9);out=out*(1-blk[...,None])+np.array([5,5,10.])*blk[...,None]
inn=[(u+(640-u)*.022,v+(560-v)*.022) for u,v in hull]
line=np.clip(stroke([inn],4.2)+stroke([open_curve([(402,560),(378,545),(356,556),(362,582),(384,598)]),open_curve([(925,448),(944,440),(945,472),(930,502)])],3),0,1)
glow(line,[40,255,90],20,1.5);glow(line,[40,255,90],7,1.5)
out=out*(1-line[...,None])+np.array([120,255,145.])*line[...,None]
# eyes: narrowed blades, no pupils
eL=open_curve([(450,462),(520,480),(600,498),(668,506)])+open_curve([(668,506),(640,546),(584,570),(524,560),(480,522),(450,462)]);eR=open_curve([(706,484),(760,452),(820,412),(876,366)])+open_curve([(876,366),(876,430),(850,486),(802,516),(752,514),(706,484)])
E=poly(eL,eR,blur=.8);glow(E,[30,255,80],26,1.5);glow(E,[60,255,110],10,1.0)
yy=np.mgrid[0:H,0:W][0];out=out*(1-E[...,None])+np.array([64,255,92.])*E[...,None]
ec=N.distance_transform_edt(E>.5);hot=(np.clip((ec-5)/9,0,1)*E)[...,None];out=out*(1-hot)+np.array([205,255,190.])*hot
# grin: blade shape, white
mo=open_curve([(524,584),(560,604),(620,608),(700,594),(770,566),(834,528)])+open_curve([(834,528),(822,582),(780,636),(710,668),(640,672),(580,646),(546,614),(524,584)]);G=poly(mo,blur=.8)
glow(G,[150,255,180],14,.8);out=out*(1-G[...,None])+np.array([250,255,250.])*G[...,None]
Image.fromarray(np.clip(out,0,255).astype('uint8')).save(D+'sh2.png')
Image.fromarray(np.clip(out,0,255).astype('uint8')).crop((0,150,800,900)).save(D+'sh3.png')
