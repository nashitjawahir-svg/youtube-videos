"""Chooses the best mix of takes: every word right, tunes as varied as possible. pick.py <name> -> out/narr/Real-<name>.mp3"""
import sys,json,itertools,random,subprocess,numpy as np,soundfile as sf,parselmouth as pm
def phr(x):  # tune of every phrase, 16 kHz in
    h=160;n=len(x)//h;e=20*np.log10(np.sqrt((x[:n*h].reshape(-1,h)**2).mean(1))+1e-6);q=e<np.percentile(e,95)-24;f=pm.Sound(x,16000).to_pitch_ac(time_step=.01,pitch_floor=75,pitch_ceiling=400,voicing_threshold=.5).selected_array['frequency'];n=min(n,len(f));S=[];st=0;run=0
    for i in range(n+1):
        if i==n or q[i]:run+=1
        else:
            if run>=12:st=i
            run=0
        if run==12 or i==n:
            if i-run-st>40:S.append((st,i-run+1))
            st=i
    R=[]
    for a,b in S:
        g=f[a:b];v=np.flatnonzero(g>0)
        if len(v)<22:continue
        s=12*np.log2(g[v]/100);s=np.convolve(np.pad(s,4,'edge'),np.ones(9)/9,'valid');u=(v-v[0])/(v[-1]-v[0]);R.append((np.interp(np.linspace(0,1,12),u,s),np.median(s[u>.85])-np.median(s),np.median(s)))
    return R
def score(R):
    C=np.array([r[0]-r[0].mean() for r in R]);c=np.corrcoef(C);return c[np.triu_indices(len(C),1)].mean(),np.mean([r[1]<-1.5 for r in R]),np.std([r[2] for r in R])
if __name__=='__main__':
    n=sys.argv[1];T=f'out/narr/takes-{n}/';r=json.load(open(T+'r.json'));G={}
    for i,k,q,h in r:G.setdefault(i,[]).append((q,k,h))
    K={}
    for i,v in G.items():
        b=max(q for q,_,_ in v);K[i]=[(k,sf.read(T+f'{i}-{k}.wav')[0]) for q,k,_ in v if q>=min(b,.999)];print(n,'group',i,'good takes',len(K[i]) if b>=.999 else 0,'' if b>=.999 else max(v)[2])
    F={(i,k):phr(np.interp(np.arange(0,len(a),1.5),np.arange(len(a)),a)) for i in K for k,a in K[i]}
    best=min(itertools.product(*[[k for k,_ in K[i]] for i in sorted(K)]),key=lambda c:(lambda s:s[0]+.4*abs(s[1]-.6)-.05*min(s[2],3))(score([p for i,k in zip(sorted(K),c) for p in F[i,k]])))
    s=score([p for i,k in zip(sorted(K),best) for p in F[i,k]]);print(n,'chosen',best,'same-tune %.2f, falls %.0f%%, height spread %.1f'%(s[0],100*s[1],s[2]));P=[]
    for i,k in zip(sorted(K),best):
        a=dict(K[i])[k].copy();a[:200]*=np.linspace(0,1,200);a[-1400:]*=np.linspace(1,0,1400)**2;P+=[a*.07/np.sqrt((a[np.abs(a)>.04*np.abs(a).max()]**2).mean()),np.zeros(int(24000*.3))]
    y=np.concatenate(P);y+=np.random.default_rng(1).normal(size=len(y))*10**(-66/20);sf.write(T+'mix.wav',y,24000,subtype='FLOAT');subprocess.run(['ffmpeg','-y','-v','error','-i',T+'mix.wav','-af','aresample=48000:resampler=soxr,highpass=f=70,equalizer=f=320:t=q:w=1:g=-1.5,highshelf=f=8000:g=2,volume=9dB,alimiter=limit=.84:attack=5:release=90:level=disabled','-b:a','256k',f'out/narr/Real-{n}.mp3'],check=True);print(n,'seconds',round(len(y)/24000,1))
