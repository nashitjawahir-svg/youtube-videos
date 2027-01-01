// New cast for the lies story, on top of ../art/lib.js
Object.assign(C,{
 you:{skin:'#e9b488',sh:'#cf9163',hair:'#4a2b1f',hi:'#7a4c36',top:'#ff7a2f',leg:'#2c3a66',shoe:'#fff',h:'mess',hood:1,hc:'#d95a14'},
 judge:{skin:'#f3c3a0',sh:'#d99a78',hair:'#f4f1ea',hi:'#fff',top:'#2a2140',leg:'#2a2140',shoe:'#111',h:'wig',tie:'#fff'},
 thief:{skin:'#f0bb94',sh:'#d8966f',hair:'#3b2a2a',hi:'#5c4444',top:'#f4f4fb',st:'#41406a',leg:'#41406a',shoe:'#222',h:'bald',tash:1},
 guard:{skin:'#8a5434',sh:'#6d3d25',hair:'#1c1420',hi:'#3a2b3c',top:'#2456a6',leg:'#1b2c57',shoe:'#111',h:'cap',tie:'#0f1c3c'},
 typist:{skin:'#f6c9a0',sh:'#e2a67c',hair:'#a8422a',hi:'#d0694a',top:'#2aa58c',leg:'#333',shoe:'#333',h:'bun',lash:1},
 gran:{skin:'#f3c9ab',sh:'#d9a283',hair:'#cfcbd8',hi:'#f2f0f7',top:'#b06ad0',leg:'#444',shoe:'#444',h:'bun',lash:1},
 teacher:{skin:'#94603f',sh:'#744428',hair:'#1f1522',hi:'#40303f',top:'#c53b6b',leg:'#333',shoe:'#222',h:'bob',lash:1},
 pm:{skin:'#f6c9a0',sh:'#e2a67c',hair:'#8b8792',hi:'#c2beca',top:'#22315e',leg:'#1b2447',shoe:'#111',h:'slick',tie:'#e2352f'}
});
const _hair=hair;hair=function(c,back){const H=c.hair,h=c.hi;
 if(c.h=='mess'&&!back)return P('M-96,6 Q-116,-40 -92,-72 L-112,-96 Q-84,-98 -70,-104 L-74,-132 Q-44,-118 -22,-118 L-8,-150 Q12,-126 30,-118 L58,-140 Q62,-112 76,-98 L108,-100 Q96,-78 96,-60 Q112,-30 94,8 Q84,-8 82,-34 Q66,-30 54,-52 Q40,-26 14,-48 Q-2,-22 -28,-46 Q-46,-24 -80,-36 Q-82,-10 -96,6z',H)+F('M-64,-86 Q-34,-102 2,-100 Q-36,-90 -56,-72z',h);
 if(c.h=='wig'&&back)return[-1,1].map(q=>[-40,-4,32,66].map(y=>E(q*104,y,25,21,H)).join('')).join('');
 if(c.h=='wig')return P('M-98,-6 Q-112,-100 0,-112 Q112,-100 98,-6 Q84,-44 62,-56 H-62 Q-84,-44 -98,-6z',H)+[-66,-34,0,34,66].map((x,i)=>P(`M${x-14},${-74-(i%4?10:0)} q14,-18 28,0`,'none',{stroke:'#cdc6ba','stroke-width':6})).join('')+P('M0,-110 V-60','none',{stroke:'#cdc6ba','stroke-width':5});
 return _hair(c,back)};
const _b2=body;body=function(k,o={}){const c=typeof k=='string'?C[k]:k,s=_b2(k,o);return c.hc?s.replaceAll('#c92a25',c.hc).replaceAll('#b8231f',c.hc):s};
