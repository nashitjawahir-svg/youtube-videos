"""Joins recorded lines into one track with even volume and pauses. python join.py <work folder> <script.md> -> master.wav, times.json"""
import sys,json,os,numpy as np,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from record import parse,one,V,TAG,NEW
import hashlib,re
W,S=sys.argv[1:3];R=44100;o=[np.zeros(int(.4*R))];t=.4;T=[];miss=[];prev=None
sec=[];n=0
for l in open(S):
    l=l.strip()
    if l.startswith('## '):sec.append((n,l[3:]))
    elif re.match(r'\*\*([A-Z ]+):\*\* ',l):n+=1
for x in parse(S):
    g=next((g for k,g in TAG if k in x['text']),'')+x['text'];f=f"{W}/{x['i']:03d}_{hashlib.md5((NEW.get(x['who'],x['who'])+g).encode()).hexdigest()[:8]}.wav"
    if not os.path.exists(f):miss.append(x['i']);continue
    a,_=sf.read(f);h=441;e=np.sqrt(np.array([(a[i:i+h]**2).mean() for i in range(0,len(a)-h,h)]));v=e[e>e.max()*.1];a=a*(.085/np.sqrt((v**2).mean()));p=np.abs(a).max()
    if p>.8:a=np.tanh(a/.8)*.8 if p<1.6 else a*(.8/p)
    x0=np.where(np.abs(a)>.02)[0]
    if len(x0):a=a[max(0,x0[0]-int(.03*R)):min(len(a),x0[-1]+int(.09*R))].copy();a[:200]*=np.linspace(0,1,200);a[-400:]*=np.linspace(1,0,400)
    gap=(.34 if prev==x['who'] else .28)+min(x['beat'],2)*.6
    if T:o.append(np.zeros(int(gap*R)));t+=gap
    T.append(dict(i=x['i'],who=x['who'],text=x['text'],start=round(t,3),end=round(t+len(a)/R,3),sec=max(k for k,(c,_) in enumerate(sec) if c<=x['i'])));o.append(a);t+=len(a)/R;prev=x['who']
o.append(np.zeros(int(1.5*R)));m=np.concatenate(o);sf.write(W+'/master.wav',m,R);json.dump(dict(lines=T,sections=sec,length=len(m)/R),open(W+'/times.json','w'))
print('missing',miss,'length',round(len(m)/R/60,2),'min')
