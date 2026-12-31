"""story.json -> build/audio.wav + build/timeline.json (scene times, word times)."""
import json,sys,os,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
D=os.environ.get('YT_CACHE','/opt/ytmaker'); story=json.load(open(sys.argv[1])); out=sys.argv[2]
SR=24000; rng=np.random.default_rng(7)
k=Kokoro(f'{D}/kokoro-v1.0.onnx',f'{D}/voices-v1.0.bin')
def env(n,a,r):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
def lp(x,c):  # FFT low-pass
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(f/c)**4),len(x))
def sfx(name):
    T=lambda s:np.arange(int(s*SR))/SR
    if name=='slam':
        t=T(.9); return .9*np.sin(2*np.pi*(55+60*np.exp(-t*30))*t)*np.exp(-t*7)+.5*lp(rng.normal(size=len(t)),900)*np.exp(-t*22)*3
    if name=='knock':
        o=np.zeros(int(1.3*SR))
        for i in range(3):
            t=T(.2); h=np.sin(2*np.pi*140*t)*np.exp(-t*38)+.6*lp(rng.normal(size=len(t)),700)*np.exp(-t*60); s=int(i*.33*SR); o[s:s+len(h)]+=h
        return o*.9
    if name=='creak':
        t=T(1.7); f=190+70*np.sin(t*2.3)+25*np.sin(t*17); p=np.cumsum(f)/SR; g=(np.sin(2*np.pi*(14+6*np.sin(t*3))*t)>0)*1.; return .28*lp(np.sign(np.sin(2*np.pi*p))*(.4+.6*g),1500)*np.sin(np.pi*t/1.7)
    if name=='sting':
        t=T(2.2); return .3*sum(np.sin(2*np.pi*f*t+3*np.sin(t*31)) for f in (233,247,370,392,740))*env(len(t),.01,.6)*.7
    if name=='heartbeat':
        o=np.zeros(int(2.4*SR))
        for s in (0,.28,1.1,1.38):
            t=T(.22); h=np.sin(2*np.pi*52*t)*np.exp(-t*16); i=int(s*SR); o[i:i+len(h)]+=h
        return o
    if name=='beep':
        t=T(.28); return .22*np.sin(2*np.pi*880*t)*env(len(t),.005,.12)
    if name=='steps':
        o=np.zeros(int(2.2*SR))
        for i in range(4):
            t=T(.16); h=lp(rng.normal(size=len(t)),320)*np.exp(-t*30)*5; s=int(i*.52*SR); o[s:s+len(h)]+=h
        return o*.6
    if name=='static':
        t=T(1.); return .14*rng.normal(size=len(t))*np.sin(np.pi*t)
    if name=='whoosh':
        t=T(.8); return .7*lp(rng.normal(size=len(t)),700)*np.sin(np.pi*t/.8)**2
    if name=='ring':
        t=T(1.6); return .16*(np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t))*((t%.8)<.5)
    if name=='drip':
        t=T(.35); return .55*np.sin(2*np.pi*(700*t+900*t*t))*np.exp(-t*16)
    if name=='bell':
        t=T(1.4); return .3*(np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*2637*t))*np.exp(-t*4)
    if name=='engine':
        t=T(3.); return (.35*lp(np.sign(np.sin(2*np.pi*(46+2*np.sin(t*2))*t)),260)+.5*lp(rng.normal(size=len(t)),150))*np.minimum(1,np.minimum(t/.5,(3-t)/.6))
    raise SystemExit(f'unknown sfx: {name}')
def sentences(lines):
    # lines are joined, then cut only where a sentence really ends, so commas stay inside one breath
    return [x for x in re.split(r'(?<=[.!?…])\s+',' '.join(lines).strip()) if x]
def pause(x):  # silence after a sentence
    return story.get('pause',1)*(.75 if x.endswith(('…','...')) else .65 if x[-1]=='?' else .42 if len(x.split())<=2 else .55)
clips=[];fx=[];scenes=[];words=[];now=0.
for sc in story['scenes']:
    st=now; now+=sc.get('before',.08)
    for line in sentences(sc.get('say',[])):
        a,sr=k.create(line,voice=story.get('voice','am_michael'),speed=story.get('speed',.96),lang='en-us'); assert sr==SR
        nz=np.flatnonzero(np.abs(a)>.01); a=a[max(0,nz[0]-400):nz[-1]+1200]
        ws=line.split(); w=[len(re.sub(r'\W','',x))+1.6+(2.5 if x[-1] in '.,!?…:;' else 0) for x in ws]
        d=len(a)/SR; c=now; tot=sum(w)
        # caption groups: up to 3 words, broken at punctuation
        g=[]
        for x,y in zip(ws,w):
            e=c+d*y/tot; g.append([x,round(c,3),round(e,3)]); c=e
            if len(g)==3 or x[-1] in '.,!?…:;': words.append(g); g=[]
        if g: words.append(g)
        clips.append((now,a)); now+=d+pause(line)
    now+=sc.get('after',0)
    now=max(now,st+sc.get('min',0))
    for s in sc.get('sfx',[]):
        fx.append((st+s.get('at',0) if s.get('at',0)>=0 else now+s['at'],sfx(s['name'])*s.get('vol',1)))
    scenes.append([round(st,3),round(now,3)])
n=int((now+.3)*SR); v=np.zeros(n); e=np.zeros(n)
def add(b,t,a):
    i=int(max(0,t)*SR); m=min(len(a),n-i)
    if m>0: b[i:i+m]+=a[:m]
for t,a in clips: add(v,t,a)
for t,a in fx: add(e,t,a)
t=np.arange(n)/SR
drone=sum(np.sin(2*np.pi*f*t+i)*(1+.5*np.sin(2*np.pi*t/(7+i*2))) for i,f in enumerate((55,55.6,82.4,110.7)))*.018+lp(rng.normal(size=n),180)*.05
mix=v/max(.01,np.abs(v).max())*.8+e*.5+drone*story.get('drone',1)*np.minimum(1,(t[-1]-t)/1.)
os.makedirs(out,exist_ok=True); sf.write(f'{out}/audio.wav',mix/max(1,np.abs(mix).max()/.95),SR)
json.dump(dict(duration=n/SR,scenes=scenes,words=words),open(f'{out}/timeline.json','w'))
print(f'{n/SR:.1f}s, {len(scenes)} scenes')
ends=[(t+len(a)/SR,t2) for (t,a),(t2,_) in zip(clips,clips[1:])]
print('pauses between sentences:',' '.join(f'{b-a:.2f}' for a,b in ends))
