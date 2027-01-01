"""Cuts each scene into lines (real word ends) and checks the words. python cut.py SCENES"""
import sys,json,re,glob,subprocess,difflib,os,numpy as np,soundfile as sf,sherpa_onnx
from concurrent.futures import ThreadPoolExecutor
from scipy.signal import resample_poly
from full import C,L,W;from scene import real_cuts
d=glob.glob('/opt/ytmaker/pocket/sherpa-onnx-whisper-base.en')[0];R=44100
N=dict(zip('0 1 2 3 4 5 6 7 8 9 10 12'.split(),'zero one two three four five six seven eight nine ten twelve'.split()))
nm=lambda t:[N.get(w,w) for w in re.sub(r"[^a-z0-9 ]",'',t.lower().replace('mom','mum').replace('-',' ').replace('%',' percent')).split()]
def go(k):
    r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'/base.en-encoder.int8.onnx',decoder=d+'/base.en-decoder.int8.onnx',tokens=d+'/base.en-tokens.txt',num_threads=1)
    subprocess.run(['ffmpeg','-v','error','-y','-i',W+k+'.mp3','-ac','1','-ar','44100',W+k+'.wav'],check=True);a,_=sf.read(W+k+'.wav',dtype='float32');S=json.load(open(W+k+'.json'))['voice_segments'];out=[];cut={}
    for i,(s,w,c) in zip(C[k],real_cuts(a,R,S)):
        cut[i]=(s,w,c);x=a[int(s*R):int(c*R)];st=r.create_stream();st.accept_waveform(16000,np.concatenate([np.zeros(8000,'float32'),resample_poly(x,160,441).astype('float32'),np.zeros(12000,'float32')]));r.decode_stream(st);t=st.result.text.strip();A,B=nm(L[i][1]),nm(t)
        q=difflib.SequenceMatcher(None,A,B).ratio()
        if q<.8 or A[-1:]!=B[-1:] or A[:1]!=B[:1]:out.append(f'{k} {i} {q:.2f} {w-s:.1f}s {L[i][0]}: {L[i][1][:60]} ... {L[i][1][-30:]} => {t[:60]} ... {t[-30:]}')
    json.dump(cut,open(W+k+'.cut.json','w'));return [f'{k}: {len(cut)} lines, {len(out)} to look at']+out
if __name__=='__main__':
    with ThreadPoolExecutor(3) as p:[print('\n'.join(x)) for x in p.map(go,sys.argv[1])]
