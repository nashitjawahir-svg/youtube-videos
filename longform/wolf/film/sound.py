# all the sound for the film, made from scratch: voices + effects + backgrounds + music, timed by timeline.json
# /opt/b3d/v/bin/python sound.py out.wav      (voice wavs come from voices/wolf/cut.py)
import json,os,sys,re,subprocess,zlib,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve,lfilter
R=44100;H=os.path.dirname(os.path.abspath(__file__));V=H+'/../../voices/wolf/';SC=os.environ.get('WV','/tmp/claude-0/s/919141991373/scratchpad/wolfv/')
TL=json.load(open(H+'/timeline.json'));N=int((TL['total']+.5)*R);pi=np.pi;g=np.random.default_rng(7)
md=open(H+'/../../scripts/wolf.md').read();WHO=[m[1] for l in md.split('\n') if (m:=re.match(r'^\*\*([A-Z ]+):\*\* (.*)',l.strip()))]
tt=lambda s:np.arange(int(s*R))/R
def bp(x,a,b,o=2):return sosfilt(butter(o,[a/(R/2),min(.98,b/(R/2))],'band',output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f/(R/2),output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f/(R/2),'high',output='sos'),x)
def ed(x,a=.004,r=.05):
    x=x.copy();i,j=min(len(x)//2,int(a*R)),min(len(x)//2,int(r*R));x[:i]*=np.linspace(0,1,i);x[-j:]*=np.linspace(1,0,j);return x
def nm(x,p):return x*p/(np.abs(x).max()+1e-9)
nz=lambda s:g.normal(size=int(s*R))
def cv(s,*p):q=np.linspace(0,1,len(p));return np.interp(np.linspace(0,1,int(s*R)),q,p)
def gl(f):return np.cumsum(f)/R*2*pi
def at(n,*L):
    o=np.zeros(int(n*R))
    for t,x in L:
        i=int(t*R);k=min(len(x),len(o)-i)
        if k>0:o[i:i+k]+=x[:k]
    return o
IR={}
def rev(x,s=1.6,w=.3,tail=True):
    if s not in IR:q=nz(s)*np.exp(-tt(s)*5/s);IR[s]=lp(q,5200)/np.sqrt((q**2).sum())
    y=fftconvolve(x,IR[s]);y[:len(x)]=y[:len(x)]*w+x;y[len(x):]*=w;return ed(y,.0005,.2)
# a made-up throat: buzzing source through mouth shapes
def throat(f,F=((700,90),(1150,110),(2600,160)),noise=.05,rough=0):
    s=len(f)/R;ph=np.cumsum(f)/R;src=2*(ph%1)-1
    if rough:src=src*(1+rough*lp(g.normal(size=len(f)),70)*9)
    src=src+g.normal(size=len(f))*noise;return sum(bp(src,max(40,a-b),a+b,1)*k for (a,b),k in zip(F,(1,.6,.3)))
def howl(s=2.6,b=330,top=620,seed=0):
    vib=1+.012*np.sin(2*pi*5.2*tt(s)+seed)*cv(s,0,0,1,1,1);f=cv(s,b,top*.9,top,top*1.02,top,top*.97,top*.82,b*.9)*vib;p=gl(f)
    x=np.sin(p)+.42*np.sin(2*p)+.2*np.sin(3*p)+.07*np.sin(4*p)+bp(nz(s),500,1600)*.05;return x*cv(s,0,.7,1,1,.95,.8,.45,0)
def pack(s,n,seed=3):
    q=np.random.default_rng(seed);return at(s+3,*[(q.uniform(0,s*.45),howl(q.uniform(1.8,s),q.uniform(240,420),q.uniform(430,760),i)*q.uniform(.4,1)) for i in range(n)])
def thump(f=70,s=.5,d=9,c=.5):return np.sin(gl(f*(1+2.2*np.exp(-tt(s)*38))))*np.exp(-tt(s)*d)+c*bp(nz(s),200,2600)*np.exp(-tt(s)*45)
def hit(k=1):return np.tanh(1.8*(thump(85/k,.5,11,.9)+.8*bp(nz(.5),700,4200)*np.exp(-tt(.5)*34)))
def boom(s=2.4):return np.tanh(1.6*(np.sin(gl(38+60*np.exp(-tt(s)*9)))*np.exp(-tt(s)*2.2)+lp(nz(s),900)*1.2*np.exp(-tt(s)*4.5)+.4*bp(nz(s),800,5000)*np.exp(-tt(s)*18)))
def whoosh(s=.5,lo=300,hi=2600):
    x=nz(s);e=np.sin(pi*np.linspace(0,1,len(x))**.8)**2;a=bp(x,lo,hi*.5,1);b=bp(x,hi*.5,hi*2,1);return (a+b*e)*e
def bell(f,s=1.4,d=4):return sum(a*np.sin(2*pi*f*r*tt(s))*np.exp(-tt(s)*d*k) for r,a,k in((1,1,1),(2.01,.5,1.6),(3.02,.25,2.4),(5.4,.12,4)))
def clicks(s,n,lo,hi,d=60,seed=1):
    q=np.random.default_rng(seed);return at(s,*[(q.uniform(0,s*.8),bp(nz(.12),lo,hi)*np.exp(-tt(.12)*d)*q.uniform(.3,1)) for _ in range(n)])
def ha(n=5,f=190,F=((800,110),(1250,120),(2700,180)),r=.17,d=.96):return at(n*r+.2,*[(i*r,ed(throat(cv(r*.75,f*1.15,f*.9)*d**i,F,.25),.015,.06)*(1-.1*i)) for i in range(n)])
def glass():
    q=np.random.default_rng(5);return at(1.4,(0,hp(nz(.5),2500)*np.exp(-tt(.5)*14)*.6),*[(q.uniform(0,.6)**1.4,bell(q.uniform(1900,6200),.4,16)*q.uniform(.1,.5)) for _ in range(26)])
def knock(f=180,s=.16):return np.sin(2*pi*f*tt(s))*np.exp(-tt(s)*38)+.5*bp(nz(s),f*2,f*9)*np.exp(-tt(s)*60)
# crowd: lots of copies of our own voices, sped up and slowed down, so no words can be made out
def voices():
    L=[]
    for k in range(1,21):
        r,a=wavfile.read(SC+f'{k}.wav');a=(a.astype(float)/32768);a=a if a.ndim==1 else a.mean(1);L.append(a*(.09/np.sqrt((a[np.abs(a)>.02]**2).mean())))
    return L
VO=voices()
def walla(s,n=46,lo=.7,hi=1.5,seed=2):
    q=np.random.default_rng(seed);o=np.zeros(int(s*R))
    for _ in range(int(n*s/3)):
        a=VO[q.integers(15)];i=q.integers(0,len(a)-R*3);sp=q.uniform(lo,hi);y=np.interp(np.arange(0,R*2.4,sp),np.arange(int(R*2.6)),a[i:i+int(R*2.6)]);y=ed(y[::-1],.3,.3);p=q.integers(-len(y)//2,len(o));a0=max(0,p);y=y[a0-p:];k=min(len(y),len(o)-a0);o[a0:a0+k]+=y[:k]
    return o
def cheer(s=2.6):
    q=np.random.default_rng(8);o=sum(at(s,(q.uniform(0,.3),ed(throat(cv(s*.8,f:=q.uniform(170,420),f*q.uniform(1.15,1.5),f*1.2,f)*(1+.02*np.sin(tt(s*.8)*q.uniform(20,40))),((q.uniform(550,850),120),(q.uniform(950,1400),160),(2700,200)),.3),.12,.9))) for _ in range(34));return nm(o,1)*.8*cv(s,.2,1,1,.7,.35,0)+bp(nz(s),500,3200)*.13*cv(s,0,1,.9,.5,.2,0)
def scream(f=620,s=.9):return ed(throat(cv(s,f*.8,f*1.3,f*1.2,f)*(1+.03*np.sin(tt(s)*48)),((950,140),(1600,180),(3000,260)),.2),.03,.25)
def growl(s=1.1,f=62,b=.9):return ed(throat(cv(s,f,f*1.2,f*.95)*(1+.06*np.sin(tt(s)*2*pi*23)),((420,160),(900,200),(2000,300)),.5,b),.12,.3)
def heart():return at(.8,(0,thump(52,.3,14,.1)),(.24,thump(46,.3,15,.08)*.75))
def eng(s=1.6,f=(40,85,62)):
    p=np.cumsum(cv(s,*f))/R;return ed(lp(np.tanh(3*((2*(p%1)-1)+.6*(2*((p*.5)%1)-1))),900)+lp(nz(s),300)*.5,.1,.4)
def power():
    s=1.3;f=cv(s,90,150,420);return ed((lp(2*((np.cumsum(f)/R)%1)-1,1900)*.5+.5*np.sin(gl(f*2))+bp(nz(s),1500,7000)*.3*cv(s,0,1))*cv(s,.1,.5,1,1)*(.75+.25*np.sin(tt(s)*2*pi*19)),.05,.25)
def steps(n=6,r=.33,v=.5):return at(n*r+.3,*[(i*r+.02*(i%2),(thump(95,.16,26,.15)+bp(nz(.16),400,2400)*np.exp(-tt(.16)*40)*v)*(1 if i%2 else .8)) for i in range(n)])
def gallop():return at(1.9,*[(b*.42+o,(thump(75,.18,24,.2))*a) for b in range(4) for o,a in((0,.8),(.09,.6),(.2,1))])
def sniff(n=2):return at(n*.26+.2,*[(i*.26,ed(bp(nz(.17),900,4200)*cv(.17,.2,1,.4),.02,.04)) for i in range(n)])
def boop(f=520):return ed(np.sin(gl(cv(.16,f,f*1.7)))*np.exp(-tt(.16)*9),.004,.05)
def thunder():return at(3.4,(0,bp(nz(.5),300,6000)*np.exp(-tt(.5)*9)),(.06,lp(nz(3.2),240)*3.2*cv(3.2,.6,1,.5,.8,.35,.3,.1,0)))
def zap():s=.5;return ed(np.sign(np.sin(gl(cv(s,1800,260,900,140))+3*np.sin(tt(s)*2*pi*67)))*.35*np.exp(-tt(s)*6)+hp(nz(s),2500)*.4*np.exp(-tt(s)*11),.002,.1)
def crunch():return clicks(.35,16,900,5200,55)
def sting():return rev(at(1.6,(0,sum(lp(2*((f*tt(1.3))%1)-1,1500)*np.exp(-tt(1.3)*2.6) for f in(146.8,155.6,220,311)) *.3),(0,thump(50,.8,5,.4))),1.6,.3)
def rumble(s=2):return ed(lp(nz(s),95,3)*6*cv(s,.3,1,.9,.4,0),.1,.4)
def babycry():return at(1.9,*[(t,ed(throat(cv(.62,390,560,540,430)*(1+.02*np.sin(tt(.62)*36)),((1000,160),(1900,200),(3400,260)),.15),.04,.12)) for t in(0,.68,1.3)])
def chime():return rev(at(1.8,*[(i*.07,bell(f,1.3,4.5)*.5) for i,f in enumerate((880,1174.7,1396.9,1760))]),1.6,.35)
def breath(s=.8):return ed(bp(nz(s),500,2600,1)*cv(s,0,.9,.5,.1,0),.05,.15)
def gasp():return at(.8,*[(g.uniform(0,.12),ed(bp(nz(.42),900*g.uniform(.8,1.3),3800,1)*cv(.42,.1,1,.5),.03,.15)) for _ in range(6)])
def metal(f=420,s=.9,d=7):return sum(np.sin(2*pi*f*r*tt(s)+r)*np.exp(-tt(s)*d*(1+.2*i)) for i,r in enumerate((1,1.47,2.09,2.56,3.91,5.3)))*.3+hp(nz(s),3000)*.3*np.exp(-tt(s)*50)
def dig():return at(.9,(0,ed(bp(nz(.28),900,5200)*cv(.28,.3,1,.2),.01,.08)),(.5,lp(nz(.3),900)*2*np.exp(-tt(.3)*13)))
def pap():return clicks(.4,22,1800,7800,70,3)+ed(bp(nz(.4),1500,6000)*.25*cv(.4,0,1,.3,0),.01,.1)
def drum(n=1):return at(.9+n*.1,*[(i*.1,np.tanh(1.5*thump(62,.8,6.5,.4))) for i in range(n)])
def yelp(f=700):return ed(throat(cv(.26,f*.8,f*1.7,f*.75),((1100,200),(2100,250),(3300,300)),.15),.01,.08)
def rip():return ed(hp(nz(.45),1200)*(.4+.6*(np.sin(gl(cv(.45,60,150)))>0))*cv(.45,.5,1,.6),.005,.06)
def roar():return rev(growl(1.9,88,1.1)*cv(1.9,.3,1,1,.6)+throat(cv(1.9,130,190,150,90),((600,160),(1100,200),(2200,300)),.5,.7)*cv(1.9,.1,1,.8,.3),1.6,.35)
def slow():s=1.5;return ed(np.sin(gl(cv(s,210,70,40)))*.8+lp(nz(s),500)*.6*cv(s,1,.3,0),.05,.4)
def gong():return rev(sum(np.sin(2*pi*92*r*tt(3.4)+r)*np.exp(-tt(3.4)*(1+.35*i))*(.9**i) for i,r in enumerate((1,1.52,2.07,2.71,3.4,4.3,5.1)))*.4,2.6,.35)
SND=dict(whoosh=(whoosh,.3),hit=(hit,.6),stomp=(lambda:thump(64,.4,11,.35),.55),heart=(heart,.62),boom=(boom,.8),pat=(lambda:lp(knock(130,.14),1500),.26),rumble=(rumble,.45),hush=(lambda:ed(bp(nz(1),300,1400,1)*cv(1,.1,1,.3,0),.2,.4),.12),chime=(chime,.28),boop=(boop,.26),bonk=(lambda:at(.4,(0,np.sin(gl(cv(.3,620,410)))*np.exp(-tt(.3)*14)),(0,knock(300)*.7)),.42),snap=(lambda:clicks(.16,5,1200,6000,70),.4),power=(power,.42),gallop=(gallop,.42),bighit=(lambda:at(1.9,(0,hit(1.3)),(0,boom(1.8)*.7)),.85),slide=(lambda:ed(bp(nz(.7),700,3600)*cv(.7,1,.7,.3,0),.02,.2),.26),sting=(sting,.5),gong=(gong,.5),glass=(glass,.42),thud=(lambda:thump(72,.4,12,.3),.52),growl=(growl,.4),sniff=(sniff,.24),breath=(breath,.17),yelp=(yelp,.34),steps=(steps,.32),paper=(pap,.27),bell=(lambda:rev(at(2,*[(i*.16,bell(980,1.5,3.2)+metal(980,1.5,20)*.4) for i in range(3)]),1.6,.2),.45),gasp=(gasp,.3),engine=(eng,.42),crunchb=(lambda:at(.8,(0,crunch()),(.3,crunch()*.8)),.3),crunch=(crunch,.34),rise=(lambda:ed((sum(lp(2*((np.cumsum(cv(1.6,f,f*2))/R)%1)-1,2400) for f in(73,110,146.8))*.3+hp(nz(1.6),2000)*.3)*cv(1.6,0,.25,1),.05,.08),.36),bearroar=(roar,.72),roar=(cheer,.5),steps1=(lambda:steps(1),.3),cloth=(lambda:ed(bp(nz(.35),600,3000,1)*cv(.35,0,1,.3,.6,0),.02,.1),.17),zap=(zap,.36),thunder=(thunder,.7),pop=(lambda:boop(330)+knock(500,.16)*.3,.34),step=(lambda:steps(1),.3),drum=(drum,.6),grunt=(lambda:ed(throat(cv(.28,150,125,95),((600,120),(1000,140),(2400,200)),.2),.02,.1),.3),howl=(lambda:rev(howl(),2.6,.4),.42),howls=(lambda:rev(pack(3.2,7),2.6,.45),.5),bigthud=(lambda:at(1.6,(0,thump(48,1.1,5,.5)),(.05,lp(nz(1),500)*np.exp(-tt(1)*6))),.72),dig=(dig,.3),crack=(lambda:clicks(.5,14,500,5000,38,4)+at(.5,(0,knock(140))),.46),rip=(rip,.38),splash=(lambda:ed(bp(nz(1.1),500,5000)*cv(1.1,1,.6,.4,.2,0)+lp(nz(1.1),300)*1.2*np.exp(-tt(1.1)*8),.005,.3),.48),roll=(lambda:ed(lp(nz(1.1),420)*(.5+.5*np.sin(tt(1.1)*2*pi*9))*2,.05,.3),.36),kettle=(lambda:ed(np.sin(gl(cv(1.3,900,2100,2350)*(1+.006*np.sin(tt(1.3)*60))))*cv(1.3,.1,.7,1)+hp(nz(1.3),3000)*.2,.1,.15),.2),gust=(lambda:ed(bp(nz(1.9),200,1200,1)*cv(1.9,0,.5,1,.5,0),.1,.4),.36),fist=(lambda:clicks(.3,7,600,3000,60,6)+at(.3,(.02,knock(110)*.5)),.36),scream=(lambda:at(1.6,*[(g.uniform(0,.35),scream(g.uniform(330,720),g.uniform(.7,1.1))) for _ in range(9)]),.3),clap1=(lambda:at(.5,(0,bp(nz(.3),700,3800)*np.exp(-tt(.3)*36)+knock(210,.3)*.5)),.62),babycry=(babycry,.3),pant=(lambda:at(1.5,*[(i*.28,ed(bp(nz(.2),700,2800,1)*cv(.2,.1,1,.1),.03,.06)) for i in range(5)]),.2),tummy=(lambda:ed(throat(cv(1.1,70,120,60,140,80)*(1+.2*np.sin(tt(1.1)*41)),((260,90),(520,110),(900,160)),.1,.5),.1,.3),.36),scratch=(lambda:at(.7,*[(i*.1,ed(hp(nz(.08),1800),.02,.03)) for i in range(6)]),.22),birdlaugh=(lambda:at(1.1,*[(i*.15,ed(np.sin(gl(cv(.1,1500,2100,1300)+150*np.sin(tt(.1)*400))),.01,.03)*(1-.1*i)) for i in range(6)]),.26),snore=(lambda:at(2.1,(0,ed(throat(cv(.9,62,74,66),((350,140),(800,180),(1900,260)),.7,.9)*cv(.9,0,1,.6),.1,.2)),(1.15,breath(.8)*.6)),.3),flop=(lambda:lp(knock(95,.3),900)+at(.3,(.07,bp(nz(.2),300,1800)*np.exp(-tt(.2)*26))),.4),rain=(lambda:ed(bp(nz(2),1000,7000)*cv(2,0,1,1,0),.2,.5),.15),laugh=(lambda:ha(5,170),.34),laughg=(lambda:at(1.6,*[(g.uniform(0,.3),ha(6,g.uniform(140,300),r=g.uniform(.14,.2))) for _ in range(6)]),.34),laughp=(lambda:at(1.4,(0,ha(6,290,r=.14)),(.1,ha(5,230))),.34),fork=(lambda:metal(1900,.5,13),.24),crowdtv=(lambda:bp(cheer(2),600,2600),.24),thudsoft=(lambda:lp(thump(70,.4,13,.2),700),.4),slowmo=(slow,.42),stone=(lambda:ed(lp(nz(1.2),700)*(.6+.4*lp(nz(1.2),30)*12)*1.6,.1,.3)+at(1.2,(.95,thump(70,.25,16,.4))),.4),crownset=(lambda:rev(at(2.2,*[(i*.02,bell(f,1.9,2.6)*.4) for i,f in enumerate((587.3,880,1174.7,1480))],(0,knock(260))),1.6,.4),.4),chainsaw=(lambda:ed(np.tanh(4*(2*((np.cumsum(cv(1.5,70,120,105,135))/R)%1)-1)+nz(1.5)*.4)*.6,.06,.3),.24),clang=(lambda:metal(370,1.1,5),.46),horn=(lambda:ed(sum(lp(2*((f*tt(1.1))%1)-1,2200) for f in(311,392))*.5,.03,.1),.34),yell=(lambda:ed(throat(cv(.6,210,320,260),((780,120),(1250,150),(2600,200)),.2),.03,.15),.34),caralarm=(lambda:np.concatenate([ed(np.sign(np.sin(2*pi*f*tt(.2)))*.4,.005,.01) for f in(880,660)*4]),.13),shing=(lambda:ed(sum(np.sin(2*pi*f*tt(.9))*np.exp(-tt(.9)*5) for f in(2950,3920,5230))*.3+hp(nz(.9),5000)*.4*np.exp(-tt(.9)*9),.01,.2),.26),glassput=(lambda:at(.5,(0,knock(240,.1)),(0,bell(2300,.4,14)*.3)),.3),drumroll=(lambda:at(1.9,*[(i*.06,bp(nz(.12),180,3200)*np.exp(-tt(.12)*34)*(.3+.7*i/28)) for i in range(28)]),.3),fire=(lambda:ed(lp(nz(1.6),1100)*1.3*cv(1.6,.2,1,.8,.3)+clicks(1.6,40,1500,6000,80),.1,.4),.4),howlstick=(lambda:rev(lp(howl(1.5,250,410),900),1.6,.3),.4),howlbig=(lambda:rev(at(4.6,(0,howl(3.8,300,560)),(.1,howl(3.4,220,420,2)*.5),(.9,pack(3,12,9)[:int(3.6*R)]*.4)),2.6,.5),.8),ring1=(lambda:at(1.3,(0,bell(2640,1.1,5)),(.22,bell(2640,.8,8)*.5),(.36,bell(2640,.7,10)*.35),(.45,bell(2640,.6,12)*.25)),.26),gate=(lambda:ed(lp(nz(1.5),500)*1.4*cv(1.5,.4,1,.6)+.3*throat(cv(1.5,60,95,70),((500,60),(1300,90),(2500,120)),.1,.6),.1,.2)+at(1.5,(1.2,thump(55,.3,12,.5))),.52),sob=(lambda:at(1.2,*[(i*.3,ed(throat(cv(.2,310,350,270),((500,110),(1500,160),(2700,200)),.5),.04,.08)) for i in range(4)]),.18))
# recorded-style effects (voices/wolf/wolfsfx.py) take the place of the made-up ones
def rec(n,cut=None):
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V+f'sfx/{n}.mp3','-ac','1','-ar','44100','-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
    i=np.argmax(np.abs(y)>.02*np.abs(y).max());y=y[max(0,i-200):]
    if cut:y=ed(y[:int(cut*R)],.002,min(.5,cut*.4))
    return y
def spd(x,k):return np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
def bigpack():h,b,p=rec('howl'),rec('howlbig'),rec('howls');return at(8,(0,p),(.25,spd(h,.86)*.7),(.7,spd(b,1.12)*.6),(1.1,spd(h,1.17)*.5))
SND['dryer']=(None,.5);SND['drip']=(None,.3)
for n,f in dict(dryer=lambda:rec('dryer',1.3),drip=lambda:rec('drip'),howl=lambda:rec('howl'),howls=bigpack,howlbig=lambda:at(8,(0,rec('howlbig')),(.05,spd(rec('howlbig'),.75)*.35),(1.3,bigpack()*.35)),howlstick=lambda:lp(spd(rec('howl'),.9),1000),growl=lambda:rec('growl',1.6),yelp=lambda:rec('yelp'),bearroar=lambda:rec('bearroar'),babycry=lambda:rec('babycry'),roar=lambda:rec('cheer'),crowdtv=lambda:bp(rec('cheer',2.5),600,2600),gasp=lambda:rec('gaspc'),gaspq=lambda:rec('gaspc'),laughg=lambda:rec('laughc'),laughp=lambda:rec('laughc',1.8),thunder=lambda:rec('thunder'),glass=lambda:rec('glass'),bighit=lambda:rec('bighit'),hit=lambda:rec('hit'),boom=lambda:rec('boom'),power=lambda:rec('power'),gallop=lambda:rec('gallop'),engine=lambda:rec('engine')).items():SND[n]=(f,SND[n][1] if n in SND else .3)
need={a[1] for s in TL['shots'] for a in(s.get('s') or [])};miss=need-set(SND);assert not miss,miss
if sys.argv[1]=='try':
    for n in sorted(need):
        try:f=SND[n][0]();assert np.isfinite(f).all() and np.abs(f).max()>0
        except Exception as e:print(n,e)
    sys.exit()
def duckenv(act,dn,a=.06,r=.35):  # smooth step down while someone talks
    step=441;q=np.repeat(act[::step],1).astype(float);o=np.zeros(len(q));x=0.
    for i,v in enumerate(q):x+=(v-x)*(1-np.exp(-.01/(a if v>x else r)));o[i]=x
    return 1-(1-dn)*np.interp(np.arange(N),np.arange(len(q))*step,o)
# 1. voices
vo=np.zeros(N);act=np.zeros(N,bool);starts=[]
def retake(i):
    f=V+'scenes/r%d.mp3'%i
    if not os.path.exists(f):return None
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ac','1','-ar','44100','-f','f32le','-'],capture_output=True).stdout,'f4').astype(float);return y*(.09/np.sqrt((y[np.abs(y)>.02]**2).mean()))
NEW=set(json.load(open(V+'scenes/16.cut.json')))  # the new ending replaces these
for k in range(1,21):
    a=VO[k-1]
    for i,(s,w,e) in json.load(open(V+f'scenes/{k}.cut.json')).items():
        if k<16 and i in NEW:continue
        i=int(i)
        if str(i) not in TL['lines']:continue
        x=retake(i);x=x if x is not None else a[int(s*R):int(min(e,w+.22)*R)]*(4.3 if WHO[i]=='ROXY' else 1);x=x.copy();act_=np.abs(x)>.02
        rm=np.sqrt((x[act_]**2).mean()) if act_.any() else .09;x*=np.clip(.1/rm,.7,1.9);x=ed(x,.004,.01);p=int(TL['lines'][str(i)]*R);n=min(len(x),N-p);vo[p:p+n]+=x[:n];act[max(0,p-int(.05*R)):p+int(TL['dur'][str(i)]*R)]=True;starts.append((i,p))
EXTRA=[('hood',7,.1,4.3)]  # voice file, shot number, seconds into the shot, length
for nme,sh,dt,ln in EXTRA:
    r_,x=wavfile.read(SC+nme+'.wav');x=x[:int(ln*R)].astype(float)/32768;x*=.1/np.sqrt((x[np.abs(x)>.02]**2).mean());x=ed(x,.004,.05);p=int((TL['shots'][sh]['t0']+dt)*R);vo[p:p+len(x)]+=x;act[p:p+int((ln-.05)*R)]=True
vo=np.tanh(vo*1.15)/1.15
# 2. effects: full size in the gaps, tucked right down when somebody is talking
fx=np.zeros((2,N+R*6));over=[]
cache={}
for s in TL['shots']:
    for n_,(dt,name,v) in enumerate(s.get('s') or []):
        f,l=SND[name];k=(name,len([1 for q in cache if q[0]==name])%3) if name not in('babycry','howlbig') else (name,0)
        if k not in cache:cache[k]=nm(f(),l)
        x=cache[k];p=int((s['t0']+dt)*R);pan=.5+.18*np.sin(zlib.crc32(f'{p}{name}'.encode()));x=x[:fx.shape[1]-p]
        fx[0,p:p+len(x)]+=x*v*np.cos(pan*pi/2)*1.41;fx[1,p:p+len(x)]+=x*v*np.sin(pan*pi/2)*1.41
        if p<N and act[p]:over.append((round(p/R,1),name))
fx=fx[:,:N]
# 3. backgrounds (16-second loops)
def loop(x):
    f=int(1.5*R);a=x[:-f].copy();w=np.linspace(0,1,f);a[:f]=a[:f]*np.sqrt(w)+x[-f:]*np.sqrt(1-w);return a
def slowv(s,lo,hi,f=.25,seed=0):q=np.random.default_rng(seed);return np.interp(np.arange(int(s*R))/R,np.arange(0,s+5,1/f),q.uniform(lo,hi,int((s+5)*f)+1))
A=17.5
def birds():
    q=np.random.default_rng(4);L=[]
    for _ in range(15):
        t,f=q.uniform(0,15),q.uniform(2300,4300)
        for j in range(q.integers(2,6)):L.append((t+j*.14,ed(np.sin(gl(cv(.09,f,f*q.uniform(1.1,1.4),f*.95))),.015,.03)*q.uniform(.15,.5)))
    return at(A,*L)*.5+lp(nz(A),700)*.12
def drops(n,seed=1):q=np.random.default_rng(seed);return at(A,*[(q.uniform(0,A-.1),bp(nz(.03),1500,6000)*np.exp(-tt(.03)*160)*q.uniform(.2,1)) for _ in range(n)])
def crick():
    o=np.zeros(int(A*R))
    for f,sp,v in((4300,2.1,.3),(3800,1.55,.2)):o+=np.sin(2*pi*f*tt(A))*np.clip(np.sin(2*pi*28*tt(A)),0,1)*(np.sin(2*pi*sp*tt(A))>.35)*v
    return lp(o,6000)+lp(nz(A),400)*.25
AMB=dict(crowd=lambda:nm(walla(A,60),1)*.7+bp(nz(A),400,2200,1)*.05,crowdq=lambda:nm(lp(walla(A,26,seed=5),1800),1),rain=lambda:bp(nz(A),700,7500,1)*.4+drops(500)*1.2,rainin=lambda:lp(bp(nz(A),200,5000,1),1100)*.9+lp(drops(200,3),2000)*2,night=crick,wind=lambda:bp(nz(A),180,900,1)*slowv(A,.3,1),blizzard=lambda:bp(nz(A),250,1700,1)*slowv(A,.5,1,.6)+np.sin(gl(slowv(A,420,640,.5,2)))*.03*slowv(A,0,1,.5,3),birds=birds,falls=lambda:lp(nz(A),2600,1)*.5+lp(nz(A),300)*.8,engines=lambda:lp(np.tanh(2*(2*((41*tt(A))%1)-1)),300)*.8+lp(nz(A),250)*.7,city=lambda:lp(nz(A),420)*slowv(A,.5,1)+at(A,(4,lp(2*((330*tt(.35))%1)-1,900)*.06),(11,lp(2*((294*tt(.5))%1)-1,800)*.05)))
for n in('crowd','rain','birds','night','blizzard','falls'):AMB[n]=(lambda n:lambda:rec(n))(n)
AMB['crowdq']=lambda:lp(rec('crowd'),1500);AMB['rainin']=lambda:lp(rec('rain'),900)
LV=dict(crowd=.05,crowdq=.022,rain=.03,rainin=.026,night=.01,wind=.022,blizzard=.045,birds=.011,falls=.035,engines=.035,city=.016)
def sections(key,mn=0):
    S=[]
    for s in TL['shots']:
        m=s.get(key)
        if m and(not S or S[-1][1]!=m):S.append([s['t0'],m])
    return [(a,S[i+1][0] if i+1<len(S) else TL['total'],m) for i,(a,m) in enumerate(S)]
am=np.zeros((2,N));AC={}
for a,b,m in sections('a'):
    if m=='none':continue
    if m not in AC:x=loop(AMB[m]());AC[m]=x*LV[m]/np.sqrt((x**2).mean())
    x=AC[m];n=int((b-a+.25)*R);p=max(0,int((a-.1)*R));n=min(n,N-p);i=(np.arange(n)+p)%len(x);am[0,p:p+n]+=ed(x[i],.25,.3);am[1,p:p+n]+=ed(x[(i+int(5.3*R))%len(x)],.25,.3)
# 4. music, all in D minor / F major so moods join up
mid=lambda n:440*2**((n-69)/12);NC={}
def note(kind,n,s):
    k=(kind,n,round(s,2))
    if k in NC:return NC[k]
    f=mid(n);t=tt(s)
    if kind=='pad':x=ed(sum(lp(2*((f*d*t+r)%1)-1,1000,1) for d,r in((.996,.1),(1.004,.6),(1,.3)))*.22,.35*min(1,s/2),.4*min(1,s/2))
    elif kind=='str':x=ed(sum(lp(2*((f*d*t+r)%1)-1,1900,1) for d,r in((.997,.1),(1.003,.6)))*.28,.03,.06)*np.exp(-t*2)
    elif kind=='brass':x=ed(sum(lp(2*((f*d*t+r)%1)-1,1500,1) for d,r in((.998,.1),(1.002,.6),(.5,.2)))*.25*np.minimum(1,.35+t*3),.04,.12)
    elif kind=='bass':x=ed(np.tanh(1.6*(np.sin(2*pi*f*t)+.35*np.sin(4*pi*f*t)))*np.exp(-t*1.6),.006,.05)*.7
    elif kind=='piano':x=ed(sum(np.sin(2*pi*f*h*t*(1+.0003*h*h))*np.exp(-t*(1.3+h*.9))/h**1.35 for h in range(1,7)),.003,.08)*.55
    elif kind=='pizz':x=ed(sum(np.sin(2*pi*f*h*t)*np.exp(-t*(7+h*3))/h**1.2 for h in range(1,6)),.002,.03)*.7
    elif kind=='bell':x=ed(bell(f,s,2.6),.002,.1)*.4
    elif kind=='flute':x=ed((np.sin(gl(f*(1+.006*np.sin(t*33)*np.minimum(1,t*3))))+.18*np.sin(4*pi*f*t)+bp(nz(s),f*.9,f*2.2,1)*.05),.05,.08)*.42
    NC[k]=x;return x
DR={'k':lambda:np.tanh(2*thump(50,.4,10,.3))*.8,'s':lambda:(bp(nz(.25),900,6000)*np.exp(-tt(.25)*20)+knock(190,.25)*.7)*.6,'h':lambda:hp(nz(.07),7000)*np.exp(-tt(.07)*60)*.22,'t':lambda:rev(np.tanh(1.7*thump(68,.7,7,.3)),1.6,.2)*.8,'T':lambda:rev(np.tanh(1.7*thump(50,1,5,.3)),1.6,.25),'r':lambda:knock(900,.07)*.3,'c':lambda:hp(nz(1.4),4000)*np.exp(-tt(1.4)*3)*.3}
DR={k:f() for k,f in DR.items()}
Dm,Bb,F_,C_,Gm,Am=(50,53,57),(46,50,53),(53,57,60),(48,52,55),(55,58,62),(57,60,64)
TH=[(0,62),(1,69),(1.5,67),(2,65),(3,64),(3.5,65),(4,62),(5,70),(5.5,69),(6,67),(7,65),(8,65),(9,72),(9.5,70),(10,69),(11,67),(11.5,69),(12,64),(13,67),(14,64),(15,60)]  # the wolf tune
def music(m,n,pos=0):
    o=np.zeros((2,n+R*4));L=n/R
    def put(t,x,v=1,p=.5):
        i=int(t*R)
        if i>=n or i<0:return
        k=min(len(x),o.shape[1]-i);o[0,i:i+k]+=x[:k]*v*np.cos(p*pi/2)*1.41;o[1,i:i+k]+=x[:k]*v*np.sin(p*pi/2)*1.41
    bpm=dict(fight=146,fight2=164,drums=132,train=126,sad=66,warm=82,funny=118,magic=92,rise=100,dark=70,hit=80,hold=60)[m];b=60/bpm;B=int(L/b)+1;pr={'sad':[Dm,Bb,F_,C_],'warm':[F_,C_,Dm,Bb],'funny':[F_,F_,Gm,C_],'magic':[F_,(55,59,62),Dm,Bb],'rise':[Bb,C_,Dm,Dm],'dark':[Dm,Dm,(46,50,53),(45,49,52)]}.get(m,[Dm,Bb,F_,C_])
    for bt in range(B):
        t=bt*b;c=pr[(bt//4)%4];u=min(1,bt/max(1,B-1));q=bt%4
        if m in('fight','fight2'):
            if q==0:[put(t,note('brass',x,b*3.6),.34,.3+.2*i) for i,x in enumerate(c)]
            for e in range(4):put(t+e*b/4,note('str',c[0]+(12 if e in(0,3) else 0)+(0 if e<2 else 7),b/4+.08),.4,.35);put(t+e*b/4,DR['h'],.8 if e%2 else .4,.65)
            put(t,note('bass',c[0]-12,b*.5),.6);put(t+b/2,note('bass',c[0]-12,b*.4),.5)
            put(t,DR['k'],.62 if q in(0,2) else .25);q in(1,3) and put(t,DR['s'],.6);q==2 and put(t+b/2,DR['t'],.5)
            if bt%16==0:put(t,DR['c'],.7)
        elif m=='drums':
            for e,v in((0,1),(.5,.45),(.75,.6)):put(t+e*b,DR['t'],v*.6,.35+.3*(e>0))
            q==0 and put(t,DR['T'],.8);put(t+b/2,DR['r'],.6,.7);put(t,note('str',c[0]-12,b*.45),.5);q==3 and put(t+.25*b,DR['t'],.5)
        elif m=='train':
            put(t,DR['k'],.5);put(t+b/2,DR['h'],1,.6);q in(1,3) and put(t,DR['s'],.35)
            for e in range(2):put(t+e*b/2,note('str',c[(bt*2+e)%3]+12,b/2+.1),.38,.3+.4*e);put(t+e*b/2,note('bass',c[0]-12,b*.45),.42)
            if q==0:[put(t,note('pad',x+12,b*4.2),.3,.3+.2*i) for i,x in enumerate(c)]
        elif m=='sad':
            if q==0:[put(t,note('pad',x,b*4.4),.34,.3+.2*i) for i,x in enumerate(c)]
            put(t,note('piano',c[(0,1,2,1)[q]]+12,b*2.4),.5,.45);q==0 and put(t,note('piano',c[0]-12,b*4),.5)
        elif m=='warm':
            if q==0:[put(t,note('pad',x,b*4.4),.28,.3+.2*i) for i,x in enumerate(c)];put(t,note('bass',c[0]-12,b*3),.3)
            put(t,note('piano',c[q%3]+12,b*1.8),.42,.4);put(t+b/2,note('piano',c[(q+1)%3]+12,b*1.5),.3,.6)
        elif m=='funny':
            put(t,note('pizz',c[0]-12 if q in(0,2) else c[0]-5,b),.62,.45)
            for x in c[1:]:put(t+b*.62,note('pizz',x+12,b*.6),.3,.6)
            mel=[(72,0),(None,0),(69,0),(72,.62),(74,0),(70,.62),(67,0),(None,0)][bt%8]
            if mel[0]and(bt//8)%2==0:put(t+mel[1]*b,note('pizz',mel[0],b),.45,.35)
            put(t+b*.62,DR['r'],.35,.7);q in(1,3) and put(t,DR['h'],.7)
        elif m=='magic':
            if q==0:[put(t,note('pad',x+12,b*4.4),.24,.3+.2*i) for i,x in enumerate(c)]
            for e in range(2):put(t+e*b/2,note('bell',c[(bt*2+e)%3]+24+(12 if (bt+e)%5==0 else 0),1.6),.2,.25+.5*((bt+e)%2))
        elif m=='rise':
            v=.25+.75*u
            if q==0:[put(t,note('pad',x,b*4.3),.34*v+.08,.3+.2*i) for i,x in enumerate(c)];[put(t,note('brass',x,b*3.8),.3*v*u,.5) for x in c]
            for e in range(4 if u>.35 else 2):put(t+e*b/(4 if u>.35 else 2),note('str',c[e%3]+12,b/2),.34*v,.4)
            put(t,DR['t'],.6*v);u>.5 and put(t+b/2,DR['t'],.45*v);q==0 and put(t,DR['T'],.7*v)
        elif m=='dark':
            if q==0:[put(t,note('pad',x-12,b*4.5),.42,.3+.2*i) for i,x in enumerate(c[:2])];put(t,note('bass',c[0]-24 if c[0]>49 else c[0]-12,b*3),.3)
            put(t,DR['r'],.16,.7);q==2 and put(t,note('piano',c[2]+12,b*3),.22,.6)
        elif m=='hit':
            if q==0:put(t,DR['T'],1);[put(t,note('brass',x,b*3),.42,.3+.2*i) for i,x in enumerate((c[0]-12,c[0],c[2]))]
            for e in range(4):put(t+e*b/4,note('str',c[0],b/4+.06),.36,.4)
            q==3 and [put(t+e*b/4,DR['t'],.3+.15*e) for e in range(4)]
        elif m=='hold':
            if q==0:put(t,note('pad',38,b*4.5),.38)
    if m in('warm','sad','magic','fight','hit','rise','fight2') and L>6:
        k={'warm':'flute','sad':'flute','magic':'bell','fight':'brass','hit':'brass','rise':'brass','fight2':'brass'}[m]
        if m!='rise':
            z=np.repeat(0,0)
            for r in range(int(L/(16*b))+1):
                if (r+pos)%2==0:
                    for j,(x,p) in enumerate(TH):
                        d=(TH[j+1][0] if j+1<len(TH) else 16)-x;p+=12 if k!='brass' else 0
                        if m in('warm','magic'):p+=3 if p%12 in(2,) else 0
                        put((r*16+x)*b,note(k,p,max(.3,d*b)),.3 if k!='brass' else .22,.55)
    o[0]=rev(o[0],1.6,.22)[:o.shape[1]];o[1]=rev(o[1],1.6,.22)[:o.shape[1]];e=np.ones(o.shape[1]);e[n:n+int(.35*R)]=np.linspace(1,0,int(.35*R));e[n+int(.35*R):]=0;a=int((.03 if m in('fight','fight2','hit','drums') else .3)*R);e[:a]*=np.linspace(0,1,a);return o*e
ML=dict(fight=.075,fight2=.08,drums=.062,train=.07,sad=.046,warm=.046,funny=.04,magic=.042,rise=.072,dark=.046,hit=.08,hold=.022)
mu=np.zeros((2,N+R*5))
for j,(a,b,m) in enumerate(sections('m')):
    if m=='none':continue
    x=music(m,int((b-a)*R),j);z=x[:,:int((b-a)*R)];x*=ML[m]/(np.sqrt((z**2).mean())+1e-6);p=int(a*R);k=min(x.shape[1],mu.shape[1]-p);mu[:,p:p+k]+=x[:,:k]
mu=mu[:,:N]
dm,df,da=duckenv(act,.3),duckenv(act,.17,.03,.2),duckenv(act,.5)
out=vo[None]*1.5+fx*.85*df+am*da+mu*dm
# gentle limiter
step=220;pk=np.array([np.abs(out[:,i:i+step]).max() for i in range(0,N,step)]);pk=np.maximum.reduce([np.roll(pk,k) for k in range(-3,4)]);gn=np.minimum(1,.89/np.maximum(pk,1e-6));gn=np.convolve(np.pad(gn,8,'edge'),np.ones(5)/5,'same')[8:-8];out*=np.interp(np.arange(N),np.arange(len(gn))*step,gn)
out=np.clip(out,-.97,.97);out[:,-int(.3*R):]*=np.linspace(1,0,int(.3*R))
wavfile.write(sys.argv[1],R,(out.T*32767).astype('i2'))
rms=lambda x,w:20*np.log10(np.sqrt((x[...,w]**2).mean())+1e-9)
bg=(fx*.85*df+am*da+mu*dm);print('minutes',round(N/R/60,2),'| talking: voice %.1f dB, everything else %.1f dB'%(rms(vo*1.5,act),rms(bg,act)),'| gaps %.1f dB'%rms(bg,~act),'| limiter worked on %.1f%%'%(100*(gn<.97).mean()))
w=[]
for i,p in starts:
    n=int(TL['dur'][str(i)]*R);v,q=vo[p:p+n]*1.5,bg[:,p:p+n];d=20*np.log10(np.sqrt((v**2).mean())/np.sqrt((q**2).mean()));w.append((round(d,1),i,WHO[i]))
print('closest lines (voice above the rest, dB):',sorted(w)[:12]);print('sounds starting during talk (turned down):',len(over),over)
