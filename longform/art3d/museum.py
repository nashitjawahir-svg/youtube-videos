# python museum.py <outdir> <first> <step> <total> : 3D museum, flat characters
import bpy,sys,math,os
from mathutils import Vector
O,a,st,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);H=os.path.dirname(os.path.abspath(__file__))+'/cut/'
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def lin(h):return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(1,3,5))+(1,)
def mat(c,r=.5,em=0,metal=0):
    m=bpy.data.materials.new(c);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=lin(c);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=metal
    if em:b.inputs['Emission Color'].default_value=lin(c);b.inputs['Emission Strength'].default_value=em
    return m
def box(x,y,z,w,d,h,m,bev=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(w,d,h);bpy.ops.object.transform_apply(scale=True);o.data.materials.append(m)
    q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=6;bpy.ops.object.shade_smooth_by_angle(angle=.7);return o
def cyl(x,y,z,r,h,m,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=40,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(m);return o
def cut(n,x,y,z,h,k=.95):
    im=bpy.data.images.load(H+n+'.png');w=h*im.size[0]/im.size[1];bpy.ops.mesh.primitive_plane_add(size=1,location=(x,y,z+h/2),rotation=(math.pi/2,0,0));o=bpy.context.object;o.scale=(w,h,1)
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();i=t.nodes.new('ShaderNodeTexImage');i.image=im;e=t.nodes.new('ShaderNodeEmission');e.inputs[1].default_value=k;tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');u=t.nodes.new('ShaderNodeOutputMaterial')
    for p,q in((i.outputs[0],e.inputs[0]),(i.outputs[1],mx.inputs[0]),(tr.outputs[0],mx.inputs[1]),(e.outputs[0],mx.inputs[2]),(mx.outputs[0],u.inputs[0])):t.links.new(p,q)
    o.data.materials.append(m);return o
wall,pil,trim,gold,wht,red=mat('#3a2a78',.7),mat('#7d68c9',.45),mat('#a493e6',.4),mat('#ffc93c',.25,0,.7),mat('#e6e2f5',.35),mat('#b3203f',.6)
for i in range(-5,6):
    for j in range(-3,9):box(i*1.6,j*1.6,-.05,1.58,1.58,.1,mat('#4d3a94',.18) if (i+j)%2 else mat('#33266b',.18),.01)
box(0,11,4,20,.3,9,wall);box(-7.2,4,4,.3,16,9,wall);box(7.2,4,4,.3,16,9,wall)
for y in(1.5,5,8.5):
    for s in(-1,1):
        x=s*5.4;cyl(x,y,3.6,.42,7,pil);box(x,y,.2,1.25,1.25,.4,trim);box(x,y,7,1.25,1.25,.35,trim);cyl(x,y,.5,.56,.22,trim)
def plinth(x,y,n,t):
    box(x,y,.6,1.7,1.3,1.2,wht);box(x,y,1.25,1.9,1.5,.14,wht);cut(n,x,y-.1,1.3,2.5);cut(t,x,y-.69,.42,.48,.9)
    for s in(-1,1):
        cyl(x+s*1.3,y-1.3,.5,.05,1,gold);cyl(x+s*1.3,y-1.3,.04,.2,.08,gold);bpy.ops.mesh.primitive_uv_sphere_add(radius=.1,location=(x+s*1.3,y-1.3,1.05));bpy.context.object.data.materials.append(gold)
    c=bpy.data.curves.new('r','CURVE');c.dimensions='3D';c.bevel_depth=.055;p=c.splines.new('POLY');p.points.add(16)
    for k in range(17):u=k/8-1;p.points[k].co=(x+u*1.3,y-1.3,.3+.62*u*u,1)
    o=bpy.data.objects.new('r',c);S.collection.objects.link(o);c.materials.append(red)
    l=bpy.data.lights.new('s','SPOT');l.energy=900;l.spot_size=.55;l.spot_blend=.5;l.color=(1,.86,.55);o=bpy.data.objects.new('s',l);S.collection.objects.link(o);o.location=(x,y-2.2,7.5);o.rotation_euler=(Vector((x,y,1))-o.location).to_track_quat('-Z','Y').to_euler()
plinth(-3.3,5,'wave','p1');plinth(3.3,5,'gasp','p2');cut('sign',0,10.6,4.0,.9,1)
def beam(x,y,r,h=7.6):
    o=cyl(x,y,h/2+.02,r,h,wall,.22);m=bpy.data.materials.new('bm');m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1,.82,.45,1);e.inputs[1].default_value=1.1;tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.04;u=t.nodes.new('ShaderNodeOutputMaterial')
    for p,q in((tr.outputs[0],mx.inputs[1]),(e.outputs[0],mx.inputs[2]),(mx.outputs[0],u.inputs[0])):t.links.new(p,q)
    o.data.materials[0]=m;o.visible_shadow=o.visible_diffuse=o.visible_glossy=False
beam(-3.3,5,1.5);beam(3.3,5,1.5);beam(0,2.6,2.1)
# bed in real 3D, Milo flat inside it
wood=mat('#9a5c35',.5);box(0,3.3,.95,2.7,.22,1.9,wood,.15);box(0,1.7,.38,2.4,3.2,.4,wood,.06);box(0,1.75,.66,2.3,3,.3,wht,.12);box(0,2.95,1.12,1.5,.3,.75,mat('#ffffff',.7),.14)
cut('milo',0,2.62,.66,1.55);box(0,1.2,.84,2.5,2.45,.36,mat('#3f6fd8',.75),.15);box(0,2.36,.9,2.52,.42,.4,mat('#8cc3ff',.75),.14)
cut('guide',2.0,2.0,0,2.6)
def area(p,t,e,s,c):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=s;l.color=c;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
area((0,0,7.4),(0,2,0),430,1.2,(1,.85,.55));area((-5,-4,5),(0,4,1),420,4,(.55,.5,1));area((5,-3,4),(0,5,2),300,4,(.9,.55,1))
area((0,6,7.5),(0,11,3),500,3,(.7,.55,1))
S.world=bpy.data.worlds.new('w');S.world.use_nodes=True;S.world.node_tree.nodes['Background'].inputs[0].default_value=(.02,.012,.07,1)
c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);S.collection.objects.link(cam);S.camera=cam;c.lens=30
S.render.engine='CYCLES';S.cycles.samples=10;S.cycles.use_denoising=True;S.cycles.max_bounces=4;S.cycles.transparent_max_bounces=12;S.render.threads_mode='FIXED';S.render.threads=1 if st>1 else 4
S.render.resolution_x,S.render.resolution_y=960,540;S.view_settings.view_transform='Standard';S.render.use_persistent_data=True
for f in range(a,N,st):
    p=f'{O}/{f:03d}.png'
    if os.path.exists(p):continue
    u=f/(N-1);u=u*u*(3-2*u);cam.location=(-4.2+4.6*u,-6.0+1.5*u,3.3-.9*u);cam.rotation_euler=(Vector((-.2+.3*u,4,1.75))-cam.location).to_track_quat('-Z','Y').to_euler();S.render.filepath=p;bpy.ops.render.render(write_still=True)
