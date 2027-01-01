"""Simple listening copy: a still picture per scene, who is talking and the words. python listen.py <work folder> <out.mp4>"""
import sys,json,subprocess,os,textwrap
from PIL import Image,ImageDraw,ImageFont
W,O=sys.argv[1:3];H=os.path.dirname(os.path.abspath(__file__))+'/../';F=H+'../blocky/poppins-800.ttf';D=json.load(open(W+'/times.json'));L=D['lines'];P=W+'/pic';os.makedirs(P,exist_ok=True)
B=['art/out/01-eleven-times','art/out/02-nursery','art/out/03-the-photo','art/out/04-the-museum','art/out/05-thirteen','art/out/06-go-nineteen','art/out/06-go-nineteen','art/out/01-eleven-times','art/out/07-you-said-again','art3d/3d-bus','art/out/04-the-museum','art3d/3d-stage','art3d/3d-loft']
bg=[Image.open(H+b+'.jpg').convert('RGB').resize((1280,720)) for b in B];f1,f2,f3=(ImageFont.truetype(F,n) for n in(32,30,26));t=[]
for k,x in enumerate(L):
    im=bg[x['sec']].copy();d=ImageDraw.Draw(im);w=textwrap.wrap(x['text'],66)[:5];h=78+len(w)*40;d.rectangle((0,720-h,1280,720),fill='#140c28');d.text((640,720-h+32),x['who'],font=f1,fill='#ffd23f',anchor='mm')
    for j,q in enumerate(w):d.text((640,720-h+74+j*40),q,font=f2,fill='white',anchor='mm')
    s=D['sections'][x['sec']][1];d.rectangle((0,0,30+d.textlength(s,font=f3)+20,50),fill='#140c28');d.text((24,25),s,font=f3,fill='white',anchor='lm');im.save(f'{P}/{k:03d}.jpg',quality=88);a=0 if k==0 else x['start'];b=L[k+1]['start'] if k+1<len(L) else D['length'];t.append(f"file '{P}/{k:03d}.jpg'\nduration {b-a:.3f}\n")
open(W+'/pic.txt','w').write(''.join(t)+f"file '{P}/{len(L)-1:03d}.jpg'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+'/pic.txt','-i',W+'/master.wav','-af','loudnorm=I=-15:TP=-1.5','-r','8','-c:v','libx264','-preset','veryfast','-tune','stillimage','-crf','26','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-t',str(D['length']),'-movflags','+faststart',O],check=True)
