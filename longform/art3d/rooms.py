# python rooms.py <bus|stage|loft> <outdir> <first> <step> <total>
from kit import *
random.seed(4);W=sys.argv[1]
if W=='bus':
    wet=mat('#1b2550',.12);box(0,2,-.05,40,30,.1,wet,.01);box(0,2.6,.06,40,5,.14,mat('#2a3768',.3),.05)
    lit=mat('#ffcf7a',.5,2.2)
    for i in range(16):
        h=random.uniform(3,8);x=-15+i*2;box(x,13+random.uniform(0,2),h/2,1.8,1.5,h,mat('#1d2b60',.8),.03)
        for _ in range(7):box(x+random.uniform(-.65,.65),12.2,random.uniform(.5,h-.4),.2,.1,.28,lit,.01)
    fr=mat('#3f8fb0',.35);gl=bpy.data.materials.new('gl');gl.use_nodes=True;t=gl.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.35,.75,1,1);e.inputs[1].default_value=.5;tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.13;u=t.nodes.new('ShaderNodeOutputMaterial')
    for p,q in((tr.outputs[0],mx.inputs[1]),(e.outputs[0],mx.inputs[2]),(mx.outputs[0],u.inputs[0])):t.links.new(p,q)
    box(0,2.9,3.55,5.8,2.3,.18,fr,.08);box(0,2.9,3.42,5,.3,.06,mat('#e8fbff',.5,6),.02)
    for x in(-2.7,2.7):
        for y in(2,3.8):box(x,y,1.8,.14,.14,3.4,fr)
        box(x,2.9,1.9,.03,1.7,2.6,gl,.005)
    box(0,3.8,1.9,5.3,.03,2.6,gl,.005);box(0,3.78,.62,5.3,.1,.1,fr)
    box(0,3.05,.62,4,.7,.12,mat('#2e7f9c',.4),.05)
    for x in(-1.6,1.6):box(x,3.1,.33,.12,.5,.5,fr)
    cut('busad',1.95,3.72,1.25,1.7);cut('mbench',-.85,2.62,.13,2.45);cut('jbench',.75,2.62,.13,2.45)
    cyl(4.2,1.8,1.7,.06,3.4,mat('#8f97b3',.3));cut('bus',4.2,1.7,2.7,.9)
    cyl(-4.6,2,2.6,.08,5.2,mat('#39456e',.4));box(-4.2,2,5.2,1,.2,.12,mat('#39456e',.4));box(-3.9,2,5.1,.5,.24,.08,mat('#ffe7a8',.5,9));beam(-3.9,2,1.7,5,(1,.85,.5,1),.06,.25)
    rain=mat('#bcd8ff',.3,.55)
    for _ in range(330):
        x,y,z=random.uniform(-8,8),random.uniform(-1.2,9),random.uniform(0,6.5)
        if -3.1<x<3.1 and y<4.1 and z<3.9:continue
        o=cyl(x,y,z,.009,random.uniform(.25,.5),rain);o.rotation_euler=(0,.18,0)
    area((0,2.7,3.35),(0,2.8,0),150,2.4,(.75,.95,1));area((-3.9,2,5),(-3.9,2,0),260,.6,(1,.8,.45));area((6,-5,7),(0,3,1),420,5,(.35,.45,1))
    shoot(lambda u:((-3.6+4.2*u,-5.4+1.9*u,1.9-.1*u),(-.3+.3*u,3,1.75)),(.012,.025,.1,1),32)
if W=='stage':
    for i in range(24):box(-9.2+i*.8,3,-.05,.78,9,.1,mat('#a9653a',.22) if i%2 else mat('#94552f',.22),.015)
    box(0,-1.55,-.55,20,.15,1,mat('#5c2f1c',.5));box(0,-1.5,-.02,20,.25,.12,mat('#ffcf7a',.4,.4));box(0,-6,-1.1,24,9,.1,mat('#12082a',.9))
    for s in(-1,1):
        for i in range(13):cyl(s*(.35+i*.62),7+.25*(i%2),3.4,.36,7.2,mat('#c42d4b',.75) if i%2 else mat('#a81f3e',.75))
    for s in(-1,1):
        for i in range(4):cyl(s*(7+i*.5),1.5+.3*(i%2),3.4,.42,7.2,mat('#8f1a36',.8))
    for i in range(15):
        o=cyl(-7.7+i*1.1,1.2,6.15,.62,1.5,mat('#ffc93c',.5),.62);o.scale=(1,.35,1)
    cut('show',0,1.0-.35,5.35,.95)
    cut('mdance',-1.55,1.2,-.14,4.0);cut('jdance',1.65,1.4,-.14,4.1)
    met=mat('#aab2cc',.2,0,1);cyl(.1,1.6,.05,.35,.08,met);cyl(.1,1.6,.95,.035,1.8,met);o=cyl(.1,1.55,1.95,.1,.28,mat('#2b2e45',.4));o.rotation_euler=(.5,.2,0);bpy.ops.mesh.primitive_uv_sphere_add(radius=.14,location=(.14,1.48,2.1));bpy.context.object.data.materials.append(met);bpy.ops.object.shade_smooth()
    gold=mat('#ffc93c',.3);rope([(3.5+.42*math.cos(k/16*math.pi),0,.25+.5*math.sin(k/16*math.pi)) for k in range(17)],.06,gold)
    for x in(3.1,3.9):box(x,0,.24,.2,.34,.44,gold,.09)
    for x,c in((-2.6,(1,.85,.45,1)),(0,(1,.5,.85,1)),(2.6,(.45,.85,1,1))):beam(x*1.1,4.9,1.7,7.4,c,.07,.2)
    CO=[mat(c,.5,.5) for c in('#ffd23f','#3fa7e0','#37b58a','#f25c8a','#a05be0')]
    for _ in range(150):
        o=box(random.uniform(-6,6),random.uniform(-1,5),random.uniform(.5,6),.1,.015,.07,random.choice(CO),.002);o.rotation_euler=[random.uniform(0,3) for _ in range(3)]
    for r_ in range(2):
        for i in range(13):cut('fan',-6+i*1.0+r_*.5+random.uniform(-.12,.12),-2.7-r_*1.1,-.55-r_*.1+random.uniform(-.1,.1),1.55,1)
    area((-3,-3,7),(-1.2,2.3,1),620,1.2,(1,.85,.5));area((3.4,-3,7),(1.5,2.5,1),560,1.2,(.55,.85,1));area((0,1,7),(0,7,3),300,3,(1,.5,.7))
    shoot(lambda u:((-3.2+3.4*u,-8.6+1.3*u,1.3+.6*u),(-.1+.1*u,2.4,2.15)),(.03,.01,.06,1),31)
if W=='loft':
    A=mat('#9c6339',.45);B=mat('#87532f',.45);D=mat('#6b4026',.7);beamm=mat('#a8693d',.55)
    for i in range(22):box(-7.35+i*.7,3,-.05,.68,13,.1,A if i%2 else B,.015)
    def roof(s):
        for i in range(13):
            o=box(s*3.05,-2.6+i*.9,3.2,.12,.87,8.1,D,.02);o.rotation_euler=(0,-s*.66,0)
        for y in(-1,2.2,5.4):o=box(s*2.9,y,3.1,.26,.28,8,beamm,.05);o.rotation_euler=(0,-s*.66,0)
    roof(-1);roof(1)
    for y in(-1,2.2,5.4):box(0,y,5.15,2.2,.26,.26,beamm,.05)
    for i in range(18):
        x=-6.0+i*.7
        if abs(x)<1.1:box(x,7.6,.72,.68,.12,1.2,D,.02);box(x,7.6,5.2,.68,.12,2.1,D,.02)
        else:box(x,7.6,3,.68,.12,6,D,.02)
    box(0,8.6,2.8,5,.05,4,mat('#a7e1ff',.5,1.1));box(0,8.5,1.3,5,.05,1,mat('#6cc070',.5,.8))
    bpy.ops.mesh.primitive_torus_add(major_radius=1.25,minor_radius=.17,major_segments=60,location=(0,7.3,2.5),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(beamm);bpy.ops.object.shade_smooth()
    box(0,7.35,2.5,.1,.1,2.6,beamm);box(0,7.35,2.5,2.6,.1,.1,beamm)
    card,tape=mat('#d39a60',.7),mat('#edd0a0',.5)
    def crate(x,y,z,w,h,r=0):
        for o in(box(x,y,z+h/2,w,w*.8,h,card,.03),box(x,y,z+h/2,w*.16,w*.81,h*1.01,tape,.02)):o.rotation_euler=(0,0,r)
    crate(-3.3,4.6,0,1.5,1.2,.15);crate(-3.2,4.6,1.2,1.1,.8,-.1);crate(3.4,4.6,0,1.5,1.2,-.2);crate(3.3,4.7,1.2,1,.75,.2);crate(-4.3,2.6,0,1.1,.85,.3);crate(4.3,2.4,0,1.2,.9,-.3)
    wool=mat('#f4f0ff',.9)
    for _ in range(26):
        a_=random.uniform(0,6.28);b_=random.uniform(0,1.5);bpy.ops.mesh.primitive_uv_sphere_add(radius=.2,location=(-2.45+.5*math.cos(a_)*math.cos(b_),1.5+.33*math.sin(a_)*math.cos(b_),.25+.3*math.sin(b_)));bpy.context.object.data.materials.append(wool);bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.24,location=(-1.85,1.3,.42));bpy.context.object.data.materials.append(mat('#4a4356',.6));bpy.ops.object.shade_smooth()
    cut('milly',-.95,2.3,-.1,2.35);cut('dad',1.3,2.7,-.13,3.0)
    dust=mat('#fff0c0',.5,1.5)
    for _ in range(70):bpy.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=6,radius=random.uniform(.008,.02),location=(random.uniform(-2,2),random.uniform(0,6),random.uniform(.3,3.8)));bpy.context.object.data.materials.append(dust)
    area((0,7.0,2.9),(0,1.5,.3),420,1.6,(1,.82,.5));area((0,-3,4.2),(-1,3,1),420,2.5,(1,.82,.62));area((-.9,1.2,1.6),(-.6,2.3,1.2),14,.3,(1,.75,.3))
    shoot(lambda u:((2.6-2.5*u,-5.4+1.9*u,2.3-.3*u),(0,3,1.85)),(.05,.03,.02,1),30)
