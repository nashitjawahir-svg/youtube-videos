"""Clear voice + natural delivery: our clear voice says each sentence, then follows the tune and timing of a natural take.
blend.py <takes name> <chosen k,k,k,k> <kokoro voice> <speed> <middle pitch Hz> <out name>"""
import sys,json,os,subprocess
A=sys.argv[1:];O='out/narr/';sys.argv=['x',O+'s.json',O]
T=open('narr3.py').read().replace("'t.wav'","f't-{A[5]}.wav'");exec(T[:T.index('for n,v,sp,up,w in')])
from scipy.ndimage import gaussian_filter1d as G1
AL="Then the bus driver looks at you.|So you look at the toast.|And you offer him some."
TX=["What if saying I'm on my way actually worked?|It's nine in the morning, and you're in bed.","Your friend Jaz texts you: where are you?|You type, on my way.","And now, you're on your way.|Still in your pyjamas, still holding the toast.","The bus driver looks at you.|You look at the toast.|You offer him some."]
name,ks,v,sp,mid,out=A[0],[int(x) for x in A[1].split(',')],A[2],float(A[3]),float(A[4]),A[5]
def feat(x):
    m=pm.Sound(x,SR).to_mfcc(number_of_coefficients=12,window_length=.025,time_step=.01).to_array()[1:];m=(m-m.mean(1,keepdims=True))/(m.std(1,keepdims=True)+1e-6);return np.hstack([m.T,G1(np.gradient(m,axis=1),1).T*1.5])
def dtw(a,b):
    D=np.sqrt(((a[:,None]-b[None])**2).sum(2));n,m=D.shape;C=np.full((n+1,m+1),1e18);C[0,0]=0
    for i in range(1,n+1):
        for j in range(max(1,int(i*m/n)-90),min(m,int(i*m/n)+90)+1):C[i,j]=D[i-1,j-1]+min(C[i-1,j-1],C[i-1,j]+.6,C[i,j-1]+.6)
    i,j=n,m;M=np.zeros(n);c=np.zeros(n)
    while i>0 and j>0:
        M[i-1]+=j-1;c[i-1]+=1;k=int(np.argmin([C[i-1,j-1],C[i-1,j],C[i,j-1]]));i-=k!=2;j-=k!=1
    return G1(M/np.maximum(c,1),3)
def f0(x):return pm.Sound(x,SR).to_pitch_ac(time_step=.01,pitch_floor=65,pitch_ceiling=420,voicing_threshold=.45).selected_array['frequency']
Z=[];gaps=[]
for gi,k_ in enumerate(ks):
    S=(AL if k_>=20 and gi==3 else TX[gi]).split('|');ref,_=sf.read(O+f'takes-{name}/{gi}-{k_}.wav');Fr=f0(ref);vv=Fr>0;md=np.exp(np.median(np.log(Fr[vv])));tt=np.arange(len(Fr));st=G1(np.interp(tt,tt[vv],12*np.log2(Fr[vv]/md)),2)
    cl=[clean(s,v,sp) for s in S];gp=int(.15*SR);joined=np.concatenate([y for c in cl for y in(c,np.zeros(gp))]);M=dtw(feat(joined+rng.normal(size=len(joined))*1e-4),feat(ref));off=0
    for si,c in enumerate(cl):
        a0=int(off/SR*100);n=len(c)//240;mp=np.interp(np.arange(n)+a0,np.arange(len(M)),M);off+=len(c)+gp
        rate=np.clip(G1(np.gradient(mp),9),.72,1.38);s=pm.Sound(c,SR);m=call(s,'To Manipulation',.01,65,420);p=call(m,'Extract pitch tier');d=call(m,'Extract duration tier');N=call(p,'Get number of points');ts=[call(p,'Get time from index',i) for i in range(1,N+1)];own=np.array([call(p,'Get value at index',i) for i in range(1,N+1)]);own=12*np.log2(own/np.median(own));call(p,'Remove points between',0,len(c)/SR)
        for x,o_ in zip(ts,own):call(p,'Add point',x,float(mid*2**(np.clip(np.interp(np.interp(x*100,np.arange(n),mp),tt,st),-7,9)/12)))
        for i in range(0,n,4):call(d,'Add point',i/100,float(rate[i]))
        call([p,m],'Replace pitch tier');call([d,m],'Replace duration tier');y=call(m,'Get resynthesis (overlap-add)').values[0];y[:150]*=np.linspace(0,1,150);y[-1200:]*=np.linspace(1,0,1200)**2;Z.append(y);gaps.append(.25 if si<len(cl)-1 else .36)
Z=even(Z);x=np.concatenate([y for a,g in zip(Z,gaps) for y in(a,np.zeros(int(g*SR)))]);print(out,'seconds',round(len(x)/SR,1),'clear',round(hnr(x),1),fin(x,out),flush=True)
