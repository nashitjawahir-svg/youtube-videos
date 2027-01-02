import json,numpy as np,subprocess
V='/home/user/youtube-videos/longform/voices/wolf/scenes/';o={}
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','12000','-f','f32le','-'],capture_output=True).stdout,'f4')
for k in range(1,21):
    a=rd(V+f'{k}.mp3')
    for i,(s,w,_) in json.load(open(V+f'{k}.cut.json')).items():
        x=a[int(s*12000):int(w*12000)+900]
        if i=='52':
            x=rd(V+'r52.mp3');q=np.flatnonzero(abs(x)>.01);x=x[q[0]:]
        e=np.array([np.sqrt((x[j:j+1000]**2).mean()) for j in range(0,max(1,len(x)-200),1000)]);e=e/(np.percentile(e,92)+1e-6);o[i]=[round(float(min(1,max(0,v*1.1-.12))),2) for v in e]
json.dump(o,open('/home/user/youtube-videos/longform/wolf/film/mouth.json','w'))
