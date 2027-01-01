// Our 2D cartoon style. Everything returns SVG strings. Feet at 0,0; teen is about 430 tall.
const K='#1d1730',LW=7;let uid=0;const id=()=>'i'+(++uid);
const a=(o={})=>Object.entries(o).map(([k,v])=>` ${k}="${v}"`).join('');
const P=(d,f='none',o={})=>`<path d="${d}" fill="${f}"${a({stroke:K,'stroke-width':LW,'stroke-linejoin':'round','stroke-linecap':'round',...o})}/>`;
const F=(d,f,o={})=>`<path d="${d}" fill="${f}"${a(o)}/>`;
const R=(x,y,w,h,f,r=0,o={})=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}"${a({stroke:K,'stroke-width':LW,...o})}/>`;
const r=(x,y,w,h,f,q=0,o={})=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${q}" fill="${f}"${a(o)}/>`;
const E=(x,y,w,h,f,o={})=>`<ellipse cx="${x}" cy="${y}" rx="${w}" ry="${h}" fill="${f}"${a({stroke:K,'stroke-width':LW,...o})}/>`;
const e=(x,y,w,h,f,o={})=>`<ellipse cx="${x}" cy="${y}" rx="${w}" ry="${h}" fill="${f}"${a(o)}/>`;
const G=(s,t,o={})=>`<g transform="${t}"${a(o)}>${s}</g>`;
const T=(s,x,y,z,f='#fff',o={})=>`<text x="${x}" y="${y}" font-size="${z}" fill="${f}"${a({'font-family':'Pop','text-anchor':'middle',...o})}>${s}</text>`;
const LG=(c,o={})=>{const i=id();return[`<linearGradient id="${i}" x1="${o.x1||0}" y1="${o.y1||0}" x2="${o.x2??0}" y2="${o.y2??1}">${c.map(([p,q,z=1])=>`<stop offset="${p}" stop-color="${q}" stop-opacity="${z}"/>`).join('')}</linearGradient>`,`url(#${i})`]};
const RG=c=>{const i=id();return[`<radialGradient id="${i}">${c.map(([p,q,z=1])=>`<stop offset="${p}" stop-color="${q}" stop-opacity="${z}"/>`).join('')}</radialGradient>`,`url(#${i})`]};
const glow=(x,y,w,h,c,o=.8)=>{const[d,u]=RG([[0,c,o],[.5,c,o*.35],[1,c,0]]);return d+e(x,y,w,h,u,{style:'mix-blend-mode:screen'})};
const shade=(x,y,w,h,c,o=.5)=>{const[d,u]=RG([[0,c,o],[.6,c,o*.5],[1,c,0]]);return d+e(x,y,w,h,u,{style:'mix-blend-mode:multiply'})};
let S=1;const rnd=()=>{S=(S*16807)%2147483647;return S/2147483647},rr=(p,q)=>p+(q-p)*rnd();
// --- cast ---
const C={
 milo:{skin:'#f6c9a0',sh:'#e2a67c',hair:'#33202a',hi:'#55384a',top:'#2f7de0',st:'#8cc3ff',leg:'#2b2f52',shoe:'#f3f3f7',h:'spike'},
 jaz:{skin:'#8a5434',sh:'#6d3d25',hair:'#1c1420',hi:'#3a2b3c',top:'#e2352f',leg:'#596079',shoe:'#f3f3f7',h:'curls',hood:1},
 mum:{skin:'#f3c096',sh:'#dd9d74',hair:'#6b3a24',hi:'#8d5434',top:'#2f9a5c',leg:'#39456e',shoe:'#7a4a2c',h:'bun',lash:1,apron:1},
 milly:{skin:'#94603f',sh:'#744428',hair:'#1f1522',hi:'#40303f',top:'#ffc22e',leg:'#ffc22e',shoe:'#e2352f',h:'puffs',lash:1,dress:1},
 bell:{skin:'#f0bb94',sh:'#d8966f',hair:'#b9b3b5',hi:'#d8d4d6',top:'#8a6a4b',leg:'#4b4350',shoe:'#35241d',h:'bald',tash:1,tie:'#b93a3a'},
 waiter:{skin:'#c98d62',sh:'#aa6d47',hair:'#221820',hi:'#43313c',top:'#fbfbff',leg:'#23222f',shoe:'#16151c',h:'slick',vest:'#23222f',tash:2},
 guide:{skin:'#f6c9a0',sh:'#e2a67c',hair:'#33202a',hi:'#55384a',top:'#7a2338',leg:'#3b1322',shoe:'#15101c',h:'cap',tie:'#ffcf4a',tash:3},
 stone:{skin:'#e9ebf3',sh:'#b9bfd2',hair:'#dfe3ee',hi:'#fff',top:'#e3e7f1',st:'#cfd5e4',leg:'#cdd3e2',shoe:'#e9ebf3',h:'spike',stone:1}
};
const KID=[['#f6c9a0','#e2a67c'],['#8a5434','#6d3d25'],['#d99a6c','#b97a4e'],['#f9d8ba','#e6b38d'],['#6d4029','#522c1b']],HC=['#3a2330','#c9762f','#1c1420','#e8b94a','#7b4226'],TC=['#37b58a','#ff8a3c','#a05be0','#f25c8a','#ffd23f','#3fa7e0'];
const kid=n=>({skin:KID[n%5][0],sh:KID[n%5][1],hair:HC[(n*3+1)%5],hi:'#ffffff33',top:TC[(n*5+2)%6],leg:'#3b4266',shoe:'#eee',h:['bob','slick','curls','puffs','short'][n%5],lash:n%2});
function eyes(c,o){const k=o.eye||'open',[lx,ly]=o.look||[0,0],b=o.brow||[0,0],s=[];
 for(const q of[-1,1]){const x=q*40,y=-2;
  if(k=='open'||k=='wide'||k=='tear'){const w=k=='wide'?31:27,h=k=='wide'?36:31;s.push(E(x,y,w,h,'#fff',{'stroke-width':6}),e(x+lx*13,y+ly*14,k=='wide'?9:14,k=='wide'?11:17,K),e(x+lx*13+5,y+ly*14-7,5,6,'#fff'));if(k=='tear')s.push(F(`M${x-20},${y+22} q20,16 40,0 l2,8 q-22,18 -44,0z`,'#8fdcff'),P(`M${x+q*14},${y+34} q-7,16 0,24 q10,-6 0,-24z`,'#8fdcff',{'stroke-width':4}))}
  if(k=='happy')s.push(P(`M${x-24},${y+8} q24,-36 48,0`,'none',{'stroke-width':9}));
  if(k=='shut')s.push(P(`M${x-23},${y-2} q23,22 46,0`,'none',{'stroke-width':8}));
  if(k=='squeeze')s.push(P(q<0?`M${x-20},${y-16} L${x+18},${y} L${x-20},${y+16}`:`M${x+20},${y-16} L${x-18},${y} L${x+20},${y+16}`,'none',{'stroke-width':8}));
  if(k=='half'){s.push(E(x,y,27,29,'#fff',{'stroke-width':6}),e(x+lx*13,y+8,14,15,K),F(`M${x-31},${y+2} a30,32 0 0 1 62,0z`,c.skin),P(`M${x-29},${y+2} h58`,'none',{'stroke-width':8}))}
  if(c.lash&&k!='squeeze')s.push(P(`M${x+q*26},${y-15} l${q*12},-9 M${x+q*29},${y-4} l${q*13},-3`,'none',{'stroke-width':5}));
  s.push(P(`M${x-q*22},${y-46-b[0]} Q${x+q*6},${y-56-(b[0]+b[1])/2} ${x+q*28},${y-46-b[1]}`,'none',{'stroke-width':10,stroke:c.stone?'#8d95ab':c.h=='bald'?'#8d8588':c.hair}))}
 return s.join('')}
function mouth(m){const t='#fff',d='#5a1626';switch(m){
 case'smile':return P('M-26,46 q26,24 52,0','none',{'stroke-width':8});case'flat':return P('M-20,54 h40','none',{'stroke-width':8});case'side':return P('M-16,54 q22,6 36,-10','none',{'stroke-width':8});
 case'sad':return P('M-22,60 q22,-20 44,0','none',{'stroke-width':8});case'wob':return P('M-30,54 q8,-11 15,0 t15,0 t15,0 t15,0','none',{'stroke-width':8});
 case'o':return E(0,55,13,16,d,{'stroke-width':6});case'O':return E(0,57,22,27,d,{'stroke-width':6})+F('M-15,72 q15,-16 30,0 q-15,16 -30,0z','#e8677a');
 case'grin':return P('M-40,36 h80 q-4,42 -40,42 q-36,0 -40,-42z',d,{'stroke-width':6})+F('M-35,39 h70 l-3,12 h-64z',t)+F('M-20,70 q20,-16 40,0 q-20,11 -40,0z','#e8677a');
 case'shout':return P('M-38,34 q38,-16 76,0 q8,56 -38,56 q-46,0 -38,-56z',d,{'stroke-width':6})+F('M-31,37 q31,-12 62,0 l-3,10 h-56z',t)+F('M-24,78 q24,-22 48,0 q-24,20 -48,0z','#e8677a');
 case'grit':return P('M-32,42 h64 v20 h-64z',t,{'stroke-width':6})+P('M-16,42 v20 M0,42 v20 M16,42 v20 M-32,52 h64','none',{'stroke-width':4})}return''}
const HEADP='M-88,-32 Q-92,-88 -30,-90 H30 Q92,-88 88,-32 V34 Q84,92 24,92 H-24 Q-84,92 -88,34z';
function hair(c,back){const H=c.hair,h=c.hi,W={fill:H};switch(c.h+(back?'B':'')){
 case'spike':return P('M-96,4 Q-108,-96 -40,-106 L-6,-108 Q-2,-150 34,-168 Q32,-132 46,-106 Q110,-94 96,4 Q86,-8 82,-38 Q62,-30 50,-50 Q34,-28 8,-48 Q-8,-26 -34,-46 Q-52,-26 -80,-40 Q-82,-10 -96,4z',H)+F('M-70,-82 Q-40,-98 -6,-96 Q-44,-88 -64,-68z',h);
 case'curls':return[[-76,-50,26],[-60,-80,30],[-26,-98,31],[14,-102,31],[50,-88,31],[76,-56,27],[-84,-20,18],[85,-24,18]].map(([x,y,q])=>E(x,y,q,q,H)).join('')+F('M-72,-36 Q-60,-92 0,-94 Q62,-92 74,-36 Q40,-60 0,-58 Q-42,-60 -72,-36z',H)+[[-60,-88],[-22,-108],[20,-112],[54,-97]].map(([x,y])=>P(`M${x-10},${y+4} q8,-13 20,-7`,'none',{stroke:h,'stroke-width':6})).join('');
 case'bun':return E(0,-122,38,34,H)+P('M-98,40 Q-112,-98 0,-104 Q112,-98 98,40 Q86,10 84,-26 Q50,-34 30,-64 Q-10,-28 -82,-28 Q-84,10 -98,40z',H)+P('M-20,-136 q16,-12 34,-4','none',{stroke:h,'stroke-width':6});
 case'puffs':return P('M-90,-10 Q-98,-92 0,-98 Q98,-92 90,-10 Q70,-50 0,-52 Q-70,-50 -90,-10z',H)+P('M0,-96 V-54','none',{stroke:h,'stroke-width':5});
 case'puffsB':return[-1,1].map(q=>[[104,-62,34],[126,-84,26],[120,-44,24]].map(([x,y,z])=>E(q*x,y,z,z,H)).join('')+E(q*88,-64,12,16,'#e2352f',{'stroke-width':5})).join('');
 case'bob':return P('M-98,52 Q-112,-96 0,-102 Q112,-96 98,52 Q82,40 82,-22 Q20,-22 -10,-62 Q-36,-26 -82,-22 Q-82,40 -98,52z',H);
 case'slick':return P('M-92,-4 Q-104,-98 10,-104 Q104,-100 92,-4 Q82,-30 78,-50 Q0,-44 -46,-72 Q-60,-40 -80,-36z',H)+P('M-20,-88 Q30,-92 62,-72','none',{stroke:h,'stroke-width':6});
 case'short':return P('M-92,-14 Q-98,-98 0,-102 Q98,-98 92,-14 Q84,-50 60,-58 H-60 Q-84,-50 -92,-14z',H);
 case'bald':return[-1,1].map(q=>P(`M${q*74},-34 Q${q*118},-40 ${q*104},8 Q${q*98},26 ${q*84},14z`,H)).join('');
 case'cap':return P('M-94,8 Q-98,-30 -84,-46 H84 Q98,-30 94,8 Q82,-20 78,-34 H-78 Q-82,-20 -94,8z',H)+P('M-96,-54 Q-84,-128 0,-130 Q84,-128 96,-54 Q0,-34 -96,-54z',c.top)+P('M-88,-52 Q0,-26 88,-52 Q70,-16 0,-16 Q-70,-16 -88,-52z','#241019')+E(0,-88,15,15,'#ffcf4a',{'stroke-width':5})}return''}
const phonesBack=()=>P('M-96,-4 Q-104,-122 0,-124 Q104,-122 96,-4','none',{'stroke-width':30})+P('M-96,-4 Q-104,-122 0,-124 Q104,-122 96,-4','none',{stroke:'#ffc93c','stroke-width':17});
const cup=(x,l)=>R(x-22,-34,44,70,'#ffb81f',18)+r(x-13,-24,12,40,'#ffe58a',6)+(l?glow(x,0,60,60,'#ff4a4a',.9)+e(x+8,18,6,6,'#ff3b3b'):'');
function head(c,o={}){const i=id();let s=hair(c,1);
 s+=[-1,1].map(q=>E(q*90,10,14,20,c.skin,{})).join('')+P(HEADP,o.tint||c.skin)+`<clipPath id="${i}"><path d="${HEADP}"/></clipPath><g clip-path="url(#${i})">`+F('M40,-92 Q72,0 20,96 H100 V-92z',c.sh,{opacity:.55})+(o.red?F(HEADP,'#ff3b3b',{opacity:.34*o.red}):'')+(o.purple?F(HEADP,'#9a4bd8',{opacity:.55}):'')+(o.blush||o.red?[-1,1].map(q=>e(q*56,38,20,12,'#ff5f6d',{opacity:.55})).join(''):'')+'</g>'
 +eyes(c,o)+(c.tash==1?P('M-36,40 q18,-20 36,-4 q18,-16 36,4 q-18,10 -36,2 q-18,8 -36,-2z',c.hair,{'stroke-width':5}):c.tash==2?P('M-28,38 q14,-12 28,-2 q14,-10 28,2 q10,-2 12,-12','none',{'stroke-width':8}):c.tash==3?P('M-34,34 q20,-4 34,4 q14,-8 34,-4','none',{'stroke-width':9,stroke:c.hair}):'')+mouth(o.mouth||'smile')+hair(c)
 +(o.phones?phonesBack()+cup(-100,0)+cup(100,o.light):'')+(o.glasses?[-1,1].map(q=>E(q*40,0,33,33,'#ffffff22',{'stroke-width':6})).join('')+P('M-8,-2 h16'):'')
 +(o.beard?F('M-86,30 Q-80,94 0,98 Q80,94 86,30 Q70,48 44,36 Q0,24 -44,36 Q-70,48 -86,30z',c.hair,{opacity:.28}):'');return s}
// limb: shoulder -> elbow -> hand
function limb(p,w,col,st,hand,skin,o={}){const[[x0,y0],[x1,y1],[x2,y2]]=p,d=`M${x0},${y0} Q${x1},${y1} ${x2},${y2}`;let s=P(d,'none',{'stroke-width':w+13})+P(d,'none',{stroke:col,'stroke-width':w});
 if(st)s+=P(d,'none',{stroke:st,'stroke-width':w,'stroke-dasharray':'15 15','stroke-linecap':'butt'});s+=P(`M${x0+w*.28},${y0} Q${x1+w*.28},${y1} ${x2+w*.28},${y2}`,'none',{stroke:'#000',opacity:.13,'stroke-width':w*.4});
 if(hand)s+=E(x2,y2,w*.62,w*.58,skin)+(o.point?P(`M${x2},${y2} l${o.point[0]*30},${o.point[1]*30}`,'none',{'stroke-width':24})+P(`M${x2},${y2} l${o.point[0]*30},${o.point[1]*30}`,'none',{stroke:skin,'stroke-width':12}):'');return s}
function body(k,o={}){const c=typeof k=='string'?C[k]:k,sit=o.sit,lg=o.legs||[[[-28,-120],[-34,-60],[-36,-14]],[[28,-120],[34,-60],[36,-14]]],ar=o.arms||[[[-62,-226],[-98,-180],[-92,-130]],[[62,-226],[98,-180],[92,-130]]],i=id();
 const TD=o.wide?'M-66,-246 Q0,-262 66,-246 Q80,-180 78,-112 H-78 Q-80,-180 -66,-246z':'M-62,-246 Q0,-260 62,-246 Q70,-180 66,-112 H-66 Q-70,-180 -62,-246z';
 const leg=q=>limb(lg[q],c.dress?26:42,c.dress?c.skin:c.leg,0)+G(P('M-24,-20 H14 Q44,-14 44,8 Q44,16 34,16 H-24 Q-30,0 -24,-20z',c.shoe)+r(-24,8,64,8,'#00000022'),`translate(${lg[q][2][0]},${lg[q][2][1]}) scale(${(o.feet||[-1,1])[q]},1) rotate(${(o.frot||[0,0])[q]})`);
 const arm=q=>limb(ar[q],34,c.top,c.st,1,c.skin,{point:(o.point||[])[q]});
 let s='';if(o.back)for(const q of o.back)s+=arm(q);
 if(!o.noLegs&&o.lap==null)s+=leg(0)+leg(1);
 if(c.dress)s+=P('M-56,-240 Q0,-256 56,-240 L96,-76 Q0,-52 -96,-76z',c.top)+F('M30,-246 Q50,-160 52,-66 L96,-76 L56,-240z','#000',{opacity:.13})+[-190,-150].map(y=>e(0,y,7,7,'#e2352f')).join('');
 else{s+=`<clipPath id="${i}"><path d="${TD}"/></clipPath>`+P(TD,c.top)+`<g clip-path="url(#${i})">`+(c.st?[-236,-204,-172,-140].map(y=>r(-90,y,180,16,c.st)).join(''):'')+(c.vest?F('M-80,-262 H-22 L0,-180 L22,-262 H80 V-100 H-80z',c.vest):'')+F('M22,-262 Q58,-180 30,-100 H90 V-262z','#000',{opacity:.15})+'</g>'+P(TD,'none')
 +(c.hood?P('M-46,-250 Q0,-214 46,-250 Q30,-230 0,-224 Q-30,-230 -46,-250z','#b8231f')+P('M-40,-156 h80 l8,38 h-96z','#c92a25',{'stroke-width':5})+P('M-12,-230 v34 M12,-230 v34','none',{stroke:'#fff','stroke-width':5}):'')+(c.apron?P('M-40,-214 H40 L48,-108 H-48z','#fff3dc',{'stroke-width':5}):'')+(c.tie?P('M-10,-252 h20 l-4,14 l12,66 l-18,20 l-18,-20 l12,-66z',c.tie,{'stroke-width':5}):'')}
 if(o.lap!=null)for(const q of[0,1]){const m=q?1:-1,f=o.lap;s+=limb([[m*36,-100],[m*41,(f-100)/2],[m*41,f]],42,c.leg,0)+G(P('M-24,-20 H14 Q44,-14 44,8 Q44,16 34,16 H-24 Q-30,0 -24,-20z',c.shoe)+r(-24,8,64,8,'#00000022'),`translate(${m*41},${f}) scale(${m},1)`)+P(`M${m*35-29},-118 q0,-22 29,-22 q29,0 29,22 v12 q0,24 -29,24 q-29,0 -29,-24z`,c.leg)+F(`M${m*35+4},-136 q21,2 21,20 v8 q0,20 -21,21z`,'#000',{opacity:.13})}
 const hd=G(head(c,o),`translate(${(o.hx||0)},${-322+(o.hy||0)}) rotate(${o.hr||0}) scale(${o.hs||1})`);
 if(!o.armsTop)for(const q of[0,1])if(!(o.back||[]).includes(q))s+=arm(q);s+=hd;if(o.armsTop)for(const q of[0,1])if(!(o.back||[]).includes(q))s+=arm(q);return s}
const man=(k,x,y,z,o={})=>G((o.noShadow?'':e(0,12,96,16,'#140c28',{opacity:.3}))+G(body(k,o),`rotate(${o.rot||0} 0 -180)`),`translate(${x},${y}) scale(${(o.flip?-1:1)*z},${z})`,o.op?{opacity:o.op}:{});
const bubble=(t,x,y,w,h,tx,ty,z=44,o={})=>{const a=x-w/2,b=x+w/2,c=y-h/2,d=y+h/2,m=Math.max(a+70,Math.min(b-70,x+(tx-x)*.45)),up=ty<c;
 return P(`M${a+34},${c} ${up?`H${m-26} L${tx},${ty} L${m+26},${c}`:''} H${b-34} q34,0 34,34 V${d-34} q0,34 -34,34 ${up?'':`H${m+26} L${tx},${ty} L${m-26},${d}`} H${a+34} q-34,0 -34,-34 V${c+34} q0,-34 34,-34z`,o.f||'#fff')+T(t,x,y+z*.35,z,K)};
const sparkle=(x,y,q,c='#fff',o=.9)=>F(`M${x},${y-q} Q${x+q*.12},${y-q*.12} ${x+q},${y} Q${x+q*.12},${y+q*.12} ${x},${y+q} Q${x-q*.12},${y+q*.12} ${x-q},${y} Q${x-q*.12},${y-q*.12} ${x},${y-q}z`,c,{opacity:o});
const sky=(c)=>{const[d,u]=LG(c);return d+r(0,0,1920,1080,u)};
const vig=(o=.5,c='#120a2a')=>{const i=id();return`<radialGradient id="${i}" cx=".5" cy=".48" r=".75"><stop offset=".55" stop-color="${c}" stop-opacity="0"/><stop offset="1" stop-color="${c}" stop-opacity="${o}"/></radialGradient>`+r(0,0,1920,1080,`url(#${i})`)};
const beam=(pts,c,o=.5,q=[0,0,0,1])=>{const[d,u]=LG([[0,c,o],[1,c,0]],{x1:q[0],y1:q[1],x2:q[2],y2:q[3]});return d+F(pts,u,{style:'mix-blend-mode:screen'})};
const confetti=(n,y0,y1)=>{let s='';for(let i=0;i<n;i++)s+=G(r(-8,-5,16,10,TC[i%6],2),`translate(${rr(0,1920)},${rr(y0,y1)}) rotate(${rr(0,180)})`);return s};
