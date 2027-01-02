# blender scene: the boy king and his pack, mid-charge. usage: python scene.py <style> <out.png> [w] [samples]
import bpy,sys,math,random
from mathutils import Vector as V,Matrix,Euler,noise
STY,OUT=sys.argv[1],sys.argv[2]
random.seed(5);R=random.uniform
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;COL=S.collection
h2=lambda h:tuple(((int(h[i:i+2],16)/255)**2.2) for i in(1,3,5))+(1,)
PAL={
 'cinema':dict(sky0='#0a1830',sky1='#3f86a8',moon='#d8f0ff',ground='#1b2a30',tree='#0d2026',far='#1d4258',rock='#37454e',key=('#a8d4ff',3.2),rim=('#7fd0ff',900),warm=('#ff8a2a',170),hood='#1f4fb8',cloak='#7a1420',fur='#8d8a86',wolf='#5b6672',fog=.035),
 'anime':dict(sky0='#ff5a3c',sky1='#ffd76a',moon='#fff6d0',ground='#6a3b6e',tree='#3b2460',far='#c04a78',rock='#7d5590',key=('#fff0d0',4.2),rim=('#ffd27a',500),warm=('#ffb050',60),hood='#2f6dff',cloak='#d81f3a',fur='#fff0dc',wolf='#8f9cc8',fog=0),
 'vinyl':dict(sky0='#5b2bd6',sky1='#ff7ac0',moon='#fff2b0',ground='#2fae7a',tree='#138a6c',far='#7a4ae0',rock='#8f86c8',key=('#fff4e6',3.6),rim=('#ff9af0',700),warm=('#ffae4a',120),hood='#1e6bff',cloak='#ff2f48',fur='#fff3d6',wolf='#c3cbe0',fog=0),
 'comic':dict(sky0='#1b0f6e',sky1='#ff2fa0',moon='#ffe94a',ground='#27208f',tree='#150c55',far='#6a1fb0',rock='#4a3cc0',key=('#ffffff',4.4),rim=('#3ff0ff',600),warm=('#ff9a1f',80),hood='#1a8cff',cloak='#ff1f4f',fur='#ffe7a8',wolf='#6f7cff',fog=0),
 'paint':dict(sky0='#123a4a',sky1='#f0a860',moon='#fff0c8',ground='#3b4a34',tree='#17382f',far='#4f7f7c',rock='#5f6a5c',key=('#ffdcae',3.8),rim=('#ffb060',700),warm=('#ff7a2a',200),hood='#2c62a8',cloak='#a32430',fur='#d8c8aa',wolf='#77807e',fog=.008)}[STY]
TOON=STY in('anime','comic');INKW={'anime':.009,'comic':.02,'vinyl':0,'cinema':0,'paint':0}[STY]
MATS={}
def nt(m):
    m.use_nodes=True;n=m.node_tree;n.nodes.clear();return n,n.nodes.new('ShaderNodeOutputMaterial')
def emit(name,c,k=1):
    MATS[name]=dict(t='emit',c=h2(c)[:3],k=k)
    m=bpy.data.materials.new(name);n,o=nt(m);e=n.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=h2(c);e.inputs[1].default_value=k;n.links.new(e.outputs[0],o.inputs[0]);return m
def mat(name,c,rough=.6,rim=.0,bump=0,rimc=None):
    MATS[name]=dict(t='mat',c=h2(c)[:3],rough=rough,rim=rim,bump=bump)
    m=bpy.data.materials.new(name);n,o=nt(m);L=n.links.new;N=n.nodes.new;col=h2(c)
    if TOON:
        t=N('ShaderNodeBsdfToon');t.inputs['Color'].default_value=col;t.inputs['Size'].default_value=.62;t.inputs['Smooth'].default_value=.03
        e=N('ShaderNodeEmission');e.inputs[0].default_value=(col[0]*.8+.004,col[1]*.72,col[2]*1.0+.012,1);e.inputs[1].default_value=.42 if STY=='anime' else .3
        a=N('ShaderNodeAddShader');L(t.outputs[0],a.inputs[0]);L(e.outputs[0],a.inputs[1]);sh=a.outputs[0]
    else:
        b=N('ShaderNodeBsdfPrincipled');b.inputs['Base Color'].default_value=col
        b.inputs['Roughness'].default_value={'vinyl':.22,'cinema':rough,'paint':min(1,rough+.15)}[STY]
        if STY=='vinyl':b.inputs['Roughness'].default_value={'skin':.38,'wolfd':.4,'ground':.85,'tree':.5,'rock':.5}.get(name,.22);b.inputs['Specular IOR Level'].default_value=.25 if name in('skin','ground') else .5;b.inputs['Coat Weight'].default_value={'skin':.12,'wolfd':.2,'ground':0,'tree':.15}.get(name,.7);b.inputs['Coat Roughness'].default_value=.06;b.inputs['Subsurface Weight'].default_value=0 if name in('skin','wolfd') else .08;b.inputs['Subsurface Radius'].default_value=(.05,.05,.05)
        if STY=='cinema':b.inputs['Sheen Weight'].default_value=.25
        if STY in('cinema','paint') and bump:
            x=N('ShaderNodeTexNoise');x.inputs['Scale'].default_value=34 if STY=='cinema' else 9;x.inputs['Detail'].default_value=7;bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=bump*(1 if STY=='cinema' else 1.5);bp.inputs['Distance'].default_value=.02;L(x.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
        if STY=='paint':
            x=N('ShaderNodeTexNoise');x.inputs['Scale'].default_value=5;x.inputs['Detail'].default_value=4;x.inputs['Distortion'].default_value=1.6;r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.36;r.color_ramp.elements[1].position=.64
            r.color_ramp.elements[0].color=(col[0]*.45,col[1]*.55,col[2]*.75,1);r.color_ramp.elements[1].color=(min(1,col[0]*1.5+.02),min(1,col[1]*1.35+.01),min(1,col[2]*1.15),1);L(x.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color'])
        sh=b.outputs[0]
    if rim:
        f=N('ShaderNodeLayerWeight');f.inputs[0].default_value=.32;p=N('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=3.0 if not TOON else 1;L(f.outputs['Facing'],p.inputs[0]);k=p.outputs[0]
        if TOON:
            g=N('ShaderNodeMath');g.operation='GREATER_THAN';g.inputs[1].default_value=.80;L(k,g.inputs[0]);k=g.outputs[0]
        e=N('ShaderNodeEmission');e.inputs[0].default_value=h2(rimc or PAL['rim'][0]);mu=N('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=rim;L(k,mu.inputs[0]);L(mu.outputs[0],e.inputs[1])
        a=N('ShaderNodeAddShader');L(sh,a.inputs[0]);L(e.outputs[0],a.inputs[1]);sh=a.outputs[0]
    if PAL['fog']:
        cdn=N('ShaderNodeCameraData');q=N('ShaderNodeMapRange');q.inputs['From Min'].default_value=5;q.inputs['From Max'].default_value=5+.9/PAL['fog']*(1 if STY=='cinema' else .5);q.inputs['To Max'].default_value=.88;q.interpolation_type='SMOOTHSTEP' if STY=='paint' else 'LINEAR';L(cdn.outputs['View Distance'],q.inputs[0])
        e=N('ShaderNodeEmission');e.inputs[0].default_value=h2(PAL['sky1']);e.inputs[1].default_value=.55;x=N('ShaderNodeMixShader');L(q.outputs[0],x.inputs[0]);L(sh,x.inputs[1]);L(e.outputs[0],x.inputs[2]);sh=x.outputs[0]
    L(sh,o.inputs[0]);return m
INK=bpy.data.materials.new('ink');n,o=nt(INK);t=n.nodes.new('ShaderNodeBsdfTransparent');e=n.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.004,.002,.012,1);g=n.nodes.new('ShaderNodeNewGeometry');x=n.nodes.new('ShaderNodeMixShader');lp=n.nodes.new('ShaderNodeLightPath');mx=n.nodes.new('ShaderNodeMath');mx.operation='MAXIMUM';iv=n.nodes.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1
n.links.new(lp.outputs['Is Camera Ray'],iv.inputs[1]);n.links.new(iv.outputs[0],mx.inputs[1]);n.links.new(g.outputs['Backfacing'],mx.inputs[0]);n.links.new(mx.outputs[0],x.inputs[0]);n.links.new(e.outputs[0],x.inputs[1]);n.links.new(t.outputs[0],x.inputs[2]);n.links.new(x.outputs[0],o.inputs[0])
def ink(ob,w=1):
    if INKW:
        ob.data.materials.append(INK);s=ob.modifiers.new('ink','SOLIDIFY');s.thickness=INKW*w;s.offset=1;s.use_flip_normals=True;s.material_offset=len(ob.data.materials)-1;s.use_rim=False
    return ob
XF=Matrix.Identity(4);GRP='';PH=0;PK=0;OBS=[]
MOVE={'legs','shins','feet','body','h1','h2','wr','fl','cloak'}
def chain(p,segs,angs,out=(0,0,0)):
    o=[V(p)]
    for l,a,x in zip(segs,angs,out):a=math.radians(a);o.append(o[-1]+V((x*l,-math.sin(a)*l,-math.cos(a)*l)))
    return o
def leg(ph):
    a=2*math.pi*ph;r=max(0,-math.sin(a));th=16+44*math.cos(a);k=14+95*r**1.2+16*max(0,math.cos(a));return th,th-k,r
def mesh(name,v,f,m,smooth=True,sub=0,inkw=1):
    if GRP[:1]=='h' and PK and name not in MOVE:return bpy.data.objects.new('x',bpy.data.meshes.new('x'))
    v=[XF@V(q) for q in v];d=bpy.data.meshes.new(name);d.from_pydata([tuple(q) for q in v],[],f);d.update()
    ob=bpy.data.objects.new(name,d);COL.objects.link(ob);OBS.append((ob,GRP,name,PK));d.materials.append(m)
    for p in d.polygons:p.use_smooth=smooth
    if sub:ob.modifiers.new('s','SUBSURF').levels=sub;ob.modifiers['s'].render_levels=sub
    if inkw:ink(ob,inkw)
    return ob
def tubev(pts,rad,seg=14,st=6,flat=1.0):
    """smooth tapered tube as raw verts/faces"""
    P=[V(p) for p in pts];Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];r=[rad[0]]+list(rad)+[rad[-1]];C=[];RR=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for s in range(st):
            t=s/st;C.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3));RR.append(r[i]+(r[i+1]-r[i])*(t*t*(3-2*t)))
    C.append(P[-1]);RR.append(r[-1]);v=[];f=[];up=V((0,0,1))
    T=(C[1]-C[0]).normalized();n=T.cross(up if abs(T.z)<.9 else V((1,0,0))).normalized()
    for i,c in enumerate(C):
        T=(C[min(i+1,len(C)-1)]-C[max(i-1,0)]).normalized();n=(n-T*n.dot(T)).normalized();b=T.cross(n)
        for s in range(seg):
            a=2*math.pi*s/seg;v.append(c+(n*math.cos(a)+b*math.sin(a)*flat)*max(RR[i],.0006))
    for i in range(len(C)-1):
        for s in range(seg):a=i*seg+s;b=i*seg+(s+1)%seg;f.append((a,b,b+seg,a+seg))
    k=len(v);v+=[C[0]-(C[1]-C[0]).normalized()*RR[0]*.5,C[-1]+(C[-1]-C[-2]).normalized()*RR[-1]*.5]
    for s in range(seg):f.append((k,(s+1)%seg,s));f.append((k+1,k-seg+s,k-seg+(s+1)%seg))
    return v,f
def join(parts):
    v=[];f=[]
    for a,b in parts:o=len(v);v+=a;f+=[tuple(i+o for i in q) for q in b]
    return v,f
def ball(c,s,n=20,rot=None):
    v=[];f=[];c=V(c)
    for i in range(n+1):
        for j in range(n*2):
            a=math.pi*i/n;b=math.pi*j/n;p=V((math.sin(a)*math.cos(b)*s[0],math.sin(a)*math.sin(b)*s[1],math.cos(a)*s[2]))
            if rot:p=rot@p
            v.append(c+p)
    for i in range(n):
        for j in range(n*2):a=i*n*2+j;b=i*n*2+(j+1)%(n*2);f.append((a,a+n*2,b+n*2,b))
    return v,f
M=dict(skin=mat('skin','#07070b',.35,rim=.75 if STY!='vinyl' else .35),hair=mat('hair','#4a2412' if STY!='comic' else '#7a2a10',.45,rim=.35,bump=.2),hood=mat('hood',PAL['hood'],.8,rim=.12,bump=.5),pants=mat('pants','#2a2830' if STY!='comic' else '#2b1a6a',.85,rim=.15,bump=.6),cloak=mat('cloak',PAL['cloak'],.8,rim=.1,bump=.5),fur=mat('fur',PAL['fur'],.9,rim=.15),bone=mat('bone','#f2e6c6',.5,bump=.25),wrap=mat('wrap','#cdbb94',.9,bump=.4),wood=mat('wood','#5a3520',.9,bump=.8),wolf=mat('wolf',PAL['wolf'],.85,rim=.3,bump=.5),wolfd=mat('wolfd','#1b1f29',.8,rim=.3,bump=.5),nose=mat('nose','#08080c',.2),gum=mat('gum','#7a1030',.4),
 ground=mat('ground',PAL['ground'],.95,bump=1),tree=mat('tree',PAL['tree'],.95,bump=.6),far=emit('far',PAL['far'],.55) ,rock=mat('rock',PAL['rock'],.9,bump=1),white=emit('white','#ffffff',5 if STY in('cinema','paint','vinyl') else 1.3))
EY=M['white']
# ---------- people (all face -y). Same black figurine, different hair, clothes and build ----------
top=None
def human(KING,HS,MH,MT,MP,pos,sc,yaw,seed):
  global XF,top,hs
  random.seed(seed);XF=Matrix.Translation(pos)@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Diagonal((*sc,1))
  Z=.42;HM=Matrix.Translation((0,-.40,1.84+Z))@Euler((math.radians(-4),0,math.radians(-9))).to_matrix().to_4x4()@Matrix.Rotation(math.radians(6),4,'Y')
  T=lambda vf,MM:([MM@V(q) for q in vf[0]],vf[1])
  hs=(.185,.19,.215)
  hd=ball((0,0,0),hs,26);hv=[]
  for q in hd[0]:
      q=V(q);z=q.z/hs[2]
      if z<0:q.x*=1-.30*z*z;q.y*=1-.12*z*z
      hv.append(q)
  mesh('head',*T(join([(hv,hd[1]),tubev([(0,.03,-.14),(0,.06,-.3)],[.085,.1]),ball((.183,.02,-.02),(.03,.045,.06),10),ball((-.183,.02,-.02),(.03,.045,.06),10)]),HM),M['skin'])
  def decal(poly,lift=1.02,m=EY):
      n=len(poly);c=(sum(p[0] for p in poly)/n,sum(p[1] for p in poly)/n);v=[];f=[];K=6
      def pr(x,z):
          k=max(.02,1-(x/hs[0])**2-(z/hs[2])**2);zz=z/hs[2];y=-hs[1]*math.sqrt(k)*(1-.12*zz*zz if zz<0 else 1);return V((x*1.0,y*lift-.003,z))
      for k in range(K+1):
          for p in poly:t=k/K;v.append(pr(c[0]+(p[0]-c[0])*t,c[1]+(p[1]-c[1])*t))
      for k in range(K):
          for i in range(n):a=k*n+i;b=k*n+(i+1)%n;f.append((a,b,b+n,a+n))
      o=mesh('decal',*T((v,f),HM),m,inkw=0);return o
  def smooth(p,n=6):
      o=[]
      for i in range(len(p)):
          a,b,c,d=[V((*q,0)) for q in(p[i-1],p[i],p[(i+1)%len(p)],p[(i+2)%len(p)])]
          for s in range(n):t=s/n;q=.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3);o.append((q.x,q.y))
      return o
  for s in(-1,1):decal(smooth([(s*.022,-.012),(s*.062,.018),(s*.112,.046),(s*.108,.006),(s*.078,-.026),(s*.040,-.030)]))
  decal(smooth([(-.072,-.088),(-.03,-.098),(.02,-.097),(.066,-.078),(.086,-.060),(.072,-.100),(.030,-.130),(-.03,-.128)]),1.03)
  if KING: # birthmark: a line down through YOUR left eye (Ace has it on the right)
    def strip(w,l,m):
        c=[(.060,.125),(.069,.085),(.078,.045),(.088,.005),(.100,-.035),(.112,-.072)];n=len(c)
        for k in range(n-1):
            f=lambda q:w*(.25+.75*math.sin(math.pi*(q+.35)/(n-.3)))
            decal([(c[k][0]-f(k),c[k][1]),(c[k][0]+f(k),c[k][1]),(c[k+1][0]+f(k+1),c[k+1][1]-.001),(c[k+1][0]-f(k+1),c[k+1][1]-.001)],l,m)
    strip(.0165,1.035,M['skin']);strip(.0068,1.05,EY)
  if HS=='wind':
    L=[]
    for i in range(95):
        a=R(0,2*math.pi);e=R(.05,1.25);d=V((math.cos(a)*math.sin(e),math.sin(a)*math.sin(e),math.cos(e)))
        if d.y<-.55 and d.z<.55:continue
        p=V((d.x*hs[0],d.y*hs[1],d.z*hs[2]))*.93;out=(d+V((R(-.25,.25),.65,.42))).normalized();l=R(.13,.25)
        L.append(tubev([p,p+d*.05+out*l*.35,p+out*l*.8+V((0,.03,-.01)),p+out*l*1.15+V((R(-.03,.03),.07,-.045))],[.05,.052,.03,.001],8,4,.55))
    for x,l in((-.13,.13),(-.085,.16),(-.03,.13),(.02,.17),(.075,.13),(.125,.15)):
        p=V((x,-.11,.165));L.append(tubev([p+V((0,.06,.02)),p+V((x*.15,-.055,.01)),p+V((x*.35+.015,-.085,-l*.5)),p+V((x*.3+.045,-.07,-l))],[.045,.046,.03,.001],8,5,.5))
    L.append(ball((0,.02,.035),(.188,.192,.195),16));mesh('hair',*T(join(L),HM),MH,inkw=.8)
  elif HS=='pony':
    L=[ball((0,.025,.03),(.196,.196,.205),18)]
    for i in range(22):
      x=-.15+.3*i/21;p=V((x,-.10,.16));L.append(tubev([p+V((0,.08,.03)),p+V((x*.15,-.05,0)),p+V((x*.5,-.075,-.08)),p+V((x*.55+.01,-.06,-.13-.05*(i%3==0)))],[.03,.03,.022,.001],7,4,.5))
    for s in(-1,1):
      for i in range(16):
        a=R(0,6.28);o=V((math.cos(a)*.03,math.sin(a)*.03,0));L.append(tubev([V((s*.17,.08,.09))+o,V((s*.33,.20,.12))+o*2,V((s*.42,.42,.02))+o*2.4,V((s*.42+R(-.06,.06),.66,-.10+R(-.06,.08)))],[.045,.05,.038,.002],7,5))
    mesh('hair',*T(join(L),HM),MH,inkw=.8);mesh('bob',*T(join([ball((s*.19,.09,.095),(.05,.05,.05),10) for s in(-1,1)]),HM),M['pop'])
  elif HS=='beanie':
    L=[]
    for s in range(46):
      a=R(-2.2,2.2);c=V((math.sin(a)*.17,-math.cos(a)*.165*(1 if abs(a)<1.3 else .9),-.10-R(0,.07)));d=V((math.sin(a)*.5,-math.cos(a)*.35,-1)).normalized();L.append(tubev([c,c+d*.06,c+d*R(.10,.17)],[.035,.032,.002],7,3,.6))
    mesh('beard',*T(join([l for l in L]),HM),MH,inkw=.6)
    mesh('beanie',*T(join([([p for p in map(V,ball((0,.02,.07),(.205,.208,.20),18)[0])],ball((0,.02,.07),(.205,.208,.20),18)[1][:18*18])]),HM),M['pop'])
    mesh('brim',*T(tubev([(math.cos(a)*.205,.02+math.sin(a)*.208,.075) for a in[2*math.pi*i/20 for i in range(21)]],[.036]*21,9,2),HM),M['wrap'])
  # bone crown
  if KING:
    CR=HM@Matrix.Translation((0,.0,.175))@Matrix.Rotation(math.radians(-9),4,'X');P=[]
    rg=[(math.cos(a)*.2,math.sin(a)*.205,0) for a in[2*math.pi*i/20 for i in range(21)]];P.append(tubev(rg,[.021]*21,8,2))
    for i in range(11):
        a=2*math.pi*i/11-math.pi/2;c,s=math.cos(a),math.sin(a);h=.31 if i%2==0 else .17
        P.append(tubev([(c*.2,s*.205,-.02),(c*.225,s*.23,h*.5),(c*.212,s*.217,h)],[.026,.021,.002],8,4))
    mesh('crown',*T(join(P),CR),M['bone'])
  # torso + sleeves + hood
  q=lambda x,y,z:(x,y,z+Z)
  def arm(sd,ph):
      a=-14+46*math.cos(2*math.pi*ph);o=chain(q(sd*.17,-.20,1.48),(.17,.19,.17,.17),(a,a,a+92,a+98),(sd*.75,sd*.35,-sd*.1,-sd*.45));d=(o[4]-o[3]).normalized();return [o[0],o[1],o[2],o[3]*.25+o[4]*.75],o[4]+d*.05,d
  AL,HL,DL=arm(1,PH+.5);AR,HR,DR=arm(-1,PH)
  mesh('body',*join([tubev([q(0,.03,.93),q(0,-.05,1.12),q(0,-.17,1.34),q(0,-.25,1.50),q(0,-.29,1.60)],[.165,.17,.205,.195,.10],22,6,.72),
   tubev([q(-.17,-.24,1.48),q(-.36,-.27,1.60),q(-.50,-.34,1.84),q(-.53,-.40,1.98)] if KING else AR,[.095,.088,.074,.066]),tubev(AL,[.095,.088,.078,.066])]),MT)
  mesh('hem',*join([tubev([q(0.0+math.cos(a)*.166,.03+math.sin(a)*.12,.92+R(-.01,.01)) for a in[2*math.pi*i/16 for i in range(17)]],[.022]*17,8,2)]),MT)
  mesh('hoodcol',*tubev([q(math.cos(a)*.155,-.23+math.sin(a)*.14,1.585-.05*(-math.sin(a))) for a in[2*math.pi*i/18 for i in range(19)]],[.055]*19,10,2),MT)
  if not KING:
    mesh('zip',*join([tubev([q(0,-.175-.20*t+.0,1.0+.5*t) for t in(0,.3,.6,.9)],[.012]*4,6,3)]+[tubev([q(s*.155,-.02-.0,1.0),q(s*.20,-.13,1.3),q(s*.17,-.17,1.5)],[.03,.03,.03],6,4) for s in(-1,1)]),M['pop'])
  def fist(c,d,u):
      c,d,u=V(c),V(d).normalized(),V(u).normalized();s=d.cross(u);P=[ball(c,(.062,.062,.066),12)]
      for i in range(4):
          b=c+u*(.045-.03*i);P.append(tubev([b-s*.03+d*.03,b+d*.078-s*.01,b+d*.07+s*.045,b+d*.02+s*.055],[.019,.020,.019,.017],8,3))
      P.append(tubev([c+s*-.03+u*.03,c+d*.05+u*.07,c+d*.08+s*.03+u*.05],[.021,.02,.016],8,3));return join(P)
  up=V((0,0,1))
  if KING:
      if not PK:mesh('h1',*fist(q(-.535,-.43,2.06),(0,-1,.1),(-.12,-.1,1)),M['skin'])
  else:mesh('h1',*fist(HR,DR,up-DR*up.dot(DR)),M['skin'])
  mesh('h2',*fist(HL,DL,up-DL*up.dot(DL)),M['skin'])
  mesh('wr',*join([tubev([q(-.525,-.385,1.95),q(-.535,-.41,2.01)] if KING else [HR-DR*.11,HR-DR*.05],[.071,.066]),tubev([HL-DL*.11,HL-DL*.05],[.071,.066])]),M['wrap'])
  A=[ball(q(0,.0,.915),(.205,.20,.15),16)];B=[];C=[]
  for sd,ph in((1,PH),(-1,PH+.5)):
      a,b,r=leg(ph);o=chain(q(sd*.095,.02,.97),(.33,.33,.31,.24,.08),(a,a,b,b,b),(sd*.14,sd*.05,0,0,0));kn=o[2]
      A.append(tubev([o[0],o[1],kn,o[3],o[4]],[.13,.12,.10,.088,.078],14,5));B.append(tubev([o[3]*.25+o[4]*.75,o[5]],[.066,.056]));fa=math.radians(b+(-34*r if r>.2 else 6))
      C.append(ball(o[5]+V((0,-math.cos(fa)*.07,-.02+math.sin(fa)*.07)),(.06,.145,.052),14,Matrix.Rotation(-fa,3,'X')))
  mesh('legs',*join(A),MP);mesh('shins',*join(B),M['wrap']);mesh('feet',*join(C),M['skin'])
  if KING:
    # fur mantle
    F=[]
    for i in range(210):
        a=R(0,2*math.pi);k=R(0,1);c=V(q(math.cos(a)*(.12+.17*k),-.22+math.sin(a)*(.11+.10*k),1.60-.13*k));d=V((math.cos(a)*.8,math.sin(a)*.5+.5,-.35+R(-.2,.25))).normalized();l=R(.07,.14)
        F.append(tubev([c-d*.03,c+d*l*.5,c+d*l+V((0,.01,-.025))],[.034,.028,.001],6,3))
    mesh('mantle',*join(F),M['fur'],inkw=.5)
    # cloak flying back
    v=[];f=[];NX,NY=22,26
    for j in range(NY+1):
        t=j/NY
        for i in range(NX+1):
            u=i/NX*2-1;w=.24+.50*t;v.append(V(q(u*w+.05*math.sin(t*6)+.16*t,-.08+1.5*t+.05*math.cos(u*9+t*5-2*math.pi*PH)*t,1.50+.13*t*math.sin(t*5.2+u*1.3-2*math.pi*PH)-.28*t*t+.085*math.sin(u*8.5+t*2)*(.3+t)-(.12*(i%3==1)+.16*(i%4==2))*(j==NY)*-1)))
    for j in range(NY):
        for i in range(NX):a=j*(NX+1)+i;f.append((a,a+1,a+NX+2,a+NX+1))
    ck=mesh('cloak',v,f,M['cloak'],inkw=0);so=ck.modifiers.new('t','SOLIDIFY');so.thickness=.014;ck.modifiers.new('s','SUBSURF').render_levels=1;ink(ck)
    # torch
    sv=random.getstate();TD=V((-.12,-.12,1)).normalized();B=V(q(-.535,-.47,2.05));mesh('torch',*tubev([B-TD*.40,B,B+TD*.24],[.02,.024,.034],10,4),M['wood']);mesh('tw',*tubev([B+TD*.16,B+TD*.31],[.052,.06],12,3),M['wrap'])
    top=B+TD*.31
    for col,k,sc in(('#ff5a10',3.2,1.0),('#ffb020',5,.68),('#fff0a0',9,.38)):
        fl=[];random.seed(900+PK)
        for i in range(7):
            a=i*.9;r0=.045*sc;c=top+V((math.cos(a)*r0,math.sin(a)*r0-.03*(1-sc),0));h=R(.22,.42)*sc
            fl.append(tubev([c,c+V((R(-.03,.03),.05,h*.4)),c+V((R(-.05,.05)+.02,.15*sc,h*.75)),c+V((R(-.05,.05),.27*sc,h))],[.055*sc,.068*sc,.035*sc,.001],8,4))
        mesh('fl',*join(fl),emit('f'+col,col,k if not TOON else 1.15),inkw=0)
  if KING:top=XF@top
  XF=Matrix.Identity(4)
M['pop']=mat('pop',{'cinema':'#c9a227','anime':'#ffe14a','vinyl':'#ffe14a','comic':'#3dff9a','paint':'#d9a830'}[STY],.7,rim=.1)
M['jk2']=mat('jk2',{'cinema':'#a84a16','anime':'#ff8a1f','vinyl':'#ff8a2a','comic':'#ff7a10','paint':'#b85a24'}[STY],.7,rim=.1,bump=.4);M['jk3']=mat('jk3',{'cinema':'#2f5c38','anime':'#2fbf71','vinyl':'#35c47a','comic':'#12b86a','paint':'#4a6b3e'}[STY],.8,rim=.1,bump=.4)
M['hr2']=mat('hr2',{'cinema':'#8a2a5e','anime':'#ff5aa8','vinyl':'#ff6ab4','comic':'#ff3fd0','paint':'#a8486a'}[STY],.5,rim=.3);M['hr3']=mat('hr3','#b5561e',.6,rim=.3);M['jean']=mat('jean','#2d4470',.85,rim=.15,bump=.4)
HUM=[(True,'wind',M['hair'],M['hood'],M['pants'],(0,-.55,-.02),(1.1,1.1,1.1),0,5),(False,'pony',M['hr2'],M['jk2'],M['jean'],(1.02,.75,-.10),(.95,.95,.95),-10,21),(False,'beanie',M['hr3'],M['jk3'],M['pants'],(-1.02,1.05,-.12),(1.28,1.18,1.12),12,31)]
for n,h in enumerate(HUM):
    for PK in range(8):PH=PK/8;GRP='h%d'%n;human(*h)
T=lambda vf,MM:([MM@V(q) for q in vf[0]],vf[1])
# ---------- wolves ----------
def wolf(pos,yaw,sc,ph,dark,seed,tilt=0):
    random.seed(seed);D=Matrix.Translation(pos)@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')@Matrix.Scale(sc,4)
    P=[tubev([(0,.78,.84),(0,.35,.83),(0,-.12,.84),(0,-.45,.92),(0,-.72,1.10),(0,-.95,1.25)],[.14,.185,.235,.245,.20,.15],18,6),ball((0,-.99,1.27),(.155,.19,.15),16),tubev([(0,-1.06,1.265),(0,-1.25,1.225),(0,-1.44,1.195)],[.115,.078,.055],14,5,.85),tubev([(0,-1.04,1.17),(0,-1.2,1.085),(0,-1.35,1.03)],[.08,.055,.034],12,4,.7)]
    for s in(-1,1):P.append(tubev([(s*.095,-.94,1.35),(s*.125,-.915,1.46),(s*.135,-.89,1.57)],[.066,.045,.002],8,4,.5))
    lg=[]
    for sd,o in((1,0),(-1,.13)):
        a=2*math.pi*(PH+o);r=max(0,-math.sin(a));th=6+52*math.cos(a);lg.append(chain((sd*.14,-.42,.8),(.38,.27,.14),(th,th-12-80*r,th-20-95*r),(0,0,0)))
    for sd,o in((1,.45),(-1,.58)):
        a=2*math.pi*(PH+o);r=max(0,-math.sin(a));th=24+44*math.cos(a);lg.append(chain((sd*.13,.7,.82),(.33,.30,.27),(th,th-58-35*r,th-12-25*r),(0,0,0)))
    for k,l in enumerate(lg):
        P.append(tubev(l,[.13,.085,.052,.046] if k<2 else [.16,.10,.05,.046],12,5));e=V(l[-1]);P.append(ball(e+V((0,-.045,-.02)),(.062,.095,.045),10))
    P.append(tubev([(0,.78,.90),(0,1.08,1.0),(0,1.42,1.02),(0,1.78,.90)],[.06,.105,.10,.004],12,5))
    for i in range(330):
        y=R(-.98,.9);t=(y+.98)/1.88;a=R(-1,1)*2.3;r=(.16 if y<-.7 else .235-.06*max(0,y));cz=1.24+(y+.95)*-.62 if y<-.45 else .86
        c=V((math.sin(a)*r,y,max(cz,.84)+math.cos(a)*r*.95));d=V((math.sin(a)*.5,.9,math.cos(a)*.42+R(-.2,.2))).normalized();l=R(.08,.17)*(1.35 if y<-.3 else .8)
        P.append(tubev([c-d*.05,c+d*l*.45,c+d*l],[.04,.03,.001],6,2))
    for s in(-1,1):
        for i in range(16):c=V((s*.13,R(-1.0,-.86),R(1.12,1.32)));d=V((s*.65,.6,R(-.6,.1))).normalized();l=R(.1,.19);P.append(tubev([c,c+d*l*.5,c+d*l],[.035,.028,.001],6,2))
    vf=join(P);mesh('wolf',*T(vf,D),M['wolfd' if dark else 'wolf'],inkw=.7)
    mesh('nose',*T(ball((0,-1.475,1.215),(.042,.035,.032),10),D),M['nose'],inkw=0);mesh('gum',*T(ball((0,-1.17,1.145),(.06,.17,.035),10,Matrix.Rotation(.33,3,'X')),D),M['gum'],inkw=0)
    te=[]
    for s in(-1,1):
        te.append(tubev([(s*.042,-1.40,1.17),(s*.042,-1.405,1.095)],[.014,.001],6,2));te.append(tubev([(s*.026,-1.325,1.05),(s*.026,-1.33,1.12)],[.012,.001],6,2))
        for k in range(4):te.append(tubev([(s*(.05+.008*k),-1.35+.055*k,1.17),(s*(.05+.008*k),-1.35+.055*k,1.13)],[.011,.001],6,2))
    mesh('teeth',*T(join(te),D),M['bone'],inkw=0)
    for s in(-1,1):
        e=ball((0,0,0),(.045,.014,.017),10,Euler((0,-s*.5,s*.62)).to_matrix());mesh('we',*T(([V(p)+V((s*.088,-1.145,1.318)) for p in e[0]],e[1]),D),EY,inkw=0)
for PK in range(8):PH=PK/8;GRP='W';wolf((0,0,0),0,1,0,0,1)
GRP='env';PK=0
WV=[((-1.85,.05,.02),13,1.14,0),((1.92,-.05,-.02),-15,1.18,1),((2.95,2.1,.05),-14,1.12,0),((-3.0,2.2,.05),14,1.12,1),((.45,3.9,.1),-4,1.05,0),((-.9,5.0,.1),3,1.05,0),((4.4,4.4,.1),-14,1.1,1),((-4.6,4.7,.1),14,1.1,0)]
# ---------- forest ----------
random.seed(11);v=[];f=[];N=90;NJ=170
for j in range(NJ+1):
    for i in range(N+1):x=(i/N-.5)*44;y=-48+j/NJ*86;v.append(V((x,y,(noise.noise(V((x*.35,y*.35,0)))*.32+noise.noise(V((x*1.4,y*1.4,3)))*.07)*(.3+.7*min(1,abs(x)/4.5))-.06+max(0,abs(x)-4)*.10)))
for j in range(NJ):
    for i in range(N):a=j*(N+1)+i;f.append((a,a+1,a+N+2,a+N+1))
mesh('ground',v,f,M['ground'],inkw=0)
def pine(x,y,h,seed):
    random.seed(seed);P=[tubev([(x,y,-.3),(x+R(-.1,.1),y,h*.9)],[h*.03,.02],8,4)];n=8
    for k in range(n):
        t=k/n;z=h*(.2+.78*t);r=h*.24*(1-t)**.85+.06;m=13;vv=[V((x,y,z+h*.17))]
        for i in range(m*2):a=math.pi*i/m+k*.7;rr=r*(1 if i%2==0 else .58)*R(.85,1.15);vv.append(V((x+math.cos(a)*rr,y+math.sin(a)*rr,z-(h*.05 if i%2==0 else 0))))
        vv.append(V((x,y,z+h*.03)));ff=[(0,1+i,1+(i+1)%(2*m)) for i in range(2*m)]+[(2*m+1,1+(i+1)%(2*m),1+i) for i in range(2*m)];P.append((vv,ff))
    mesh('pine',*join(P),M['tree'],smooth=False,inkw=.8)
for i,(x,y,h) in enumerate([(-4.6,2.2,7.5),(4.9,2.4,8),(-6.4,4.6,9),(6.8,5,9.5),(-3.9,7.6,8.5),(4.3,8.2,8.5),(-8.6,7.5,10),(9,8,10.5),(-6.2,11,9),(6.5,11.5,9),(-2.6,13,7.5),(2.9,13.5,7.6),(-10.5,13,11),(11,13.5,11),(-4.6,16,8),(5,16.5,8),(-3.2,-1.2,0),(-8,18,9),(8.4,18,9)]):
    if h:pine(x,y,h,40+i)
for i in range(26):
    x=R(-7,7);y=R(-2.6,9);s=R(.1,.42)
    if abs(x)<2.4 and y<4:s=R(.05,.1)
    b=ball((x,y,s*.2),(s*R(.9,1.5),s*R(.8,1.2),s*.75),7);b=([p+noise.noise(p*3.1/max(s,.2)*.35)*s*.7*V((1,1,.7)) for p in b[0]],b[1]);mesh('rock',*b,M['rock'],smooth=False,inkw=.8)
# foreground blades for depth
g=[]
for i in range(60):
    x=R(-3.4,3.4);y=R(-4.5,-3.1)
    if abs(x)<1.0:continue
    g.append(tubev([(x,y,-.1),(x+R(-.05,.05),y+.02,R(.15,.3)),(x+R(-.2,.2),y+.06,R(.3,.62))],[.018,.014,.001],5,3,.4))
mesh('grass',*join(g),M['tree'],inkw=.5)
# moon, sky, peaks
def disc(r,y,x,z,m):
    n=64;mesh('disc',[V((x,y,z))]+[V((x+math.cos(a)*r,y,z+math.sin(a)*r)) for a in[2*math.pi*i/n for i in range(n)]],[(0,1+i,1+(i+1)%n) for i in range(n)],m,inkw=0)
# big trunk used only for hidden cuts: it slides past the lens and covers the join
random.seed(77);v=[];f=[];n=40
for j in range(13):
    for i in range(n):a=2*math.pi*i/n;r=1+.10*(i%3==0)+.05*noise.noise(V((i*.9,j*.8,0)))+R(-.02,.02);v.append(V((math.cos(a)*r,math.sin(a)*r,-3+j*.5)))
for j in range(12):
    for i in range(n):a=j*n+i;b=j*n+(i+1)%n;f.append((a,b,b+n,a+n))
mesh('wipe',v,f,mat('bark','#24123c' if STY=='anime' else '#3a6272',.95,bump=.6),smooth=False,inkw=0)
disc(8.0,42,1.0,12.5,emit('moon',PAL['moon'],1.5 if not TOON else 1))
for y,hh,sd,k in((38,7,3,1),(33,4.8,9,.7)):
    random.seed(sd);v=[];f=[];n=46
    for i in range(n+1):x=-46+92*i/n;v+=[V((x,y,-3)),V((x,y,hh*(.45+.55*abs(noise.noise(V((x*.13,sd,0)))*2.2))+R(-.4,.4)+abs(x)*.07))]
    for i in range(n):a=2*i;f.append((a,a+2,a+3,a+1))
    m=emit('pk%d'%y,PAL['far'],.75*k);mesh('peak',v,f,m,smooth=False,inkw=0)
sk=bpy.data.materials.new('sky');n,o=nt(sk);tc=n.nodes.new('ShaderNodeTexCoord');sx=n.nodes.new('ShaderNodeSeparateXYZ');rp=n.nodes.new('ShaderNodeValToRGB');e=n.nodes.new('ShaderNodeEmission');rp.color_ramp.elements[0].color=h2(PAL['sky1']);rp.color_ramp.elements[1].color=h2(PAL['sky0']);rp.color_ramp.elements[0].position=.06;rp.color_ramp.elements[1].position=.42
n.links.new(tc.outputs['Generated'],sx.inputs[0]);n.links.new(sx.outputs[2],rp.inputs[0]);n.links.new(rp.outputs[0],e.inputs[0]);n.links.new(e.outputs[0],o.inputs[0]);mesh('sky',[V((-90,48,-4)),V((90,48,-4)),V((90,48,70)),V((-90,48,70))],[(0,1,2,3)],sk,inkw=0)
# embers
random.seed(3);P=[]
for i in range(90):c=V((R(-2.6,2.2),R(-2.5,2),R(.4,3.4)));s=R(.004,.014);P.append(tubev([c,c+V((R(.0,.03),.05,.02))],[s,s*.3],5,2))
mesh('emb',*join(P),emit('emb','#ff9a30',7 if not TOON else 1.2),inkw=0)
# ---------- light + camera ----------
def light(t,loc,tgt,c,e,size=1):
    d=bpy.data.lights.new('l',t);d.color=h2(c)[:3];d.energy=e;o=bpy.data.objects.new('l',d);COL.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler()
    if t=='SUN':d.angle=.01 if TOON else .05
    elif t=='AREA':d.size=size
    else:d.shadow_soft_size=size
light('SUN',(5,-6,7.5) if STY!='cinema' else (4,7,7),(0,0,1),*PAL['key']);light('AREA',(-4.5,4.5,4.2),(0,0,1.5),*PAL['rim'],3);light('AREA',(5,4.5,3.6),(0,0,1.3),PAL['rim'][0],PAL['rim'][1]*.8,3);light('POINT',top+V((0,-.2,.2)),(0,0,0),*PAL['warm'],.08)
if not TOON:light('AREA',(1.5,-6.5,3.4),(0,0,1.4),'#9fc4ff' if STY=='cinema' else '#fff0e0',{'cinema':110,'vinyl':330,'paint':170}[STY],4)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=h2(PAL['sky1']);bg.inputs[1].default_value={'cinema':.10,'vinyl':.55,'paint':.28}.get(STY,.25)
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);COL.objects.link(cam);S.camera=cam;cam.location=(.24,-4.95,.55);cd.lens=25;cam.rotation_euler=((V((-.06,0,1.80))-cam.location).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(math.radians(-5),3,'Z')).to_euler()
if STY in('cinema','vinyl','paint'):cd.dof.use_dof=True;cd.dof.focus_distance=3.95;cd.dof.aperture_fstop={'cinema':1.6,'vinyl':1.1,'paint':2.8}[STY]
mix=lambda a,b,t:V(a)+(V(b)-V(a))*t
ease=lambda t:1-(1-t)**3
sm=lambda t:t*t*(3-2*t)
SH={'anime':[24,16],'cinema':[16,18]}[STY]
def cam_at(f):
    if STY=='anime':
        if f<24:
            t=f/23;u=ease(min(1,t*1.5));p=mix((.10,-2.05,2.30),(.55,-5.3,.42),u);return p,mix((0,-1,2.36),(-.05,0,1.80),u),mix((30,0,0),(25,0,0),u).x,-9*(1-u)-4
        t=(f-24)/15;return mix((4.9,-3.0,1.25),(3.9,-4.1,1.05),t),mix((.2,-.5,1.55),(-.1,-.6,1.65),t),24,7-4*t
    if f<16:
        t=f/15;u=sm(t);return mix((-1.15,-4.5,.38),(-.35,-3.5,.8),u),mix((-.15,-.5,1.55),(-.05,-.7,1.95),u),24,-9+10*u
    t=(f-16)/17;u=sm(t);return mix((.55,-3.3,1.55),(.16,-2.0,2.12),u),mix((-.1,-.9,2.35),(0,-1.0,2.42),u),mix((28,0,0),(38,0,0),u).x,-7+5*u
SH={'anime':[24,16],'cinema':[16,18]}[STY]

import numpy as np,json
BUF=bytearray();GEO=[];GI={}
def put(a):
    i=len(BUF);BUF.extend(a.astype('<f4' if a.dtype.kind=='f' else '<u4').tobytes());return [i,int(a.size)]
for o,g,n,k in OBS:
    d=o.data;d.calc_loop_triangles();c=len(d.vertices);P=np.empty(c*3,'f4');d.vertices.foreach_get('co',P);NV=np.empty(c*3,'f4');d.vertex_normals.foreach_get('vector',NV);t=np.empty(len(d.loop_triangles)*3,'i4');d.loop_triangles.foreach_get('vertices',t)
    q=dict(tris=len(t)//3,y=float(P.reshape(-1,3)[:,1].mean()),x=float(P.reshape(-1,3)[:,0].mean()))
    if not d.polygons[0].use_smooth:
        P=P.reshape(-1,3)[t];H=NV.reshape(-1,3)[t];w=P.reshape(-1,3,3);fn=np.cross(w[:,1]-w[:,0],w[:,2]-w[:,0]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-9;q.update(p=put(P.ravel()),n=put(np.repeat(fn,3,0).ravel().astype('f4')),h=put(H.ravel()))
    else:q.update(p=put(P),n=put(NV),i=put(t.astype('u4')))
    mk=[m for m in o.modifiers if m.name=='ink'];q['ink']=mk[0].thickness if mk else 0;q['m']=d.materials[0].name.split('.')[0];q['two']=n=='cloak';GI[o.name]=len(GEO);GEO.append(q)
I4=Matrix.Identity(4);FR=[];DUR=8
fl=lambda m:[round(x,5) for r in m.transposed() for x in r]
for f in range(sum(SH)):
    T=f/12;L=[];SIDE=STY=='anime' and f>=24
    for o,g,n,k in OBS:
        gi=GI[o.name];q=GEO[gi]
        if n in('sky','wipe'):continue
        if g[0]=='h':
            hn=int(g[1]);off=(0,3,6)[hn];pk=(f+off)%8
            if n in MOVE and not(n=='h1' and hn==0) and k!=pk:continue
            ph=pk/8;b=.11*math.cos(2*math.pi*ph)**2-.03;c=V(HUM[hn][5])+V((0,0,1.3));L.append([gi,q['m'],fl(Matrix.Translation(c+V((0,0,b)))@Matrix.Rotation(.045*math.sin(2*math.pi*ph),4,'Y')@Matrix.Rotation(.07+.03*math.cos(4*math.pi*ph),4,'X')@Matrix.Translation(-c))])
        elif g=='W':
            for w,(p,yw,sc,dk) in enumerate(WV):
                pk=(f+w*3)%8
                if k!=pk:continue
                a=2*math.pi*pk/8;D=Matrix.Translation(V(p)+V((0,1.9 if SIDE and w==1 else 0,0))+V((0,.10*math.sin(a),.03+.09*max(0,math.cos(a+.5)))))@Matrix.Rotation(math.radians(yw),4,'Z')@Matrix.Translation((0,0,.8))@Matrix.Rotation(.10*math.sin(a+.6),4,'X')@Matrix.Translation((0,0,-.8))@Matrix.Scale(sc,4)
                L.append([gi,'wolfd' if dk and q['m']=='wolf' else q['m'],fl(D)])
        elif n in('pine','rock'):
            if SIDE and n=='pine' and 1.5<q['x']<8:continue
            LL=29;y=((q['y']+9.5+T*8.5)%LL)-9.5;L.append([gi,q['m'],fl(Matrix.Translation((0,y-q['y'],-max(0,y-15.5)*(2.4 if n=='pine' else .2))))])
        elif n=='grass':
            for z in range(3):y=((z*9+T*8.5)%27)-5;L.append([gi,q['m'],fl(Matrix.Translation((0,y,0)))])
        elif n=='ground':L.append([gi,q['m'],fl(Matrix.Translation((0,T*8.5,0)))])
        elif n=='emb':
            for z in(0,1):L.append([gi,q['m'],fl(Matrix.Translation((.2*math.sin(T*2),((T*3.2+z*4.5)%9)-4.5,.15*math.sin(T*3)))) ])
        else:L.append([gi,q['m'],fl(I4)])
    p,t,ln,ro=cam_at(f);sh=V((noise.noise(V((T*6,0,1))),noise.noise(V((T*6,5,1))),noise.noise(V((T*6,9,1)))))*.07
    c=p+sh;cm=Matrix.Translation(c)@((t+sh*.5-c).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(math.radians(ro),3,'Z')).to_4x4()
    half=18/ln
    # hidden cut 1: a black wolf runs right across the lens at the end of day shot 1 and the start of day shot 2
    if STY=='anime' and 20<=f<28:
        u=(f-23.5)/4;dp=.95
        for o,g,n,k in OBS:
            if g=='W' and k==f%8:q=GEO[GI[o.name]];L.append([GI[o.name],'wolfd' if q['m']=='wolf' else q['m'],fl(cm@Matrix.Translation((u*3.9,-1.72,-dp-.42))@Matrix.Rotation(math.radians(90),4,'Y')@Matrix.Rotation(math.radians(-90),4,'X')@Matrix.Scale(2.05,4))])
    # hidden cut 2: a tree trunk passes the lens, day on one side, night on the other
    w=(f-39.5) if STY=='anime' else (f+.5)
    if (STY=='anime' and f>=35) or (STY=='cinema' and f<5):
        for o,g,n,k in OBS:
            if n=='wipe':rd=half*1.75;L.append([GI[o.name],'bark',fl(cm@Matrix.Translation((w/4.2*half*3.3,0,-1.0-rd*.55))@Matrix.Rotation(math.radians(-86),4,'X')@Matrix.Rotation(w*.10,4,'Z')@Matrix.Scale(rd,4))])
    FR.append(dict(cam=fl(cm),lens=ln,focus=(t-p).length,o=L))
open(OUT+'/%s.bin'%STY,'wb').write(BUF)
json.dump(dict(sty=STY,pal=PAL,mats=MATS,geo=GEO,frames=FR,top=list(top)),open(OUT+'/%s.json'%STY,'w'))
print('tris a frame',sum(GEO[x[0]]['tris'] for x in FR[0]['o']),'things',len(FR[0]['o']))
