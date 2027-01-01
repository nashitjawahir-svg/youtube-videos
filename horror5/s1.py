from kit import *
SOD=(1,.47,.13)
def road(lamps=(0,),hl=1,seed=4,night=1):
    s=start();world((.02,.03,.06),.25);rd=tex('asphalt_02',3);gr=tex('forest_leaves_02',2.5,tint=(.6,.7,.5));R=dict(l=[],h=[])
    box((-3.3,-30,-.1),(3.3,150,0),rd);box((-40,-30,-.1),(-3.3,150,.06),gr);box((3.3,-30,-.1),(40,150,.06),gr);wh=mat((.75,.75,.7),.7)
    for i in range(-5,25):box((-.06,i*6,0),(.06,i*6+2.4,.004),wh)
    for x in(-3.05,3.05):box((x-.05,-30,0),(x+.05,150,.003),wh)
    fa=model('fir_sapling_medium',(0,-60,0));ks=[];bpy.context.view_layer.update();[ks.append(o) for o in fa.children_recursive if o.type=='MESH'];print('trees',[(o.name,tuple(round(x,1) for x in o.dimensions),tuple(round(x,1) for x in o.matrix_world.translation)) for o in ks]);ks=[o for o in ks if o.dimensions.z>1.2] or ks;f=[]
    for o in ks:
        o.parent=None;o.location=(0,-60,0);f.append(o);g=random.Random(seed)
    for P in range(-1,6):
        g.seed(seed)
        for i in range(12):
            sd=-1 if i%2 else 1;dup(f[i%len(f)],(sd*(6.6+g.random()*3.4),P*24+i*2+g.random()*1.5,0),g.random()*6,g.uniform(.9,1.35))
    if lamps:
        m=model('street_lamp_01',(0,-60,0))
        for y in lamps:
            dup(m,(-5,y,0),math.pi/2);R['l']+=[light('SPOT',(-4.0,y,5.6),1500,SOD,to=(-3.6,y,0),size=2,ang=120,blend=.8)]
    for x in(-.6,.6):R['h'].append(light('SPOT',(x-1.6,.9,.7),700*hl,(1,.9,.72),to=(x-2.0,26,-.1),size=1,ang=52,blend=.7))
    R['c']=cam((-1.6,0,1.25),(-1.6,20,1.15),24);return s,R
def anim(n,N,man_at,y,lamps,every=1):
    if not want(n):return
    s,R=road(lamps);s.render.resolution_x,s.render.resolution_y=(960,540) if Q=='final' else(320,180);s.cycles.samples=9 if Q=='final' else 4
    if man_at:man(man_at,math.pi if man_at[0]>-3 else math.pi*.55+math.pi/2*0)
    os.makedirs(OUT+n,exist_ok=True);o=[x for x in(*R['h'],R['c'])];b=[x.location.y for x in o]
    for i in range(0,N,every):
        p=OUT+f'{n}/{i:03d}.png'
        if os.path.exists(p):continue
        for x,y0 in zip(o,b):x.location.y=y0+y(i)
        shot(p)
e=1 if Q=='final' else 12
anim('loop',44,None,lambda i:i*24/44,(),e)
anim('pass',80,(-4.15,46,.06),lambda i:i*50/80,(46,),e)
anim('brake',42,(-1.75,30,0),lambda i:23.5*(1-(1-i/41)**2),(30,),e)
if want('a5','a6','a9','a9b','a12','a11'):
    s,R=road((30,));m=man((-3.5,30,.02),math.pi*.9);R['c'].location.y=10
    for h in R['h']:h.location.y+=10
    take('a5');c=cam((-2.5,26.6,1.55),(-3.45,30,1.35),40,f=2.8);take('a6')
    m['root'].location=(-1.75,30,0);m['root'].rotation_euler.z=math.pi
    for h in R['h']:h.location.y=24.5
    cam((-1.6,23.5,1.25),(-1.7,30,1.05),28);take('a9');cam((-1.35,28.2,1.66),(-1.75,30,1.66),45,f=2);take('a9b')
    hide(m['root']);cam((-1.6,23.5,1.25),(-1.6,40,1.1),28);take('a12')
def cabin(day=0):
    s=start();fb=cloth((.10,.10,.11));dk=mat((.03,.03,.032),.5,bump=.2);world((.4,.5,.65) if day else(.01,.012,.02),.9 if day else .3)
    box((-.78,-.3,.2),(-.72,2.5,.95),dk);box((.72,-.3,.2),(.78,2.5,.95),dk);box((-.8,-.3,1.46),(.8,2.3,1.5),cloth((.2,.2,.19)));box((-.8,-.3,.1),(.8,2.6,.15),dk)
    for x in(-.76,.76):
        for y in(.98,2.15):b=box((x-.03,y,.9),(x+.03,y+.12,1.5),dk)
    def pad(a,b,m,r=.06):
        o=box(a,b,m);q=o.modifiers.new('b','BEVEL');q.width=r/max(o.scale);q.segments=4
        o2=o;bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);q.width=r;[setattr(p,'use_smooth',True) for p in o.data.polygons];return o
    for x in(-.38,.38):pad((x-.25,.55,.3),(x+.25,1.05,.5),fb);o=pad((x-.25,.98,.42),(x+.25,1.14,1.05),fb);o.rotation_euler.x=-.16;o=pad((x-.13,1.08,1.1),(x+.13,1.19,1.3),fb,.05);[box((x+q-.008,1.1,1.0),(x+q+.008,1.12,1.12),mat((.5,.5,.5),.2,1)) for q in(-.06,.06)]
    pad((-.68,1.7,.3),(.68,2.2,.5),fb);pad((-.68,2.15,.42),(.68,2.32,1.02),fb);box((-.7,2.3,.9),(.7,2.6,.95),dk)
    if day:light('AREA',(-2.5,0,2.2),90,(1,.95,.88),to=(0,1,1),size=2);light('AREA',(0,-1.2,1.5),14,(.8,.9,1),to=(0,1,1),size=1)
    else:light('AREA',(0,-.05,1.32),16,(1,1,1),to=(0,1.5,1),size=.12)
    bpy.ops.mesh.primitive_torus_add(major_radius=.18,minor_radius=.014,location=(-.38,.42,.86),rotation=(1.1,0,0));bpy.context.object.data.materials.append(dk)
    cam((0,-.12,1.28),(0,1.6,.98),20);return s
DRV={**SIT,'upperarm01.L':(-30,46,0),'upperarm01.R':(-30,-46,0),'lowerarm01.L':(-42,0,-42),'lowerarm01.R':(-42,0,42)}
if want('k_empty','k_man','k_after'):
    cabin();d=boy((-.38,1.0,.0),0,DRV);take('k_empty');m=man((.0,1.95,-.02),math.pi,{**SIT,'lowerleg01.L':(130,0,0),'lowerleg01.R':(130,0,0)},skirt=None);take('k_man');hide(d['root']);take('k_after')
if want('k_mum'):
    cabin(1);mum((-.38,1.0,.02),0,{**DRV,'head':(-3,0,8)},face={},hair=('long',BRN));man((.02,2.0,.02),0,{**SIT,'neck01':(4,0,0),'head':(10,0,-6)},skirt=None,stretch={'jaw':1.15},face=dict(smile=1.8));take('k_mum')
if want('a14','a19'):
    s=start();room(-2,2,-2,2,2.5,tex('plastered_wall_02',2),tex('laminate_floor_02',2));model('WoodenTable_01',(0,.6,0)).scale=(1,1,1.455);model('classic_laptop',(0,.55,.8),0);model('desk_lamp_arm_01',(-.6,.8,.8),.5);light('AREA',(-2,-.3,1.9),45,(.6,.75,1),to=(0,.6,.8),size=1.2);light('AREA',(.02,.42,1.02),3,(.6,.8,1),to=(0,-.6,1.1),size=.3)
    boy((.05,-.35,-.02),math.pi,{'head':(12,0,0),'neck01':(8,0,0)});cam((.95,-1.5,1.75),(-.05,.5,1.05),35,f=2.8);take('a14')
if want('a20','a13h'):
    s=start();world((.35,.45,.6),.5);box((-9,4,0),(9,4.3,5),tex('red_brick_plaster_patch_02',2.5));box((-9,-9,-.1),(9,4,0),tex('asphalt_03',3));d=mat((.02,.08,.05),.25);box((1.6,3.93,0),(2.55,4.02,2.1),d);box((1.5,3.9,0),(1.6,4.05,2.2),mat((.7,.7,.68)));box((2.55,3.9,0),(2.65,4.05,2.2),mat((.7,.7,.68)));box((-2.2,3.96,1),(.2,4.02,2.2),mat((.02,.025,.03),.05))
    model('metal_trash_can',(3.5,3.4,0));model('potted_plant_04',(1.0,3.5,0));dry=tex('asphalt_03',3,tint=(.35,.35,.38),rough=.15);box((-3.2,-2.6,0),(-.9,2,.002),dry);light('AREA',(-5,-6,7),500,(.85,.9,1),to=(0,2,0),size=5);cam((2.2,-5.2,1.65),(-.7,1.5,.7),26);take('a20')
