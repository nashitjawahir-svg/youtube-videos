"""Voices, tune and effects for the 10 second test clip -> out/snip/audio.wav + t.json"""
import sys,json,os
O='out/snip/';json.dump(dict(scenes=[]),open(O+'s.json','w'));sys.argv=['x',O+'s.json',O]
src=open('../maker/audio.py').read();exec(src[:src.index('hits=[];marks=[]')])
for c in CAST.values():c['speed']=c.get('speed',.96)*.93  # owner, 1 Jan 2027: everyone a little slower
L=[('hero','My little sister asked for a pet.',.12),('mum',"Fine. But only a small one!",.16),('girl','He is small.',.16),('hero',"That's probably normal.",None)]
T=12.;n=int(T*SR);v=np.zeros(n);e=np.zeros(n);mu=np.zeros(n);t=np.arange(n)/SR
def add(b,at,a):
    i=int(at*SR);m=min(len(a),n-i);b[i:i+m]+=a[:m]
now=.05;W=[];M=[]
for i,(c,x,g) in enumerate(L):
    a,d=speak(x,c);add(v,now,a*(1 if c=='hero' else .95));ws=x.split();w=[len(q)+1.6 for q in ws];p=now
    for q,y in zip(ws,w):W.append((q,round(p,3),round(p+d*y/sum(w),3),c));p+=d*y/sum(w)
    M.append((c,round(now,3),round(now+d,3)));now+=d+(g or 0)
    if i==2:Q=now+.8;now=Q+1.5     # crane up, then the quack
E_=now;bonk=E_+.6;end=bonk+.95
def quack(f,d,r):
    m=int(d*SR);q=np.arange(m)/SR;f0=f*(1+.25*np.exp(-q*18)-.22*q/d)*(1+.02*np.sin(2*np.pi*23*q));ph=2*np.pi*np.cumsum(f0)/SR;s=sum(np.sin(h*ph)/h**.55*sum(np.exp(-((h*f-F*r)/(B*r))**2)*g for F,B,g in((950,260,1),(1750,300,.8),(2700,400,.35))) for h in range(1,40) if h*f<11000)
    s*=np.minimum(1,q/.012)*np.minimum(1,(d-q)/.09);return np.tanh(2.2*s/np.abs(s).max())
def pluck(f,d=.5):
    q=np.arange(int(d*SR))/SR;return(np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*f*4*q)*np.exp(-q*30)+.2*np.sin(4*np.pi*f*q))*np.exp(-q*9)*np.minimum(1,q/.003)
rv=M[2][2]
# cheerful tune until the reveal
ch=((261.6,329.6,392),(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7));b=.25;k=0;tt=.05
while tt<rv-.05:
    c=ch[(k//4)%4];add(mu,tt,.5*pluck(c[(0,1,2,1)[k%4]]*2));
    if k%2==0:add(mu,tt,.55*pluck(c[0]/2,.35))
    else:add(mu,tt,.1*rng.normal(size=1400)*np.exp(-np.arange(1400)/260))
    k+=1;tt+=b
add(mu,rv-.02,.6*pluck(196,.8)*np.sin(1+np.arange(int(.8*SR))/SR*26)) # tune wobbles out
def thud(g=1):q=np.arange(int(.7*SR))/SR;return g*(np.sin(2*np.pi*(46*q+4*(1-np.exp(-q*22))))*np.exp(-q*7)+.35*lp(rng.normal(size=len(q)),300)*np.exp(-q*14))
def wh(d,g):m=int(d*SR);x=rng.normal(size=m);x=lp(x,2600)-lp(x,500);return g*x*np.sin(np.pi*np.arange(m)/m)**2
add(e,rv+.08,wh(.55,.5));add(e,Q,1.0*room(np.pad(quack(150,.62,.72),(0,SR//2)),.8,.25)[:int(1.1*SR)]);add(e,Q,thud(.7))
for a in(M[1][1],M[2][1],M[3][1]-.06):add(e,max(0,a-.06),wh(.12,.16)) # soft swish on cuts
add(e,M[3][1]-.35,wh(.3,.25))
q=np.arange(int(.22*SR))/SR;sq=np.sin(2*np.pi*np.cumsum(900+900*np.sin(np.pi*q/.22))/SR)*np.sin(np.pi*q/.22)**.6
add(e,bonk,.5*sq);add(e,bonk,thud(.35));add(e,bonk+.16,.45*quack(430,.16,1.25))
for i,f in enumerate((392,329.6,261.6)):add(mu,bonk+.12+i*.1,.55*pluck(f*2,.4))
# garden: air and a few birds all the way through
air=lp(rng.normal(size=n),1500)-lp(rng.normal(size=n),300);amb=.012*air/air.std()
for at in(.6,1.9,3.4,5.0,6.6,8.2,9.6):
    for j in range(3):q=np.arange(int(.07*SR))/SR;add(amb,at+j*.11,.035*np.sin(2*np.pi*np.cumsum(3300+j*260+900*np.sin(np.pi*q/.07))/SR)*np.sin(np.pi*q/.07))
m=int(end*SR);act=np.clip(lp((np.abs(v)>.02)*1.,4),0,1);x=(v*.8+e*.55+mu*.16*(1-.3*act)+amb)[:m];x*=np.minimum(1,(end-t[:m])/.04);x=np.tanh(x*1.1)
sf.write(O+'audio.wav',x/np.abs(x).max()*.93,SR);hop=SR//24;lev=[float(np.sqrt((v[i*hop:(i+1)*hop]**2).mean())) for i in range(int(end*24)+1)]
json.dump(dict(end=end,words=W,marks=M,quack=Q,bonk=bonk,lev=lev),open(O+'t.json','w'));print('length',round(end,2),M,'quack',round(Q,2),'bonk',round(bonk,2))
