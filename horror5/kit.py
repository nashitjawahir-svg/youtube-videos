"""Scene kit for the realistic horror videos. Run with /opt/b3d/v/bin/python."""
import bpy,json,os,math,random,urllib.request,sys,time
from mathutils import Vector,Matrix,Euler
import numpy as np
A='/opt/b3d/a';H='/opt/b3d/h';T=H+'/mh/makehuman/data/targets/macrodetails/'
def get(u,p):
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p),exist_ok=True)
        for k in range(4):
            try:
                open(p+'.t','wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'assets-client/1.0'}),timeout=90).read());os.rename(p+'.t',p);break
            except Exception as e:
                if k==3:raise
                time.sleep(2)
    return p
def info(n):return json.load(open(get(f'https://api.polyhaven.com/files/{n}',f'{A}/i/{n}.json')))
def reset(res=(1920,1080),spp=64):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try:bpy.ops.preferences.addon_enable(module='io_scene_gltf2')
    except Exception as e:print(e)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=spp;s.cycles.use_denoising=True;s.cycles.adaptive_threshold=.05
    s.cycles.max_bounces=6;s.cycles.sample_clamp_indirect=4;s.render.resolution_x,s.render.resolution_y=res;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.use_persistent_data=True
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1);return s
def world(col,k):
    b=bpy.context.scene.world.node_tree.nodes['Background'];b.inputs[0].default_value=(*col,1);b.inputs[1].default_value=k
def hdri(n,k=1,rot=0,res='2k'):
    p=get(info(n)['hdri'][res]['hdr']['url'],f'{A}/h/{n}_{res}.hdr');t=bpy.context.scene.world.node_tree;e=t.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(p);m=t.nodes.new('ShaderNodeMapping');c=t.nodes.new('ShaderNodeTexCoord');m.inputs[2].default_value[2]=rot
    t.links.new(c.outputs[0],m.inputs[0]);t.links.new(m.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],t.nodes['Background'].inputs[0]);t.nodes['Background'].inputs[1].default_value=k
def model(n,loc=(0,0,0),rot=0,s=1,res='1k',e=None):
    g=info(n)['gltf'];g=g.get(res,g[min(g)])['gltf'];d=f'{A}/m/{n}';p=get(g['url'],f'{d}/{n}.gltf')
    for k,v in g['include'].items():get(v['url'],f'{d}/{k}')
    old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=p);new=[o for o in bpy.data.objects if o not in old]
    r=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(r)
    for o in new:
        if o.parent is None:o.parent=r
    r.location=loc;r.rotation_euler=e or (0,0,rot);r.scale=(s,)*3;return r
def tex(n,scale=1,tint=None,rough=None,bump=1,res='2k'):
    """Poly Haven texture, box-projected in world metres."""
    if n+str(scale)+str(tint) in bpy.data.materials:return bpy.data.materials[n+str(scale)+str(tint)]
    f=info(n);m=bpy.data.materials.new(n+str(scale)+str(tint));m.use_nodes=True;t=m.node_tree;N=t.nodes;b=N['Principled BSDF'];c=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');mp.inputs[3].default_value=(1/scale,)*3;t.links.new(c.outputs['Position'],mp.inputs[0])
    def im(key,nc):
        k=next((k for k in key if k in f),None)
        if not k:return None
        u=f[k][res]['jpg']['url'];x=N.new('ShaderNodeTexImage');x.image=bpy.data.images.load(get(u,f'{A}/t/{os.path.basename(u)}'),check_existing=True);x.projection='BOX';x.projection_blend=.2
        if nc:x.image.colorspace_settings.name='Non-Color'
        t.links.new(mp.outputs[0],x.inputs[0]);return x
    d=im(('Diffuse','diff','Color'),0);o=d.outputs[0]
    if tint:
        mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;t.links.new(o,mx.inputs[6]);mx.inputs[7].default_value=(*tint,1);o=mx.outputs[2]
    t.links.new(o,b.inputs['Base Color']);r=im(('Rough','rough','arm'),1)
    if rough is not None:b.inputs['Roughness'].default_value=rough
    elif r:t.links.new(r.outputs[0],b.inputs['Roughness'])
    h=im(('Displacement','disp'),1)
    if h:
        bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.6*bump;bp.inputs['Distance'].default_value=.02;t.links.new(h.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal'])
    return m
def mat(col,rough=.6,metal=0,emit=0,sss=0,bump=0,bs=40,alpha=1,trans=0):
    m=bpy.data.materials.new('m');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Alpha'].default_value=alpha;b.inputs['Transmission Weight'].default_value=trans
    if emit:b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=emit
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.012,.005,.003)
    if bump:
        n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=bs;n.inputs['Detail'].default_value=6;p=t.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=bump;p.inputs['Distance'].default_value=.01;t.links.new(n.outputs[0],p.inputs['Height']);t.links.new(p.outputs[0],b.inputs['Normal'])
    return m
def box(a,b,m):
    """Box between two corners."""
    a,b=Vector(a),Vector(b);bpy.ops.mesh.primitive_cube_add(size=1,location=(a+b)/2);o=bpy.context.object;o.scale=[max(1e-3,abs(x)) for x in b-a];o.data.materials.append(m);return o
def room(x0,x1,y0,y1,h,wall,floor,ceil=None,skip=''):
    """Skip any of N(y1) S(y0) E(x1) W(x0) C F."""
    t=.1;P=dict(N=((x0,y1,0),(x1,y1+t,h)),S=((x0,y0-t,0),(x1,y0,h)),E=((x1,y0,0),(x1+t,y1,h)),W=((x0-t,y0,0),(x0,y1,h)),C=((x0,y0,h),(x1,y1,h+t)),F=((x0,y0,-t),(x1,y1,0)))
    return {k:box(*v,dict(C=ceil or wall,F=floor).get(k,wall)) for k,v in P.items() if k not in skip}
def aim(o,to):o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
def light(kind,loc,e,col=(1,1,1),to=None,size=.3,ang=60,blend=.5,sy=None):
    d=bpy.data.lights.new('l',kind);o=bpy.data.objects.new('l',d);bpy.context.collection.objects.link(o);o.location=loc;d.energy=e;d.color=col
    if kind=='AREA':
        d.size=size
        if sy:d.shape='RECTANGLE';d.size_y=sy
    elif kind=='SPOT':d.spot_size=math.radians(ang);d.spot_blend=blend;d.shadow_soft_size=size*.1
    elif kind=='POINT':d.shadow_soft_size=size
    if to:aim(o,to)
    return o
def cam(loc,to,mm=28,f=None,focus=None,roll=0):
    d=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',d);bpy.context.collection.objects.link(o);o.location=loc;aim(o,to);o.rotation_euler.rotate_axis('Z',math.radians(roll));d.lens=mm
    if f:d.dof.use_dof=True;d.dof.aperture_fstop=f;d.dof.focus_distance=focus or (Vector(to)-Vector(loc)).length
    bpy.context.scene.camera=o;return o
def fog(size,dens,col=(1,1,1),loc=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.scale=size;m=bpy.data.materials.new('fog');m.use_nodes=True;t=m.node_tree;t.nodes.remove(t.nodes['Principled BSDF']);v=t.nodes.new('ShaderNodeVolumeScatter');v.inputs[0].default_value=(*col,1);v.inputs['Density'].default_value=dens;v.inputs['Anisotropy'].default_value=.3;t.links.new(v.outputs[0],t.nodes['Material Output'].inputs['Volume']);o.data.materials.append(m);return o
_B=None
def _base():
    global _B
    if _B:return _B
    V=[];F=[];g=''
    for l in open(H+'/base.obj'):
        if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
        elif l[:2]=='g ':g=l.split()[1]
        elif l[:2]=='f ':F.append((g,[int(x.split('/')[0])-1 for x in l.split()[1:]]))
    _B=(np.array(V),F,json.load(open(H+'/default.mhskel')),json.load(open(H+'/default_weights.mhw'))['weights']);return _B
def _target(V,n,k=1):
    for l in open(T+n+'.target'):
        q=l.split()
        if len(q)==4 and q[0][0]!='#':V[int(q[0])]+=k*np.array([float(x) for x in q[1:]])
def human(age='young',sex='male',pose={},loc=(0,0,0),rot=0,height=None,skin=None,top=None,legs=None,hair=None,skirt=None,body='averagemuscle-averageweight',stretch={},puff=1,bald=False,tweak=None,eyes=(.9,.9,.88),iris=(.03,.017,.01),face=None,lids=1):
    """Posed person. pose: {bone:(x,y,z) degrees, applied about the world axes of the unrotated body}. stretch: {bone: length factor}. Faces -Y, feet on z=0. Materials None = leave that part out."""
    V,F,sk,W=_base();V=V.copy();face=dict(face or {});_target(V,f'caucasian-{sex}-{age}');_target(V,f'universal-{sex}-{age}-{body}')
    J={k:V[v].mean(0) for k,v in sk['joints'].items()};cv=lambda p:np.stack([p[...,0],-p[...,2],p[...,1]],-1)
    if face.get('smile') or face.get('gape'):  # sculpt the mouth before posing (V: x right, y up, z front; decimetres)
        hd=J['head____tail'];lips=[i for g,f in F if g=='body' for i in f];lips=np.unique(lips);tg=J['tongue00____head'] if 'tongue00____head' in J else hd
        my=J['oris05____tail'][1] if 'oris05____tail' in J else tg[1];P=V[lips];fr=P[:,2]>tg[2]-.1
        for sx in(-1,1):
            c=np.array([sx*.24,my+.02,P[fr&(abs(P[:,1]-my)<.1)][:,2].max()-.12]);w=np.exp(-((V-c)**2).sum(1)/(2*.13**2));sm=face.get('smile',0);V+=w[:,None]*np.array([sx*.10,.11,-.05])*sm
    bones=sk['bones'];M={};order=[]
    def add(b):
        if b in order:return
        if bones[b]['parent']:add(bones[b]['parent'])
        order.append(b)
    for b in bones:add(b)
    for b in order:
        h=Vector(cv(J[bones[b]['head']]));t=Vector(cv(J[bones[b]['tail']]));par=M.get(bones[b]['parent'],Matrix());r=Matrix()
        if b in pose:r=Euler([math.radians(x) for x in pose[b]]).to_matrix().to_4x4()
        if b in stretch:
            d=(t-h).normalized();r=r@Matrix.Scale(stretch[b],4,d)
        M[b]=par@Matrix.Translation(h)@r@Matrix.Translation(-h)
    X=cv(V);X4=np.c_[X,np.ones(len(X))];Y=np.zeros((len(X),3));S=np.zeros(len(X))
    for b,l in W.items():
        if b not in M or not l:continue
        i=np.array([q[0] for q in l]);w=np.array([q[1] for q in l]);Y[i]+=(X4[i]@np.array(M[b]).T)[:,:3]*w[:,None];S[i]+=w
    ok=S>1e-4;Y[ok]/=S[ok,None];Y[~ok]=X[~ok]
    bi=np.unique(np.concatenate([f for g,f in F if g=='body']));z0=Y[bi,2].min();tall=np.ptp(X[bi,2]);k=(height or tall*.1)/tall
    Y=(Y-[0,0,z0])*k;R=bpy.data.objects.new('human',None);bpy.context.collection.objects.link(R);R.location=loc;R.rotation_euler=(0,0,rot);R['k']=k
    def part(name,test,m,off=0,sub=1,noise=0,thick=0,ns=.25):
        fs=[f for g,f in F if g==name and (test is None or all(test(X[i]*.1*k*10/ (k*10) ) for i in f))]
        if not fs or m is None:return
        ids=sorted({i for f in fs for i in f});mp={v:i for i,v in enumerate(ids)};me=bpy.data.meshes.new(name);P=Y[ids]
        me.from_pydata([tuple(p) for p in P],[],[[mp[i] for i in f] for f in fs]);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);o.parent=R;me.materials.append(m)
        for p in me.polygons:p.use_smooth=True
        if name=='helper-tights' or name=='helper-skirt':q=o.modifiers.new('sm','SMOOTH');q.factor=.5;q.iterations=14 if name=='helper-tights' else 6
        if off:
            d=o.modifiers.new('o','DISPLACE');d.mid_level=0;d.strength=off
        if sub:
            q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
        if noise:
            tx=bpy.data.textures.new('n','CLOUDS');tx.noise_scale=ns;tx.noise_depth=3;d=o.modifiers.new('n','DISPLACE');d.texture=tx;d.strength=noise;d.mid_level=.5;d.texture_coords='LOCAL'
        if thick:
            q=o.modifiers.new('t','SOLIDIFY');q.thickness=thick
        if tweak:tweak(name,o)
        return o
    neckz=J['head____head'][1]*.1-.045 if 'head____head' in J else 9
    hips=J['upperleg01.L____head'][1]*.1+.03
    R['parts']=0;out=dict(root=R)
    out['body']=part('body',None,skin,sub=2)
    if top:out['top']=part('helper-tights',lambda x:hips-.12<x[2]<neckz,top,off=.034*puff,sub=2,noise=.035*puff,thick=.004)
    if legs:out['legs']=part('helper-tights',lambda x:x[2]<=hips+.06,legs,off=.028*puff,sub=2,noise=.03*puff,thick=.004)
    if skirt:out['skirt']=part('helper-skirt',None,skirt,off=.01,sub=2,noise=.03,thick=.004)
    if isinstance(hair,tuple):out['hair']=strands(R,Y,[f for g,f in F if g=='body'],M,J,cv,z0,k,*hair)
    elif hair:out['hair']=part('helper-hair',None,hair,off=.004,sub=2,noise=.02,ns=.05)
    if hair and isinstance(hair,tuple):pass
    ew=mat(eyes,.08)
    hr=np.array(M['head'])[:3,:3];fw=Vector(hr@np.array([0,-1,-.07])).normalized();im=mat(iris or (0,0,0),.05)
    for e in('helper-l-eye','helper-r-eye'):
        eo=part(e,None,ew,sub=2)
        if iris and eo:
            q=np.array([v.co for v in eo.data.vertices]);c=(q.max(0)+q.min(0))/2;rr=np.ptp(q,axis=0).min()/2;bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=rr*.45);b=bpy.context.object;b.parent=R;b.location=Vector(c)+fw*(float(((q-c)@np.array(fw)).max())-rr*.36);b.data.materials.append(im);[setattr(p,'use_smooth',True) for p in b.data.polygons]
    for e in('helper-upper-teeth','helper-lower-teeth'):part(e,None,mat((.62,.56,.42),.3),sub=1)
    if 'jaw' not in pose:part('helper-tongue',None,mat((.25,.07,.07),.35),sub=1)
    def at(j):return R.matrix_basis@Vector((cv(J[j])*1.0))*1
    out['head']=Matrix.Translation(loc)@Matrix.Rotation(rot,4,'Z')@Vector(((np.array(M['head'])@np.r_[cv(J[bones['head']['tail']])*.5+cv(J[bones['head']['head']])*.5,1])[:3]-[0,0,z0])*k);return out
STAND={'upperarm01.L':(0,38,0),'upperarm01.R':(0,-38,0)}
def skin(tone=(.55,.33,.24),pale=0,wet=0):
    t=np.array(tone)*(1-pale)+np.array((.55,.56,.52))*pale;return mat(tuple(t),.42-.22*wet,sss=.12,bump=.1+.2*(pale>.7),bs=220)
def paint(col):return mat(col,.75,bump=.12,bs=90)
def cloth(col,rough=.9):return mat(col,rough,bump=.35,bs=160)
def shot(path,depth=False):
    s=bpy.context.scene;s.render.image_settings.file_format='PNG';s.render.filepath=path;s.render.use_compositing=False;t=time.time();bpy.ops.render.render(write_still=True);print('shot',os.path.basename(path),round(time.time()-t,1),flush=True)

def dup(r,loc,rot=None,s=None):
    """Linked copy of a model or person root."""
    m={}
    def go(o,p):
        n=o.copy();bpy.context.collection.objects.link(n);m[o]=n
        if p:n.parent=p;n.matrix_parent_inverse=o.matrix_parent_inverse.copy()
        for c in o.children:go(c,n)
        return n
    n=go(r,None);n.location=loc
    if rot is not None:n.rotation_euler=(0,0,rot)
    if s:n.scale=(s,)*3
    return n
def surf(P,m,name='s',sub=1,thick=0):
    """Smooth grid surface from an array (rows, cols, 3)."""
    a,b=P.shape[:2];me=bpy.data.meshes.new(name);me.from_pydata([tuple(p) for p in P.reshape(-1,3)],[],[(i*b+j,i*b+j+1,(i+1)*b+j+1,(i+1)*b+j) for i in range(a-1) for j in range(b-1)]);o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    if sub:q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
    if thick:q=o.modifiers.new('t','SOLIDIFY');q.thickness=thick
    return o
def folds(x,y,seed=0,n=7):
    g=np.random.default_rng(seed);o=0*x
    for i in range(n):
        a=g.uniform(0,6.28);f=g.uniform(9,30);o=o+np.abs(np.sin((x*np.cos(a)+y*np.sin(a))*f/2+g.uniform(0,6)+1.5*np.sin(x*3+y*4+i)))**.6/f
    return o-o.mean()
def lying(x,y,z,m,seed=0,body=1,rot=0,breath=0,w=.95,l=2.05,head=1):
    """Sheet over a bed (head at +y). body=0: flat."""
    U,Vv=np.meshgrid(np.linspace(-.72,.72,90),np.linspace(-l/2,l/2,120));H=np.zeros_like(U);b=lambda cx,cy,sx,sy,h:h*np.exp(-np.abs((U-cx)/sx)**2.6-np.abs((Vv-cy)/sy)**2.6)
    if body:
        for t in(b(0,.78*head,.11,.14,.23),b(0,.30,.23,.36,.21+breath),b(0,-.1,.20,.25,.17),b(-.09,-.5,.09,.45,.13),b(.09,-.5,.09,.45,.13),b(-.09,-.88,.06,.08,.24),b(.09,-.88,.06,.08,.24),b(.27,.15,.06,.35,.12),b(-.27,.15,.06,.35,.12)):H=np.maximum(H,t)
        from scipy.ndimage import gaussian_filter as gf
        H=np.maximum(gf(H,3.2),H*.55)
    over=np.maximum(0,np.abs(U)-w/2);X=np.sign(U)*np.minimum(np.abs(U),w/2+over*.12);F=folds(U,Vv,seed)*(.55+.5*(H>.03));Z=H+F*.55-over*1.25+over*.2*np.sin(Vv*17+seed)
    P=np.stack([X+.02*np.sin(Vv*23+seed)*(over>0),Vv,Z],-1);o=surf(P,m,'sheet');o.location=(x,y,z);o.rotation_euler=(0,0,rot);return o
def seated(x,y,z,m,seed=0,rot=0,h=.82,lean=0,turn=0):
    """Someone sitting up under a sheet. Faces -Y."""
    a=np.linspace(0,2*np.pi,160);r=np.linspace(0,1,120)**1.5;A,Rr=np.meshgrid(a,r);g=np.random.default_rng(seed)
    hh=h-.0*Rr;prof=np.interp(Rr,[0,.05,.12,.2,.27,.32,.42,.6,.8,1],[0,.055,.09,.10,.092,.12,.245,.27,.31,.40]);dep=np.interp(Rr,[0,.05,.12,.2,.27,.32,.42,.6,.8,1],[0,.06,.10,.115,.10,.09,.13,.2,.36,.5]);Z=np.interp(Rr,[0,.05,.12,.2,.27,.32,.42,.6,.8,1],[1,.985,.94,.86,.78,.73,.66,.42,.18,0])*h
    amp=np.clip((Rr-.25)*1.3,0,1)*.15;fo=amp*(.55*np.sin(A*9+3*Rr+g.uniform(0,6))+.3*np.sin(A*17+5*Rr+g.uniform(0,6))+.3*np.sin(A*5+g.uniform(0,6)))
    X=prof*(1+fo)*np.sin(A);Y=-dep*(1+fo)*np.cos(A)*np.where(np.cos(A)>0,1.25,.8)
    B=(A+np.pi)%(2*np.pi)-np.pi;G=lambda a,w,z,q:np.exp(-((B-a)/w)**2-((Z/h-z)/q)**2);Y-=.042*G(0,.17,.865,.03)-.034*(G(.42,.2,.897,.022)+G(-.42,.2,.897,.022))-.055*G(0,.3,.795,.03) # nose, eyes, open mouth
    up=np.clip(Z/h-.3,0,1);Y-=lean*up*.3
    o=surf(np.stack([X,Y,Z],-1),m,'seat');o.location=(x,y,z);o.rotation_euler=(0,0,rot);return o

def strands(R,Y,faces,M,J,cv,z0,k,style,col,n=5200,seed=3):
    """Real hair: thousands of thin curves that fall over the head and shoulders. style: short, long, wet."""
    from mathutils.bvhtree import BVHTree
    g=np.random.default_rng(seed);tr=BVHTree.FromPolygons([tuple(p) for p in Y],[tuple(f) for f in faces]);X=lambda q:(np.array(M['head'])@np.r_[q,1])[:3]
    a=cv(J['head____head']);b=cv(J['head____tail']);c=(X(a*.35+b*.65)-[0,0,z0])*k;Rm=np.array(M['head'])[:3,:3];Rm=Rm/np.linalg.norm(Rm,axis=0);S=.16*(np.linalg.norm(b-a)*k/.2)
    long=style!='short';L=(.085 if not long else .52)*(S/.16);N=7 if not long else 15;cu=bpy.data.curves.new('hair','CURVE');cu.dimensions='3D';cu.bevel_depth=.00055 if not long else .0007;cu.bevel_resolution=0;part0=g.uniform(-.1,.1)
    n=n if long else 9500;cl=g.normal(size=(260,3));made=0;tries=0
    while made<n and tries<n*6:
        tries+=1;d=g.normal(size=3);d/=np.linalg.norm(d);el=np.degrees(np.arcsin(d[2]));fr=-d[1];lim=(22 if not long else 16)*max(0,fr)-34*max(0,-fr)-2
        if el<lim:continue
        w=Rm@d;h=tr.ray_cast(Vector(c+w*S*2.2),Vector(-w))
        if h[0] is None or (h[0]-Vector(c)).length>S*1.6:continue
        p=np.array(h[0]);nr=np.array(h[1]);nr=nr if nr@w>0 else -nr;q=cl[np.argmax(cl@d)];side=np.sign(d[0]-part0) or 1
        v=nr*(.16 if not long else .12)+Rm@(np.array([side*.5*(1 if long else .05),-.75 if not long else .25,-.12 if not long else -.35])+q*(.10 if long else .16));st=L*g.uniform(.75,1.08)/N;P=[p-nr*.002];lay=.004+.012*g.random()*(1.4 if not long else 1)
        for i in range(N):
            v=v/np.linalg.norm(v);v=v+np.array([0,0,-1])*(.55 if long else .24)+g.normal(size=3)*.03;v/=np.linalg.norm(v);p=p+v*st;e,nn,_,ds=tr.find_nearest(Vector(p))
            if e is not None:
                e=np.array(e);nn=np.array(nn);sd=(p-e)@nn
                if sd<lay:p=e+nn*lay;v=v-nn*min(0,v@nn)
            P.append(p)
        sp=cu.splines.new('POLY');sp.points.add(len(P)-1);made+=1
        for i,(pt,u) in enumerate(zip(sp.points,P)):pt.co=(*u,1);pt.radius=1-.75*(i/(len(P)-1))**2
    o=bpy.data.objects.new('hair',cu);bpy.context.collection.objects.link(o);o.parent=R;m=bpy.data.materials.new('hairm');m.use_nodes=True;bs=m.node_tree.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(*col,1);bs.inputs['Roughness'].default_value=.38 if style!='wet' else .2;bs.inputs['Specular IOR Level'].default_value=.6;cu.materials.append(m);return o
BLK=(.012,.009,.008);BRN=(.05,.025,.013)
SIT={'upperleg01.L':(-86,0,0),'upperleg01.R':(-86,0,0),'lowerleg01.L':(82,0,0),'lowerleg01.R':(82,0,0)}
def boy(loc=(0,0,0),rot=0,pose={},**k):
    a=dict(pose={**STAND,**pose},skin=skin((.56,.35,.26)),top=cloth((.035,.06,.13)),legs=cloth((.03,.035,.05)),hair=('short',BLK),height=1.74);a.update(k);return human(loc=loc,rot=rot,**a)
def man(loc=(0,0,0),rot=0,pose={},**k):
    c=cloth((.04,.035,.033));a=dict(pose={**STAND,'neck01':(7,0,6),'head':(5,0,5),**pose},skin=skin((.5,.33,.26),pale=.35),top=c,legs=cloth((.02,.02,.02)),skirt=c,hair=('short',(.03,.025,.022)),height=1.9);a.update(k);return human(loc=loc,rot=rot,**a)
def mum(loc=(0,0,0),rot=0,pose={},**k):
    a=dict(sex='female',pose={**STAND,**pose},skin=skin((.6,.39,.3)),top=cloth((.42,.13,.10)),legs=cloth((.05,.06,.1)),hair=('long',BRN),height=1.68,face=dict(smile=1.4));a.update(k);return human(loc=loc,rot=rot,**a)
def ellie(loc=(0,0,0),rot=0,pose={},**k):
    a=dict(sex='female',age='child',pose={**STAND,**pose},skin=skin((.62,.42,.33)),top=cloth((.55,.5,.5)),legs=cloth((.55,.5,.5)),skirt=cloth((.55,.5,.5)),hair=('long',BLK),height=1.3);a.update(k);return human(loc=loc,rot=rot,**a)
CRAWL=dict(pose={'root':(78,0,0),'upperleg01.L':(-95,0,-25),'upperleg01.R':(-95,0,25),'lowerleg01.L':(75,0,0),'lowerleg01.R':(75,0,0),'upperarm01.L':(-65,40,-20),'upperarm01.R':(-50,-40,10),'lowerarm01.L':(-15,0,0),'lowerarm01.R':(-10,0,0),'neck01':(-35,0,0),'head':(-35,0,35)},stretch={'upperarm01.L':1.5,'upperarm01.R':1.5,'lowerarm01.L':1.6,'lowerarm01.R':1.6,'neck02':1.5})
def thing(loc=(0,0,0),rot=0,**k):
    c=mat((.03,.028,.03),.6,bump=.4,bs=60);a=dict(sex='female',skin=skin(pale=.9,wet=.5),top=c,legs=c,skirt=None,hair=('wet',BLK),**CRAWL);a.update(k);return human(loc=loc,rot=rot,**a)
def hand(loc,e,sk,long=1,curl=0,s=1,sleeve=None,age='young',sex='male',flip=0):
    """One left hand and forearm, wrist at loc, fingers along local -Z."""
    V,F,skl,W=_base();B=skl['bones'];po={};st={}
    for f in range(1,6):
        for q in(1,2,3):
            b=f'finger{f}-{q}.L'
            if b in B:
                if f>1:po[b]=(0,curl,0)
                st[b]=long if f>1 else 1+(long-1)*.5
    h=human(age=age,sex=sex,pose=po,stretch=st,skin=sk,top=sleeve,height=1.75 if age=='young' else 1.3);R=h['root'];k=R['k'];J={a:V[v].mean(0) for a,v in skl['joints'].items()}
    b=h['body'];VV=np.array([v.co for v in b.data.vertices]);tip=VV[np.argmax(VV[:,0])];E0=None
    import bmesh
    cut=tip[0]-.62*(1 if age=='young' else .72)*1.0
    for o in list(R.children):
        if o.name.split('.')[0] not in('body','helper-tights'):bpy.data.objects.remove(o);continue
        bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.x<cut],context='VERTS');bm.to_mesh(o.data);bm.free()
    wr=Vector(tip)+(Vector((-.12,0,.16)));d=(Vector(tip)-wr).normalized();q=d.rotation_difference(Vector((0,0,-1))).to_matrix().to_4x4();R.matrix_world=Matrix.Translation(loc)@Euler(e).to_matrix().to_4x4()@Matrix.Diagonal((-s if flip else s,s,s,1))@q@Matrix.Translation(-wr);return h
Q=os.environ.get('Q','draft');OUT='/home/user/youtube-videos/horror5/img/'+('' if Q=='final' else 'draft/');os.makedirs(OUT,exist_ok=True);WANT=[w for w in sys.argv[1:] if w!='-']
RES,SPP=((1440,810),22) if Q=='final' else((480,270),8)
def want(*n):return [x for x in n if (not WANT or any(x.startswith(w) for w in WANT)) and not(Q=='final' and os.path.exists(OUT+x+'_d.png'))]
def start():return reset(RES,SPP)
def take(n):
    """Picture plus a depth map (brightness = 1/distance) for the moving camera."""
    if n not in want(n):return
    s=bpy.context.scene;shot(OUT+n+'.png');vl=bpy.context.view_layer;m=bpy.data.materials.get('DEP')
    if not m:
        m=bpy.data.materials.new('DEP');m.use_nodes=True;t=m.node_tree;t.nodes.clear();c=t.nodes.new('ShaderNodeCameraData');d=t.nodes.new('ShaderNodeMath');d.operation='DIVIDE';d.inputs[0].default_value=.3;e=t.nodes.new('ShaderNodeEmission');o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(c.outputs['View Z Depth'],d.inputs[1]);t.links.new(d.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],o.inputs[0])
    vl.material_override=m;k=(s.cycles.samples,s.cycles.use_denoising,s.view_settings.view_transform,s.view_settings.look,s.cycles.max_bounces);bg=s.world.node_tree.nodes['Background'];bk=bg.inputs[1].default_value;bg.inputs[1].default_value=0;vis=[o for o in bpy.data.objects if o.type=='LIGHT' and not o.hide_render]
    for o in vis:o.hide_render=True
    s.cycles.samples=4;s.cycles.use_denoising=False;s.cycles.max_bounces=0;s.view_settings.look='None';s.view_settings.view_transform='Raw';s.render.image_settings.color_mode='BW';s.render.image_settings.color_depth='16';p=OUT+n+'_d.png';s.render.filepath=p;bpy.ops.render.render(write_still=True)
    for o in vis:o.hide_render=False
    s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8';vl.material_override=None;s.cycles.samples,s.cycles.use_denoising,s.view_settings.view_transform,s.view_settings.look,s.cycles.max_bounces=k;bg.inputs[1].default_value=bk
def text(t,loc,size,m,rot=(math.pi/2,0,0),ext=.001):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.size=size;c.align_x='CENTER';c.align_y='CENTER';c.extrude=ext;o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;c.materials.append(m);return o
def hide(*o,on=False):
    for x in o:
        for y in ([x]+list(x.children_recursive) if hasattr(x,'children_recursive') else x):y.hide_render=not on
def show(*o):hide(*o,on=True)
