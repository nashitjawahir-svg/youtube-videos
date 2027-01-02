"""Cuts each scene into lines (real word ends) and checks the words. python cut.py SCENES"""
import sys,json,re,glob,subprocess,difflib,os,numpy as np,soundfile as sf,sherpa_onnx
from concurrent.futures import ThreadPoolExecutor
from scipy.signal import resample_poly
from full import C,L,W,say
TMP='/tmp/claude-0/s/919141991373/scratchpad/wolfv/';os.makedirs(TMP,exist_ok=True)
d=glob.glob('/opt/ytmaker/pocket/sherpa-onnx-whisper-base.en')[0];R=44100
N=dict(zip('0 1 2 3 4 5 6 7 8 9 10 12'.split(),'zero one two three four five six seven eight nine ten twelve'.split()))
nm=lambda t:[N.get(w,w) for w in re.sub(r"[^a-z0-9 ]",'',t.lower().replace('mom','mum').replace('-',' ').replace('%',' percent')).split()]
def real_cuts(a,R,seg):
    """best set of silences for the line ends, judged on how long every line should be as well as when it should end"""
    h=R//100;e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]);on=list(e>e.max()*.035)+[0]*30;runs=[];st=None;q=0
    for i,v in enumerate(on):
        if v:
            if st is None:st=i
            l=i;q=0
        elif st is not None:
            q+=1
            if q>=9:runs.append((st/100,(l+1)/100));st=None
    runs=[r for r in runs if r[1]-r[0]>.05];n=len(seg);m=len(runs);z=runs[-1][1]/seg[-1]['end_time_seconds'];E=[g['end_time_seconds']*z for g in seg];D=[(g['end_time_seconds']-g['start_time_seconds'])*z for g in seg]
    INF=1e9;B=[[INF]*(m+1) for _ in range(n+1)];P=[[0]*(m+1) for _ in range(n+1)];B[0][0]=0
    for k in range(1,n+1):
        for j in range(k,m-(n-k)+1):
            y=runs[j-1][1];gap=(runs[j][0]-y) if j<m else .8
            for i in range(max(k-1,j-25),j):
                if B[k-1][i]<INF:
                    d=y-runs[i][0];c=B[k-1][i]+abs(d-D[k-1])*1.3+.35*abs(y-E[k-1])-1.2*min(gap,.6)
                    if c<B[k][j]:B[k][j]=c;P[k][j]=i
    j=m;o=[]
    for k in range(n,0,-1):i=P[k][j];o.append((i,j));j=i
    o=o[::-1];out=[];b=0
    for i,j in o:y=runs[j-1][1];c=(y+runs[j][0])/2 if j<m else y+.25;out.append((b,y,c));b=c
    return out
def go(k):
    r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'/base.en-encoder.int8.onnx',decoder=d+'/base.en-decoder.int8.onnx',tokens=d+'/base.en-tokens.txt',num_threads=1)
    subprocess.run(['ffmpeg','-v','error','-y','-i',W+k+'.mp3','-ac','1','-ar','44100',TMP+k+'.wav'],check=True);a,_=sf.read(TMP+k+'.wav',dtype='float32');S=json.load(open(W+k+'.json'))['voice_segments'];out=[];cut={}
    rc=real_cuts(a,R,S)
    if k=='15':q=C[k].index(205);rc[q]=(rc[q][0],16.82,16.97);rc[q+1]=(16.97,)+tuple(rc[q+1][1:])  # fixed by hand
    for i,(s,w,c) in zip(C[k],rc):
        cut[i]=(s,w,c);x=a[int(s*R):int(c*R)];st=r.create_stream();st.accept_waveform(16000,np.concatenate([np.zeros(8000,'float32'),resample_poly(x,160,441).astype('float32'),np.zeros(12000,'float32')]));r.decode_stream(st);t=st.result.text.strip();A,B=nm(L[i][1]),nm(t)
        q=difflib.SequenceMatcher(None,A,B).ratio()
        if q<.8 or A[-1:]!=B[-1:] or A[:1]!=B[:1]:out.append(f'{k} {i} {q:.2f} {w-s:.1f}s {L[i][0]}: {L[i][1][:60]} ... {L[i][1][-30:]} => {t[:60]} ... {t[-30:]}')
    json.dump(cut,open(W+k+'.cut.json','w'));return [f'{k}: {len(cut)} lines, {len(out)} to look at']+out
if __name__=='__main__':
    with ThreadPoolExecutor(3) as p:[print('\n'.join(x)) for x in p.map(go,sys.argv[1:])]
