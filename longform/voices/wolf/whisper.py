# how whispery is each line? voiced = share of the talking that has a real note in it (whispering has none). python whisper.py <scene dir> <tags/full dir or -> scenes...
import sys,json,subprocess,numpy as np
def load(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4')
def voiced(x):
    n=640;h=320;F=np.stack([x[i:i+n] for i in range(0,len(x)-n,h)]) if len(x)>n+h else np.zeros((1,n));e=np.sqrt((F**2).mean(1));k=e>max(e.max()*.08,1e-4);G=F[k]*np.hanning(n)
    if not len(G):return 0,0,-99
    S=np.fft.irfft(abs(np.fft.rfft(G,2048))**2);S=S[:,:n]/(S[:,:1]+1e-9);p=S[:,36:230];m=p.max(1);f=16000/(36+p.argmax(1));v=m>.45
    return v.mean(),(np.median(f[v]) if v.any() else 0),20*np.log10(np.sqrt((F[k]**2).mean())+1e-9)
if __name__=='__main__':
    D=sys.argv[1]
    for k in sys.argv[2:]:
        x=load(f'{D}/{k}.mp3');c=json.load(open(f'{D}/{k}.cut.json'));r=[(int(i),*voiced(x[int(a*16000):int(b*16000)])) for i,(a,b,_) in c.items()]
        print(k,'average voiced %.2f'%np.mean([q[1] for q in r]),'breathy lines:',[(q[0],round(float(q[1]),2)) for q in r if q[1]<.55],'loudness spread %.1f dB'%np.std([q[3] for q in r]))
