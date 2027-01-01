// Flat characters as see-through cutouts for 3D rooms -> cut/*.png (feet on the bottom edge)
const{chromium}=require('playwright'),fs=require('fs'),A=__dirname+'/../art/';fs.mkdirSync(__dirname+'/cut',{recursive:true});
const J=`const SL=[[[-28,-122],[-40,-100],[-40,0]],[[28,-122],[40,-100],[40,0]]];const CUT={
guide:[600,560,man('guide',260,530,1,{noShadow:1,eye:'half',look:[-1,0],mouth:'grin',brow:[2,10],hr:4,arms:[[[-62,-226],[-120,-190],[-64,-150]],[[62,-226],[150,-250],[226,-300]]],flip:1})],
wave:[440,560,man('stone',220,540,1,{noShadow:1,arms:[[[-62,-226],[-100,-180],[-80,-130]],[[62,-226],[130,-270],[120,-370]]],eye:'happy',mouth:'grin'})],
gasp:[440,560,man('stone',220,540,1,{noShadow:1,eye:'wide',mouth:'O',hr:4,arms:[[[-62,-226],[-96,-180],[-20,-180]],[[62,-226],[96,-180],[20,-180]]]})],
milo:[300,300,G(head(C.milo,{eye:'wide',look:[.8,-.1],brow:[18,-4],mouth:'wob'}),'translate(150,185)')],
sign:[900,150,R(8,8,884,134,'#ffcf4a',18)+T('THINGS YOU SAID',450,103,82,K)],
p1:[600,200,R(8,8,584,184,'#ffcf4a',14)+T('WAVING AT A MAN',300,90,54,K)+T('(he was waving at his dog)',300,148,34,K)],
p2:[600,200,R(8,8,584,184,'#ffcf4a',14)+T('HAPPY BIRTHDAY',300,90,56,K)+T('(to the cake)',300,148,38,K)],
mbench:[440,560,man('milo',220,540,1,{noShadow:1,legs:SL,eye:'open',look:[1,.3],mouth:'sad',brow:[16,-6],hr:6,arms:[[[-62,-226],[-100,-180],[-50,-130]],[[62,-226],[92,-170],[40,-130]]]})],
jbench:[440,560,man('jaz',220,540,1,{noShadow:1,phones:1,light:1,legs:SL,eye:'tear',look:[-.3,.8],mouth:'wob',brow:[18,-8],hr:-8,armsTop:1,arms:[[[-62,-226],[-110,-170],[-26,-176]],[[62,-226],[120,-160],[42,-150]]]})+G(R(-62,-36,124,72,'#8a5434',26)+T('MILLY',0,16,40,'#4f8dff'),'translate(193,363) rotate(-8) scale(.78)')+P('M264,390 L228,371','none',{'stroke-width':14})+P('M264,390 L228,371','none',{stroke:'#4f8dff','stroke-width':7})],
mdance:[620,620,man('milo',310,590,1,{noShadow:1,rot:-9,eye:'squeeze',mouth:'shout',brow:[12,14],hr:-10,blush:1,legs:[[[-28,-120],[-90,-90],[-110,-20]],[[28,-120],[110,-110],[60,-60]]],arms:[[[-62,-226],[-160,-230],[-170,-340]],[[62,-226],[150,-260],[190,-190]]]})],
jdance:[620,620,man('jaz',310,590,1,{noShadow:1,rot:8,eye:'happy',mouth:'grin',brow:[14,14],hr:10,legs:[[[-28,-120],[-110,-110],[-50,-20]],[[28,-120],[110,-96],[96,-18]]],arms:[[[-62,-226],[-150,-200],[-100,-110]],[[62,-226],[150,-280],[130,-390]]],point:[0,[.3,-1]]})],
fan:[200,420,e(100,190,58,66,'#150a2b')+r(24,232,152,200,'#150a2b',46)+P('M150,290 L160,110','none',{stroke:'#150a2b','stroke-width':26})+G(r(-34,-54,68,108,'#0d0620',10)+r(-26,-45,52,86,'#ffd9a0',5)+r(-14,-8,9,30,'#2f7de0',3)+r(6,-12,9,34,'#e2352f',3),'translate(160,70)')],
dad:[560,600,man({...C.milo,leg:'#5b5148'},280,570,1,{noShadow:1,flip:1,wide:1,beard:1,eye:'wide',look:[.7,.5],mouth:'O',brow:[18,-4],hr:4,hs:.88,arms:[[[-66,-226],[-120,-170],[-70,-130]],[[66,-226],[130,-220],[170,-250]]]})],
milly:[560,600,man('milly',230,570,1,{noShadow:1,hs:1.25,hy:-4,eye:'open',look:[1,-.2],mouth:'o',brow:[16,8],hr:4,arms:[[[-56,-226],[-60,-150],[50,-180]],[[56,-226],[90,-160],[150,-190]]],armsTop:1})+G(P('M-70,20 Q-76,-78 0,-80 Q76,-78 70,20','none',{'stroke-width':34})+P('M-70,20 Q-76,-78 0,-80 Q76,-78 70,20','none',{stroke:'#ffc93c','stroke-width':21})+cup(-72,0)+cup(72,1)+['Jaz','Milo','Jaz','Milo'].map((t,j)=>G(T(t,0,5,15,j%2?'#1d4fb0':'#a3213f'),'rotate('+[-52,-18,18,52][j]+') translate(0,-76)')).join(''),'translate(342,378) rotate(4) scale(1.24)')],
busad:[300,400,R(6,6,288,388,'#ffd23f',10)+T('LOST',150,90,76,K)+T('SOMETHING?',150,140,38,K)+E(150,260,76,70,'#fff')+T('?',150,298,104,K)],
bus:[300,220,R(8,8,284,204,'#e2352f',24)+T('BUS',150,142,104)],
show:[1000,170,R(8,8,984,154,'#ffcf4a',30)+T('TALENT SHOW',500,118,100,K)]}`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1000,height:700},deviceScaleFactor:2});const f=fs.readFileSync(A+'../../blocky/poppins-800.ttf').toString('base64');
await p.setContent(`<style>@font-face{font-family:Pop;src:url(data:font/ttf;base64,${f})}body{margin:0;background:transparent}svg{display:block}</style><div id=a></div><b style="font-family:Pop">a</b>`);
await p.addScriptTag({content:fs.readFileSync(A+'lib.js','utf8')+J+`;window.go=n=>{const[w,h,s]=CUT[n];document.getElementById('a').innerHTML='<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+s+'</svg>';return[w,h]};window.N=Object.keys(CUT)`});await p.evaluate(()=>document.fonts.ready);
for(const n of await p.evaluate(()=>window.N)){const[w,h]=await p.evaluate(n=>window.go(n),n);await p.waitForTimeout(60);await p.screenshot({path:__dirname+`/cut/${n}.png`,clip:{x:0,y:0,width:w,height:h},omitBackground:true})}await b.close()})();
