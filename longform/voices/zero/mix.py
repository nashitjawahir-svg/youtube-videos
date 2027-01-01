import sys;sys.path.insert(0,'/home/user/youtube-videos/longform/voices')
from scene import real_cuts
import json,subprocess,numpy as np,soundfile as sf
R=44100;g=np.random.default_rng(3);W='/tmp/claude-0/s/919141991373/scratchpad/zero/'
def load(n):
    subprocess.run(['ffmpeg','-v','error','-y','-i',W+n+'.mp3','-ac','1','-ar','44100',W+n+'.wav'],check=True);a,_=sf.read(W+n+'.wav');a*=.09/np.sqrt((a[np.abs(a)>.02]**2).mean());return a,json.load(open(W+n+'.json'))['voice_segments']
def ding(far=False):
    t=np.arange(int(1.3*R))/R;x=sum(k*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,k,d in((1568,.5,4),(3136,.22,7),(4710,.1,11),(2093,.18,5)))*.34
    return np.convolve(x,np.ones(9)/9,'same')*.55 if far else x
def gavel():
    t=np.arange(int(.35*R))/R;return .5*np.sin(2*np.pi*170*t)*np.exp(-t*28)+.25*g.normal(size=len(t))*np.exp(-t*90)
def clap(s=2.6):
    o=np.zeros(int(s*R))
    for _ in range(900):
        p=int(g.uniform(0,s-.05)*R);L=int(.018*R);o[p:p+L]+=g.normal(size=L)*np.exp(-np.arange(L)/(.003*R))*g.uniform(.02,.09)
    e=np.minimum(1,np.minimum(np.linspace(0,8,len(o)),np.linspace(3,0,len(o))));return np.convolve(o,np.ones(6)/3,'same')*e
def pluck(f,d=.5):
    t=np.arange(int(d*R))/R;return np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*2*f*t)*np.exp(-t*9))*np.exp(-t*7)
def music(n,mood):
    o=np.zeros(n+R);seq=[110,0,130.8,0,123.5,0,110,0] if mood=='tense' else [196,246.9,293.7,246.9,220,261.6,329.6,261.6];st=.42 if mood=='tense' else .27;i=0
    while int(i*st*R)<n:
        f=seq[i%8]
        if f:x=pluck(f);p=int(i*st*R);m=min(len(x),len(o)-p);o[p:p+m]+=x[:m]
        i+=1
    o=o[:n];k=min(n//4,int(.5*R));o[:k]*=np.linspace(0,1,k);o[-k:]*=np.linspace(1,0,k);return o*.028
def build(n,after,end):
    a,S=load(n);o=[];T=[];t=0;fx=[]
    for i,(s0,w1,s1) in enumerate(real_cuts(a,R,S)[:end]):
        x=a[int(s0*R):int(s1*R)].copy();x[:150]*=np.linspace(0,1,150);x[-300:]*=np.linspace(1,0,300);T.append((i,t,t+w1-s0));word=t+w1-s0;o.append(x);t+=len(x)/R
        for y,lead,gap in after.get(i,()):
            fx.append((word+lead,y,i));g=max(0,word+lead+gap-t);o.append(np.zeros(int(g*R)));t+=g
    m=np.concatenate(o+[np.zeros(R)])
    for p,y,_ in fx:
        q=int(p*R);k=min(len(y),len(m)-q);m[q:q+k]+=y[:k]
    return m,T,[(p,i) for p,_,i in fx]
D={2:[(ding(True),.35,.95)],3:[(gavel(),.25,.3),(clap(2.4),.6,2.3)],6:[(ding(),.25,.9)],10:[(ding(True),.3,.9)],12:[(ding(True),.3,.95)]}
m,T,F=build('don',D,14);b=next(s for i,s,_ in T if i==5);c=next(s for i,s,_ in T if i==9)
for x0,x1,md in((0,b,'tense'),(b+4,c,'fun'),(c,len(m)/R,'fun')):
    q=music(int((x1-x0)*R),md);p=int(x0*R);m[p:p+len(q)]+=q[:len(m)-p]
sf.write(W+'don_mix.wav',np.clip(m,-.98,.98),R)
r,TR,_=build('ryan',{2:[(ding(True),.35,1)]},3);q=music(len(r),'tense');sf.write(W+'ryan_mix.wav',np.clip(r+q,-.98,.98),R)
json.dump(dict(don=T,ryan=TR,fx=F,dl=len(m)/R,rl=len(r)/R),open(W+'t.json','w'));print(len(m)/R,len(r)/R,F)

for p,i in F:
    w=next(e for k,_,e in T if k==i);n=next((s for k,s,_ in T if k==i+1),0);print('line',i,'words end',round(w,2),'sound',round(p,2),'next line',round(n,2))
