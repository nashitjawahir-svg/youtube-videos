import json,subprocess,numpy as np,soundfile as sf
src=open('mix.py').read();exec(src[:src.index('def build')])
from full import C,L,W as WA
from scipy.signal import lfilter,butter
A={};cuts={}
def lev(a):return a*(.09/np.sqrt((a[np.abs(a)>.02]**2).mean()))
a,S=load('don')
for gg,(s,w,c) in zip(S,real_cuts(a,R,S)):cuts[('t',gg['dialogue_input_index'])]=(a[int(s*R):int(c*R)],w-s)
for k in C:
    x,_=sf.read(WA+k+'.wav');x=lev(x)
    for i,(s,w,c) in json.load(open(WA+k+'.cut.json')).items():cuts[int(i)]=(x[int(s*R):int(c*R)],w-s)
for i,t in {0:0,1:1,2:2,3:3,4:4,6:6,7:7,11:9,12:10,14:11,15:12,18:1,23:3}.items():cuts[i]=cuts[('t',t)]
subprocess.run(['ffmpeg','-v','error','-y','-i',WA+'crowd.mp3','-ac','1','-ar','44100',WA+'crowd.wav'],check=True);cw=lev(sf.read(WA+'crowd.wav')[0])
# a big crowd out of three voices: many shifted copies
parts=np.array_split(cw,3);n=int(2.8*R);aw=np.zeros(n)
for k in range(24):
    p=parts[k%3];sp=g.uniform(.86,1.16);y=np.interp(np.arange(0,len(p)-1,sp),np.arange(len(p)),p);q=int(g.uniform(0,.35)*R);m=min(len(y),n-q);aw[q:q+m]+=y[:m]*g.uniform(.2,.5)
aw*=.45/np.abs(aw).max()
def env(x,a=.01,r=.1):
    x=x.copy();i,j=int(a*R),int(r*R);x[:i]*=np.linspace(0,1,i);x[-j:]*=np.linspace(1,0,j);return x
def noise(s,lo,hi,v):
    b,c=butter(2,[lo/(R/2),hi/(R/2)],'band');return env(lfilter(b,c,g.normal(size=int(s*R)))*v,.02,s*.5)
def whoosh():
    t=np.linspace(0,1,int(.7*R));x=np.cumsum(g.normal(size=len(t)));x=np.diff(x-np.convolve(x,np.ones(60)/60,'same'),prepend=0);return .16*x/np.abs(x).max()*np.sin(np.pi*t)**2*2
def crash():
    o=noise(.5,1500,9000,.5)
    for _ in range(9):
        t=np.arange(int(.3*R))/R;p=int(g.uniform(0,.2)*R);y=.1*np.sin(2*np.pi*g.uniform(1800,5200)*t)*np.exp(-t*22);o[p:p+len(y)]+=y[:len(o)-p]
    return o
def ring():
    t=np.arange(int(.9*R))/R;return env(.11*(np.sin(2*np.pi*440*t)+np.sin(2*np.pi*554*t))*(np.sin(2*np.pi*11*t)>0)*((t<.38)|(t>.5)))
def rumble():
    t=np.arange(int(1.1*R))/R;return env(.45*np.sin(2*np.pi*(62*t+2.2*np.sin(2*np.pi*3*t)))*(.5+.5*np.sin(2*np.pi*13*t)),.08,.3)
def boom():
    t=np.arange(int(2*R))/R;return .5*np.sin(2*np.pi*(58*t+6*(1-np.exp(-t*9))))*np.exp(-t*2.4)+.14*sum(np.sin(2*np.pi*f*t) for f in(523,659,784,1047))*np.exp(-t*1.8)*.5
def fruit():
    o=np.zeros(int(4.6*R));p=0.;s=.34
    while p<3.5:
        d=ding()*g.uniform(.35,.6);q=int(p*R);m=min(len(d),len(o)-q);o[q:q+m]+=d[:m];p+=s;s=max(.045,s*.86)
    return np.tanh(o)*.8
def jing():
    o=np.zeros(int(1.5*R))
    for k,f in enumerate((392,523,659,784)):x=pluck(f,.9);q=int(k*.13*R);o[q:q+len(x)]+=x[:len(o)-q]*.22
    return o
F,N_=lambda:ding(True),lambda:ding()
S1=lambda y,l=.32,gp=.95:[(y,l,gp)]
fx={2:S1(F()),3:[(gavel(),.25,.3),(clap(2.4),.6,2.3)],5:S1(whoosh(),.3,.7),6:S1(N_(),.25,.9),12:S1(F()),15:S1(F()),16:[(whoosh(),.5,.9)],19:S1(F(),.32,1.3),21:S1(boom(),.15,1.7),23:[(gavel(),.25,.3),(jing(),.6,1.3)]}
for i in(26,29,30,31,33):fx[i]=S1(N_(),.25,.8)
for i in(37,41,52,61,66,68,72,75,97):fx[i]=S1(F(),.3,.85)
for i in(58,91,99,122,123,124,147,161,162,163,191,226):fx[i]=S1(N_(),.32,1.0)
fx[38]=[(clap(2.2),.2,2.1)];fx[58]=[(N_(),.3,.9),(rumble(),1.2,1.1)];fx[63]=[(jing(),.2,1.3)];fx[70]=[(ring(),.25,1.1)]
fx[78]=[(ding()*.7,.3,.1)]+[(ding()*.6,.3+k,.8) for k in(.28,.5,.62,.78)];fx[97]=S1(F(),.9,2.0);fx[99]=S1(N_(),.9,2.0);fx[104]=[(jing(),.2,1.3)];fx[122]=S1(F(),.5,1.1);fx[123]=S1(F());fx[124]=S1(F());fx[109]=[(np.zeros(9),.9,.3)]
fx[155]=[(aw,.1,2.6)];fx[158]=[(clap(2)*.6,.2,1.6)];fx[161]=S1(N_(),.6,1.9);fx[170]=[(fruit(),.6,4.4)];fx[173]=[(np.zeros(9),1,.4)];fx[187]=[(np.zeros(9),1.8,.5)];fx[211]=[(np.zeros(9),1.1,.3)];fx[223]=[(np.zeros(9),1.,.4)];fx[224]=[(crash(),.1,1.3)];fx[237]=S1(N_(),.45,1.6)
for i in(59,80,100,112,125,148,175,191,219,235):fx.setdefault(i,[]).append((np.zeros(9),1.1,.25))
o=[np.zeros(int(.3*R))];t=.3;T=[];P=[]
for i in range(238):
    if i==156:continue
    x,w=cuts[i];x=x.copy()
    if L[i][0]=='ASTRONAUT':
        b,c=butter(2,[400/(R/2),3000/(R/2)],'band');x=np.tanh(lfilter(b,c,x)*3)*.4
    x[:150]*=np.linspace(0,1,150);x[-300:]*=np.linspace(1,0,300);T.append((i,round(t,3),round(t+w,3)));word=t+w;o.append(x);t+=len(x)/R
    for y,l,gp in fx.get(i,()):
        P.append((word+l,y,i));q=max(0,word+l+gp-t);o.append(np.zeros(int(q*R)));t+=int(q*R)/R
m=np.concatenate(o+[np.zeros(2*R)])
for p,y,_ in P:q=int(p*R);k=min(len(y),len(m)-q);m[q:q+k]+=y[:k]
def bed(n,md):
    Q={'tense':([110,0,130.8,0,123.5,0,110,0],.42,7),'fun':([196,246.9,293.7,246.9,220,261.6,329.6,261.6],.27,9),'quiet':([261.6,0,329.6,0,392,0,329.6,0,220,0,261.6,0,329.6,0,261.6,0],.46,3),'warm':([261.6,329.6,392,523.3,349.2,440,523.3,440,293.7,349.2,440,349.2,392,493.9,392,329.6],.36,4)}[md];o=np.zeros(n+3*R);k=0
    while int(k*Q[1]*R)<n:
        f=Q[0][k%len(Q[0])]
        if f:
            tt=np.arange(int(1.3*R))/R;x=np.sin(2*np.pi*f*tt+.5*np.sin(4*np.pi*f*tt)*np.exp(-tt*9))*np.exp(-tt*Q[2]);p=int(k*Q[1]*R);o[p:p+len(x)]+=x
        k+=1
    o=o[:n];f=min(n//3,int(1.2*R));o[:f]*=np.linspace(0,1,f);o[-f:]*=np.linspace(1,0,f);return o*.024
st={i:s for i,s,_ in T}
for a0,b0,md in((0,5,'tense'),(5,16,'fun'),(17,21,'tense'),(24,44,'fun'),(44,57,'fun'),(57,60,'warm'),(60,80,'fun'),(81,92,'quiet'),(98,101,'quiet'),(101,107,'fun'),(109,126,'quiet'),(131,149,'quiet'),(149,153,'tense'),(173,192,'warm'),(192,202,'fun'),(202,220,'fun'),(220,238,'warm')):
    s=st[a0];e=st.get(b0,len(m)/R);q=bed(int((e-s)*R),md);p=int(s*R);m[p:p+len(q)]+=q[:len(m)-p]
sf.write(WA+'master.wav',np.clip(m,-.98,.98),R);json.dump(dict(lines=T,fx=[(round(p,2),i,len(y)) for p,y,i in P],length=len(m)/R),open(WA+'times.json','w'));print('minutes',round(len(m)/R/60,2))
bad=[]
for p,y,i in P:
    if len(y)<100:continue
    w=next(e for k,_,e in T if k==i);n=next((s for k,s,_ in T if k>i),1e9);lim=1.0 if len(y)==int(1.3*R) else len(y)/R-.35
    if p<w+.09 or (p+min(lim,.6)>n+.02):bad.append((i,round(p-w,2),round(n-p,2)))
print('sounds too close to talking:',bad)
