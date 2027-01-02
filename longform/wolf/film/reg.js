// shot list. S(items, options, draw). items: number = quiet seconds, 'N' = spoken line N, 'N:a-b' = that part of it
// options: l look, b look changes, s sounds [[time,name,volume]], m music from here on, a background sound, in/out smart cut 'tree'|'wolf'
const SHOTS=[];let SCN=0,DEFO={};const scene=(n,o={})=>{SCN=n;DEFO=o};const S_=(items,o,fn)=>SHOTS.push({n:SCN,items,o:{...DEFO,...o},fn});
const AGE={6:{h:.6,kid:1},8:{h:.68,kid:.85},11:{h:.79,kid:.5},14:{h:.9,kid:.2},15:{h:.97},16:{}};
const Y=(age,o={})=>P('YOU',{...AGE[age],t:TT,...o}),KG=(o={})=>P('YOU',{t:TT,crown:1,royal:1,...o});
let TT=0,TALK={};const talk=n=>TALK[n]||0,saying=n=>talk(n)>.06;
const kc=(u,a,b,e=sm)=>{const k=e(u);camSet(mix(a[0],b[0],k),mix(a[1],b[1],k),mix(a[2]||28,b[2]||a[2]||28,k),mix(a[3]||0,b[3]||0,k))};
const shake=(a,t=TT)=>{if(a<=0)return;const d=[noi(t*23,1)*a,noi(t*21,5)*a,noi(t*25,9)*a];CAM.p.add(v3(d));CAM.t.add(v3([d[0]*.6,d[1]*.6,d[2]*.6]));CAM.roll+=noi(t*19,13)*a*9};
const hitShake=(t,at,a=.35)=>{const q=t-at;if(q>=0)shake(a*Math.exp(-q*5))};
const orbit=(c,r,a,z,lens=28,tz)=>camSet([c[0]+sin(a)*r,c[1]-cos(a)*r,z],[c[0],c[1],tz===undefined?c[2]:tz],lens);
const gal=(n,o={})=>{for(let i=0;i<n;i++){const r=rng(i*3+(o.sd||1));r();const x=(o.x||0)+r(-1,1)*(o.w||5),y=(o.y||0)+(o.keepx?0:0)+r(-1,1)*(o.d||5);if(o.keep&&!o.keep(x,y))continue;Wf(PACK[i%4],{at:[x,y+(o.vy||0)*TT,0],yaw:(o.yaw||0)+(o.ry||0)*r(-1,1),pose:o.pose||'run',ph:TT*(o.sp||1.9)+r(),t:TT+i,h:r(.85,1.1),eye:o.eye,jaw:o.jaw,look:o.look,roll:o.roll,tilt:o.tilt})}};
const heap=(x,y)=>{[['GREY',0,0,20],['TAN',1.1,.4,-60],['DARK',-1.2,.5,70],['PALE',.2,1.1,170],['GREY',-.9,-.8,130],['PALE',1.3,-.8,-130]].forEach(([n,a,b,w],i)=>Wf(n,{at:[x+a,y+b,0],yaw:w,pose:'lie',eye:'shut',t:TT+i}))};
const fist3=(x,y,z,s,c)=>{put(G('fist',fistS),mat(SK,{rim:.75}),mul(T(x,y,z),RY(PI/2),SC(s)),{ink:.006});glow(x,y+.25*s,z,.2*s,c||GOLD,.6);put(G('fring',()=>tube([...Array(17)].map((_,i)=>[cos(i*PI/8)*.1,.03,sin(i*PI/8)*.1]),Array(17).fill(.012),6,1)),mat(c||GOLD,{e:1,k:LK.n?6:1.3}),mul(T(x,y,z),SC(s)),{ink:0})};
// captions: how old you are, and which day it is
const capt=(s,t,o={})=>{const d=o.d||2.2,q=t-(o.at||.15);if(q>0&&q<d)txt(s,o.x||640,o.y||78,o.s||62,o.c||'#ffd04a',{s:back(q*5),a:min(1,(d-q)*5)})};
