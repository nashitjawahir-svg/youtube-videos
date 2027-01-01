// The rest of the cast for the lies story
Object.assign(C,{
 ollie:{skin:'#8a5434',sh:'#6d3d25',hair:'#1c1420',hi:'#3a2b3c',top:'#35b37e',leg:'#2b3157',shoe:'#fff',h:'curls'},
 dad:{skin:'#e9b488',sh:'#cf9163',hair:'#4a2b1f',hi:'#7a4c36',top:'#4f8f5f',leg:'#3b4b78',shoe:'#5a3a26',h:'bobble',hat:'#e2453a',tash:1,apron:1},
 dadj:{skin:'#e9b488',sh:'#cf9163',hair:'#4a2b1f',hi:'#7a4c36',top:'#f2b134',st:'#d8543f',leg:'#3b4b78',shoe:'#5a3a26',h:'bobble',hat:'#e2453a',tash:1,arm3:1},
 dady:{skin:'#e9b488',sh:'#cf9163',hair:'#4a2b1f',hi:'#7a4c36',top:'#4f8f5f',leg:'#3b4b78',shoe:'#5a3a26',h:'short',tash:1},
 bee:{skin:'#e9b488',sh:'#cf9163',hair:'#4a2b1f',hi:'#7a4c36',top:'#ffc928',leg:'#e2557a',shoe:'#e2352f',h:'colander',lash:1},
 beep:{skin:'#e9b488',sh:'#cf9163',hair:'#4a2b1f',hi:'#7a4c36',top:'#9fd0ff',st:'#ffffff',leg:'#9fd0ff',shoe:'#ff9ac0',h:'colander',lash:1},
 little:{skin:'#e9b488',sh:'#cf9163',hair:'#4a2b1f',hi:'#7a4c36',top:'#ffb04a',leg:'#2c3a66',shoe:'#fff',h:'mess'},
 dentist:{skin:'#c98d62',sh:'#aa6d47',hair:'#221820',hi:'#43313c',top:'#eef6ff',leg:'#8fb6d8',shoe:'#fff',h:'slick',tash:2,tie:'#3fa7e0'},
 ref:{skin:'#f6c9a0',sh:'#e2a67c',hair:'#c9762f',hi:'#f0a35c',top:'#ffe14a',st:'#2a2a35',leg:'#2a2a35',shoe:'#111',h:'short'},
 host:{skin:'#94603f',sh:'#744428',hair:'#17121c',hi:'#4b3f58',top:'#6a35c9',leg:'#33205f',shoe:'#111',h:'slick',tie:'#ffcf4a'},
 lady:{skin:'#f3c9ab',sh:'#d9a283',hair:'#e0b04a',hi:'#f6d78a',top:'#e7799f',leg:'#555',shoe:'#444',h:'bob',lash:1},
 nest:{skin:'#f6c9a0',sh:'#e2a67c',hair:'#8a5a35',hi:'#b98a58',top:'#3fa7e0',leg:'#444',shoe:'#333',h:'nest',lash:1},
 singer:{skin:'#f0bb94',sh:'#d8966f',hair:'#7b4226',hi:'#a5654a',top:'#46b8a8',leg:'#46b8a8',shoe:'#fff',h:'scrub'},
 astro:{skin:'#f6c9a0',sh:'#e2a67c',hair:'#33202a',hi:'#55384a',top:'#f1f4fb',leg:'#e3e8f4',shoe:'#c9d0e2',h:'short',helm:1},
 you2:{skin:'#e9b488',sh:'#cf9163',hair:'#4a2b1f',hi:'#7a4c36',top:'#ff7a2f',leg:'#2c3a66',shoe:'#fff',h:'mess',hood:1,hc:'#d95a14'}
});
{const h0=hair;hair=function(c,back){const H=c.hair;
 if(c.h=='bobble'){if(back)return P('M-98,30 Q-106,-20 -88,-40 H88 Q106,-20 98,30 Q90,40 82,20 H-82 Q-90,40 -98,30z',H);return E(0,-172,36,34,'#fff')+P('M-14,-186 q10,-10 22,-4 M-20,-166 q14,8 34,2','none',{stroke:'#d8d2e0','stroke-width':5})+P('M-98,-44 Q-104,-150 0,-152 Q104,-150 98,-44z',c.hat)+[-52,0,52].map(x=>P(`M${x*.5},-148 Q${x},-110 ${x*1.1},-70`,'none',{stroke:'#00000022','stroke-width':7})).join('')+R(-106,-76,212,42,'#fff',20)+[-70,-35,0,35,70].map(x=>P(`M${x},-68 v26`,'none',{stroke:'#d8d2e0','stroke-width':6})).join('')}
 if(c.h=='colander'){if(back)return P('M-100,60 Q-112,-60 0,-80 Q112,-60 100,60 Q92,84 76,70 H-76 Q-92,84 -100,60z',H);return P('M-90,-20 Q-60,-62 0,-62 Q60,-62 90,-20 Q50,-40 0,-38 Q-50,-40 -90,-20z',H)+P('M-112,-62 q-30,-4 -26,20 q6,16 30,6 M112,-62 q30,-4 26,20 q-6,16 -30,6','none',{'stroke-width':17})+P('M-112,-62 q-30,-4 -26,20 q6,16 30,6 M112,-62 q30,-4 26,20 q-6,16 -30,6','none',{stroke:'#aeb6c9','stroke-width':7})+P('M-104,-48 Q-100,-156 0,-158 Q100,-156 104,-48z','#c3cbdc')+[[0,-130,3],[-36,-122,3],[36,-122,3],[-62,-100,4],[-22,-98,4],[22,-98,4],[62,-100,4],[-76,-74,4],[-44,-74,4],[0,-72,4],[44,-74,4],[76,-74,4]].map(([x,y])=>e(x,y,7,7,'#5b6484')).join('')+R(-114,-60,228,22,'#dbe1ee',11)}
 if(c.h=='nest')return back?'':P('M-104,20 Q-150,-20 -118,-62 Q-150,-110 -98,-122 Q-92,-170 -42,-150 Q-10,-190 28,-154 Q84,-176 92,-124 Q148,-116 120,-64 Q150,-14 104,20 Q92,-10 84,-30 Q30,-20 0,-50 Q-36,-16 -84,-30 Q-90,-8 -104,20z',H)+[[-80,-60,30],[-30,-110,40],[40,-90,36],[80,-50,26],[-60,-120,24],[10,-60,30]].map(([x,y,w],i)=>P(`M${x-w},${y} q${w},${i%2?-28:26} ${w*2},0 M${x-w+8},${y+12} q${w},${i%2?20:-24} ${w*1.6},-4`,'none',{stroke:c.hi,'stroke-width':6})).join('')+G(E(0,0,30,24,'#5aa9e8')+E(22,-20,17,16,'#5aa9e8')+e(27,-23,4,5,K)+P('M37,-20 l18,5 l-17,7z','#ffb02e',{'stroke-width':4})+P('M-28,-2 l-24,-14 l4,22z','#3f86c9',{'stroke-width':5})+P('M-10,-4 q14,18 26,2','none',{'stroke-width':4}),'translate(6,-176)');
 if(c.h=='scrub')return h0({...c,h:'short'},back)+(back?'':P('M-100,-44 Q-108,-132 0,-134 Q108,-132 100,-44 Q0,-76 -100,-44z','#46b8a8')+P('M-96,-48 Q0,-78 96,-48','none',{stroke:'#2f9486','stroke-width':8}));
 if(c.helm&&back)return E(0,-4,150,146,'#dfe6f4')+e(0,-4,128,124,'#b8d8f5');
 return h0(c,back)}}
{const h1=head;head=function(c,o={}){return h1(c,o)+(c.helm?E(0,-4,150,146,'#bfe6ff',{'fill-opacity':.16})+P('M-104,-70 Q-70,-118 -14,-124','none',{stroke:'#fff','stroke-width':15,opacity:.85})+E(0,-4,150,146,'none',{stroke:'#eef2fb','stroke-width':14})+E(0,-4,158,154,'none'):'')}}
{const b1=body;body=function(k,o={}){const c=typeof k=='string'?C[k]:k;let s=b1(k,o);if(c.arm3)s+=limb([[10,-196],[46,-170],[40,-118]],34,c.top,c.st,0,c.skin)+G(r(-20,-9,40,16,'#d8543f',6),'translate(40,-116)');return s}}
