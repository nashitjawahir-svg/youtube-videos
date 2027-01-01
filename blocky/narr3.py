"""Clear narrators: clean voice, no squashing, gentle pitch life (PSOLA), soft edges, faint room tone. -> out/narr/Clear-*.mp3"""
import sys,json,os,subprocess
O='out/narr/';sys.argv=['x',O+'s.json',O]
src=open('../maker/audio.py').read();exec(src[:src.index('hits=[];marks=[]')])
import parselmouth as pm
from parselmouth.praat import call
T=open('narr.py').read();exec(T[T.index('L=['):T.index('\nfor n,v')])
def hnr(a):
    h=pm.Sound(a,SR).to_harmonicity_cc().values;return float(np.median(h[h>-100]))
def clean(l,v,sp):
    a,_=k.create(l,voice=v,speed=sp,lang='en-us');a=a.astype(np.float64);nz=np.flatnonzero(np.abs(a)>.006*np.abs(a).max());a=a[max(0,nz[0]-500):nz[-1]+2400].copy();i,o=240,1400;a[:i]*=np.linspace(0,1,i);a[-o:]*=np.cos(np.linspace(0,np.pi/2,o))**2;return a
def act(a):
    e=np.sqrt(lp(a*a,12).clip(0));return float(np.sqrt((a[e>.1*e.max()]**2).mean()))
def even(Z):  # every sentence equally loud, as one steady gain each
    return [a*(.08/act(a)) for a in Z]
def life(a,up,wide):
    s=pm.Sound(a,SR);m=call(s,'To Manipulation',.01,70,400);p=call(m,'Extract pitch tier');n=call(p,'Get number of points')
    if n<4:return a
    P=[(call(p,'Get time from index',i),call(p,'Get value at index',i)) for i in range(1,n+1)];md=np.exp(np.mean([np.log(f) for _,f in P]));call(p,'Remove points between',0,len(a)/SR)
    for t,f in P:call(p,'Add point',t,float(md*2**(up/12)*(f/md)**wide))
    call([p,m],'Replace pitch tier');return call(m,'Get resynthesis (overlap-add)').values[0]
def fin(x,name):
    bed=rng.normal(size=len(x)+SR//4);bed=lp(bed,2500);bed*=10**(-62/20)/bed.std();y=np.concatenate([x,np.zeros(SR//4)]);y=y/np.abs(y).max()*.85+bed;sf.write(O+'t.wav',y,SR,subtype='PCM_24')
    # roll off rumble, less boxiness, a little more crispness; level set with plain gain, no squashing
    f='aresample=48000:resampler=soxr,highpass=f=75,equalizer=f=320:t=q:w=1:g=-2.5,equalizer=f=3800:t=q:w=1.1:g=2.5,highshelf=f=8500:g=2';r=subprocess.run(['ffmpeg','-hide_banner','-i',O+'t.wav','-af',f+',ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    I=float(r.split('I:')[-1].split()[0]);P=float(r.split('Peak:')[-1].split()[0]);g=-16.5-I
    subprocess.run(['ffmpeg','-y','-v','error','-i',O+'t.wav','-af',f+f',volume={g}dB,alimiter=limit=.84:attack=5:release=90:level=disabled','-b:a','256k',O+name+'.mp3'],check=True);return f'-16.5 limiter trims {max(0,P+g+1.5):.1f} dB peaks'
for n,v,sp,up,w in(('1','am_michael',1.03,1.5,1.22),('2','am_puck',.94,1.5,1.2),('3','am_fenrir',.95,1,1.1),('4','bm_lewis',1.0,2,1.22),('5','af_heart',1.0,0,1.12)):
    A=[clean(l,v,sp) for l,_ in L];sp_=lambda Z:round(float(np.ptp([20*np.log10(act(a)/np.abs(a).max()) for a in Z])),1);jump=sp_(A);B=even([life(a,up,w) for a in A]);J=lambda Z:np.concatenate([y for a,(l,g) in zip(Z,L) for y in(a,np.zeros(int(max(0,g-.08)*SR)))]);a,b=J(A),J(B)
    old,_=sf.read(O+f'Narrator-{n}.mp3');od=subprocess.run(['ffmpeg','-v','error','-i',O+f'Narrator-{n}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    print(n,v,'sec',round(len(b)/SR,1),'clearness: old',round(hnr(np.frombuffer(od,np.float32).astype(float)),1),'original',round(hnr(a),1),'new',round(hnr(b),1),'| old volume jump between sentences',jump,'dB |',fin(b,'Clear-'+n),flush=True)
