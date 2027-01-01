"""Records one scene as an acted conversation (Text to Dialogue, eleven_v4) and returns each line as its own clip.
act(lines, out) with lines = [(voice_id, '[feeling] words')]; saves out.mp3 and out.json once, so it is never paid for twice."""
import json,subprocess,os,base64
def act(D,out,stability=0.0):
    if not os.path.exists(out+'.json'):
        body=json.dumps({'model_id':'eleven_v4','inputs':[{'voice_id':v,'text':t} for v,t in D],'settings':{'stability':stability}})
        c=subprocess.run(['curl','-s','-m','110','-D',out+'.h','-o',out+'.r','-w','%{http_code}','-H','Content-Type: application/json','-d',body,'https://api.elevenlabs.io/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128'],capture_output=True,text=True).stdout
        if c!='200':raise SystemExit(c+' '+open(out+'.r').read()[:300])
        d=json.load(open(out+'.r'));open(out+'.mp3','wb').write(base64.b64decode(d.pop('audio_base64')));json.dump(d,open(out+'.json','w'))
        print(os.path.basename(out),'cost',[l.split(':')[1].strip() for l in open(out+'.h') if l.lower().startswith('character-cost')])
    return json.load(open(out+'.json'))['voice_segments']
def real_cuts(a,R,segments):
    """ElevenLabs' line times drift up to 1-2 s early. Returns the true (start, end of words, cut point) of each line from the silences."""
    import numpy as np
    h=R//100;e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]);on=list(e>e.max()*.035)+[0]*30;runs=[];s=None;q=0
    for i,v in enumerate(on):
        if v:
            if s is None:s=i
            l=i;q=0
        elif s is not None:
            q+=1
            if q>=15:runs.append((s/100,(l+1)/100));s=None
    o=[];b=0;p=-1;z=runs[-1][1]/segments[-1]['end_time_seconds']  # stretch their times to the real length, then snap to the nearest silence
    for g in segments:
        w=g['end_time_seconds']*z;k=min(range(p+1,len(runs)),key=lambda k:abs(runs[k][1]-w));p=k;y=runs[k][1];n=runs[k+1][0] if k+1<len(runs) else y+.4;c=(y+n)/2;o.append((b,y,c));b=c
    return o
