// Extra scene for the joined video: the subscribe and like reminder.
PIC.sub=p=>{fill('#1b1830','#0a0912');const on=p>.5,k=ease(cl(p*7)),pr=p>.44&&p<.5?.93:1;
 guy(250,740,1.12,COMBO({look:1,smile:1,armR:-1.7+Math.sin(T*5)*.12}));
 c.save();c.translate(790,270);c.scale(k*pr,k*pr);R(-300,-75,600,150,75,on?'#5a5a66':'#e8261c');txt(on?'SUBSCRIBED':'SUBSCRIBE',0,34,92,'#fff','A');c.restore();
 const l=cl((p-.18)*6),liked=p>.62;c.save();c.globalAlpha=l;c.translate(660,470);const s=1+(liked?Math.max(0,.35-(p-.62)*4):0);c.scale(s,s);E(0,0,72,72,liked?'#2f7dff':'#3a3557');R(-36,-6,18,42,4,'#fff');c.fillStyle='#fff';c.beginPath();c.moveTo(-12,-6);c.lineTo(6,-42);c.quadraticCurveTo(24,-40,16,-8);c.lineTo(38,-8);c.quadraticCurveTo(46,20,30,36);c.lineTo(-12,36);c.fill();c.restore();
 c.save();c.globalAlpha=l;c.translate(900,470);E(0,0,72,72,on?'#ffb800':'#3a3557');c.rotate(on?Math.sin(T*16)*.25*Math.max(0,1-(p-.5)*4):0);c.fillStyle='#fff';c.beginPath();c.moveTo(-34,22);c.quadraticCurveTo(-24,10,-24,-10);c.arc(0,-10,24,Math.PI,0);c.quadraticCurveTo(24,10,34,22);c.fill();E(0,30,9,7,'#fff');c.restore();
 if(p<.5){const q=ease(cl((p-.15)/.29)),x=1180-330*q,y=640-330*q;c.fillStyle='#fff';c.strokeStyle='#111';c.lineWidth=5;c.beginPath();[[0,0],[0,62],[15,48],[26,72],[38,66],[27,43],[46,42]].forEach((v,i)=>i?c.lineTo(x+v[0],y+v[1]):c.moveTo(x+v[0],y+v[1]));c.closePath();c.fill();c.stroke()}};
