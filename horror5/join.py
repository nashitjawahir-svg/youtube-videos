"""join.py: build/v0..v5.mp4 + out/0..5.wav -> out/horror5.mp4 (1080p) + out/horror5.srt. Run with /opt/ytmaker/venv/bin/python"""
import json,subprocess as sp,numpy as np,soundfile as sf,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));FPS=24;GAP=1.0;au=[];srt=[];t=0;L=[]
n=lambda f:int(sp.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f]).split()[0].strip(b','))
enc=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=pix_fmt,profile,time_base','-of','json','build/v5.mp4'])
ts=lambda x:f'{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{int(x%1*1000):03d}'
for p in range(6):
    a,sr=sf.read(f'out/{p}.wav');f=n(f'build/v{p}.mp4');k=round(f/FPS*sr);a=np.pad(a[:k],((0,max(0,k-len(a))),(0,0)));g=round(GAP*FPS) if p<5 else 48
    print(p,'starts',round(t,2),'frames',f,'sound-picture difference',round(len(sf.read(f"out/{p}.wav")[0])/sr-f/FPS,3))
    for x in json.load(open(f'out/{p}.json'))['srt']:srt.append((t+x[0],t+x[1],x[2]))
    au+=[a,np.zeros((round(g/FPS*sr),2))];t+=(f+g)/FPS;L.append((p,g))
sf.write('build/all.wav',np.concatenate(au),sr)
open('out/horror5.srt','w').write('\n'.join(f'{i+1}\n{ts(a)} --> {ts(b)}\n{s}\n' for i,(a,b,s) in enumerate(srt)))
inp=sum((['-i',f'build/v{p}.mp4'] for p,_ in L),[]);fc=''.join(f'[{p}:v]tpad=stop={g}:stop_mode=add:color=black,setpts=PTS-STARTPTS[v{p}];' for p,g in L)+''.join(f'[v{p}]' for p,_ in L)+'concat=n=6:v=1[v]'
sp.run(['ffmpeg','-v','error','-y']+inp+['-i','build/all.wav','-filter_complex',fc+';[6:a]volume=7.5dB,aresample=192000,alimiter=limit=0.84:attack=2:release=60:level=0,aresample=48000[a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','12M','-bufsize','24M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','out/horror5.mp4'],check=True)
print('total',round(t,1))
