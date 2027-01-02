# builds anim.py from scene.py: quick moving test. usage: python anim.py <anime|cinema> <outdir> <width> <samples> <part> <parts>
s=open('scene.py').read()
def R(a,b):
    global s
    assert a in s,a[:60]; s=s.replace(a,b,1)
R("STY,OUT=sys.argv[1],sys.argv[2]","PART,PARTS=int(sys.argv[5]),int(sys.argv[6]);STY,OUT=sys.argv[1],sys.argv[2]")
R("def ink(ob,w=1):","GRP='';OBS=[]\ndef ink(ob,w=1):")
R("    ob=bpy.data.objects.new(name,d);COL.objects.link(ob)","    ob=bpy.data.objects.new(name,d);COL.objects.link(ob);OBS.append((ob,GRP,name,XF.copy()))")
R("  global XF,top,hs\n","  global XF,top,hs,GRP\n  GRP='h%d'%seed\n")
i=s.index("wolf((-1.85");j=s.index("\n",i)
s=s[:i]+"""for n,(p,y,sc,ph,dk,sd) in enumerate([((-1.85,.05,.02),13,1.14,1,0,1),((1.92,-.05,-.02),-15,1.18,0,1,2),((2.95,2.1,.05),-14,1.12,1,0,3),((-3.0,2.2,.05),14,1.12,0,1,4),((.45,3.9,.1),-4,1.05,1,0,6)]):
    for q in(0,1):GRP='w%d%d'%(n,q^ph);wolf(p,y,sc,q,dk,sd,2)
GRP='env'"""+s[j:]
R("    vf=join(P);mesh('wolf'","    XF=Matrix.Identity(4);vf=join(P);mesh('wolf'")
i=s.index("S.render.resolution_x=W");k=s[i:]
s=s[:i]+k.replace("bpy.ops.render.render(write_still=True)","""
S.render.use_persistent_data=True;S.render.threads_mode='FIXED';S.render.threads=2;S.cycles.max_bounces=2
legs=[]
for o,g,n,x in list(OBS):
    if g[0]=='h' and n in('legs','shins','feet'):
        c=o.copy();COL.objects.link(c);legs.append((o,g,0,Matrix.Identity(4)));legs.append((c,g,1,x@Matrix.Diagonal((-1,1,1,1))@x.inverted()))
LS={l[0].name for l in legs}
mix=lambda a,b,t:V(a)+(V(b)-V(a))*t
ease=lambda t:1-(1-t)**3
sm=lambda t:t*t*(3-2*t)
SH={'anime':[24,16],'cinema':[20,20]}[STY]
def cam_at(f):
    if STY=='anime':
        if f<24:
            t=f/23;u=ease(min(1,t*1.5));p=mix((.10,-2.05,2.30),(.55,-5.3,.42),u);return p,mix((0,-1,2.36),(-.05,0,1.80),u),mix((30,0,0),(25,0,0),u).x,-9*(1-u)-4
        t=(f-24)/15;return mix((5.0,-2.9,.55),(4.0,-3.9,.9),t),mix((.3,-.4,1.35),(-.2,-.5,1.6),t),24,7-4*t
    if f<20:
        t=f/19;u=sm(max(0,min(1,(t-.45)/.4)));p=mix((-1.55,-3.0+.35*t,.62),(-.55,-3.7,.75),u);return p,mix((-1.62,-1.2,1.42),(-.1,-.6,2.15),u),30-5*u,-8+12*u
    t=(f-20)/19;u=sm(t);return mix((.55,-3.3,1.55),(.16,-2.0,2.12),u),mix((-.1,-.9,2.35),(0,-1.0,2.42),u),mix((28,0,0),(38,0,0),u).x,-7+5*u
base={o.name:o.matrix_world.copy() for o,*_ in OBS}
import mathutils
N=sum(SH);S.render.image_settings.file_format='PNG'
for f in range(N):
    if f%PARTS!=PART:continue
    T=f/12
    for o,g,n,x in OBS:
        if g and g[0]=='w':
            st=(f//2)%2;o.hide_render=(int(g[2])!=st);k=int(g[1]);b=.13*abs(math.sin(math.pi*(T*3+k*.37)));o.matrix_world=Matrix.Translation((0,.12*math.sin(T*3+k*2),b))
        elif g and g[0]=='h' and o.name not in LS:
            k=int(g[1:])*.21;b=.10*abs(math.sin(math.pi*(T*3+k)));pv=x.translation+V((0,0,1.0));o.matrix_world=Matrix.Translation(pv+V((0,0,b)))@Matrix.Rotation(.05*math.sin(T*9.4+k),4,'Y')@Matrix.Rotation(.04*math.sin(T*18.8+k),4,'X')@Matrix.Translation(-pv)
            if n=='cloak':o.matrix_world=o.matrix_world@Matrix.Translation((0,0,.04*math.sin(T*16)))
        elif n in('pine','rock'):
            y0=sum((v.co.y for v in o.data.vertices),0)/len(o.data.vertices) if 'y0' not in o else o['y0'];o['y0']=y0;L=24;y=((y0+5-T*8.5)%L)-5;o.matrix_world=Matrix.Translation((0,y-y0,0))
        elif n=='emb':o.matrix_world=Matrix.Translation((.3*math.sin(T*2),(-T*2)%1.5,.25*math.sin(T*3)))
    for o,g,q,m in legs:
        k=int(g[1:])*.21;o.hide_render=((f//2)%2)!=q;o.matrix_world=Matrix.Translation((0,0,.10*abs(math.sin(math.pi*(T*3+k)))))@m
    p,t,ln,ro=cam_at(f);sh=V((noise.noise(V((T*6,0,1))),noise.noise(V((T*6,5,1))),noise.noise(V((T*6,9,1)))))*.07
    cam.location=p+sh;cd.lens=ln;cam.rotation_euler=((t+sh*.5-cam.location).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(math.radians(ro),3,'Z')).to_euler();cd.dof.focus_distance=(t-p).length
    S.render.filepath=OUT+'/%s_%03d.png'%(STY,f);bpy.ops.render.render(write_still=True)
""")
open('anim.py','w').write(s)
