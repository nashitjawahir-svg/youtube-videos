"""script.py -> out/<n>.wav + out/<n>.json for one story, or `join`. All sounds are made here, nothing sampled."""
import sys,json,os
import numpy as np,soundfile as sf
P='/home/user/youtube-videos/';O=P+'horror5/out/';os.makedirs(O,exist_ok=True)
open(O+'_e.json','w').write('{"scenes":[]}');arg=sys.argv[1];sys.argv=['x',O+'_e.json',O]
src=open(P+'maker/audio.py').read();exec(src[:src.index('hits=[];marks=[]')].replace("lang='en-us'","lang=m.get('lang','en-us')"))
from script import ST
CAST.update({
 'hero':dict(voice='bm_lewis',lang='en-gb',speed=1.05,comp=1.8,wet=.02),  # owner picked voice 3 of six for this video, 1 January 2027
 'oldlady':dict(voice='bf_isabella',lang='en-gb',speed=.72,pitch=.86,wet=.5,drive=1.3,comp=1.6,color=1),
 'mumflat':dict(voice='bf_isabella',lang='en-gb',speed=.84,pitch=1.0,wet=.06,color=1),
 'mumfar':dict(voice='bf_isabella',lang='en-gb',speed=.95,pitch=.98,wet=.75,color=1),
 'dadfar':dict(voice='bm_george',lang='en-gb',speed=.95,pitch=.97,wet=.75,color=1),
 'copy':dict(voice='bm_lewis',lang='en-gb',speed=.84,pitch=.96,wet=.3,low=.22,color=1),
 'knockat':dict(voice='bm_lewis',lang='en-gb',speed=.95,wet=.35,color=1),
 'phonegirl':dict(voice='af_bella',speed=1.02,pitch=1.1,band=1,color=1),
 'girl':{**CAST['girl'],'color':1}})
T=lambda s:np.arange(int(s*SR))/SR;nz=lambda t:rng.normal(size=len(t));bp=lambda x,a,b:lp(x,b)-lp(x,a)
def FX(n):
    if n in('click',):t=T(.12);return .5*bp(nz(t),900,5000)*np.exp(-t*90)+.5*np.sin(2*np.pi*170*t)*np.exp(-t*60)
    if n=='buzz_on':
        t=T(.9);g=np.array([1 if (x<.05 or .12<x<.16 or x>.3) else 0 for x in t]);return .22*g*np.exp(-np.maximum(0,t-.35)*4)*(np.sign(np.sin(2*np.pi*100*t))*.5+bp(nz(t),1500,6000))+np.pad(FX('click'),(0,len(t)-len(T(.12))))
    if n=='swell':t=T(3);x=sum(strings(f,len(t),k) for k,f in enumerate((233,247,311,329,466,494)));x=room(x/np.abs(x).max(),1.5,.4);return .5*x*np.minimum(1,t/1.5)**1.6*np.minimum(1,(3-t)/1.0)
    if n=='stab':t=T(2.6);x=sum(strings(f*(1+.03*np.exp(-0)),len(t),k) for k,f in enumerate((415,440,466,622,659,932,988)));x=room(x/np.abs(x).max()*np.exp(-t*1.5),1.5,.4);return .75*x+.7*np.sin(2*np.pi*(38*t))*np.exp(-t*2.5)
    if n in('scream','scream2'):
        t=T(1.6);r=1+(.25*np.sin(2*np.pi*31*t));f0=(620 if n=='scream' else 480)*(1+.35*np.minimum(1,t/.25)-.25*t/1.6);ph=2*np.pi*np.cumsum(f0*(1+.04*bp(nz(t),5,40)*12))/SR
        v=sum(np.sin(h*ph)*a for h,a in((1,1),(2,.9),(3,.8),(4,.5),(5,.45),(7,.25)))*(.6+.4*np.sign(np.sin(2*np.pi*(57*t))));x=np.tanh(1.6*(.5*v*r+1.0*bp(nz(t),900,6500)))
        x=x+1.1*np.sin(2*np.pi*(45*t+2*(1-np.exp(-t*12))))*np.exp(-t*3);x*=np.minimum(1,t/.004)*np.minimum(1,(1.6-t)/.5);return room(x,1.1,.35)
    if n=='thud':return sfx('slam')
    if n=='bang':t=T(1.2);return room((1.5*lp(nz(t),900)*np.exp(-t*22)+np.sin(2*np.pi*70*t)*np.exp(-t*14))*1.2,.7,.5)
    if n=='brakes':t=T(1.6);f=980+120*np.sin(t*9)-160*t;return (.28*np.sin(2*np.pi*np.cumsum(f)/SR+2*bp(nz(t),20,200))+.5*bp(nz(t),500,2600))*np.minimum(1,t/.06)*np.minimum(1,(1.6-t)/.35)
    if n=='horn':t=T(1.1);x=sum(np.sign(np.sin(2*np.pi*f*t)) for f in(415,523));return room(.3*lp(x,2600)*np.minimum(1,t/.02)*np.minimum(1,(1.1-t)/.05),1.6,.35)
    if n=='powerdown':t=T(1.1);return .8*np.sin(2*np.pi*np.cumsum(150*np.exp(-t*2.2))/SR)*np.exp(-t*2)+np.pad(FX('click'),(0,len(t)-len(T(.12))))
    if n=='static':t=T(1.7);g=(bp(nz(t),3,14)>0);return .3*bp(nz(t),1200,8000)*(.3+.7*g)*np.minimum(1,(1.7-t)/.3)
    if n in('creakdoor','creak'):
        t=T(2.4 if n=='creakdoor' else 1.1);d=t[-1];rate=18+26*np.sin(np.pi*t/d)**2+6*np.sin(t*5);p=np.cumsum(rate)/SR;im=np.diff(np.floor(p),prepend=0);ir=T(.05);b=sum(np.sin(2*np.pi*f*ir)*np.exp(-ir*k) for f,k in((430,70),(910,90),(1660,120)));x=np.convolve(im*(.6+.4*rng.random(len(t))),b)[:len(t)];return room(.45*x*np.sin(np.pi*t/d)**.5,1.2,.5)
    if n in('stepsfar','steps1','run','slaps'):
        N,g,L=dict(stepsfar=(4,.62,2.9),steps1=(1,.5,.8),run=(7,.24,2.1),slaps=(5,.31,2.1))[n];o=np.zeros(int(L*SR))
        for i in range(N):
            t=T(.2);h=lp(nz(t),260)*np.exp(-t*26)*6+bp(nz(t),700,2800)*np.exp(-t*(70 if n!='slaps' else 40))*(.25 if n!='slaps' else 1.1);s=int((i*g+(.07*(i%2) if n=='slaps' else 0))*SR);o[s:s+len(h)]+=h*(.8+.2*rng.random())
        return room(o*.5,1.5 if n=='stepsfar' else .6,1.1 if n=='stepsfar' else .35)
    if n=='whisper':
        t=T(2.2);e=np.clip(bp(nz(t),1,7)*9,0,1);x=sum(bp(nz(t),f,f*1.35)*np.clip(bp(nz(t),1,8)*10,0,1) for f in(700,1500,2500,4200));return room(.55*x*e*np.sin(np.pi*t/2.2),1.4,.6)
    if n=='breath':t=T(2.6);g=np.exp(-((t-.6)/.33)**2)+.8*np.exp(-((t-1.75)/.42)**2);x=bp(nz(t),350,1300)+.6*bp(nz(t),1900,2900)*(t>1.2);return 1.1*x*g*(1+.5*np.sin(2*np.pi*27*t)*(t>1.2))
    if n.startswith('callbell'):t=T(.95);f={'callbell':880,'callbell2':932,'callbell3':830}[n];g=((t%.48)<.3);return room(.26*lp(g*1.,300)*(np.sin(2*np.pi*f*t)+.45*np.sin(2*np.pi*f*3*t)+.2*np.sin(2*np.pi*f*5.02*t)),1.3,.45)
    if n=='springs':t=T(1.2);o=sum(np.sin(2*np.pi*(f*t+14*np.sin(t*40)/40))*np.exp(-t*k)*a for f,k,a in((310,6,.5),(520,8,.4),(1130,9,.3),(1790,12,.2)));return room(.6*o+.8*lp(nz(t),300)*np.exp(-t*12),1,.4)
    if n=='shutter':t=T(1.9);return room(.5*bp(nz(t),250,2600)*(.4+.6*(np.sin(2*np.pi*17*t)>0))*np.minimum(1,t/.1)*np.minimum(1,(1.9-t)/.1),1,.4)
    if n=='scrape':t=T(.8);return room(.6*bp(nz(t),300,1700)*(.5+.5*np.sin(2*np.pi*41*t))*np.sin(np.pi*t/.8),.8,.4)
    if n=='heart':return 1.1*sfx('heartbeat')
    if n=='birds':
        o=np.zeros(int(5*SR))
        for i in range(11):
            t=T(.14+.1*rng.random());f=2600+1500*rng.random();h=.07*np.sin(2*np.pi*(f*t+900*np.sin(t*55)/55*3))*np.sin(np.pi*t/t[-1]);s=int(rng.random()*4.6*SR);o[s:s+len(h)]+=h[:len(o)-s]
        return room(o,.8,.3)
    if n in('tick','tickrev'):
        o=np.zeros(int(2.2*SR))
        for i in range(4):t=T(.05);h=.5*bp(nz(t),1500,6000)*np.exp(-t*130)+.3*np.sin(2*np.pi*1900*t)*np.exp(-t*120);s=int(i*.5*SR);o[s:s+len(h)]+=h
        o=room(o,.5,.3);return o[::-1]*1.3 if n=='tickrev' else o
    if n=='clink':t=T(.8);return .35*sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((2150,9),(3470,14),(5230,20)))
    if n=='detune':t=T(3);d=np.cumsum(1-.12*np.minimum(1,t/2))/SR;return .32*room(sum(np.sin(2*np.pi*f*d)*(1+.3*np.sin(t*9)) for f in(523.3,554.4,784))*np.sin(np.pi*t/3),1.5,.6)
    if n=='tap':t=T(3);return .3*bp(nz(t),700,5200)*(1+.3*bp(nz(t),3,15)*6)*np.minimum(1,t/.2)*np.minimum(1,(3-t)/.5)
    if n=='thunder':t=T(4);return room((2.6*lp(nz(t),120)*np.exp(-t*.9)*(1+.8*np.clip(bp(nz(t),1,5)*9,-1,1))+1.1*bp(nz(t),200,3000)*np.exp(-t*9))*np.minimum(1,t/.01),1.5,.4)
    if n=='buzzphone':t=T(1.1);return .4*((t%.55)<.38)*(np.sign(np.sin(2*np.pi*155*t))*.5+.4*np.sin(2*np.pi*310*t))*.8
    if n=='knock':return room(1.2*sfx('knock'),.6,.3)
    raise SystemExit('sfx '+n)
def bed(kind,n):
    t=np.arange(n)/SR;L,R=[nz(t) for _ in'ab'];sl=lambda p,a=0:.5+.5*np.sin(2*np.pi*t/p+a)
    if kind=='road':e=sum(np.sin(2*np.pi*f*t+.6*np.sin(t*1.3))*a for f,a in((41,.5),(82,.35),(123,.12)));return [.16*e+.9*lp(x,210)*(.8+.3*sl(9))+.10*bp(x,500,2200) for x in(L,R)]
    if kind=='ward':return [.9*bp(x,140,420)*(.35+.8*sl(11,a))+.12*bp(x,900,1600)*sl(7,a) for x,a in((L,0),(R,1.3))]
    if kind=='shop':h=sum(np.sin(2*np.pi*f*t)*a for f,a in((100,.35),(200,.22),(300,.1),(1200,.03),(3000,.012)));return [.11*h+.10*lp(x,500) for x in(L,R)]
    if kind=='mirror':return [.10*lp(x,700)+.02*bp(x,2000,6000) for x in(L,R)]
    if kind=='storm':return [.42*bp(x,700,7000)*(.7+.3*sl(13,a))+.55*lp(x,160) for x,a in((L,0),(R,2))]
def music(kind,n):
    """Grows from nearly nothing to a dense cluster by the end of the story."""
    t=np.arange(n)/SR;u=t/t[-1];o=np.zeros((2,n))
    notes=dict(road=(73.4,110,146.8,155.6,220,233),ward=(138.6,207.7,277.2,293.7,415,440),shop=(98,103.8,196,207.7,392,415),mirror=(261.6,329.6,392,370,523.3,554.4),storm=(55,82.4,87.3,164.8,174.6,311))[kind]
    for k,f in enumerate(notes):
        a=np.clip((u-k*.15)/.3,0,1)**1.3 if kind!='mirror' else (np.clip(1.25-u*1.3,0,1) if k in(0,1,2) else np.clip(u*1.5-.3,0,1))*.8
        x=np.zeros(n);seg=int(20*SR)
        for i in range(0,n,seg):x[i:i+seg]=strings(f*(1-(.03*(i/n) if kind=='mirror' else 0)),min(seg,n-i),k)
        for i in range(seg,n,seg):w=int(.2*SR);g=np.ones(n);q=slice(max(0,i-w),min(n,i+w));x[q]*=np.abs(np.linspace(-1,1,q.stop-q.start))
        p=(-.3,.3,-.15,.15,.4,-.4)[k];x=x*a*(.6+.4*np.sin(2*np.pi*t/(8+k*1.7)+k));o[0]+=x*(1-p);o[1]+=x*(1+p)
    if kind in('storm','shop'):b=.5+(.4 if kind=='shop' else .25)*u;ph=np.cumsum(b)/SR%1;o+=np.sin(2*np.pi*48*t)*np.exp(-ph*7)*u*1.6
    return [room(x,2,.4) for x in o]
def build(i):
    name,kind,shots=ST[i];SC=[];now=0;V=[];F=[];Q=[];tl=[];caps=[];srt=[]
    for sid,lines,o in shots:
        st=now;now+=o.get('before',.1);last='hero'
        for mode,line in parts(lines):
            if mode!=last:now+=.4
            last=mode;a,d=speak(line,mode);V.append((now,a,mode));srt.append((now,now+d+.25,line,mode))
            if CAST[mode].get('color')==1:caps.append((round(now-st,3),round(now-st+d+.35,3),line))
            now+=d+{'.':.6,'!':.55,'?':.6}.get(line[-1],.32)*(.7 if len(line.split())<=2 else 1)
        now=max(now+o.get('after',0)*1.4,st+o.get('min',0))
        for f,at,vol,pan in o.get('sfx',[]):
            if f in('stab','scream','scream2'):SC.append((st if at>=0 else now)+at)
            F.append(((st if at>=0 else now)+at,FX(f)*vol,pan))
        if 'quiet' in o:a,b=o['quiet'];Q.append(((st if a>=0 else now)+a,(st if b>0 or(b==0 and a>=0) else now)+b))
        tl.append(dict(id=sid,a=round(st,3),b=round(now,3),caps=caps));caps=[]
    n=int(now*SR);t=np.arange(n)/SR;v=np.zeros(n);e=np.zeros((2,n))
    def add(b,t0,a):
        j=int(max(0,t0)*SR);m=min(len(a),n-j)
        if m>0:b[j:j+m]+=a[:m]
    for a,x,m in V:add(v,a,x)
    for a,x,p in F:add(e[0],a,x*min(1,1-p));add(e[1],a,x*min(1,1+p))
    act=np.abs(v)>.02;ref=np.sqrt((v[act]**2).mean());rm=lambda X:np.sqrt((((X[0]+X[1])/2)**2).mean())
    B=bed(kind,n);M=music(kind,n);g=np.ones(n)
    for a,b in Q:g*=1-np.clip(np.minimum((t-a)/.03,(b-t)/.03),0,1)
    fade=np.minimum(1,np.minimum(t/.8,(now-t)/.5)) if name!='open' else np.minimum(1,t/.05)
    u=t/now;ml=10**((-25+9*u)/20)
    sw=np.zeros(n)                                  # music climbs for 9 s into each silence or scare, then the cut lands harder
    for a in [a for a,b in Q if a>10]+SC:sw=np.maximum(sw,np.where(t<a,np.clip(1-(a-t)/9,0,1)**1.6,np.clip(1-(t-a)/1.5,0,1)))
    ml=ml*10**(7.5*sw/20);R=np.stack([strings(f,n,k)*np.clip(sw-.15,0,1)*(.75+.25*np.sin(2*np.pi*(5+2.5*sw)*t)) for k,f in enumerate(dict(road=(311,329.6),ward=(587.3,622.3),shop=(830.6,880),mirror=(987.8,1046.5),storm=(622.3,659.3)).get(kind,(311,329.6)))])
    M=M+np.stack([R[0]+.5*R[1],.5*R[0]+R[1]])*(.55*rm(M)/(rm(R)+1e-9))*.6
    duck=1-.35*np.clip(lp(act*1.,2.5),0,1)
    gF=np.ones(n)
    for a,b in Q:gF*=1-np.clip(np.minimum((t-a)/.25,(b-t)/.02),0,1)
    L=[v+.62*e[c]*gF+g*fade*duck*(B[c]*ref*10**(-21/20)/rm(B)+M[c]*ref*ml/rm(M)) for c in(0,1)]
    sf.write(f'{O}{i}.wav',np.stack(L,1)*.5,SR,subtype='FLOAT');json.dump(dict(name=name,dur=n/SR,shots=tl,srt=srt),open(f'{O}{i}.json','w'));print(i,name,round(n/SR,1),'s',sum(len(' '.join(l).split()) for _,l,_ in shots),'words',flush=True)
for c in arg:build(int(c))
