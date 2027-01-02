# grade frames + cut + sound for the moving test. usage: python animpost.py <dir> <out.mp4>
import sys,os,cv2,subprocess,numpy as np
from concurrent.futures import ProcessPoolExecutor
D,OUT=sys.argv[1:3]
def seq():
    q=[('anime',i) for i in range(24)]+[('anime',24+i) for i in range(16)]+[('hit',39),('hit2',39)]+[('cinema',i) for i in range(40)]
    return q
def one(a):
    n,(k,i)=a;s='anime' if k!='cinema' else k;src=f'{D}/{s}_{i:03d}.png';t=f'{D}/g_{n:03d}.jpg';im=cv2.imread(src);im=cv2.resize(im,(1280,720),interpolation=cv2.INTER_CUBIC);cv2.imwrite(f'{D}/u_{n}.png',im)
    subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/post.py',s,f'{D}/u_{n}.png',t,str(n)],check=True);im=cv2.imread(t)
    if k=='hit':
        g=cv2.GaussianBlur(cv2.cvtColor(im,6),(0,0),1.5);b=(g>112).astype(np.uint8)*255;im=cv2.merge([b,b,b])
        for _ in range(70):
            r=np.random.RandomState(_);an=r.uniform(0,6.283);d=np.array([np.cos(an),np.sin(an)]);p=np.array([-d[1],d[0]]);c=np.array([600,330]);e=c+d*900;cv2.fillPoly(im,[np.int32([c+d*r.uniform(230,420),e+p*r.uniform(3,16),e-p*9])],(20,0,10) if _%3 else (255,255,255),16)
    if k=='hit2':
        im=255-one_hit
    # whip blur either side of the cuts
    w={23:60,24:60,39:50,42:40,61:45,62:45}.get(n,0)
    if w and k not in('hit','hit2'):im=cv2.blur(im,(w,1))
    cv2.imwrite(t,im,[1,94])
if __name__=='__main__':
    q=list(enumerate(seq()));h2=[x for x in q if x[1][0]=='hit2']
    with ProcessPoolExecutor(4) as ex:list(ex.map(one,[x for x in q if x[1][0]!='hit2']))
    for n,_ in h2:cv2.imwrite(f'{D}/g_{n:03d}.jpg',255-cv2.imread(f'{D}/g_{n-1:03d}.jpg'))
    sr=44100;T=len(q)/12;N=int(T*sr);x=np.zeros(N);r=np.random.RandomState(1)
    def add(t,y,g):i=int(t*sr);m=min(len(y),N-i);x[i:i+m]+=y[:m]*g
    tt=lambda d:np.arange(int(d*sr))/sr
    def boom(f,d):t=tt(d);return np.sin(2*np.pi*(f*t+f*1.2*(1-np.exp(-t*18))/18))*np.exp(-t*5/d)
    def noi(d,lo):t=tt(d);n=r.normal(0,1,len(t));k=int(sr/lo);return np.convolve(n,np.ones(k)/k,'same')*np.sqrt(k)
    for i in range(int(T*6)):
        if not 3.15<i/6<3.6:add(i/6,boom(62,.28),.34 if i%3 else .6);add(i/6+.02,noi(.07,1400)*np.exp(-tt(.07)*50),.10)
    for c in(0,2,5.17):t=tt(.55);add(max(0,c-.3),noi(.55,2600)*np.sin(np.pi*t/.55)**2,.16)
    add(3.33,boom(38,1.8),1.0);add(3.33,noi(.5,3000)*np.exp(-tt(.5)*9),.4)
    t=tt(3.3);h=420+260*np.clip(t/.7,0,1)-120*np.clip((t-1.6)/1.2,0,1)+7*np.sin(33*t);ph=2*np.pi*np.cumsum(h)/sr;add(3.6,(np.sin(ph)+.35*np.sin(2*ph)+.12*np.sin(3*ph))*np.sin(np.pi*np.clip(t/3.3,0,1))**.7,.14)
    t=tt(T);x+=.10*np.sin(2*np.pi*55*t)*(1+.4*np.sin(2*np.pi*.5*t))+.05*np.sin(2*np.pi*82.4*t)
    x=np.tanh(x*1.3)*.8;import wave;w=wave.open(D+'/a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','12','-i',D+'/g_%03d.jpg','-i',D+'/a.wav','-vf','fps=24','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',OUT],check=True)
