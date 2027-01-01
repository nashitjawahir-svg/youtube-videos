"""Livelier narrators: widens the natural rise and fall without changing the voice itself. -> out/narr/*.mp3"""
import sys,json,os,subprocess
O='out/narr/';sys.argv=['x',O+'s.json',O]
src=open('../maker/audio.py').read();exec(src[:src.index('hits=[];marks=[]')])
import pyworld as pw
T=open('narr.py').read();exec(T[T.index('L=['):T.index('\nfor n,v')])
def lively(a,mid,wide):
    a=a.astype(np.float64);f,t=pw.harvest(a,SR,f0_floor=65,f0_ceil=420);sp=pw.cheaptrick(a,f,t,SR);ap=pw.d4c(a,f,t,SR);v=f>0;m=np.exp(np.median(np.log(f[v])));g=f.copy();g[v]=np.clip(mid*(f[v]/m)**wide,80,400);return pw.synthesize(g,sp,ap,SR),12*np.std(np.log2(f[v]/m)),m
for n,v,sp,mid,w in(('1',"am_michael",1.06,150,1.5),('2','am_puck',.95,165,1.4),('3','am_fenrir',.95,170,1.4),('4','bm_lewis',1.04,140,1.5),('5','af_heart',1.02,205,1.25)):
    CAST['n']=dict(voice=v,speed=sp);x=np.concatenate([y for l,g in L for y in(speak(l,'n')[0][:-700],np.zeros(int(g*SR)))]);y,s0,m0=lively(x,mid,w);y=comp(y,1.5);sf.write(O+'t.wav',y/np.abs(y).max()*.9,SR)
    subprocess.run(['ffmpeg','-y','-v','error','-i',O+'t.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','160k',O+f'Narrator-{n}.mp3'],check=True);print(n,v,'sec',round(len(y)/SR,1),'was',round(m0),'Hz spread',round(s0,1),'-> ',mid,'Hz',round(s0*w,1),flush=True)
