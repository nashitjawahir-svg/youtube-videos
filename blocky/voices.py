"""Voice samples for the cast -> out/voices/*.mp3"""
import sys,json,os,subprocess
O='out/voices/';os.makedirs(O,exist_ok=True);json.dump(dict(scenes=[]),open(O+'s.json','w'));sys.argv=['x',O+'s.json',O]
src=open('../maker/audio.py').read();exec(src[:src.index('hits=[];marks=[]')])
CAST['jaz']=dict(voice='am_puck',speed=1.14,pitch=1.06,comp=1.8);CAST['crumb']=dict(voice='bm_george',speed=.82,pitch=.9,wet=.05)
for c in CAST.values():c['speed']=c.get('speed',.96)*.93  # owner, 1 Jan 2027: everyone a little slower
for n,(c,L) in {'1-Milo':('hero',['My little sister asked for a pet.',"That's probably normal."]),'2-Mum':('mum',['Fine. But only a small one!',"Don't worry about it, love."]),'3-Pip':('girl',['He is small.','Found you, Tom.']),'4-Jaz':('jaz',["Bro, trust me, I've got a plan.",'Okay, that was a bad plan.']),'5-Mr-Crumb':('crumb',['Good evening, Milo.','Lovely night to leave a window open.'])}.items():
    x=np.concatenate([y for l in L for y in(speak(l,c)[0],np.zeros(int(.3*SR)))]);sf.write(O+'t.wav',x,SR);subprocess.run(['ffmpeg','-y','-v','error','-i',O+'t.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','160k',O+n+'.mp3'],check=True);print(n,round(len(x)/SR,1))
