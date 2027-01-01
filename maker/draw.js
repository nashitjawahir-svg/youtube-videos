// Drawing kit. World is 1080x1920. Floor line at y=1150. Any number in a view may be
// [from,to] (eased over the scene) or [from,to,startFrac,endFrac].
const W=1080,H=1920,FL=1150;let c,ST,TL,T;
const ease=x=>x*x*(3-2*x),cl=x=>Math.max(0,Math.min(1,x));
function tw(v,p){return Array.isArray(v)&&typeof v[0]=='number'?v[0]+(v[1]-v[0])*ease(cl((p-(v[2]||0))/((v[3]??1)-(v[2]||0)))):v}
function res(o,p){const r={};for(const k in o)r[k]=k=='cols'?o[k]:tw(o[k],p);return r}
const R=(x,y,w,h,r,f)=>{c.fillStyle=f;c.beginPath();c.roundRect(x,y,w,h,r||0);c.fill()};
const E=(x,y,a,b,f)=>{c.fillStyle=f;c.beginPath();c.ellipse(x,y,a,b||a,0,0,7);c.fill()};
const L=(pts,w,f)=>{c.strokeStyle=f;c.lineWidth=w;c.lineCap=c.lineJoin='round';c.beginPath();pts.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.stroke()};
const sh=(h,k)=>{const n=parseInt(h.slice(1),16);return'#'+[16,8,0].map(s=>Math.max(0,Math.min(255,Math.round((n>>s&255)*k))).toString(16).padStart(2,'0')).join('')};
const glow=(x,y,r,col,a)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'transparent');c.save();c.globalAlpha*=a;c.globalCompositeOperation='screen';c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()};
const txt=(s,x,y,z,f,font,al)=>{c.font=`${z}px ${font||'P'}`;c.textAlign=al||'center';c.fillStyle=f;c.fillText(s,x,y)};
// Every prop draws around its own origin: (0,0) = where it touches the floor/wall centre.
const P={
 black(o){c.fillStyle='#000';c.fillRect(-3*W,-3*H,7*W,7*H)},
 door(o){const w=230,h=520,a=o.open||0,col=o.color||'#8a5a3a';R(-w/2-16,-h-16,w+32,h+16,4,sh(col,.35));R(-w/2,-h,w,h,0,o.inside||'#020206');
  if(o.eyes&&a>.2){E(35,-h+150,9,11,'#fff');E(80,-h+150,9,11,'#fff')}
  if(o.fingers)for(let i=0;i<4;i++)R(-w/2+w*(1-a*.75)-22,-h/2-60+i*32,70*o.fingers,22,11,'#aab4b2');
  const dw=w*(1-a*.75),sk=a*26;c.fillStyle=col;c.beginPath();c.moveTo(-w/2,-h);c.lineTo(-w/2+dw,-h+sk*.5);c.lineTo(-w/2+dw,sk);c.lineTo(-w/2,0);c.fill();
  R(-w/2+dw*.16,-h+48,dw*.68,185,3,sh(col,.68));R(-w/2+dw*.16,-h+275,dw*.68,200,3,sh(col,.68));E(-w/2+dw*.9,-h/2+10,11,13,'#e5b93c');if(o.number)txt(o.number,-w/2+dw/2,-h+160,70,'#e8d9b0','A')},
 window(o){R(-150,-190,300,380,6,'#2b2230');R(-132,-172,264,344,0,'#0c1838');E(60,-90,34,34,'#e9e4c8');E(74,-98,30,30,'#0c1838');
  if(o.face){R(-60,-60*o.face+60,120,150,30,'#05050a');E(-24,-60*o.face+110,10,13,'#fff');E(24,-60*o.face+110,10,13,'#fff');}
  if(o.rain)for(let i=0;i<26;i++){const x=(i*71)%260-130,y=((i*97+T*900)%340)-170;L([[x,y],[x-5,y+26]],2,'#8fb4e855')}
  R(-6,-172,12,344,0,'#2b2230');R(-132,-6,264,12,0,'#2b2230');R(-165,185,330,20,4,'#3b2e3e')},
 bed(o){const b=o.color||'#2f66c4';R(-250,-200,26,200,6,'#4a2c26');R(230,-130,24,130,6,'#4a2c26');R(-235,-105,475,75,14,b);R(-235,-60,475,34,6,sh(b,.65));R(-225,-140,130,54,20,'#dfe3ee');if(o.lump){c.fillStyle=sh(b,1.15);c.beginPath();c.ellipse(60,-95,150,70*o.lump,0,Math.PI,0);c.fill()}},
 desk(o){R(-200,-215,400,24,5,'#8d5430');R(-180,-192,24,192,0,'#6d3f25');R(156,-192,24,192,0,'#6d3f25')},
 monitor(o){R(-20,-40,40,40,0,'#141420');R(-60,-10,120,12,4,'#141420');R(-150,-240,300,205,12,'#161622');R(-136,-226,272,177,4,o.screen||'#2c5cff');if(o.text)txt(o.text,0,-125,o.size||44,'#fff','A');if(o.glow!==0)glow(0,-140,420,o.screen||'#3d6bff',.5)},
 lamp(o){const f=o.flicker&&Math.sin(T*37)*Math.sin(T*11)>.25?.25:1;R(-5,-130,10,130,0,'#3a2b30');R(-40,-8,80,10,5,'#3a2b30');c.fillStyle=f<1?'#7c332f':'#ff6b5a';c.beginPath();c.moveTo(-38,-200);c.lineTo(38,-200);c.lineTo(66,-115);c.lineTo(-66,-115);c.fill();glow(0,-130,460,o.color||'#ff7a4a',.55*f)},
 poster(o){c.rotate(o.tilt??-.1);R(-95,-130,190,260,4,'#d9cfae');R(-80,-115,160,230,0,'#1d2d5c');if(o.text)txt(o.text,0,20,o.size||60,'#ffd23f','A');else{E(0,-25,48,48,'#e8623a');c.fillStyle='#101a3a';c.beginPath();c.moveTo(-80,115);c.lineTo(-80,60);c.lineTo(-25,5);c.lineTo(20,55);c.lineTo(45,30);c.lineTo(80,65);c.lineTo(80,115);c.fill()}},
 wardrobe(o){const g=(o.open||0)*70;R(-160,-560,320,560,8,'#5d3821');R(-146,-545,292,520,0,'#030308');if(o.eyes&&g>15){E(-18,-370,9,12,'#fff');E(18,-370,9,12,'#fff')}R(-146,-545,144-g,520,4,'#7c4d2c');R(2+g,-545,144-g,520,4,'#7c4d2c');E(-22-g,-290,9,9,'#e5b93c');E(22+g,-290,9,9,'#e5b93c')},
 mirror(o){R(-130,-520,260,480,130,'#b08a3e');R(-112,-502,224,444,112,'#33486a');L([[-60,-380],[10,-460]],8,'#ffffff33');if(o.shadow){c.save();c.globalAlpha*=o.shadow;R(-45,-370,90,90,16,'#040408');R(-55,-280,110,220,20,'#040408');E(-18,-330,8,10,'#fff');E(18,-330,8,10,'#fff');c.restore()}},
 phone(o){R(-210,-420,420,840,50,'#0a0a12');R(-190,-398,380,796,36,o.screen||'#22386a');const a=(o.lines||'').split('|');a.forEach((s,i)=>{if(!s)return;const me=s[0]=='>',t=me?s.slice(1):s;let z=34;c.font=z+'px P';while(c.measureText(t).width>300)c.font=--z+'px P';const w=c.measureText(t).width+44,y=-330+i*96,k=cl((o.show??99)-i);if(k<=0)return;c.save();c.globalAlpha*=k;R(me?172-w:-172,y,w,74,28,me?'#2f7dff':'#56648a');txt(t,me?172-w/2:-172+w/2,y+49,z,'#fff');c.restore()});glow(0,0,620,'#4a78ff',.25)},
 panel(o){R(-400,-250,800,500,12,'#e8e2cc');R(-384,-234,768,468,6,'#141a33');txt(o.head||'',0,-150,56,'#f0b93a','M');txt(o.big||'',0,45,o.size||170,o.color||'#7ee08a','M');txt(o.sub||'',0,170,44,'#fff','M')},
 text(o){txt(o.text,0,0,o.size||80,o.color||'#fff',o.font||'M')},
 table(o){R(-170,-170,340,22,6,'#7a4a2c');R(-140,-150,20,150,0,'#5a351f');R(120,-150,20,150,0,'#5a351f')},
 stairs(o){for(let i=0;i<8;i++)R(-260+i*65,-65*(i+1),520-i*65,66,0,i%2?'#3b2a3d':'#46324a')},
 tree(o){R(-26,-420,52,420,10,'#120e16');for(const[a,b,d]of[[-190,-640,16],[170,-660,16],[-110,-760,12],[70,-800,12],[-250,-480,10],[230,-500,10]])L([[0,-380],[a*.5,b*.72],[a,b]],d*1.6,'#120e16')},
 car(o){const k=o.color||'#a33b3b';R(-260,-170,520,120,34,k);R(-150,-270,310,120,40,sh(k,.75));R(-130,-250,130,85,16,'#16243f');R(15,-250,120,85,16,'#16243f');for(const x of[-155,155]){E(x,-48,50,50,'#08080c');E(x,-48,20,20,'#555')}if(o.lights)glow(270,-120,420,'#ffe9a8',.8)},
 house(o){c.fillStyle='#2b1722';c.beginPath();c.moveTo(-390,-520);c.lineTo(0,-780);c.lineTo(390,-520);c.fill();R(-340,-520,680,520,0,'#1c1830');const lit=(o.lit||'').split('');[[-190,-400],[190,-400],[-190,-160],[190,-160]].forEach(([x,y],i)=>{const on=lit[i]=='1';R(x-70,y-75,140,150,4,on?'#ffcf6b':'#0a0c1c');if(on)glow(x,y,210,'#ffb347',.5);if(lit[i]=='2'){E(x-16,y,7,9,'#fff');E(x+16,y,7,9,'#fff')}R(x-3,y-75,6,150,0,'#1c1830')});R(-50,-170,100,170,4,'#5a2f22')},
 shadow(o){const w=Math.sin(T*1.7)*.02,k='#030306';c.rotate(w);R(-52,-560,104,300,30,k);const a=o.reach||0;for(const s of[-1,1]){L([[s*45,-530],[s*(95+a*50),-330-a*160],[s*(80+a*150),-90-a*330]],22,k);L([[s*22,-280],[s*28,-140],[s*24,0]],26,k);for(let i=-1;i<2;i++)L([[s*(80+a*150),-90-a*330],[s*(80+a*150)+i*16,-40-a*350]],8,k)}R(-20,-600,40,60,0,k);c.save();c.translate(0,-640);c.rotate(o.tilt??.12);R(-58,-66,116,128,26,k);if(o.eyes!==0){glow(0,-8,130,'#cfe0ff',.35);E(-23,-10,12,14,'#fff');E(23,-10,12,14,'#fff');E(-23,-8,4,5,'#000');E(23,-8,4,5,'#000')}if(o.smile){c.strokeStyle='#fff';c.lineWidth=7;c.beginPath();c.arc(0,8,30,.25,2.9);c.stroke()}c.restore()},
 hand(o){const n=o.len||3,q=[[0,0]];for(let i=1;i<=n;i++)q.push([i*95,(i%2?-55:45)+Math.sin(T*3+i)*7]);L(q,40,'#58625f');L(q,30,'#b9c4c1');const[x,y]=q[n];E(x+22,y,46,36,'#b9c4c1');for(let i=0;i<5;i++){const a=-1.1+i*.45+Math.sin(T*4+i)*.05;const p=[x+30+Math.cos(a)*120,y+Math.sin(a)*105];L([[x+30,y],[x+30+Math.cos(a-.2)*65,y+Math.sin(a-.25)*62],p],15,'#b9c4c1');E(p[0],p[1],9,9,'#333c3a')}},
 // pose: front | side | back. dir -1 flips. look -1..1, scared 0..1, walk 0/1, sit, armUp 0..1
 person(o){if(o.hero)Object.assign(o,{shirt:'#4f86d9',hair:'#33221f',skin:'#e6b592',stripes:1,hat:0});const s=o.shirt||'#4f86d9',h=o.hair||'#33221f',k=o.skin||'#e6b592',pose=o.pose||'front';if(o.dir==-1)c.scale(-1,1);const wk=o.walk?Math.sin(T*9):0;if(o.walk)c.translate(0,-Math.abs(wk)*6);
  const leg='#2a4468';E(0,o.walk?Math.abs(wk)*6:2,75,12,'#00000055');
  if(pose=='side'){if(o.sit){R(-26,-128,100,40,12,leg);R(44,-110,32,104,8,leg);R(42,-14,50,16,8,'#c0392b')}else for(const d of[-1,1]){c.save();c.translate(0,-112);c.rotate(d*wk*.5);R(-17,0,34,100,8,d<0?sh(leg,.75):leg);R(-19,92,52,20,8,'#c0392b');c.restore()}
   R(-40,-262,80,155,18,s);if(o.stripes)for(let i=0;i<3;i++)R(-40,-240+i*40,80,9,0,sh(s,1.35));c.save();c.translate(0,-238);c.rotate(o.armUp?-1.6-o.armUp:o.sit?-1.1:-wk*.55);R(-14,0,28,95,14,sh(s,.85));E(0,98,15,15,k);c.restore();
   R(-55,-392,112,122,20,k);R(-62,-414,124,58,18,h);R(-62,-400,44,92,14,h);E(28,-335,8,11,'#1b1b2b');if(o.scared)E(40,-300,9,12*o.scared,'#7a3f45');else R(28,-303,24,7,3,'#7a3f45');}
  else{for(const x of[-34,4]){R(x,-112,30,104,6,leg);R(x-3,-14,38,16,7,'#c0392b')}
   for(const d of[-1,1]){c.save();c.translate(d*62,-245);c.rotate(o.armUp&&d>0?-2.6*o.armUp:-d*.06);R(-15,0,30,112,14,sh(s,.85));E(0,114,16,16,k);c.restore()}
   R(-60,-262,120,160,24,s);if(o.stripes)for(let i=0;i<3;i++)R(-60,-238+i*42,120,10,0,sh(s,1.35));R(-20,-280,40,24,0,sh(k,.85));
   if(pose=='back'){R(-68,-416,136,140,30,h)}else{R(-62,-400,124,126,24,k);R(-70,-420,140,60,24,h);R(-70,-400,20,70,8,h);R(50,-400,20,70,8,h);c.fillStyle=h;c.beginPath();c.moveTo(-6,-415);c.lineTo(14,-446);c.lineTo(32,-415);c.fill();
    const bl=(T%3.4)<.12,z=o.scared||0,lk=(o.look||0)*6;for(const x of[-29,29]){if(bl)R(x-13,-336,26,4,2,'#5a3a33');else{R(x-14,-350-z*4,28,26+z*8,8,'#fff');if(!o.blank)R(x-5+lk,-346-z*2,10,17,5,'#1a2036');else glow(x,-337,40,'#fff',.5)}c.save();c.translate(x,-362-z*6);c.rotate((x<0?-1:1)*z*.28);R(-16,-4,32,7,3,h);c.restore()}
    if(o.smile){c.strokeStyle='#7a3f45';c.lineWidth=6;c.beginPath();c.arc(0,-308,16,.2,2.9);c.stroke()}else R(-12-z*2,-304,24+z*4,7+z*13,5,'#7a3f45')}}
  if(o.hat){R(-80,-405,160,20,8,sh(o.hat,.85));R(-62,-455,124,58,20,o.hat)}},
};
function bg(v){const w=v.wall||'#2b3566',f=v.floor||'#241a2c';
 if(v.set=='none'){c.fillStyle=v.wall||'#030308';c.fillRect(-W,-H,3*W,3*H);return}
 if(v.set=='outside'){const g=c.createLinearGradient(0,0,0,FL);g.addColorStop(0,'#050817');g.addColorStop(1,v.wall||'#1b2450');c.fillStyle=g;c.fillRect(-W,-H,3*W,H+FL);for(let i=0;i<70;i++)E((i*397)%1500-200,(i*211)%820,1.5+i%3*.7,0,`rgba(255,255,255,${.3+.3*Math.sin(T*2+i)})`);E(860,230,62,62,'#e9e4c8');E(884,215,54,54,'#080c20')}
 else{c.fillStyle=w;c.fillRect(-W,-H,3*W,H+FL);for(let x=-W;x<2*W;x+=120){c.fillStyle='#ffffff0a';c.fillRect(x,-H,60,H+FL)}R(-W,FL-34,3*W,34,0,sh(w,.55))}
 c.fillStyle=f;c.fillRect(-W,FL,3*W,2*H);if(v.set!='outside')for(let y=FL+50,d=50;y<H+600;d*=1.35,y+=d){c.fillStyle='#00000030';c.fillRect(-W,y,3*W,5)}}
function frame(t,cap=true){T=t;let i=TL.scenes.findIndex(s=>t<s[1]);if(i<0)i=TL.scenes.length-1;const[a,b]=TL.scenes[i],p=cl((t-a)/(b-a)),v=ST.scenes[i].view;
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.fillStyle='#000';c.fillRect(0,0,W,H);
 const m=res(v.cam||{zoom:[1,1.06]},p),z=m.zoom||1,k=(m.shake||0)*14;c.save();c.translate(W/2+Math.sin(t*61)*k,800+Math.cos(t*53)*k);c.scale(z,z);c.translate(-(m.x??W/2),-(m.y??800));
 bg(v);for(const q of v.props||[]){const o=res(q,p);if(o.from!==undefined&&p<o.from||o.to!==undefined&&p>o.to)continue;c.save();c.globalAlpha=o.alpha??1;c.translate(o.x??W/2,o.y??FL);c.scale(o.s??1,o.s??1);if(o.rot)c.rotate(o.rot);if(!P[o.type])throw Error('unknown prop '+o.type);P[o.type](o);c.restore()}
 c.restore();
 const dk=tw(v.dark??.45,p);const g=c.createRadialGradient(W/2,800,300,W/2,800,1250);g.addColorStop(0,`rgba(3,3,14,${dk*.12})`);g.addColorStop(1,`rgba(2,2,8,${Math.min(1,dk+.3)})`);c.fillStyle=g;c.fillRect(0,0,W,H);
 if(v.red)glow(W/2,800,1200,'#ff2020',tw(v.red,p));
 if(cap){const w=TL.words.find((w,j)=>t>=w[0][1]&&t<Math.min(w[w.length-1][2]+.25,TL.words[j+1]?.[0][1]??1e9));if(w){let z=78;const sp=22;c.font=z+'px P';let tot=()=>w.reduce((s,q)=>s+c.measureText(q[0]).width,0)+sp*(w.length-1);while(tot()>940){z-=3;c.font=z+'px P'}let x=(W-tot())/2;c.textAlign='left';for(const q of w){c.lineWidth=20;c.lineJoin='round';c.strokeStyle='#000';c.strokeText(q[0],x,1420);c.fillStyle=t>=q[1]&&t<q[2]?(q[3]?'#fff':'#ffd23f'):(q[3]||'#fff');c.fillText(q[0],x,1420);x+=c.measureText(q[0]).width+sp}}}}
function thumb(){const h=ST.thumbnail,s=TL.scenes[h.scene];frame(s[0]+(s[1]-s[0])*(h.at??.5),false);const g=c.createLinearGradient(0,1150,0,H);g.addColorStop(0,'transparent');g.addColorStop(.45,'#05050fe0');g.addColorStop(1,'#05050f');c.fillStyle=g;c.fillRect(0,1150,W,H-1150);const put=(s,y,z,f)=>{do{c.font=z+'px A';z-=6}while(c.measureText(s).width>960);c.textAlign='center';c.lineWidth=26;c.lineJoin='round';c.strokeStyle='#000';c.strokeText(s,W/2,y);c.fillStyle=f;c.fillText(s,W/2,y)};put(h.top.toUpperCase(),1410,150,'#fff');put(h.big.toUpperCase(),1660,250,'#ffd23f')}
async function init(st,tl){ST=st;TL=tl;c=document.querySelector('canvas').getContext('2d');await Promise.all(['P','A'].map(f=>document.fonts.load('40px '+f)))}
const grab=(q=.92)=>document.querySelector('canvas').toDataURL('image/jpeg',q).split(',')[1];
