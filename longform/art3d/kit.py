"""Shared 3D building blocks. from kit import *; then build a room and call shoot()."""
import bpy,sys,math,os,random
from mathutils import Vector
H=os.path.dirname(os.path.abspath(__file__))+'/cut/'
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
def beam(x,y,r,h=7.6,col=(1,.82,.45,1),k=.04,top=.22):
    o=cyl(x,y,h/2+.02,r,h,mat('#ffffff'),top);m=bpy.data.materials.new('bm');m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=col;e.inputs[1].default_value=1.1;tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=k;u=t.nodes.new('ShaderNodeOutputMaterial')
    for p,q in((tr.outputs[0],mx.inputs[1]),(e.outputs[0],mx.inputs[2]),(mx.outputs[0],u.inputs[0])):t.links.new(p,q)
    o.data.materials[0]=m;o.visible_shadow=o.visible_diffuse=o.visible_glossy=False
def area(p,t,e,s,c):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=s;l.color=c;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def rope(pts,r,m):
    c=bpy.data.curves.new('r','CURVE');c.dimensions='3D';c.bevel_depth=r;p=c.splines.new('POLY');p.points.add(len(pts)-1)
    for k,q in enumerate(pts):p.points[k].co=(*q,1)
    o=bpy.data.objects.new('r',c);S.collection.objects.link(o);c.materials.append(m);return o
def shoot(path,world,lens=30,size=(960,540),spp=10):
    """path(u) gives camera position and where it looks, u from 0 to 1. argv: outdir first step total"""
    O,a,st,N=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);os.makedirs(O,exist_ok=True)
    S.world=bpy.data.worlds.new('w');S.world.use_nodes=True;S.world.node_tree.nodes['Background'].inputs[0].default_value=world
    c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);S.collection.objects.link(cam);S.camera=cam;c.lens=lens
    S.render.engine='CYCLES';S.cycles.samples=spp;S.cycles.use_denoising=True;S.cycles.max_bounces=4;S.cycles.transparent_max_bounces=14;S.render.threads_mode='FIXED';S.render.threads=1
    S.render.resolution_x,S.render.resolution_y=(1920,1080) if os.environ.get('HD') else size;S.view_settings.view_transform='Standard';S.render.use_persistent_data=True
    for f in range(a,N,st):
        p=f'{O}/{f:03d}.png'
        if os.path.exists(p):continue
        u=f/(N-1);u=u*u*(3-2*u);q,t=path(u);cam.location=q;cam.rotation_euler=(Vector(t)-cam.location).to_track_quat('-Z','Y').to_euler();S.render.filepath=p;bpy.ops.render.render(write_still=True)
