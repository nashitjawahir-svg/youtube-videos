// quick drawing of the baked 3D. One sun shadow, everything else faked in the shader.
window.boot=async(sty,W,H)=>{
const J=await(await fetch('/d/'+sty+'.json')).json(),B=await(await fetch('/d/'+sty+'.bin')).arrayBuffer(),P=J.pal,NIGHT=sty=='cinema',SS=window.SSAA||1;
const lin=h=>new THREE.Vector3(...[1,3,5].map(i=>Math.pow(parseInt(h.slice(i,i+2),16)/255,2.2))),V=(x,y,z)=>new THREE.Vector3(x,y,z);
const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H,false);R.autoClear=false;R.outputColorSpace=THREE.LinearSRGBColorSpace;
const G=J.geo.map(g=>{const b=new THREE.BufferGeometry(),f=a=>new THREE.BufferAttribute(new Float32Array(B,a[0],a[1]),3);b.setAttribute('position',f(g.p));b.setAttribute('normal',f(g.n));b.setAttribute('hn',g.h?f(g.h):b.attributes.normal);if(g.i)b.setIndex(new THREE.BufferAttribute(new Uint32Array(B,g.i[0],g.i[1]),1));b.computeBoundingSphere();return b});
// sun camera for the shadow
const sunP=NIGHT?V(4,7,7):V(5,-6,7.5),SD=sunP.clone().sub(V(0,0,1)).normalize(),SC=new THREE.OrthographicCamera(-7,7,7,-7,1,45);SC.up.set(0,0,1);SC.position.copy(SD).multiplyScalar(20).add(V(0,1.2,1));SC.lookAt(0,1.2,1);SC.updateMatrixWorld();
const SR=new THREE.WebGLRenderTarget(1536,1536,{depthBuffer:true});SR.depthTexture=new THREE.DepthTexture(1536,1536,THREE.UnsignedIntType);SR.depthTexture.compareFunction=THREE.LessEqualCompare;SR.depthTexture.magFilter=SR.depthTexture.minFilter=THREE.LinearFilter;
const U={sm:{value:SR.depthTexture},sM:{value:new THREE.Matrix4()},SD:{value:SD},sun:{value:lin(P.key[0]).multiplyScalar(P.key[1])},rim:{value:lin(P.rim[0])},rE:{value:P.rim[1]},warm:{value:lin(NIGHT?'#ffa860':P.warm[0]).multiplyScalar(P.warm[1]*(NIGHT?.5:1))},top:{value:V(...J.top).add(V(0,-.2,.2))},amb:{value:lin(P.sky1).multiplyScalar(NIGHT?.1:.25)},fogc:{value:lin(P.sky1).multiplyScalar(.55)},fill:{value:lin('#9fc4ff').multiplyScalar(110)},focus:{value:4},ap:{value:0},s0:{value:lin(P.sky0)},s1:{value:lin(P.sky1)}};
U.sM.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(SC.projectionMatrix).multiply(SC.matrixWorldInverse);
const agx=THREE.ShaderChunk.tonemapping_pars_fragment.replace('uniform float toneMappingExposure;','const float toneMappingExposure=1.;').replace('color = AgXOutsetMatrix * color;','color=pow(max(color,0.),vec3(1.35));color=max(vec3(0.),mix(vec3(dot(color,vec3(.2126,.7152,.0722))),color,1.4));color = AgXOutsetMatrix * color;');
const vs=`varying vec3 wp,wn,op;void main(){op=position;vec4 w=modelMatrix*vec4(position,1.);wp=w.xyz;wn=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*viewMatrix*w;}`;
const head=`#include <common>
${NIGHT?'#define NIGHT\n'+agx:''}
varying vec3 wp,wn,op;uniform mediump sampler2DShadow sm;uniform mat4 sM;uniform vec3 SD,sun,rim,warm,top,amb,fogc,fill,col,s0,s1;uniform float rE,rough,rimk,bump,focus,ap,ek;
vec3 enc(vec3 c){
#ifdef NIGHT
c=AgXToneMapping(c);
#endif
return pow(clamp(c,0.,1.),vec3(1./2.2));}
float coc(float d){return clamp(ap*abs(d-focus)/d,0.,1.);}
vec4 outp(vec3 c,float d){return vec4(enc(c),1.-coc(d));}
`;
const exp='';
const FS=head+`
float h3(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float sh(vec3 n){vec4 q=sM*vec4(wp+n*.03,1.);if(q.x<0.||q.y<0.||q.x>1.||q.y>1.)return 1.;q.z-=.0012;return texture(sm,q.xyz);}
float gg(vec3 n,vec3 l,vec3 v,float r){vec3 h=normalize(l+v);float a=r*r,nh=max(dot(n,h),0.),d=nh*nh*(a*a-1.)+1.,f=.04+.96*pow(1.-max(dot(l,h),0.),5.);return a*a/(3.1416*d*d)*f/max(4.*max(dot(l,h),.1)*max(dot(l,h),.1)*(r+.5),.05);}
void main(){vec3 n=normalize(wn);if(!gl_FrontFacing)n=-n;vec3 v=cameraPosition-wp;float d=length(v);v/=d;
#ifdef NIGHT
if(bump>0.&&d<14.){vec3 p=op*38.;float a=ns(p),b=ns(p+vec3(.35,0,0)),c=ns(p+vec3(0,.35,0)),e=ns(p+vec3(0,0,.35));vec3 g=vec3(b-a,c-a,e-a);n=normalize(n-bump*.55*(g-n*dot(g,n)));}
#endif
float nv=abs(dot(n,v)),s=sh(n),face=1.-pow(nv,.64);
vec3 r1=vec3(-4.5,4.5,4.2)-wp,r2=vec3(5.,4.5,3.6)-wp,t=top-wp;float d1=dot(r1,r1),d2=dot(r2,r2),dt=dot(t,t);r1/=sqrt(d1);r2/=sqrt(d2);t/=sqrt(dt);
float e1=rE/3.1416/max(d1,26.)*max(dot(r1,normalize(vec3(-4.5,4.5,2.7))),0.),e2=rE*.8/3.1416/max(d2,26.)*max(dot(r2,normalize(vec3(5,4.5,2.3))),0.),et=1./(12.566*max(dt,.05));vec3 c;
#ifdef NIGHT
vec3 k=col/3.1416;float a1=max(dot(n,r1),0.),a2=max(dot(n,r2),0.),at=max(dot(n,t),0.),as=max(dot(n,SD),0.)*s;
vec3 fl=vec3(1.5,-6.5,3.4)-wp;float df=dot(fl,fl);fl/=sqrt(df);float ef=1./3.1416/df,af=max(dot(n,fl),0.);
float oc=.55+.45*n.z;
c=k*(sun*as+rim*(e1*a1+e2*a2)*mix(.45,1.,s)+warm*et*at+fill*ef*af)+col*amb*oc;
float rr=max(rough,.3);
c+=sun*as*gg(n,SD,v,rr)+rim*(e1*a1*gg(n,r1,v,min(1.,rr+.25))+e2*a2*gg(n,r2,v,min(1.,rr+.25)))+warm*et*at*gg(n,t,v,rr)+fill*ef*af*gg(n,fl,v,min(1.,rr+.25));
c+=rim*rimk*pow(face,3.);
#else
#define TN(x) smoothstep(.522,.562,x)
vec3 k=col*.333;
c=k*(sun*TN(dot(n,SD))*s+rim*(e1*TN(dot(n,r1))+e2*TN(dot(n,r2)))*mix(.35,1.,s)+warm*et*TN(dot(n,t)))+col*amb*.75;
c+=(col*vec3(.8,.72,1.)+vec3(.004,0,.012))*.42;
c+=rim*rimk*smoothstep(.79,.81,face);
#endif
${P.fog?`c=mix(c,fogc,.88*clamp((d-5.)/${(.9/P.fog).toFixed(2)},0.,1.));`:''}
gl_FragColor=outp(c,d);}`;
const ES=head+`void main(){gl_FragColor=outp(col*ek,length(cameraPosition-wp));}`;
const mk=(f,u,side)=>new THREE.ShaderMaterial({uniforms:{...U,...u},vertexShader:vs,fragmentShader:exp+f,side,blending:THREE.NoBlending});
const MT={};for(const[n,m]of Object.entries(J.mats)){const u={col:{value:V(...m.c)},rough:{value:m.rough||.5},rimk:{value:m.rim||0},bump:{value:m.bump||0},ek:{value:m.k||1}};MT[n]=mk(m.t=='emit'?ES:FS,u,(n=='cloak'||m.t=='emit')?THREE.DoubleSide:THREE.FrontSide)}
const INK=new THREE.ShaderMaterial({uniforms:{w:{value:0}},vertexShader:`attribute vec3 hn;uniform float w;void main(){gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position+normalize(hn)*w,1.);}`,fragmentShader:`void main(){gl_FragColor=vec4(.06,.04,.13,1.);}`,side:THREE.BackSide,blending:THREE.NoBlending}),inks={};const ink=w=>inks[w]||(inks[w]=Object.assign(INK.clone(),{}),inks[w].uniforms.w.value=w,inks[w]);
const DM=new THREE.ShaderMaterial({vertexShader:`void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`void main(){gl_FragColor=vec4(1.);}`,side:THREE.DoubleSide,colorWrite:false});
// full screen passes
const FQ=new THREE.Mesh(new THREE.PlaneGeometry(2,2)),FSn=new THREE.Scene(),FC=new THREE.Camera();FQ.frustumCulled=false;FSn.add(FQ);const qv=`varying vec2 uv_;void main(){uv_=uv;gl_Position=vec4(position.xy,0.,1.);}`,Q=(f,u)=>new THREE.ShaderMaterial({uniforms:u,vertexShader:qv,fragmentShader:f,depthTest:false,depthWrite:false,blending:THREE.NoBlending}),pass=(m,t)=>{FQ.material=m;R.setRenderTarget(t);R.render(FSn,FC)};
const SKY=Q(exp+head.replace('varying vec3 wp,wn,op;','varying vec2 uv_;')+`uniform mat4 iv;uniform vec3 cp;void main(){vec4 a=iv*vec4(uv_*2.-1.,1.,1.);vec3 d=normalize(a.xyz/a.w-cp);float z=cp.z+d.z/max(length(d.xy),.02)*48.;float g=clamp(((z+4.)/74.-.06)/${NIGHT?'.36':'.25'},0.,1.);gl_FragColor=outp(mix(s1,s0,g),48.);}`,{...U,iv:{value:new THREE.Matrix4()},cp:{value:V(0,0,0)}});
const RT=new THREE.WebGLRenderTarget(W*SS,H*SS,{samples:SS>1?0:4,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter}),qw=W>>2,qh=H>>2,o8={depthBuffer:false},A=new THREE.WebGLRenderTarget(qw,qh,o8),C=new THREE.WebGLRenderTarget(qw,qh,o8);
const bl=NIGHT?[.55,.9,22]:[.72,.5,16],satf=`vec3 sat(vec3 a,float k){float l=dot(a,vec3(.299,.587,.114));return clamp(l+(a-l)*k,0.,1.);}`;
const BR=Q(`varying vec2 uv_;uniform sampler2D t;uniform vec2 px;${satf}void main(){vec3 a=vec3(0);for(int i=0;i<4;i++)a+=texture2D(t,uv_+px*(vec2(i%2,i/2)*2.-1.)).rgb*.25;${NIGHT?'':'a=sat(a,1.12);'}gl_FragColor=vec4(a*clamp((max(a.r,max(a.g,a.b))-${bl[0]})/(1.-${bl[0]}),0.,1.),1.);}`,{t:{value:RT.texture},px:{value:new THREE.Vector2(1/W,1/H)}});
const BU=Q(`varying vec2 uv_;uniform sampler2D t;uniform vec2 d;void main(){vec3 a=vec3(0);float w=0.;for(int i=-9;i<=9;i++){float x=float(i)/4.5,g=exp(-x*x*.5);a+=texture2D(t,uv_+d*x).rgb*g;w+=g;}gl_FragColor=vec4(a/w,1.);}`,{t:{value:null},d:{value:new THREE.Vector2()}});
const FI=Q(`varying vec2 uv_;uniform sampler2D t,b;uniform vec2 px;uniform float sd;${satf}void main(){vec4 c0=texture2D(t,uv_);vec3 a=c0.rgb;
${NIGHT?`float k=(1.-c0.a);if(k>.04){vec3 s=a;float w=1.;for(int i=0;i<14;i++){float f=float(i)+.5,r=sqrt(f/14.)*k*14.,g=f*2.39996;vec4 q=texture2D(t,uv_+px*r*vec2(cos(g),sin(g)));float m=step(.04,1.-q.a);s+=q.rgb*m;w+=m;}a=s/w;}`:'a=sat(a,1.12);'}
vec3 g=clamp(texture2D(b,uv_).rgb*${bl[1].toFixed(2)},0.,1.);a=1.-(1.-a)*(1.-g);
${NIGHT?`a=pow(clamp(a*1.25,0.,1.),vec3(.78));a=sat(a,1.12);float r=length(uv_-.5);a*=1.-.7*pow(clamp(r-.28,0.,1.),1.3)*2.4;float n=fract(sin(dot(gl_FragCoord.xy+sd,vec2(12.9898,78.233)))*43758.5453);a+=(n-.5)*.045;`:''}
gl_FragColor=vec4(a,1.);}`,{t:{value:RT.texture},b:{value:A.texture},px:{value:new THREE.Vector2(W/1280/W,W/1280/H)},sd:{value:0}});
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const X=cv.getContext('2d'),cam=new THREE.PerspectiveCamera();cam.matrixAutoUpdate=false;
const rng=s=>()=>(s=(s*16807)%2147483647)/2147483647;
window.go=(i,q=.95)=>{const F=J.frames[i],S=new THREE.Scene(),D=new THREE.Scene();S.matrixWorldAutoUpdate=D.matrixWorldAutoUpdate=false;
cam.matrixWorld.fromArray(F.cam);cam.matrixWorldInverse.copy(cam.matrixWorld).invert();cam.matrixWorldAutoUpdate=false;const r=.05*18/F.lens;cam.projectionMatrix.makePerspective(-r,r,r*H/W,-r*H/W,.05,120);cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
U.focus.value=F.focus;U.ap.value=NIGHT?(F.lens/1.6)*F.lens/(F.focus*1000)/36*1280/2/14:0;
for(const[g,m,M]of F.o){const a=new THREE.Mesh(G[g],MT[m]);a.matrixWorld.fromArray(M);S.add(a);const k=J.geo[g].ink;if(k){const b=new THREE.Mesh(G[g],ink(k));b.matrixWorld.copy(a.matrixWorld);S.add(b)}if(J.mats[m].t!='emit'&&m!='ground'){const c=new THREE.Mesh(G[g],DM);c.matrixWorld.copy(a.matrixWorld);D.add(c)}}
R.setRenderTarget(SR);R.clear();R.render(D,SC);
const cp=V(0,0,0).setFromMatrixPosition(cam.matrixWorld);SKY.uniforms.cp.value.copy(cp);SKY.uniforms.iv.value.copy(cam.matrixWorld).multiply(cam.projectionMatrixInverse);
R.setRenderTarget(RT);R.clear();pass(SKY,RT);R.setRenderTarget(RT);R.render(S,cam);
pass(BR,C);BU.uniforms.t.value=C.texture;BU.uniforms.d.value.set(bl[2]/1280,0);pass(BU,A);BU.uniforms.t.value=A.texture;BU.uniforms.d.value.set(0,bl[2]/720);pass(BU,C);FI.uniforms.b.value=C.texture;FI.uniforms.sd.value=i*7.3;pass(FI,null);
X.drawImage(R.domElement,0,0,W,H);
if(!NIGHT&&!F.still){const z=rng(i*77+13);for(let k=0;k<5;k++)z();X.fillStyle='rgba(255,255,255,.55)';for(let n=0;n<70;n++){const t=z()*6.283,x=Math.cos(t),y=Math.sin(t),b=(1+z()*6)*W/1280,s=W*(.46+z()*.16),e=W*.9,cx=W*.5,cy=H*.42;X.beginPath();X.moveTo(cx+x*s,cy+y*s);X.lineTo(cx+x*e-y*b,cy+y*e+x*b);X.lineTo(cx+x*e+y*b,cy+y*e-x*b);X.fill()}}
return cv.toDataURL('image/jpeg',q)};
return J.frames.length};
