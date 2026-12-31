// Widescreen commentary look: blurred picture behind, glowing framed picture in front, big captions.
// Pictures are functions PIC.name(p) drawn in a 1280x720 space (p = 0..1 through the scene).
const LW=1920,LH=1080,PIC={};let C;
const oc=(w,h)=>{const k=document.createElement('canvas');k.width=w;k.height=h;return k},big=oc(1280,720),tiny=oc(64,36);
function paint(name,p){const old=c;c=big.getContext('2d');c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.textAlign='center';if(!PIC[name])throw Error('no picture '+name);c.save();PIC[name](p);c.restore();
 const g=c.createRadialGradient(640,340,300,640,360,800);g.addColorStop(0,'transparent');g.addColorStop(1,'#000000a0');c.fillStyle=g;c.fillRect(0,0,1280,720);c=old}
function frame(t,cap=true){c=C;T=t;let i=TL.scenes.findIndex(s=>t<s[1]);if(i<0)i=TL.scenes.length-1;const[a,b]=TL.scenes[i],p=cl((t-a)/(b-a)),v=ST.scenes[i].view,q=cl((t-a)/.28),e=1-(1-q)**3;
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.imageSmoothingQuality='high';c.fillStyle='#000';c.fillRect(0,0,LW,LH);
 if(v.full){paint(v.pic,p);const z=1.02+.04*p+(1-e)*.08;c.drawImage(big,LW/2-LW*z/2,LH/2-LH*z/2,LW*z,LH*z)}
 else{paint(v.bg,.5);const k=tiny.getContext('2d');k.imageSmoothingQuality='high';k.drawImage(big,0,0,64,36);const dx=Math.sin(t*.25)*40;c.drawImage(tiny,-140+dx,-80,LW+280,LH+160);c.fillStyle='#05030c70';c.fillRect(0,0,LW,LH);
  paint(v.pic,p);const w=1440,h=810,s=(.9+.1*e)*(1+.015*p);c.save();c.globalAlpha=Math.min(1,q*2);c.translate(LW/2,470);c.scale(s,s);
  c.shadowColor='#ff4fa3';c.shadowBlur=60;c.fillStyle='#ffd0e6';c.beginPath();c.roundRect(-w/2-6,-h/2-6,w+12,h+12,38);c.fill();c.fill();c.shadowBlur=0;
  c.beginPath();c.roundRect(-w/2,-h/2,w,h,32);c.clip();const z=1.02+.06*p;c.drawImage(big,-w/2*z,-h/2*z,w*z,h*z);c.restore()}
 if(cap){const w=TL.words.find((w,j)=>t>=w[0][1]&&t<Math.min(w[w.length-1][2]+.25,TL.words[j+1]?.[0][1]??1e9));if(w){const s=w.map(q=>q[0]).join(' ');c.font='92px P';c.textAlign='center';c.lineJoin='round';c.lineWidth=24;c.strokeStyle='#000';c.strokeText(s,LW/2,960);c.fillStyle='#fff';c.fillText(s,LW/2,960)}}}
function thumb(){c=C;const h=ST.thumbnail;T=1;c.setTransform(1,0,0,1,0,0);c.fillStyle='#fff';c.fillRect(0,0,LW,LH);h.draw?PIC[h.draw]():0;PIC.thumb(h);c.setTransform(1,0,0,1,0,0);c.textAlign='center';c.font='130px P';c.fillStyle='#111';c.fillText(h.small,1330,400);let bz=250;c.font=bz+'px P';while(c.measureText(h.big).width>800){bz-=6;c.font=bz+'px P'}const w=c.measureText(h.big).width+100;R(1330-w/2,470,w,320,0,'#e8261c');c.fillStyle='#fff';c.fillText(h.big,1330,630+bz*.36)}
async function init(st,tl){ST=st;TL=tl;C=c=document.querySelector('canvas').getContext('2d');for(const n in st.photos||{}){IMG[n]=new Image();IMG[n].src=st.photos[n];await IMG[n].decode()}await Promise.all(['P','A'].map(f=>document.fonts.load('40px '+f)))}
