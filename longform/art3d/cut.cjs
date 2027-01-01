// Flat characters as see-through cutouts for 3D rooms -> cut/*.png (feet on the bottom edge)
const{chromium}=require('playwright'),fs=require('fs'),A=__dirname+'/../art/';fs.mkdirSync(__dirname+'/cut',{recursive:true});
const J=`const CUT={
guide:[600,560,man('guide',260,530,1,{noShadow:1,eye:'half',look:[-1,0],mouth:'grin',brow:[2,10],hr:4,arms:[[[-62,-226],[-120,-190],[-64,-150]],[[62,-226],[150,-250],[226,-300]]],flip:1})],
wave:[440,560,man('stone',220,540,1,{noShadow:1,arms:[[[-62,-226],[-100,-180],[-80,-130]],[[62,-226],[130,-270],[120,-370]]],eye:'happy',mouth:'grin'})],
gasp:[440,560,man('stone',220,540,1,{noShadow:1,eye:'wide',mouth:'O',hr:4,arms:[[[-62,-226],[-96,-180],[-20,-180]],[[62,-226],[96,-180],[20,-180]]]})],
milo:[300,300,G(head(C.milo,{eye:'wide',look:[.8,-.1],brow:[18,-4],mouth:'wob'}),'translate(150,185)')],
sign:[900,150,R(8,8,884,134,'#ffcf4a',18)+T('THINGS YOU SAID',450,103,82,K)],
p1:[600,200,R(8,8,584,184,'#ffcf4a',14)+T('WAVING AT A MAN',300,90,54,K)+T('(he was waving at his dog)',300,148,34,K)],
p2:[600,200,R(8,8,584,184,'#ffcf4a',14)+T('HAPPY BIRTHDAY',300,90,56,K)+T('(to the cake)',300,148,38,K)]}`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1000,height:700},deviceScaleFactor:2});const f=fs.readFileSync(A+'../../blocky/poppins-800.ttf').toString('base64');
await p.setContent(`<style>@font-face{font-family:Pop;src:url(data:font/ttf;base64,${f})}body{margin:0;background:transparent}svg{display:block}</style><div id=a></div><b style="font-family:Pop">a</b>`);
await p.addScriptTag({content:fs.readFileSync(A+'lib.js','utf8')+J+`;window.go=n=>{const[w,h,s]=CUT[n];document.getElementById('a').innerHTML='<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+s+'</svg>';return[w,h]};window.N=Object.keys(CUT)`});await p.evaluate(()=>document.fonts.ready);
for(const n of await p.evaluate(()=>window.N)){const[w,h]=await p.evaluate(n=>window.go(n),n);await p.waitForTimeout(60);await p.screenshot({path:__dirname+`/cut/${n}.png`,clip:{x:0,y:0,width:w,height:h},omitBackground:true})}await b.close()})();
