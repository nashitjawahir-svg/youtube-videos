"""timed(voice, text, out.wav): one take with letter timings, then a real gap after every sentence so none run together."""
import json,subprocess,base64,os,re,numpy as np,soundfile as sf
def timed(v,t,out,gap=.38,settings={'stability':0.5},model='eleven_v3'):
    j=out+'.json'
    if not os.path.exists(j):
        c=subprocess.run(['curl','-s','-m','110','-o',j+'.part','-w','%{http_code}','-H','Content-Type: application/json','-d',json.dumps({'text':t,'model_id':model,'voice_settings':settings}),f'https://api.elevenlabs.io/v1/text-to-speech/{v}/with-timestamps?output_format=mp3_44100_128'],capture_output=True,text=True).stdout
        if c!='200':raise SystemExit(f'FAILED {c} '+open(j+'.part').read()[:300])
        os.rename(j+'.part',j)
    d=json.load(open(j));m=out+'.mp3';open(m,'wb').write(base64.b64decode(d['audio_base64']));subprocess.run(['ffmpeg','-v','error','-y','-i',m,'-ac','1','-ar','44100',out],check=True)
    a,r=sf.read(out);A=d['alignment'];ch,st,en=A['characters'],A['character_start_times_seconds'],A['character_end_times_seconds'];txt=''.join(ch);h=r//200;cuts=[]
    for k in re.finditer(r'[.!?]+(?=\s)',txt):
        i=k.start();n=next((x for x in re.finditer(r'\[[^\]]*\]|\w',txt[k.end():]) if not x.group().startswith('[')),None)
        if not n:continue
        lo,hi=int((en[i-1]-.05)*r),int((st[k.end()+n.start()]+.05)*r);hi=max(hi,lo+int(.12*r));e=[np.sqrt((a[x:x+h]**2).mean()) for x in range(lo,hi,h)];cuts.append(lo+int(np.argmin(e))*h)
    f=int(.008*r);o=[];p=0;q=.02*np.abs(a).max()
    def trim(s,first,last):
        x=np.where(np.abs(s)>q)[0]
        if len(x):s=s[0 if first else max(0,x[0]-int(.02*r)):min(len(s),x[-1]+int(.07*r))].copy()
        if len(s)>2*f:s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
        return s
    B=cuts+[len(a)]
    for i,c in enumerate(B):o+=[trim(a[p:c],i==0,i==len(B)-1),np.zeros(int((gap-.06)*r))];p=c
    b=np.concatenate(o);sf.write(out,b,r);return len(b)/r,len(cuts)
