"""Our blocky cast in 3D (own models, no Roblox assets). cast.py -> out/cast.png. Q=final for full quality."""
import sys,os,math
sys.path.insert(0,'/home/user/youtube-videos/horror5');ARG=sys.argv[1:];sys.argv=['x','none']
from kit import *
D='/home/user/youtube-videos/blocky/'
def emp(p,loc=(0,0,0),rot=(0,0,0)):
    o=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(o);o.parent=p;o.location=loc;o.rotation_euler=[math.radians(a) for a in rot];return o
def B(p,c,s,m,r=.03,rot=(0,0,0)):
    """Rounded block: centre, size, in the parent's space."""
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(scale=True);b=o.modifiers.new('b','BEVEL');b.width=min(r,min(s)*.49);b.segments=5;bpy.ops.object.shade_smooth();o.data.materials.append(m)
    o.parent=p;o.location=c;o.rotation_euler=[math.radians(a) for a in rot];return o
def facemat(n,glow=0):
    m=bpy.data.materials.new('f');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(f'{D}faces/{n}.png');t.links.new(i.outputs[0],b.inputs['Base Color']);t.links.new(i.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.45
    if glow:t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=glow
    return m
SK=lambda c:mat(c,.55)
def man(loc,face,skin,top,legs,shoe,rot=0,s=1,stripe=None,arms=((0,0,0),(0,0,0)),leg=((0,0,0),(0,0,0)),head=(0,0,0),sleeve=.62,tall=1,glow=0,slim=1):
    """Blocky person facing -y. Joints at shoulders, hips and neck. Returns joints for posing."""
    R=emp(None,loc,(0,0,rot));R.scale=(s,)*3;sk=SK(skin);tm=cloth(top,.8);lm=cloth(legs,.8);sh=mat(shoe,.5);LH=.72*tall;TH=.74*(1+(tall-1)*.6);hw=.40*slim
    LJ=[]
    for i,x in enumerate((-.185*slim,.185*slim)):
        j=emp(R,(x,0,LH),leg[i]);LJ.append(j);B(j,(0,0,-LH/2+.05),(.335*slim,.34,LH-.1),lm);B(j,(0,-.03,-LH+.07),(.35*slim,.42,.15),sh,.05)
    T=emp(R,(0,0,LH))
    if stripe:
        sm=cloth(stripe,.8);n=7
        for k in range(n):B(T,(0,0,TH*(k+.5)/n),(2*hw-.012*(k%2),.40-.012*(k%2),TH/n+(.0 if k%2 else .012)),sm if k%2 else tm,.02 if 0<k<n-1 else .05)
    else:B(T,(0,0,TH/2),(2*hw,.40,TH),tm,.05)
    AL=.72*(1+(tall-1)*.9);J=[]
    for i,x in enumerate((-hw-.15,hw+.15)):
        j=emp(T,(x,0,TH-.1),arms[i]);J.append(j);a=AL*sleeve
        if stripe:
            for k in range(4):B(j,(0,0,.1-a*(k+.5)/4),(.272,.30,a/4+.01),sm if k%2 else tm,.02)
        else:B(j,(0,0,.1-a/2),(.272,.30,a),tm,.05)
        B(j,(0,0,.1-a-(AL-a)/2),(.245,.265,AL-a+.04),sk,.06)
    N=emp(T,(0,0,TH),head);B(N,(0,0,.33),(.70,.62,.64),sk,.14)
    bpy.ops.mesh.primitive_plane_add(size=1);f=bpy.context.object;f.parent=N;f.location=(0,-.3135,.315);f.rotation_euler=(math.pi/2,0,0);f.scale=(.82,.82,1);f.data.materials.append(facemat(face,glow));f.visible_shadow=False
    return dict(R=R,T=T,N=N,A=J,L=LJ,F=f,TH=TH,hw=hw)
def hair_milo(N):
    h=mat((.035,.018,.012),.6);B(N,(0,.045,.60),(.80,.70,.26),h,.11);B(N,(0,.25,.38),(.79,.26,.5),h,.1)
    for x in(-1,1):B(N,(x*.355,.03,.43),(.12,.52,.38),h,.05)
    for x,w,a in((-.24,.22,8),(-.04,.24,-6),(.18,.26,10)):B(N,(x,-.30,.60),(w,.10,.15),h,.045,(0,a,0))
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.17,radius2=.01,depth=.34);o=bpy.context.object;o.data.materials.append(h);b=o.modifiers.new('b','BEVEL');b.width=.02;b.segments=3;o.parent=N;o.location=(.03,.02,.84);o.rotation_euler=(0,math.radians(14),math.radians(45))
def milo(loc,face='milo',**k):
    m=man(loc,face,(.83,.50,.32),(.035,.19,.72),(.05,.06,.11),(.75,.75,.78),stripe=(.20,.47,.90),**k);hair_milo(m['N']);return m
def jaz(loc,face='jaz',**k):
    m=man(loc,face,(.24,.105,.05),(.62,.022,.03),(.16,.17,.2),(.9,.9,.9),sleeve=.8,**k);N=m['N'];h=mat((.012,.01,.012),.8)
    import random as r;r.seed(3);B(N,(0,.05,.60),(.76,.66,.22),h,.1);B(N,(0,.27,.4),(.74,.2,.42),h,.08)
    for i in range(34):B(N,(r.uniform(-.33,.33),r.uniform(-.27,.33),.70+r.uniform(-.02,.09)),(.15,.15,.15),h,.07,(r.randrange(90),r.randrange(90),0))
    p=mat((.85,.83,.78),.35);y=mat((.95,.62,.05),.4)
    for x in(-1,1):B(N,(x*.40,.03,.33),(.12,.27,.30),y,.055);B(N,(x*.425,.03,.60),(.06,.10,.36),p,.025)
    B(N,(0,.03,.80),(.91,.10,.075),p,.03);c=cloth((.48,.015,.02));B(m['T'],(0,.2,m['TH']-.03),(.7,.22,.2),c,.08);B(m['T'],(0,-.205,.24),(.46,.04,.22),c,.02);return m
def pip(loc,face='pip',**k):
    m=man(loc,face,(.86,.56,.40),(.92,.56,.03),(.92,.56,.03),(.75,.08,.06),sleeve=.85,**k);N=m['N'];h=mat((.10,.042,.018),.6);B(N,(0,.045,.60),(.80,.70,.24),h,.11);B(N,(0,.27,.36),(.78,.22,.5),h,.08);B(N,(0,-.3,.57),(.66,.09,.15),h,.04)
    for x in(-1,1):B(N,(x*.47,.08,.50),(.16,.16,.14),mat((.75,.08,.06),.5),.05);B(N,(x*.54,.08,.24),(.19,.21,.42),h,.08,(0,-x*10,0))
    B(m['T'],(0,0,.07),(.88,.47,.2),cloth((.92,.56,.03),.5),.05)
    for z in(.24,.42,.6):B(m['T'],(0,-.205,z),(.06,.03,.06),mat((.75,.08,.06),.4),.025)
    return m
def mum(loc,face='mum',**k):
    m=man(loc,face,(.83,.52,.35),(.05,.33,.17),(.09,.11,.2),(.2,.12,.08),sleeve=.85,slim=.93,tall=1.08,**k);N=m['N'];h=mat((.085,.032,.014),.55);B(N,(0,.05,.61),(.81,.71,.24),h,.11);B(N,(0,.27,.22),(.80,.22,.78),h,.09);B(N,(0,.18,.84),(.34,.34,.28),h,.13)
    for x in(-1,1):B(N,(x*.37,.06,.30),(.10,.46,.66),h,.045)
    B(N,(-.19,-.3,.58),(.38,.08,.15),h,.04,(0,12,0));B(N,(.2,-.3,.6),(.34,.08,.13),h,.04,(0,-12,0));B(m['T'],(0,-.206,.36),(.5,.03,.66),cloth((.85,.80,.70)),.02);return m
def crumb(loc,face='crumb',**k):
    m=man(loc,face,(.50,.52,.47),(.045,.045,.055),(.03,.03,.04),(.01,.01,.012),sleeve=.9,tall=1.55,slim=.82,glow=k.pop('glow',.25),**k);N=m['N'];h=mat((.012,.012,.016),.5);B(N,(0,.03,.665),(.92,.84,.05),h,.02);B(N,(0,.03,.84),(.60,.54,.36),h,.05);B(N,(0,.03,.71),(.615,.555,.06),mat((.35,.02,.02),.5),.02)
    B(m['T'],(0,-.206,m['TH']*.74),(.2,.02,m['TH']*.46),mat((.72,.72,.68),.7),.01);B(m['T'],(0,-.22,m['TH']*.72),(.07,.02,m['TH']*.42),mat((.35,.02,.02),.6),.01);return m
if __name__=='__main__':
    def cast():
        s=reset((1440,810),40) if os.environ.get('Q')=='final' else reset((720,405),14);world((.02,.03,.06),.5)
        W=.22;wall=paint((.30,.20,.42));room(-4.2,4.2,-4,2.2,3.6,wall,tex('laminate_floor_02',2.2),paint((.5,.45,.55)),skip='SN');t=.1
        for a,b in(((-4.2,2.2,0),(1.7,2.3,3.6)),((3.45,2.2,0),(4.2,2.3,3.6)),((1.7,2.2,0),(3.45,2.3,.75)),((1.7,2.2,3.0),(3.45,2.3,3.6))):box([a[0]+W*(1.6<a[0]<3.5),*a[1:]],[b[0]+W*(1.6<b[0]<3.5),*b[1:]],wall)
        fr=mat((.85,.83,.8),.5)
        for a,b in(((1.62,2.12,.67),(3.53,2.2,.77)),((1.62,2.12,2.98),(3.53,2.2,3.08)),((1.62,2.13,.76),(1.72,2.2,2.99)),((3.43,2.13,.76),(3.53,2.2,2.99)),((2.54,2.14,.76),(2.61,2.2,2.99))):box((a[0]+W,a[1],a[2]),(b[0]+W,b[1],b[2]),fr)
        box((-12,12,-2),(14,12.1,9),mat((.03,.06,.16),1,emit=.5));crumb((3.42,3.0,-.1),rot=0,arms=((0,8,0),(0,-155,0)),head=(0,8,0),glow=1.2)
        light('AREA',(2.2,2.9,3.6),60,(.45,.62,1),to=(2.9,3.1,1.8),size=.8);light('AREA',(2.5,2.6,2.2),60,(.35,.5,1),to=(1.2,-.5,.6),size=1.5)
        # wardrobe with somebody in it
        w=mat((.19,.085,.04),.55,bump=.1,bs=30);d=mat((.006,.005,.006),1)
        box((-3.7,1.25,0),(-3.62,2.18,2.75),w);box((-2.13,1.25,0),(-2.05,2.18,2.75),w);box((-3.75,1.2,2.68),(-2.0,2.18,2.8),w);box((-3.7,2.1,0),(-2.05,2.18,2.7),d);box((-3.64,1.24,.08),(-2.9,1.30,2.68),w);R=emp(None,(-2.09,1.27,0),(0,0,82));B(R,(-.37,0,1.38),(.74,.06,2.6),w,.01);B(R,(-.64,-.05,1.35),(.05,.05,.2),mat((.8,.6,.2),.3,1),.02)
        for x in(-2.80,-2.62):bpy.ops.mesh.primitive_uv_sphere_add(radius=.045,location=(x,1.75,1.72));bpy.context.object.data.materials.append(mat((1,.96,.85),.3,emit=3))
        milo((-.27,-.55,0),rot=-4,arms=((-8,10,0),(-62,-8,-20)),head=(0,-5,8));jaz((-1.42,-.2,0),rot=12,arms=((-70,0,30),(-10,-10,0)),head=(0,7,0));pip((.86,-.75,0),rot=-12,s=.72,arms=((0,5,0),(-88,-4,4)),head=(-10,0,0));mum((1.66,.25,0),rot=-12,arms=((-38,0,26),(-38,0,-26)),head=(0,6,0))
        light('AREA',(-1.5,-3.6,3.2),150,(1,.78,.55),to=(-.2,0,1),size=1.6);light('AREA',(3.2,-3.2,2.4),45,(.75,.6,1),to=(.8,0,1),size=1.5);light('AREA',(-3.4,.3,3.2),35,(1,.55,.35),to=(-1.5,-.2,1.5),size=.8)
        cam((.15,-7.6,1.75),(.12,0,1.27),46);os.makedirs(D+'out',exist_ok=True);shot(D+'out/cast.png')

    def wardrobe():
        """The reveal in the first story: he thinks he is alone in there."""
        s=reset((810,1440),40) if os.environ.get('Q')=='final' else reset((405,720),14);world((.01,.015,.03),.3);w=mat((.17,.075,.035),.6,bump=.12,bs=25)
        for i in range(7):box((-1.3+i*.37,1.6,-.1),(-1.3+i*.37+.36,1.68,3.4),w)
        box((-1.35,-1.5,-.1),(-1.27,1.7,3.4),w);box((1.27,-1.5,-.1),(1.35,1.7,3.4),w);box((-1.3,-1.5,3.05),(1.3,1.7,3.15),w);rl=mat((.6,.6,.62),.25,1);bpy.ops.mesh.primitive_cylinder_add(radius=.03,depth=2.6,location=(0,.75,2.86),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(rl)
        for i,(x,c) in enumerate(((-1.08,(.35,.05,.06)),(-.86,(.08,.10,.2)),(-.64,(.4,.3,.1)),(1.1,(.06,.2,.14)))):B(emp(None,(x,.75,0),(0,0,80+i*5)),(0,0,2.05),(.75,.11,1.35),cloth(c),.05)
        milo((-.22,0,0),'milogrin',rot=5,arms=((-10,8,0),(-118,0,-34)),head=(-4,-5,-4));B(emp(None,(.10,-.66,1.60),(-14,0,-10)),(0,0,0),(.20,.03,.36),mat((.02,.02,.03),.2),.02)
        man((.60,1.05,.28),'thing',(.20,.21,.20),(.02,.02,.022),(.02,.02,.02),(.01,.01,.01),tall=1.25,glow=.55,rot=-8,head=(4,16,0))
        light('AREA',(.02,-.72,1.25),7,(.75,.88,1),to=(-.15,0,1.9),size=.25);light('AREA',(-.1,-3.2,2.4),26,(1,.72,.45),to=(-.2,0,1.3),size=.5,sy=2.2);light('AREA',(1.0,.5,3.0),5,(.4,.55,1),to=(.6,1.0,2.2),size=.4)
        cam((.05,-3.7,1.95),(.13,0,1.80),46,f=6.5);shot(D+'out/wardrobe.png')
    os.makedirs(D+'out',exist_ok=True)
    for a in(ARG or['cast','wardrobe']):dict(cast=cast,wardrobe=wardrobe)[a]()
