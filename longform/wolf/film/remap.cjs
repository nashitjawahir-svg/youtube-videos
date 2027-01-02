// reuse old pictures after an edit. node remap.cjs <old film folder> <old timeline.json> <old pictures> <new pictures>
// matches shots by their own code, links their pictures at the new numbers; smart cuts and changed shots are left out to be drawn
const fs=require('fs'),[,,OF,OT,OP,NP]=process.argv,R=f=>JSON.parse(fs.readFileSync(f)).shots;
const load=H=>{const src=['reg.js',...fs.readdirSync(H).filter(f=>/^s\d\d\.js$/.test(f)).sort()].map(f=>fs.readFileSync(H+'/'+f,'utf8')).join('\n');return new Function('const PI=Math.PI,rng=()=>()=>0,v3=()=>0,sm=x=>x;'+src+';return SHOTS')().map(s=>JSON.stringify([s.n,s.items,s.o.l,s.o.b])+s.fn)};
const a=load(OF),b=load(__dirname),A=R(OT),B=R(__dirname+'/timeline.json'),n=a.length,m=b.length,L=[...Array(n+1)].map(()=>new Int32Array(m+1));
for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--)L[i][j]=a[i]==b[j]?L[i+1][j+1]+1:Math.max(L[i+1][j],L[i][j+1]);
const M={};for(let i=0,j=0;i<n&&j<m;)if(a[i]==b[j])M[j++]=i++;else if(L[i+1][j]>=L[i][j+1])i++;else j++;
fs.mkdirSync(NP,{recursive:true});const F=x=>Math.round(x*24),nm=(d,f)=>d+'/'+String(f).padStart(5,'0')+'.jpg';let c=0,T=F(B[m-1].t1);const ch=[];
for(let j=0;j<m;j++){if(!(j in M)){ch.push(j);continue}const o=A[M[j]],q=B[j],l=F(q.t1)-F(q.t0);if(F(o.t1)-F(o.t0)!=l){ch.push(j);continue}
const e=(x)=>x&&/tree|wolf/.test(x)?11:x?8:0,s=Math.max(e(q.in),e(o.in),e((B[j-1]||{}).out),e((A[M[j]-1]||{}).out)),z=Math.max(e(q.out),e(o.out),e((B[j+1]||{}).in),e((A[M[j]+1]||{}).in));
for(let k=s;k<l-z;k++){const d=nm(NP,F(q.t0)+k);if(!fs.existsSync(d)){fs.linkSync(nm(OP,F(o.t0)+k),d)}c++}}
console.log('kept',c,'of',T,'to draw',T-c,'changed shots',ch.join(' '));
