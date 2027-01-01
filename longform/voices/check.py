"""Listens to every recorded line with whisper and lists any that don't match the script. python check.py <work folder> <lines json> [worker count]"""
import sys,json,re,glob,difflib,numpy as np,sherpa_onnx,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
from scipy.signal import resample_poly
d=glob.glob('/opt/ytmaker/pocket/sherpa-onnx-whisper-base.en')[0]
mk=lambda:sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'/base.en-encoder.int8.onnx',decoder=d+'/base.en-decoder.int8.onnx',tokens=d+'/base.en-tokens.txt',num_threads=1)
N='zero one two three four five six seven eight nine ten eleven twelve thirteen'.split()
def norm(t):
    t=t.lower().replace('mommy','mummy').replace('mom','mum').replace('jazz','jaz').replace('mr.','mister').replace('mr ','mister ');t=re.sub(r'\b(\d|1[0-3])\b',lambda m:N[int(m[0])],t);return re.sub(r"[^a-z0-9 ]",'',t.replace('-',' ')).split()
L=[x for x in json.load(open(sys.argv[2])) if 'err' not in x];K=4
def work(w):
    r=mk();o=[]
    for x in L[w::K]:
        a,sr=sf.read(x['file'],dtype='float32');a=resample_poly(a,160,441).astype('float32');s=r.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(4000,'float32'),a,np.zeros(4000,'float32')]));r.decode_stream(s);t=s.result.text.strip()
        q=difflib.SequenceMatcher(None,norm(x['text']),norm(t)).ratio();wps=len(norm(x['text']))/max(.3,x['sec']-.3);o.append((x['i'],x['who'],round(q,2),round(wps,1),x['text'],t))
    return o
with ThreadPoolExecutor(K) as p:R=sorted(sum(p.map(work,range(K)),[]))
B=[x for x in R if x[2]<.85 or x[3]>5.2 or (x[3]<1.1 and len(x[4].split())>3)]
print(len(R),'checked',len(B),'to look at');[print(*x[:4],'|',x[4][:140],'=>',x[5][:140]) for x in B]
