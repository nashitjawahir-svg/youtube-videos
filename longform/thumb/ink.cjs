// node ink.cjs <scene.js> <out.png>  -> renders a hand-inked thumbnail scene (1280x720 @2x)
const{chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:2});
const f=fs.readFileSync(__dirname+'/../../blocky/poppins-800.ttf').toString('base64');p.on('pageerror',e=>console.log(e.message));
await p.setContent(`<style>@font-face{font-family:Pop;src:url(data:font/ttf;base64,${f})}body{margin:0;background:#000}</style><div id=a></div><span style="font-family:Pop">a</span>`);await p.evaluate(()=>document.fonts.ready);
await p.addScriptTag({content:'(()=>{'+fs.readFileSync(__dirname+'/inklib.js','utf8')+fs.readFileSync(process.argv[2],'utf8')+'\n})()'});
await p.waitForTimeout(300);await p.screenshot({path:process.argv[3]});await b.close()})();
