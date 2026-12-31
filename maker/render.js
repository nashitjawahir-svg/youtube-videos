// node render.js stories/x.json build [--sheet]   --sheet = fast preview only (2 frames per scene + thumbnail)
const{chromium}=require('playwright'),fs=require('fs'),{spawn,execFileSync}=require('child_process'),path=require('path');
const[,,sf,out,mode]=process.argv,st=JSON.parse(fs.readFileSync(sf)),tl=JSON.parse(fs.readFileSync(out+'/timeline.json')),FPS=30,N=4;
const extra=sf.replace(/\.json$/,'.js'); // optional per-story props: P.myprop=o=>{...}
for(const n in st.photos||{})st.photos[n]='data:image/jpeg;base64,'+fs.readFileSync(path.resolve(path.dirname(sf),st.photos[n])).toString('base64');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
const open=async()=>{const p=await b.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+path.resolve(__dirname,st.format=='long'?'page-long.html':'page.html'));for(const f of st.include||[])await p.addScriptTag({path:path.resolve(path.dirname(sf),f)});if(fs.existsSync(extra))await p.addScriptTag({path:extra});await p.evaluate(([s,t])=>init(s,t),[st,tl]);return p};
const p0=await open();fs.writeFileSync(out+'/thumbnail.jpg',Buffer.from(await p0.evaluate(()=>{thumb();return grab(.9)}),'base64'));
fs.rmSync(out+'/sheet',{recursive:true,force:true});fs.mkdirSync(out+'/sheet');let k=0;for(const[a,z]of tl.scenes)for(const q of[.25,.85])fs.writeFileSync(`${out}/sheet/${String(k++).padStart(3,'0')}.jpg`,Buffer.from(await p0.evaluate(t=>{frame(t);return grab(.8)},a+(z-a)*q),'base64'));
execFileSync('ffmpeg',['-v','error','-y','-i',out+'/sheet/%03d.jpg','-vf',st.format=='long'?`scale=480:-2,tile=4x${Math.ceil(k/4)}`:`scale=240:-2,tile=8x${Math.ceil(k/8)}`,'-frames:v','1',out+'/sheet.jpg']);
if(mode!='--sheet'){const F=Math.floor(tl.duration*FPS),per=Math.ceil(F/N);await Promise.all([...Array(N)].map(async(_,w)=>{const p=await open(),ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',`${out}/p${w}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let f=w*per;f<Math.min(F,(w+1)*per);f++){const d=Buffer.from(await p.evaluate(t=>{frame(t);return grab()},f/FPS),'base64');if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise((r,j)=>ff.on('close',x=>x?j(Error('ffmpeg '+x)):r()))}));
fs.writeFileSync(out+'/l.txt',[...Array(N)].map((_,i)=>`file p${i}.mp4`).join('\n'));execFileSync('ffmpeg',['-v','error','-y','-f','concat','-i',out+'/l.txt','-i',out+'/audio.wav','-af','loudnorm=I=-14:TP=-1.5','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',out+'/video.mp4'],{stdio:'inherit'})}
await b.close()})().catch(e=>{console.error(e);process.exit(1)});
