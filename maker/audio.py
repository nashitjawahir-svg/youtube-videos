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
def room(x,sec,wet):  # soft echo of a real space
    n=int(sec*SR); ir=rng.normal(size=n)*np.exp(-np.arange(n)/SR*6.9/sec); ir/=np.sqrt((ir**2).sum()); N=len(x)+n
    return x+wet*lp(np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(ir,N),N)[:len(x)],4500)
def strings(f,n,k=0):  # one thin glassy held note, slowly shimmering
    t=np.arange(n)/SR; o=np.zeros(n)
    for d in (-.0016,.0019):
        ph=2*np.pi*f*(1+d)*t+.9*np.sin(2*np.pi*(4.3+.23*k)*t+k*1.7)*min(1,f/700)
        o+=sum(a*np.sin(h*ph+h*k) for h,a in ((1,1),(2,.5),(3,.26),(4,.13),(5,.08),(6,.05)) if h*f<11000)
    return o*(.78+.22*np.sin(2*np.pi*(.13+.031*k)*t+k))
def eerie(n,hits):  # background for the Shorts: high, thin, quiet, no bass (owner's reference, 1 January 2027)
    chords=((293.7,349.2,440,698.5),(293.7,370,466.2,740),(277.2,349.2,466.2,698.5),(293.7,349.2,415.3,830.6)); seg=5.5; L=np.zeros(n); R=np.zeros(n)
    for b in range(int(n/SR/seg)+1):
        i=int(b*seg*SR); m=min(n-i,int(seg*1.35*SR))
        if m<SR//4: break
        q=np.arange(m)/SR; w=np.minimum(1,q/1.3)*np.minimum(1,np.maximum(0,(seg*1.35-q)/1.9))
        for k,f in enumerate(chords[b%4]):
            x=strings(f,m,k+b)*w*(.5,.8,.9,.75)[k]; pan=(-.16,.12,-.08,.2)[k]; L[i:i+m]+=x*(1-pan); R[i:i+m]+=x*(1+pan)
    air=rng.normal(size=n); air=lp(air,5200)-lp(air,1800); t=np.arange(n)/SR
    g=np.ones(n)
    for h in hits: g*=1-np.clip(np.minimum((t-h+1.0)/.5,(h+2.2-t)/1.6),0,1)  # falls silent just before a scare
    return [room(x+.05*air,1.9,.45)*g for x in (L,R)]
def sfx(name):
    T=lambda s:np.arange(int(s*SR))/SR
    if name=='slam':  # deep soft thud with a room tail, no crack
        t=T(2.2); x=np.sin(2*np.pi*(40*t+1.6*(1-np.exp(-t*18))))*np.exp(-t*3.4)*np.minimum(1,t/.006)+1.6*lp(rng.normal(size=len(t)),170)*np.exp(-t*9); return .95*room(x,1.4,.35)
    if name=='knock':
        o=np.zeros(int(1.3*SR))
        for i in range(3):
            t=T(.2); h=np.sin(2*np.pi*140*t)*np.exp(-t*38)+.6*lp(rng.normal(size=len(t)),700)*np.exp(-t*60); s=int(i*.33*SR); o[s:s+len(h)]+=h
        return o*.9
    if name=='creak':
        t=T(1.7); f=190+70*np.sin(t*2.3)+25*np.sin(t*17); p=np.cumsum(f)/SR; g=(np.sin(2*np.pi*(14+6*np.sin(t*3))*t)>0)*1.; return .28*lp(np.sign(np.sin(2*np.pi*p))*(.4+.6*g),1500)*np.sin(np.pi*t/1.7)
    if name=='sting':  # the eerie strings lean in all at once over a low hit, then fade
        t=T(3.2); x=sum(strings(f,len(t),k)*g for k,(f,g) in enumerate(((587.3,1),(622.3,.8),(880,.6),(932.3,.5),(1244.5,.25))))
        x=room(x*np.minimum(1,t/.05)*np.exp(-np.maximum(0,t-.5)*1.5),1.8,.5); return .55*x/np.abs(x).max()+.6*np.sin(2*np.pi*43*t)*np.exp(-t*3)*np.minimum(1,t/.01)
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
    if name=='pop':
        t=T(.16); return .4*np.sin(2*np.pi*(320*t+1500*t*t))*np.exp(-t*24)
    if name=='flush':
        t=T(2.6); x=lp(rng.normal(size=len(t)),1500); g=lp(rng.normal(size=len(t)),350)*(1+.6*np.sin(2*np.pi*9*t))
        return (.35*x+1.1*g)*np.minimum(1,t/.15)*np.exp(-np.maximum(0,t-1.1)*2.2)
    raise SystemExit(f'unknown sfx: {name}')
# The cast. pitch <1 = deeper, band = small speaker, wet = echo, low = extra octave-down layer
CAST={
 # hero and girl were chosen by the owner from a voice test (1 January 2027): do not change them
 'hero':dict(voice='am_fenrir',speed=1.1,pitch=1.17,comp=2.2,air=.25),
 'creepy':dict(voice='am_fenrir',speed=.88,pitch=1.04,comp=2,wet=.16),
 'monster':dict(voice='am_onyx',speed=.78,pitch=.76,wet=.3,low=.4,drive=1.8,rumble=.22,color='#ff4b3e',beat=.45),
 'announcer':dict(voice='bf_emma',speed=.92,band=1,wet=.05,color='#ffb84d',beat=.3),
 'badannouncer':dict(voice='bf_emma',speed=.8,pitch=.8,band=1,wet=.2,low=.25,drive=1.5,color='#ff4b3e',beat=.4),
 'intercom':dict(voice='am_fenrir',speed=.95,pitch=1.1,band=1,wet=.04,color='#9fd0ff',beat=.35),
 'device':dict(voice='af_heart',speed=.95,band=1,color='#9fd0ff',beat=.35),
 'quote':dict(voice='am_onyx',speed=.88,wet=.08,color='#ffd23f',beat=.5),  # a character's line in commentary videos
 'dad':dict(voice='bm_george',speed=.95,color='#c8f0a0',beat=.3),
 'girl':dict(voice='af_bella',speed=1.04,pitch=1.1,comp=1.5,wet=.03,color='#ffc46b',beat=.3),
 'mum':dict(voice='bf_isabella',speed=.95,color='#f7b8e0',beat=.3),
}
for n,o in story.get('cast',{}).items(): CAST[n]={**CAST.get(n,{}),**o}  # a story can add or change voices
def comp(a,ratio):  # even out loud and quiet words, like a close studio mic
    e=np.sqrt(np.maximum(1e-9,lp(a*a,14))); g=np.clip(e/max(1e-4,np.percentile(e,90)),.08,2)**(1/ratio-1); return a*np.minimum(g,3)
def speak(text,mode):
    m=CAST[mode]; p=m.get('pitch',1)
    a,sr=k.create(text,voice=m.get('voice',story.get('voice','am_michael')),speed=m.get('speed',story.get('speed',.96))/p,lang='en-us'); assert sr==SR
    nz=np.flatnonzero(np.abs(a)>.01); a=a[max(0,nz[0]-400):nz[-1]+1200]; a=a/np.abs(a).max()
    rs=lambda x,q:np.interp(np.arange(0,len(x)-1,q),np.arange(len(x)),x)
    if p!=1: a=rs(a,p)
    if m.get('low'):  # same words one register lower, squeezed back to the same length by overlap-add
        b=rs(a,.7); n0=len(a); win=1200; hop=600; w=np.hanning(win); o=np.zeros(n0+win)
        for i in range(0,n0,hop):
            j=int(i/n0*(len(b)-win-400)); 
            if i:  # align grains so the layer stays smooth
                ref=o[i:i+hop]; j+=max(range(0,400,8),key=lambda d:float(np.dot(b[j+d:j+d+hop],ref)))
            o[i:i+win]+=b[j:j+win]*w
        a=a+m['low']*o[:n0]
    if m.get('comp'): a=comp(a,m['comp']); a=a+m.get('air',0)*(a-lp(a,2600)); a=a/np.abs(a).max()
    if m.get('drive'): a=np.tanh(a*m['drive'])
    if m.get('band'): a=lp(a,3000); a=a-lp(a,420); a=np.tanh(a*2.2)
    d=len(a)
    if m.get('rumble'): t=np.arange(d)/SR; a=a+m['rumble']*np.sin(2*np.pi*41*t)*np.sin(np.pi*t/t[-1])
    if m.get('wet'):
        n=int(.9*SR); ir=rng.normal(size=n)*np.exp(-np.arange(n)/SR*6); ir/=np.sqrt((ir**2).sum()); z=np.pad(a,(0,n)); N=len(z)+n
        a=z+m['wet']*lp(np.fft.irfft(np.fft.rfft(z,N)*np.fft.rfft(ir,N),N)[:len(z)],2600)
    return a/np.abs(a[:d]).max()*.9,d/SR
def parts(lines):  # "[monster] text" switches voice; same-voice lines are joined, then cut into sentences
    out=[]
    for l in lines:
        g=re.match(r'\[(\w+)\]\s*(.*)',l); mode,t=(g[1],g[2]) if g else ('hero',l)
        if mode not in CAST: raise SystemExit(f'unknown voice: {mode}')
        if out and out[-1][0]==mode: out[-1][1].append(t)
        else: out.append([mode,[t]])
    return [(m,x) for m,ts in out for x in sentences(ts)]
def sentences(lines):
    # lines are joined, then cut only where a sentence really ends, so commas stay inside one breath
    return [x for x in re.split(r'(?<=[.!?…])\s+',' '.join(lines).strip()) if x]
def pause(x):  # silence after a sentence
    if x[-1] in ',:': return .12
    return story.get('pause',1)*(.75 if x.endswith(('…','...')) else .65 if x[-1]=='?' else .42 if len(x.split())<=2 else .55)
hits=[];marks=[];clips=[];fx=[];scenes=[];words=[];now=0.
for sc in story['scenes']:
    st=now; now+=sc.get('before',.08)
    last='hero'
    for mode,line in parts(sc.get('say',[])):
        if mode!=last: now+=max(CAST[mode].get('beat',.2),CAST[last].get('beat',.2))
        last=mode; a,d=speak(line,mode); col=CAST[mode].get('color')
        ws=line.split(); w=[len(re.sub(r'\W','',x))+1.6+(2.5 if x[-1] in '.,!?…:;' else 0) for x in ws]
        c=now; tot=sum(w)
        # caption groups: up to 3 words, broken at punctuation
        g=[]
        for x,y in zip(ws,w):
            e=c+d*y/tot; g.append([x,round(c,3),round(e,3),col]); c=e
            if len(g)==3 or x[-1] in '.,!?…:;': words.append(g); g=[]
        if g: words.append(g)
        clips.append((now,a)); marks.append((now,now+d,mode)); now+=d+pause(line)
    now+=sc.get('after',0)
    now=max(now,st+sc.get('min',0))
    for s in sc.get('sfx',[]):
        if s['name'] in('sting','slam'): hits.append(st+s.get('at',0) if s.get('at',0)>=0 else now+s['at'])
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
if story.get('music'):  # quiet bed for long videos: slow chords and a soft pulse, ducked under the voice
    bar=3.2; m=np.zeros(n)
    for b in range(int(t[-1]/bar)+1):
        f0=[110,87.31,130.81,98][b%4]; i=int(b*bar*SR); q=t[:int(bar*1.25*SR)]; w=np.sin(np.pi*q/q[-1])**.7
        add(m,b*bar,.05*w*sum(np.sin(2*np.pi*f0*r*q)/(1+j) for j,r in enumerate((1,1.5,2,3))))
        for h in range(4): q2=t[:int(.3*SR)]; add(m,(b+h/4)*bar,.13*np.sin(2*np.pi*(50*q2+3*(1-np.exp(-q2*30))/1.5))*np.exp(-q2*14))
    act=lp((np.abs(v)>.01)*1.,3); drone=drone+m*story['music']*(1-.45*np.clip(act,0,1))
eb=story.get('bed',0 if story.get('format')=='long' else 1)
mix=v/max(.01,np.abs(v).max())*.8+e*.5+drone*story.get('drone',0 if eb else 1)*np.minimum(1,(t[-1]-t)/1.)
if eb:
    act=np.abs(v)>.02*np.abs(v).max(); ref=np.sqrt((v[act]**2).mean())/np.abs(v).max()*.8
    B=eerie(n,hits); k2=ref*10**(-19/20)*eb/np.sqrt((((B[0]+B[1])/2)**2).mean()); mix=np.stack([mix+k2*x*np.minimum(1,t/.4) for x in B],1)
os.makedirs(out,exist_ok=True); sf.write(f'{out}/audio.wav',mix/max(1,np.abs(mix).max()/.95),SR)
json.dump(dict(duration=n/SR,scenes=scenes,words=words),open(f'{out}/timeline.json','w'))
print(f'{n/SR:.1f}s, {len(scenes)} scenes')
print('pauses:',' '.join(f'{b[0]-a[1]:.2f}' for a,b in zip(marks,marks[1:])))
print('voices:',' '.join(m for _,_,m in marks))
