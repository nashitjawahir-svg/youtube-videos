"""Narrator options in a warm deadpan storyteller style, our own lines -> out/narr/*.mp3"""
import sys,json,os,subprocess
O='out/narr/';os.makedirs(O,exist_ok=True);json.dump(dict(scenes=[]),open(O+'s.json','w'));sys.argv=['x',O+'s.json',O]
src=open('../maker/audio.py').read();exec(src[:src.index('hits=[];marks=[]')])
L=[("What if saying I'm on my way actually worked?",.45),("It's nine in the morning. You're in bed.",.3),("Jaz texts. Where are you? You type, on my way.",.3),("And now, you're on your way.",.5),("Still in your pyjamas. Still holding the toast.",.55),("The bus driver looks at you. You look at the toast.",.35),("You offer him some.",0)]
for n,v,sp,p in(('A','am_michael',1.0,1.0),('B','am_puck',.98,1.0),('C','bm_lewis',1.02,1.08),('D','am_fenrir',1.0,1.0),('E','bm_daniel',1.0,1.0)):
    CAST['n']=dict(voice=v,speed=sp,pitch=p,comp=1.7,air=.15);x=np.concatenate([y for l,g in L for y in(speak(l,'n')[0][:-700],np.zeros(int(g*SR)))]);sf.write(O+'t.wav',x,SR)
    subprocess.run(['ffmpeg','-y','-v','error','-i',O+'t.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','160k',O+n+'.mp3'],check=True);print(n,v,round(len(x)/SR,1),flush=True)
