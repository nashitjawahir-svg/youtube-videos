// works out when every shot and line happens -> timing.js (pictures) and timeline.json (sound). run: node times.cjs
const fs=require('fs'),H=__dirname,V=H+'/../../voices/wolf/scenes/',md=fs.readFileSync(H+'/../../scripts/wolf.md','utf8');
const L=[];for(const l of md.split('\n')){const m=l.trim().match(/^\*\*([A-Z ]+):\*\* (.*)/);if(m)L.push({n:m[1],q:m[1]!='YOU'||/^"/.test(m[2])})}
const D={};for(let k=1;k<20;k++)for(const[i,[s,w]]of Object.entries(JSON.parse(fs.readFileSync(V+k+'.cut.json'))))D[i]=i==52?1.85:w-s+.08;
const src=['reg.js',...fs.readdirSync(H).filter(f=>/^s\d\d\.js$/.test(f)).sort()].map(f=>fs.readFileSync(H+'/'+f,'utf8')).join('\n');
const stub='const PI=Math.PI,rng=()=>()=>0,v3=()=>0,sm=x=>x;';const SH=new Function(stub+src+';return SHOTS')();
let t=0;const shots=[],lines={},GAP=.24;SH.forEach((s,i)=>{const t0=t;for(const x of s.items){if(typeof x=='number'){t+=x;continue}const[id,r]=x.split(':'),[a,b]=r?r.split('-').map(Number):[0,1];if(!(id in D))throw'no line '+id;if(a==0){if(lines[id])throw'line twice '+id;lines[id]=t}t+=D[id]*(b-a);if(b==1)t+=GAP}t=Math.round(t*12)/12;shots.push([+t0.toFixed(4),+t.toFixed(4)]);});
const order=Object.keys(lines).sort((a,b)=>lines[a]-lines[b]).map(Number);const CUT=[135];/* lines recorded but no longer used */for(let i=0;i<L.length;i++)if(!(i in lines)!=CUT.includes(i))throw'missing or wrongly used line '+i;order.filter(x=>x<212).forEach((x,i,a)=>{if(i&&a[i-1]>x)throw'out of order near '+x});
// mouth strength 12 a second
let env={};try{env=JSON.parse(fs.readFileSync(H+'/mouth.json'))}catch(e){}
fs.writeFileSync(H+'/timing.js','const TM='+JSON.stringify({shots,lines,dur:D,who:L,env})+';\n');fs.writeFileSync(H+'/timeline.json',JSON.stringify({total:t,shots:SH.map((s,i)=>({scene:s.n,t0:shots[i][0],t1:shots[i][1],s:s.o.s,m:s.o.m,a:s.o.a,in:s.o.in,out:s.o.out})),lines,dur:D}));
const by={};SH.forEach((s,i)=>by[s.n]=(by[s.n]||0)+shots[i][1]-shots[i][0]);console.log(SH.length,'shots',(t/60).toFixed(2),'min',Object.entries(by).map(([k,v])=>k+':'+v.toFixed(0)+'s').join(' '));
