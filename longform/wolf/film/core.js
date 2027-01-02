// drawing core: shapes, light, looks, finishing. z is up, people face -y.
const V3=THREE.Vector3,M4=THREE.Matrix4,v3=(x,y,z)=>Array.isArray(x)?new V3(...x):x.isVector3?x.clone():new V3(x,y,z),PI=Math.PI,sin=Math.sin,cos=Math.cos,abs=Math.abs,min=Math.min,max=Math.max;
const clamp=(x,a=0,b=1)=>min(b,max(a,x)),mix=(a,b,t)=>Array.isArray(a)?a.map((q,i)=>q+(b[i]-q)*t):a+(b-a)*t,sm=t=>{t=clamp(t);return t*t*(3-2*t)},eo=t=>1-(1-clamp(t))**3,ei=t=>clamp(t)**3,seg=(t,a,b)=>clamp((t-a)/(b-a)),back=t=>{t=clamp(t);return 1+2.7*(t-1)**3+1.7*(t-1)**2};
const rng=s=>{s=(s*7919+13)|0;return(a=0,b=1)=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return a+(b-a)*(((t^t>>>14)>>>0)/4294967296)}};
const h1=(x,y,z)=>{let n=sin(x*127.1+y*311.7+z*74.7)*43758.5453;return n-Math.floor(n)},noi=(x,y=0,z=0)=>{const i=Math.floor(x),j=Math.floor(y),k=Math.floor(z),f=sm(x-i),g=sm(y-j),h=sm(z-k),l=(a,b,t)=>a+(b-a)*t;return l(l(l(h1(i,j,k),h1(i+1,j,k),f),l(h1(i,j+1,k),h1(i+1,j+1,k),f),g),l(l(h1(i,j,k+1),h1(i+1,j,k+1),f),l(h1(i,j+1,k+1),h1(i+1,j+1,k+1),f),g),h)*2-1};
const T=(x,y,z)=>new M4().makeTranslation(x,y,z),RX=a=>new M4().makeRotationX(a),RY=a=>new M4().makeRotationY(a),RZ=a=>new M4().makeRotationZ(a),SC=(x,y=x,z=x)=>new M4().makeScale(x,y,z),mul=(...m)=>m.reduce((a,b)=>a.multiply(b),new M4());
// ---------- raw shapes {p,n,i}
const shape=()=>({p:[],n:[],i:[]});
function tube(pts,rad,sg=12,st=4,flat=1,o=shape()){const P=pts.map(p=>v3(p)),Q=[P[0].clone().multiplyScalar(2).sub(P[1]),...P,P[P.length-1].clone().multiplyScalar(2).sub(P[P.length-2])],r=[rad[0],...rad,rad[rad.length-1]],C=[],R=[];
for(let i=1;i<Q.length-2;i++)for(let s=0;s<st;s++){const t=s/st,a=Q[i-1],b=Q[i],c=Q[i+1],d=Q[i+2],f=k=>.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3);C.push(new V3(f('x'),f('y'),f('z')));R.push(r[i]+(r[i+1]-r[i])*t*t*(3-2*t))}C.push(P[P.length-1]);R.push(r[r.length-1]);
let t=C[1].clone().sub(C[0]).normalize(),n=t.clone().cross(abs(t.z)<.9?new V3(0,0,1):new V3(1,0,0)).normalize();const b0=o.p.length/3;
C.forEach((c,i)=>{t=C[min(i+1,C.length-1)].clone().sub(C[max(i-1,0)]).normalize();n.addScaledVector(t,-n.dot(t)).normalize();const b=t.clone().cross(n),q=max(R[i],.0006);for(let s=0;s<sg;s++){const a=2*PI*s/sg,x=cos(a),y=sin(a);o.p.push(c.x+(n.x*x+b.x*y*flat)*q,c.y+(n.y*x+b.y*y*flat)*q,c.z+(n.z*x+b.z*y*flat)*q);const X=x*flat,L=Math.hypot(X,y);o.n.push((n.x*X+b.x*y)/L,(n.y*X+b.y*y)/L,(n.z*X+b.z*y)/L)}});
for(let i=0;i<C.length-1;i++)for(let s=0;s<sg;s++){const a=b0+i*sg+s,b=b0+i*sg+(s+1)%sg;o.i.push(a,b,b+sg,a,b+sg,a+sg)}
const k=o.p.length/3,d0=C[0].clone().sub(C[1]).normalize(),d1=C[C.length-1].clone().sub(C[C.length-2]).normalize(),e0=C[0].clone().addScaledVector(d0,R[0]*.5),e1=C[C.length-1].clone().addScaledVector(d1,R[R.length-1]*.5);o.p.push(e0.x,e0.y,e0.z,e1.x,e1.y,e1.z);o.n.push(d0.x,d0.y,d0.z,d1.x,d1.y,d1.z);for(let s=0;s<sg;s++){o.i.push(k,b0+(s+1)%sg,b0+s,k+1,k-sg+s,k-sg+(s+1)%sg)}return o}
function ball(c,s,n=12,m=null,o=shape()){const b=o.p.length/3,q=new V3(),N=new V3();c=v3(c);for(let i=0;i<=n;i++)for(let j=0;j<n*2;j++){const a=PI*i/n,d=PI*j/n,x=sin(a)*cos(d),y=sin(a)*sin(d),z=cos(a);q.set(x*s[0],y*s[1],z*s[2]);N.set(x/s[0],y/s[1],z/s[2]).normalize();if(m){q.applyMatrix4(m);N.transformDirection(m)}o.p.push(c.x+q.x,c.y+q.y,c.z+q.z);o.n.push(N.x,N.y,N.z)}for(let i=0;i<n;i++)for(let j=0;j<n*2;j++){const a=b+i*n*2+j,e=b+i*n*2+(j+1)%(n*2);o.i.push(a,a+n*2,e+n*2,a,e+n*2,e)}return o}
function xf(s,m){const q=new V3();for(let i=0;i<s.p.length;i+=3){q.set(s.p[i],s.p[i+1],s.p[i+2]).applyMatrix4(m);s.p[i]=q.x;s.p[i+1]=q.y;s.p[i+2]=q.z;q.set(s.n[i],s.n[i+1],s.n[i+2]).transformDirection(m);s.n[i]=q.x;s.n[i+1]=q.y;s.n[i+2]=q.z}return s}
const join=(...a)=>{const o=shape();for(const s of a){const b=o.p.length/3;for(const x of s.p)o.p.push(x);for(const x of s.n)o.n.push(x);for(const x of s.i)o.i.push(x+b)}return o};
function flatten(s){const o={p:[],n:[],h:[],i:null};for(let k=0;k<s.i.length;k+=3){const a=[0,1,2].map(j=>{const q=s.i[k+j]*3;return new V3(s.p[q],s.p[q+1],s.p[q+2])}),n=a[1].clone().sub(a[0]).cross(a[2].clone().sub(a[0])).normalize();for(let j=0;j<3;j++){o.p.push(a[j].x,a[j].y,a[j].z);o.n.push(n.x,n.y,n.z);const q=s.i[k+j]*3;o.h.push(s.n[q],s.n[q+1],s.n[q+2])}}return o}
function boxS(w,d,h,c=[0,0,0],o=shape()){const F=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]];for(const f of F){const n=new V3(...f),u=abs(f[2])?new V3(1,0,0):new V3(0,0,1),b=n.clone().cross(u),k=o.p.length/3;for(const[x,y]of[[-1,-1],[1,-1],[1,1],[-1,1]]){const q=n.clone().addScaledVector(u,x).addScaledVector(b,y);o.p.push(c[0]+q.x*w/2,c[1]+q.y*d/2,c[2]+q.z*h/2);o.n.push(...f)}o.i.push(k,k+1,k+2,k,k+2,k+3)}return o}
const geo=s=>{const g=new THREE.BufferGeometry(),n=new THREE.Float32BufferAttribute(s.n,3);g.setAttribute('position',new THREE.Float32BufferAttribute(s.p,3));g.setAttribute('normal',n);g.setAttribute('hn',s.h?new THREE.Float32BufferAttribute(s.h,3):n);if(s.i)g.setIndex(s.i.length>65000?new THREE.Uint32BufferAttribute(s.i,1):new THREE.Uint16BufferAttribute(s.i,1));return g};
const GC={},G=(k,f)=>GC[k]||(GC[k]=geo(f()));
// ---------- looks
const lin=h=>new V3(...[1,3,5].map(i=>Math.pow(parseInt(h.slice(i,i+2),16)/255,2.2)));
const LOOK={
 day:{s0:'#ff5a3c',s1:'#ffd76a',key:['#fff0d0',4.2],rim:['#ffd27a',500],ground:'#6a3b6e',tree:'#3b2460',far:'#c04a78',rock:'#7d5590',moon:'#fff6d0',fog:.006,amb:.25},
 morn:{s0:'#3f9fe0',s1:'#ffe3b0',key:['#fff2d0',4.3],rim:['#ffe6a8',450],ground:'#5f9a4e',tree:'#1f6a5a',far:'#7fb6d8',rock:'#8a93a8',moon:'#fffbe6',fog:.008,amb:.3},
 noon:{s0:'#2f7fe8',s1:'#a8ecff',key:['#fff8e6',4.5],rim:['#ffffff',380],ground:'#6fae4a',tree:'#24805a',far:'#6fa8e0',rock:'#98a0b0',moon:'#ffffff',fog:.006,amb:.3},
 autumn:{s0:'#3a8fb8',s1:'#ffe0a0',key:['#fff0cc',4.3],rim:['#ffc870',480],ground:'#b0602c',tree:'#c8501e',far:'#7f9fc0',rock:'#8a7a80',moon:'#fff6d8',fog:.007,amb:.28},
 snow:{s0:'#6aa0e0',s1:'#f2ecff',key:['#fff4f0',3.9],rim:['#cfe4ff',420],ground:'#dfe8ff',tree:'#3d6a90',far:'#a8c0e8',rock:'#8fa4c8',moon:'#ffffff',fog:.014,amb:.3},
 white:{s0:'#dfe6f2',s1:'#ffffff',key:['#ffffff',3.6],rim:['#ffd27a',260],ground:'#cfd6e6',tree:'#9aa6c0',far:'#d0d8ea',rock:'#b0b8cc',moon:'#ffffff',fog:.004,amb:.3},
 city:{s0:'#ff7a50',s1:'#ffe08a',key:['#fff0d0',4.2],rim:['#ffe0a0',450],ground:'#8a7898',tree:'#4a3a78',far:'#b06a9a',rock:'#8a7a9a',moon:'#fff6d0',fog:.005,amb:.28},
 night:{n:1,s0:'#0a1830',s1:'#2c5f80',key:['#bcd8ff',3.2],rim:['#7fd0ff',900],ground:'#1b2a30',tree:'#0d2026',far:'#1d4258',rock:'#37454e',moon:'#d8f0ff',fog:.035,amb:.1,fill:110},
 storm:{n:1,s0:'#0a0d22',s1:'#3a4a78',key:['#9fb4ff',2.2],rim:['#8fa8ff',800],ground:'#1a2030',tree:'#0c1524',far:'#1f2a4a',rock:'#30384c',moon:'#c0ccff',fog:.05,amb:.12,fill:120},
 snown:{n:1,s0:'#0c1a3a',s1:'#6fa0c8',key:['#bfdcff',3.4],rim:['#9fd8ff',900],ground:'#8fa8c4',tree:'#1c3a50',far:'#4a7090',rock:'#5a7088',moon:'#eaf6ff',fog:.045,amb:.14,fill:130},
 arena:{n:1,s0:'#1a0a3a',s1:'#8a3a9a',key:['#ffe0c0',3.0],rim:['#6fd0ff',1000],ground:'#3a3550',tree:'#241a40',far:'#4a2a6a',rock:'#4a4464',moon:'#fff0d8',fog:.018,amb:.16,fill:190},
 warm:{n:1,s0:'#2a1408',s1:'#a8703a',key:['#ffd8a0',3.2],rim:['#ffb060',700],ground:'#5a3420',tree:'#3a2414',far:'#6a4424',rock:'#7a5a40',moon:'#ffe8c0',fog:.012,amb:.2,fill:230},
 red:{n:1,s0:'#1a0408',s1:'#a83030',key:['#ffb0a0',2.8],rim:['#ff5040',1000],ground:'#3a2028',tree:'#200c14',far:'#4a1a24',rock:'#4a343c',moon:'#ffb0a0',fog:.03,amb:.12,fill:100}};
let R,W,H,SR,SCm,U,RT,A_,B_,cv,X,LK,NT=0,cam,S,D,FX=[],FC=[0,0];
function boot(w,h){W=w;H=h;R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H,false);R.autoClear=false;R.outputColorSpace=THREE.LinearSRGBColorSpace;
SCm=new THREE.OrthographicCamera(-9,9,9,-9,1,70);SCm.up.set(0,0,1);const q=1536;SR=new THREE.WebGLRenderTarget(q,q);SR.depthTexture=new THREE.DepthTexture(q,q,THREE.UnsignedIntType);SR.depthTexture.compareFunction=THREE.LessEqualCompare;SR.depthTexture.magFilter=SR.depthTexture.minFilter=THREE.LinearFilter;
const z=()=>({value:new V3()}),f=x=>({value:x});U={sm:f(SR.depthTexture),sM:f(new M4()),SD:z(),sun:z(),rim:z(),rE:f(1),warm:z(),top:z(),amb:z(),fogc:z(),fogd:f(.03),fill:z(),focus:f(4),ap:f(0),s0:z(),s1:z(),fc:z(),shk:f(1)};
const o={minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false};RT=new THREE.WebGLRenderTarget(W,H,{samples:4,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter});A_=new THREE.WebGLRenderTarget(W>>2,H>>2,o);B_=new THREE.WebGLRenderTarget(W>>2,H>>2,o);
cv=document.createElement('canvas');cv.width=W;cv.height=H;X=cv.getContext('2d',{willReadFrequently:false});cam=new THREE.PerspectiveCamera();cam.matrixAutoUpdate=cam.matrixWorldAutoUpdate=false;mkPost()}
const agx=()=>THREE.ShaderChunk.tonemapping_pars_fragment.replace('uniform float toneMappingExposure;','const float toneMappingExposure=1.;').replace('color = AgXOutsetMatrix * color;','color=pow(max(color,0.),vec3(1.35));color=max(vec3(0.),mix(vec3(dot(color,vec3(.2126,.7152,.0722))),color,1.4));color = AgXOutsetMatrix * color;');
const VS=`varying vec3 wp,wn,op,ic;void main(){op=position;vec4 w=vec4(position,1.);vec3 n=normal;ic=vec3(1.);
#ifdef USE_INSTANCING
w=instanceMatrix*w;n=mat3(instanceMatrix)*n;
#endif
#ifdef USE_INSTANCING_COLOR
ic=instanceColor;
#endif
w=modelMatrix*w;wp=w.xyz;wn=mat3(modelMatrix)*n;gl_Position=projectionMatrix*viewMatrix*w;}`;
const HEAD=n=>`#include <common>
${n?'#define NIGHT\n'+agx():''}
varying vec3 wp,wn,op,ic;uniform mediump sampler2DShadow sm;uniform mat4 sM;uniform vec3 SD,sun,rim,warm,top,amb,fogc,fill,col,s0,s1,fc;uniform float rE,rough,rimk,bump,focus,ap,ek,fogd,shk,al;
vec3 enc(vec3 c){
#ifdef NIGHT
c=AgXToneMapping(c);
#endif
return pow(clamp(c,0.,1.),vec3(1./2.2));}
vec4 outp(vec3 c,float d){return vec4(enc(c),1.-clamp(ap*abs(d-focus)/d,0.,1.));}
vec3 fogg(vec3 c,float d){return mix(c,fogc,.9*clamp((d-5.)*fogd/.9,0.,1.));}
`;
const FS=n=>HEAD(n)+`
float h3(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float sh(vec3 n){vec4 q=sM*vec4(wp+n*.035,1.);if(q.x<0.||q.y<0.||q.x>1.||q.y>1.)return 1.;q.z-=.0011;return mix(1.,texture(sm,q.xyz),shk);}
float gg(vec3 n,vec3 l,vec3 v,float r){vec3 h=normalize(l+v);float a=r*r,nh=max(dot(n,h),0.),d=nh*nh*(a*a-1.)+1.,lh=max(dot(l,h),.1),f=.04+.96*pow(1.-lh,5.);return a*a/(3.1416*d*d)*f/max(4.*lh*lh*(r+.5),.05);}
void main(){vec3 n=normalize(wn);if(!gl_FrontFacing)n=-n;vec3 v=cameraPosition-wp,cl=col*ic;float d=length(v);v/=d;
#ifdef NIGHT
if(bump>0.&&d<11.){vec3 p=op*38.;float a=ns(p),b=ns(p+vec3(.35,0,0)),c=ns(p+vec3(0,.35,0)),e=ns(p+vec3(0,0,.35));vec3 g=vec3(b-a,c-a,e-a);n=normalize(n-bump*.55*(g-n*dot(g,n)));}
#endif
float nv=abs(dot(n,v)),s=sh(n),face=1.-pow(nv,.64);
vec3 r1=fc+vec3(-4.5,4.5,4.2)-wp,r2=fc+vec3(5.,4.5,3.6)-wp,t=top-wp;float d1=dot(r1,r1),d2=dot(r2,r2),dt=dot(t,t);r1/=sqrt(d1);r2/=sqrt(d2);t/=sqrt(dt);
float e1=rE/3.1416/max(d1,26.)*max(dot(r1,normalize(vec3(-4.5,4.5,2.7))),0.),e2=rE*.8/3.1416/max(d2,26.)*max(dot(r2,normalize(vec3(5,4.5,2.3))),0.),et=1./(12.566*max(dt,.05));vec3 c;
#ifdef NIGHT
vec3 k=cl/3.1416;float a1=max(dot(n,r1),0.),a2=max(dot(n,r2),0.),at=max(dot(n,t),0.),as=max(dot(n,SD),0.)*s;
vec3 fl=fc+vec3(1.5,-6.5,3.4)-wp;float df=max(dot(fl,fl),12.);fl=normalize(fl);float ef=1./3.1416/df,af=max(dot(n,fl),0.);
c=k*(sun*as+rim*(e1*a1+e2*a2)*mix(.45,1.,s)+warm*et*at+fill*ef*af)+cl*amb*(.55+.45*n.z);float rr=max(rough,.3);
c+=sun*as*gg(n,SD,v,rr)+rim*(e1*a1*gg(n,r1,v,min(1.,rr+.25))+e2*a2*gg(n,r2,v,min(1.,rr+.25)))+warm*et*at*gg(n,t,v,rr)+fill*ef*af*gg(n,fl,v,min(1.,rr+.25));c+=rim*rimk*pow(face,3.);
#else
#define TN(x) smoothstep(.522,.562,x)
vec3 k=cl*.333;c=k*(sun*TN(dot(n,SD))*s+rim*(e1*TN(dot(n,r1))+e2*TN(dot(n,r2)))*mix(.35,1.,s)+warm*et*TN(dot(n,t)))+cl*amb*.75;c+=(cl*vec3(.8,.72,1.)+vec3(.004,0,.012))*.42;c+=rim*rimk*smoothstep(.79,.81,face);
#endif
gl_FragColor=outp(fogg(c,d),d);}`;
const ES=n=>HEAD(n)+`void main(){float d=length(cameraPosition-wp);gl_FragColor=outp(col*ic*ek,d);}`;
const GS=n=>HEAD(n)+`void main(){vec3 v=normalize(cameraPosition-wp);float f=pow(abs(dot(normalize(wn),v)),2.);gl_FragColor=vec4(pow(col,vec3(1./2.2))*f*ek,0.);}`;
const TS=n=>HEAD(n)+`varying vec2 tu;uniform sampler2D mp;void main(){float d=length(cameraPosition-wp);vec3 c=pow(texture2D(mp,tu).rgb,vec3(2.2))*ek;gl_FragColor=outp(c,d);}`;
const MC={};function mat(c,o={}){const k=c+JSON.stringify(o)+NT;if(MC[k])return MC[k];const u={...U,col:{value:lin(c)},rough:{value:o.rough||.7},rimk:{value:o.rim||0},bump:{value:o.bump||0},ek:{value:o.k||1},al:{value:1}};
const m=new THREE.ShaderMaterial({uniforms:u,vertexShader:VS,fragmentShader:(o.e?ES:o.g?GS:FS)(NT),side:o.two||o.e||o.g?THREE.DoubleSide:THREE.FrontSide,blending:THREE.NoBlending});if(o.g){m.transparent=true;m.depthWrite=false;m.side=THREE.FrontSide;m.blending=THREE.CustomBlending;m.blendSrc=THREE.OneFactor;m.blendDst=THREE.OneFactor;m.blendSrcAlpha=THREE.ZeroFactor;m.blendDstAlpha=THREE.OneFactor}m.userData={e:o.e||o.g,ns:o.ns};return MC[k]=m}
const TX={};function picMat(key,w,h,draw,k=1){const kk=key+NT+k;if(MC[kk])return MC[kk];if(!TX[key]){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);TX[key]=new THREE.CanvasTexture(c);TX[key].anisotropy=4}
const m=new THREE.ShaderMaterial({uniforms:{...U,mp:{value:TX[key]},col:{value:new V3(1,1,1)},ek:{value:k},rough:{value:1},rimk:{value:0},bump:{value:0},al:{value:1}},vertexShader:VS.replace('varying','varying vec2 tu;varying').replace('op=position;','op=position;tu=uv;'),fragmentShader:TS(NT),side:THREE.DoubleSide,blending:THREE.NoBlending});m.userData={e:1};return MC[kk]=m}
const INK={},ink=w=>{const k=w.toFixed(4);if(!INK[k])INK[k]=new THREE.ShaderMaterial({uniforms:{w:{value:w}},vertexShader:`attribute vec3 hn;uniform float w;void main(){vec4 p=vec4(position+normalize(hn)*w,1.);
#ifdef USE_INSTANCING
p=instanceMatrix*p;
#endif
gl_Position=projectionMatrix*viewMatrix*modelMatrix*p;}`,fragmentShader:`void main(){gl_FragColor=vec4(.06,.04,.13,1.);}`,side:THREE.BackSide,blending:THREE.NoBlending});return INK[k]};
let DM;
// put a shape in the picture. o: ink width, no shadow
let TMP=[];function put(g,m,M,o={}){if(!g.isBufferGeometry){g=geo(g);TMP.push(g)}const a=o.inst?new THREE.InstancedMesh(g,m,o.inst.length):new THREE.Mesh(g,m);if(o.inst){o.inst.forEach((q,i)=>a.setMatrixAt(i,q));if(o.cols)o.cols.forEach((c,i)=>a.setColorAt(i,new THREE.Color(...lin(c).toArray())));a.frustumCulled=false;TMP.push(a)}a.matrixWorld.copy(M||new M4());S.add(a);if(m.userData.e&&m.transparent)a.renderOrder=9;
const w=o.ink===undefined?.009:o.ink;if(w&&!NT&&!m.userData.e){const b=o.inst?new THREE.InstancedMesh(g,ink(w),o.inst.length):new THREE.Mesh(g,ink(w));if(o.inst){b.instanceMatrix=a.instanceMatrix;b.frustumCulled=false;TMP.push(b)}b.matrixWorld.copy(a.matrixWorld);S.add(b)}
if(!m.userData.e&&!o.ns){const c=o.inst?new THREE.InstancedMesh(g,DM,o.inst.length):new THREE.Mesh(g,DM);if(o.inst){c.instanceMatrix=a.instanceMatrix;c.frustumCulled=false;TMP.push(c)}c.matrixWorld.copy(a.matrixWorld);D.add(c)}return a}
// ---------- finishing
let FQ,FSn,FCm,PS=[],pass;const satf=`vec3 sat(vec3 a,float k){float l=dot(a,vec3(.299,.587,.114));return clamp(l+(a-l)*k,0.,1.);}`;
function mkPost(){DM=new THREE.ShaderMaterial({vertexShader:`void main(){vec4 p=vec4(position,1.);
#ifdef USE_INSTANCING
p=instanceMatrix*p;
#endif
gl_Position=projectionMatrix*modelViewMatrix*p;}`,fragmentShader:`void main(){gl_FragColor=vec4(1.);}`,side:THREE.DoubleSide,colorWrite:false});
FQ=new THREE.Mesh(new THREE.PlaneGeometry(2,2));FQ.frustumCulled=false;FSn=new THREE.Scene();FSn.add(FQ);FCm=new THREE.Camera();const qv=`varying vec2 uv_;void main(){uv_=uv;gl_Position=vec4(position.xy,0.,1.);}`,Q=(f,u)=>new THREE.ShaderMaterial({uniforms:u,vertexShader:qv,fragmentShader:f,depthTest:false,depthWrite:false,blending:THREE.NoBlending});pass=(m,t)=>{FQ.material=m;R.setRenderTarget(t);R.render(FSn,FCm)};const f=x=>({value:x});
for(const n of[0,1]){const bl=n?[.55,.9,22]:[.74,.45,16];PS[n]={bl,sky:Q(HEAD(n).replace('varying vec3 wp,wn,op,ic;','varying vec2 uv_;')+`uniform mat4 iv;uniform vec3 cp;void main(){vec4 a=iv*vec4(uv_*2.-1.,1.,1.);vec3 d=normalize(a.xyz/a.w-cp);float z=d.z/max(length(d.xy),.02)*48.+1.;float g=clamp(((z+4.)/74.-.06)/${n?'.36':'.25'},0.,1.);gl_FragColor=outp(mix(s1,s0,g),48.);}`,{...U,iv:f(new M4()),cp:f(new V3()),col:f(new V3()),ek:f(1)}),
br:Q(`varying vec2 uv_;uniform sampler2D t;uniform vec2 px;${satf}void main(){vec3 a=vec3(0);for(int i=0;i<4;i++)a+=texture2D(t,uv_+px*(vec2(i%2,i/2)*2.-1.)).rgb*.25;${n?'':'a=sat(a,1.12);'}gl_FragColor=vec4(a*clamp((max(a.r,max(a.g,a.b))-${bl[0]})/(1.-${bl[0]}),0.,1.),1.);}`,{t:f(RT.texture),px:f(new THREE.Vector2(1/W,1/H))}),
bu:Q(`varying vec2 uv_;uniform sampler2D t;uniform vec2 d;void main(){vec3 a=vec3(0);float w=0.;for(int i=-8;i<=8;i++){float x=float(i)/4.,g=exp(-x*x*.5);a+=texture2D(t,uv_+d*x).rgb*g;w+=g;}gl_FragColor=vec4(a/w,1.);}`,{t:f(null),d:f(new THREE.Vector2())}),
fi:Q(`varying vec2 uv_;uniform sampler2D t,b;uniform vec2 px;uniform float sd,blr;uniform vec2 bd;uniform vec3 tint;${satf}void main(){vec4 c0=texture2D(t,uv_);vec3 a=c0.rgb;
if(blr>0.){vec3 s=vec3(0);vec2 dr=bd.x>5.?(uv_-.5)*.35*blr:bd*blr*.12;for(int i=0;i<12;i++)s+=texture2D(t,uv_-dr*(float(i)/11.-.5)).rgb;a=s/12.;}
${n?`float k=(1.-c0.a);if(blr<=0.&&k>.04){vec3 s=a;float w=1.;for(int i=0;i<12;i++){float f=float(i)+.5,r=sqrt(f/12.)*k*14.,g=f*2.39996;vec4 q=texture2D(t,uv_+px*r*vec2(cos(g),sin(g)));float m=step(.04,1.-q.a);s+=q.rgb*m;w+=m;}a=s/w;}`:'a=sat(a,1.12);'}
vec3 g=clamp(texture2D(b,uv_).rgb*${bl[1].toFixed(2)},0.,1.);a=1.-(1.-a)*(1.-g);
${n?`a=pow(clamp(a*1.3,0.,1.),vec3(.76));a=sat(a,1.14);float r=length(uv_-.5);a*=1.-.6*pow(clamp(r-.28,0.,1.),1.3)*2.4;float n=fract(sin(dot(gl_FragCoord.xy+sd,vec2(12.9898,78.233)))*43758.5453);a+=(n-.5)*.04;`:''}
gl_FragColor=vec4(a*tint,1.);}`,{t:f(RT.texture),b:f(null),px:f(new THREE.Vector2(1/1280,1/720)),sd:f(0),blr:f(0),bd:f(new THREE.Vector2()),tint:f(new V3(1,1,1))})}}}
let CAM={},PL=null,POST={};
function begin(look,o={}){LK=typeof look=='string'?{...LOOK[look],...o}:look;NT=LK.n?1:0;S=new THREE.Scene();D=new THREE.Scene();S.matrixWorldAutoUpdate=D.matrixWorldAutoUpdate=false;FX=[];PL=null;POST={};FC=o.fc||[0,0];TMP.forEach(g=>g.dispose());TMP=[]}
const camSet=(p,t,lens=28,roll=0,foc)=>{CAM={p:v3(p),t:v3(t),lens,roll,foc}};
const camM=()=>{const c=CAM,z=c.p.clone().sub(c.t).normalize(),x=new V3(0,0,1).cross(z);if(x.length()<1e-3)x.set(1,0,0);x.normalize();return new M4().makeBasis(x,z.clone().cross(x),z).setPosition(c.p).multiply(RZ(c.roll*PI/180))};
function finish(fi){const L=LK,sp=v3(L.sd||(NT?[4,7,7]:[5,-6,7.5])).normalize(),fc=v3(FC[0],FC[1],0);U.SD.value.copy(sp);const ex=L.ex||9;if(SCm.right!=ex){SCm.left=-ex;SCm.right=ex;SCm.top=ex;SCm.bottom=-ex;SCm.updateProjectionMatrix()}SCm.position.copy(sp).multiplyScalar(30).add(fc).add(v3(0,0,1));SCm.lookAt(fc.x,fc.y,1);SCm.updateMatrixWorld();U.sM.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(SCm.projectionMatrix).multiply(SCm.matrixWorldInverse);
U.sun.value.copy(lin(L.key[0])).multiplyScalar(L.key[1]);U.rim.value.copy(lin(L.rim[0]));U.rE.value=L.rim[1];U.fc.value.copy(fc);U.s0.value.copy(lin(L.s0));U.s1.value.copy(lin(L.s1));U.amb.value.copy(lin(L.s1)).multiplyScalar(L.amb);U.fogc.value.copy(lin(L.s1)).multiplyScalar(NT?.55:.9);U.fogd.value=L.fog;U.fill.value.copy(lin(L.fillc||'#d8e2ff')).multiplyScalar(L.fill||110);if(PL){U.top.value.copy(PL.p);U.warm.value.copy(lin(PL.c)).multiplyScalar(PL.e)}else U.warm.value.set(0,0,0);
const c=CAM,z=c.p.clone().sub(c.t).normalize(),x=new V3(0,0,1).cross(z);if(x.length()<1e-3)x.set(1,0,0);x.normalize();const y=z.clone().cross(x);cam.matrixWorld.makeBasis(x,y,z).setPosition(c.p).multiply(RZ(c.roll*PI/180));cam.matrixWorldInverse.copy(cam.matrixWorld).invert();const r=.05*18/c.lens;cam.projectionMatrix.makePerspective(-r,r,r*H/W,-r*H/W,.05,160);cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
const fd=c.foc||c.p.distanceTo(c.t);U.focus.value=fd;U.ap.value=NT?(c.lens/2)*c.lens/(fd*1000)/36*1280/2/14:0;
R.setRenderTarget(SR);R.clear();R.render(D,SCm);const P=PS[NT];P.sky.uniforms.cp.value.copy(c.p);P.sky.uniforms.iv.value.copy(cam.matrixWorld).multiply(cam.projectionMatrixInverse);R.setRenderTarget(RT);R.clear();pass(P.sky,RT);R.setRenderTarget(RT);R.render(S,cam);
pass(P.br,B_);P.bu.uniforms.t.value=B_.texture;P.bu.uniforms.d.value.set(P.bl[2]/1280,0);pass(P.bu,A_);P.bu.uniforms.t.value=A_.texture;P.bu.uniforms.d.value.set(0,P.bl[2]/720);pass(P.bu,B_);const q=P.fi.uniforms;q.b.value=B_.texture;q.sd.value=fi*7.3%97;q.blr.value=POST.blur||0;q.bd.value.set(...(POST.dir||[9,0]));q.tint.value.set(...(POST.tint||[1,1,1]));pass(P.fi,null);
X.globalAlpha=1;X.filter=POST.bw?'grayscale(1) contrast(30) brightness('+POST.bw+')':'none';X.drawImage(R.domElement,0,0,W,H);X.filter='none';const s=W/1280;X.save();X.scale(s,s);for(const f of FX)f(X);X.restore()}
// ---------- flat extras on top (1280x720)
const speed=(a=.55,c='255,255,255',n=70,r0=.44,sd=0,cx=640,cy=302)=>FX.push(X=>{const z=rng(sd*77+13);X.fillStyle=`rgba(${c},${a})`;for(let k=0;k<n;k++){const t=z(0,6.283),x=cos(t),y=sin(t),b=z(1,8),s=1280*(r0+z(0,.16)),e=1152;X.beginPath();X.moveTo(cx+x*s,cy+y*s);X.lineTo(cx+x*e-y*b,cy+y*e+x*b);X.lineTo(cx+x*e+y*b,cy+y*e-x*b);X.fill()}});
const flash=(c,a)=>{if(a>0)FX.push(X=>{X.globalAlpha=clamp(a);X.fillStyle=c;X.fillRect(0,0,1280,720);X.globalAlpha=1})};
const rain=(t,n=150,a=.35)=>FX.push(X=>{const z=rng(5);X.strokeStyle=`rgba(190,215,255,${a})`;for(let i=0;i<n;i++){const d=z(.4,1),x=z(0,1500),y=(z(0,900)+t*2300*d)%900-90;X.lineWidth=1.6*d;X.beginPath();X.moveTo(x-y*.18,y);X.lineTo(x-y*.18-12*d,y+62*d);X.stroke()}});
const snowf=(t,n=130,sp=1,a=.85)=>FX.push(X=>{const z=rng(8);X.fillStyle=`rgba(255,255,255,${a})`;for(let i=0;i<n;i++){const d=z(.25,1)**2,x=(z(0,1400)-t*170*d*sp+30*sin(t*2+i)+28000)%1400-60,y=(z(0,800)+t*150*(d+.3))%800-40;X.beginPath();X.arc(x,y,1+4.5*d,0,7);X.fill()}});
const leaves=(t,n=40,c=['#ff9a3c','#e8503a','#ffd04a'],sp=1)=>FX.push(X=>{const z=rng(4);for(let i=0;i<n;i++){const d=z(.4,1),x=(z(0,1500)-t*260*d*sp+60000)%1500-100,y=(z(0,820)+t*130*d+40*sin(t*3+i))%820-50;X.save();X.translate(x,y);X.rotate(t*4*d+i);X.fillStyle=c[i%c.length];X.beginPath();X.ellipse(0,0,11*d,5*d*(.4+.6*abs(sin(t*5+i))),0,0,7);X.fill();X.restore()}});
const txt=(s,x,y,sz,c='#fff',o={})=>FX.push(X=>{X.save();X.translate(x,y);X.rotate((o.r||0)*PI/180);X.scale(o.s||1,o.s||1);X.globalAlpha=o.a===undefined?1:o.a;X.font=`${sz}px Pop`;X.textAlign=o.al||'center';X.textBaseline='middle';X.lineJoin='round';X.lineWidth=o.w===undefined?sz*.22:o.w;X.strokeStyle=o.k||'#0b0716';if(X.lineWidth)X.strokeText(s,0,0);X.fillStyle=c;X.fillText(s,0,0);X.restore()});
// move name slams in
const slam=(s,t,c='#fff',y=590,dur=1.5)=>{if(t<0||t>dur)return;const k=t<.18?3-2*eo(t/.18):1,a=t>dur-.2?(dur-t)/.2:1;FX.push(X=>{X.save();X.globalAlpha=a*.85;X.fillStyle='#0b0716';X.beginPath();X.moveTo(0,y-52);X.lineTo(1280,y-66);X.lineTo(1280,y+50);X.lineTo(0,y+64);X.fill();X.restore()});txt(s,640+(t<.18?0:t*12),y-2,76,c,{s:k,a,r:-.7})};
const toPic=q=>cv.toDataURL('image/jpeg',q||.95);
