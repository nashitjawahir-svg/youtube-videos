# listening copy: voices only, natural gaps, name and words on screen. python listen.py out.mp4 scenes...
import json,sys,re,subprocess,textwrap,os,numpy as np
from scipy.io import wavfile
class sf:
    read=staticmethod(lambda p,dtype=None:(lambda r:(r[1].astype('f4')/32768,r[0]))(wavfile.read(p)))
    write=staticmethod(lambda p,x,r:wavfile.write(p,r,(np.clip(x,-.98,.98)*32767).astype('i2')))
from PIL import Image,ImageDraw,ImageFont
from full import L,C,W,say
T='/tmp/claude-0/s/919141991373/scratchpad/wolfv/';R=44100;H='/home/user/youtube-videos/';F=lambda n:ImageFont.truetype(H+'blocky/poppins-800.ttf',n);f1,f2,f3=F(26),F(54),F(38)
COL=dict(YOU='#5ee6ff',DEREK='#ffb13d',MUM='#ff9ac8',NAN='#d6a8ff',COLIN='#7dea7a',ACE='#ffd23f',ROXY='#ff6ab4',FATHER='#ff6a5a',MOTHER='#ffb8a8');nm={l.split('.')[0]:l for l in re.findall(r'^## (.*)',open(H+'longform/scripts/wolf.md').read(),re.M)}
o=[];t=0;E=[];ks=sys.argv[2:]
def sil(s):
    global t
    n=int(s*R);o.append(np.zeros(n,'f4'));t+=n/R
def retake(i,x):
    f=W+'r%d.mp3'%i
    if not os.path.exists(f):return x
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ac','1','-ar','44100','-f','f32le','-'],capture_output=True).stdout,'f4');return y*(.09/np.sqrt((y[np.abs(y)>.02]**2).mean()))
sil(.4)
GAIN=dict(ROXY=4.3)  # this voice comes out very quiet
for k in ks:
    a,_=sf.read(T+k+'.wav',dtype='float32');a=a*(.09/np.sqrt((a[np.abs(a)>.02]**2).mean()));c=json.load(open(W+k+'.cut.json'));E.append((t,k,None))
    for i,(s,w,e) in c.items():
        x=a[int(s*R):int(min(e,w+.22)*R)].copy()*GAIN.get(L[int(i)][0],1);x=retake(int(i),x);x[:150]*=np.linspace(0,1,150);x[-400:]*=np.linspace(1,0,400);E.append((t,k,int(i)));o.append(x);t+=len(x)/R;sil(.24)
    sil(.9)
sf.write(T+'l.wav',np.concatenate(o),R);os.makedirs(T+'p',exist_ok=True);q=[];E=[e for n,e in enumerate(E) if e[2] is not None]
for n,(s,k,i) in enumerate(E):
    who,x=L[i];c=COL.get(who,'#9fe0d0');im=Image.new('RGB',(1280,720),'#140f26');D=ImageDraw.Draw(im);D.text((40,44),nm[k],font=f1,fill='#8d84b8',anchor='lm');D.text((640,230),who,font=f2,fill=c,anchor='mm')
    for j,l in enumerate(textwrap.wrap(say(x),50)):D.text((640,330+j*54),l,font=f3,fill='white',anchor='mm')
    f=f'{T}p/{n:03d}.jpg';im.save(f,quality=90);b=E[n+1][0] if n+1<len(E) else t;q.append(f"file '{f}'\nduration {b-(0 if n==0 else s):.3f}\n")
open(T+'p.txt','w').write(''.join(q)+f"file '{f}'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',T+'p.txt','-i',T+'l.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=20','-r','10','-c:v','libx264','-preset','ultrafast','-tune','stillimage','-crf','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-t',str(t),'-movflags','+faststart',sys.argv[1]],check=True);print('minutes',round(t/60,2))
