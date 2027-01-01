"""Directed narrator takes, pauses evened to about 0.38 s, then measured. python direct.py <work folder> Name Name ..."""
import sys,os,json,subprocess,numpy as np,soundfile as sf,parselmouth
from concurrent.futures import ThreadPoolExecutor
from say import say
W=sys.argv[1];os.makedirs(W,exist_ok=True)
T="[deadpan] You have called your teacher Mum eleven times today. [matter-of-fact] It's the same time. [curious] At eight, it's the swimming gala. You dive in beautifully. You win by a mile. You climb out, and you hold up your arms, and nobody's clapping. [dry] The race hasn't started yet. At nine, you get a new teacher, and you say good morning to her coat for a week. [deadpan] It's on a hook."
import re;NW=len(re.sub(r"\[.*?\]","",T).split())
LIB={'Alex':'yl2ZDV1MzN4HbQJbMihG','Todd':'g14YnDYCsy3k7XLlcKlO','Mark':'UgBBYS2sOqTuMpoF3BR0','Ryan':'rU18Fk3uSDhmg5Xh41o4','Jamal':'6OzrBCQf8cjERkYgzSg8','Archer':'Fahco4VZzobUeiPqni1S'}
if not os.path.exists(W+'/v.json'):subprocess.run(['curl','-s','-m','30','-o',W+'/v.json','https://api.elevenlabs.io/v2/voices?page_size=100'],check=True)
V={x['name'].split()[0]:x['voice_id'] for x in json.load(open(W+'/v.json'))['voices']};V.update(LIB)
def go(n):
    m=f'{W}/{n}.mp3'
    if not os.path.exists(m):
        if not say(V[n],T,m+'.part',settings={'stability':0.5}):return n+' failed'
        os.rename(m+'.part',m)
    w=f'{W}/{n}.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',m,'-ac','1','-ar','44100',w],check=True)
    a,r=sf.read(w);h=r//100;e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]);q=e<np.percentile(e,95)*.09
    R=[];c=0
    for z in list(q)+[False]:
        if z:c+=1
        else:
            if c>=25:R.append(c/100)
            c=0
    D=np.median(R);out=[];i=0;P=[];first=True
    while i<len(q):
        j=i
        while j<len(q) and q[j]==q[i]:j+=1
        s=a[i*h:j*h];d=(j-i)/100
        if q[i] and d>=.16:
            edge=i==0 or j==len(q);t=.12 if edge else min(.8,max(.3,.38+.3*(d-D))) if d>=.25 else d
            k=min(len(s),int(t*r));half=k//2;s=np.concatenate([s[:half],s[len(s)-(k-half):]]);s=np.concatenate([s,np.zeros(max(0,int(t*r)-len(s)))])
            if not edge and d>=.25:P.append(t)
        out.append(s);i=j
    b=np.concatenate(out);sf.write(w,b,r);f=parselmouth.Sound(w).to_pitch(.01,65,400).selected_array['frequency'];f=f[f>0];st=12*np.log2(f/np.median(f))
    return f'{n}: {len(b)/r:.1f}s, words/10s {NW/(len(b)/r)*10:.1f}, middle {np.median(f):.0f}Hz, moves {st.std():.1f} st, pause {np.median(P):.2f}s x{len(P)}'
with ThreadPoolExecutor(2) as x:print(*x.map(go,sys.argv[2:]),sep='\n')
