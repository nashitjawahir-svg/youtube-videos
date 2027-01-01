from kit import *
MO=(.5,.65,1)
def flash(l,on,E):l.data.energy=E if on else 0
def bed():
    s=start();room(-2.1,2.1,-2.2,2.4,2.5,tex('blue_plaster_weathered',2.2,tint=(.75,.8,.9)),tex('dark_wooden_planks',2),tex('damaged_plaster',2.2),skip='N');w=tex('blue_plaster_weathered',2.2,tint=(.75,.8,.9))
    box((-2.1,2.4,0),(-.6,2.5,2.5),w);box((.6,2.4,0),(2.1,2.5,2.5),w);box((-.6,2.4,0),(.6,2.5,.85),w);box((-.6,2.4,2.1),(.6,2.5,2.5),w);fr=mat((.5,.5,.47))
    for a,b in(((-.6,2.42,.85),(-.55,2.48,2.1)),((.55,2.42,.85),(.6,2.48,2.1)),((-.025,2.42,.85),(.025,2.48,2.1)),((-.6,2.42,1.45),(.6,2.48,1.5))):box(a,b,fr)
    model('GothicBed_01',(-1.0,1.0,0),0);model('ClassicNightstand_01',(.35,2.0,0),0);model('vintage_cabinet_01',(1.75,.4,0),-math.pi/2);model('Rockingchair_01',(1.3,1.7,0),-2.5)
    world((.03,.05,.1),.5);L=light('AREA',(.5,5,3.2),900,MO,to=(0,0,.4),size=.8);return s,L
if want('e1','e1d'):s,L=bed();cam((1.3,-1.9,1.5),(-.35,2.0,1.05),22);take('e1');L.data.energy=40;take('e1d')
def door():
    s=start();room(-2,2,0,3,2.5,tex('blue_plaster_weathered',2.2,tint=(.75,.8,.9)),tex('dark_wooden_planks',2),skip='N');w=tex('blue_plaster_weathered',2.2,tint=(.75,.8,.9));box((-2,3,0),(-.5,3.1,2.5),w);box((.5,3,0),(2,3.1,2.5),w);box((-.5,3,2.05),(.5,3.1,2.5),w);wt=mat((.5,.5,.46),.4);[box(a,b,wt) for a,b in(((-.56,2.96,0),(-.48,3.13,2.1)),((.48,2.96,0),(.56,3.13,2.1)),((-.56,2.96,2.04),(.56,3.13,2.12)))];return s
if want('e2','e2b'):door();world((.03,.05,.1),.3);e=ellie((.02,2.75,0),0,{'head':(-4,0,6)});light('AREA',(-1.9,.3,2),40,MO,to=(0,2.8,.8),size=.6);cam((-.25,.4,1.25),(.0,2.8,.85),30);take('e2');cam((-.15,1.75,1.15),(.02,2.75,1.08),45,f=3);take('e2b')
def landing(tall=0):
    s=start();st=tex('dark_planks',1.6);wl=tex('decrepit_wallpaper',2,tint=(.75,.72,.68));box((-1.6,-2,-.1),(1.6,1,0),st);box((-1.7,-2,-3),(-1.0,8,2.6),wl);box((1.0,1,-3),(1.7,8,2.6),wl);box((1.6,-2,-.1),(1.7,1,2.6),wl);box((-1.0,7.0,-3),(1,7.1,2.6),wl);box((-1.7,-2,2.6),(1.7,8,2.7),wl)
    for i in range(13):box((-1.0,1+i*.26,-3),(1.0,1.28+i*.26,-.19*(i+1)),st)
    box((-1,4.3,-2.57),(1,7,-2.55),tex('floor_tiles_06',1.6));r=mat((.07,.035,.02),.3)
    for i in range(14):box((.90,1+i*.26,-.19*i-.19),(.93,1.03+i*.26,-.19*i+.75),r)
    o=box((.88,0,-.03),(.95,4.5,.03),r);o.location=(.915,2.7,-.19*6.5+.76);o.rotation_euler.x=-math.atan2(.19,.26);model('hanging_picture_frame_02',(-.99,2.2,1.0),math.pi/2);return s
if want('e3','e4','e5','e8','e8b'):
    landing();world((.02,.03,.07),.25);t=light('SPOT',(.1,-.5,1.4),60,(.95,.97,1),to=(0,3.6,-1.4),size=1,ang=46,blend=.9);a=light('AREA',(.6,6.8,-.6),14,MO,to=(0,4,-2),size=.5);cam((0,-.9,1.55),(0,3.9,-1.25),24);take('e3');t.data.energy=0;a.data.energy=40;take('e4');cam((-.55,.2,.55),(.2,4.6,-2.2),22,roll=-6);take('e5')
    a.data.energy=90;q=thing((.1,3.3,-1.75),0);q['root'].rotation_euler.x=-.62;cam((.25,-.3,1.15),(0,3.2,-1.1),26);take('e8')
def ward(f):
    s=start();room(-2.1,2.1,.6,4.2,2.5,tex('blue_plaster_weathered',2.2,tint=(.75,.8,.9)),tex('dark_wooden_planks',2));world((.03,.05,.1),.3);wd=tex('dark_planks',.8,tint=(.5,.45,.4))
    for i in range(26):o=box((-.5,-.008,0),(-.03,.008,.055),wd);o.location=(-.265,.42,.55+i*.062);o.rotation_euler.x=.7;o=box((.03,-.008,0),(.5,.008,.055),wd);o.location=(.265,.42,.55+i*.062);o.rotation_euler.x=.7
    for a,b in(((-.56,.38,0),(-.5,.46,2.3)),((.5,.38,0),(.56,.46,2.3)),((-.03,.38,0),(.03,.46,2.3)),((-.6,-.3,0),(-.56,.46,2.3)),((.56,-.3,0),(.6,.46,2.3))):box(a,b,wd)
    L=light('AREA',(1.5,3.9,2.1),110,MO,to=(0,1.8,.4),size=.7);f();cam((.02,.05,1.18),(.03,2.2,.98),22);return L
if want('e7','e9','e9b','e11','e10'):
    L=ward(lambda:None);take('e7');q=thing((-.35,2.6,0),.1);take('e9');hide(q['root']);q=thing((.12,1.75,0),.05);take('e9b');hide(q['root']);h=thing((.05,1.02,-.28),0,pose={**STAND,'head':(12,0,22),'neck01':(14,0,10)},stretch={'neck02':1.5,'upperarm01.L':1.3,'upperarm01.R':1.3,'lowerarm01.L':1.5,'lowerarm01.R':1.5},height=2.0);L.data.energy=70;light('AREA',(-1.9,1.2,1.5),16,MO,to=(0,1,1.3),size=.5);take('e10');cam((.1,.12,1.25),(.07,1.02,1.32),30);take('e11')
def grip(bright=1,long=1,extra=0,col=(.55,.66,1),pale=.2):
    s=start();box((-1,.5,0),(1,.55,2),tex('dark_planks',.8,tint=(.5,.45,.4)));cl=cloth((.05,.05,.06));o=surf(np.stack([*np.meshgrid(np.linspace(-.7,.7,60),np.linspace(-.5,.5,50)),0*np.zeros((50,60))],-1)+np.stack([0*np.zeros((50,60))]*2+[folds(*np.meshgrid(np.linspace(-.7,.7,60),np.linspace(-.5,.5,50)),2)*.9],-1),cl);o.location=(0,.05,.86)
    hand((-.20,.02,1.0),(.2,-1.25,0),skin((.56,.35,.26)),curl=22,sleeve=cloth((.035,.06,.13)));sk=skin((.62,.42,.33),pale=pale,wet=.3 if long>1.2 else 0)
    hand((.19,.0,1.03),(-.25,1.2,0),sk,long=long,curl=18,age='child' if long<1.2 else 'young',sex='female')
    for i in range(extra):hand((.19,.02+.035*(i+1),1.02-.012*i),(-.25+.28*(i+1),1.2,.1),sk,long=long*1.08,curl=10+8*i,sex='female')
    light('AREA',(.1,-.5,1.5),5*bright,col,to=(0,0,1),size=.25);cam((0,-.62,1.3),(.0,.02,.98),38,f=4);return s
if want('e12'):grip(.8);take('e12')
if want('e15'):grip(.5,1.0,0,(.8,.9,1),.5);take('e15')
if want('e16'):grip(1.7,1.75,2,(.85,.93,1),.85);take('e16')
if want('e13'):
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(540,1100),(14,16,22));d=ImageDraw.Draw(im);F=lambda z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',z);d.ellipse((170,210,370,410),fill=(205,120,160));d.text((270,310),'E',font=F(110),fill='white',anchor='mm');d.text((270,490),'Ellie',font=F(72),fill='white',anchor='mm');d.text((270,565),'calling...',font=F(34),fill=(170,175,190),anchor='mm');d.ellipse((70,860,200,990),fill=(215,45,45));d.ellipse((340,860,470,990),fill=(45,190,90));d.text((270,70),'23:14',font=F(40),fill=(200,205,215),anchor='mm');p='/tmp/claude-0/s/919141991373/scratchpad/phone.png';im.save(p)
    s=start();box((-1,-1,-.02),(1,1,0),cloth((.05,.05,.06)));b=box((-.037,-.076,.03),(.037,.076,.038),mat((.01,.01,.012),.15));bpy.ops.mesh.primitive_plane_add(size=1,location=(0,0,.0386));o=bpy.context.object;o.scale=(.070,.1426,1);m=bpy.data.materials.new('scr');m.use_nodes=True;t=m.node_tree;x=t.nodes.new('ShaderNodeTexImage');x.image=bpy.data.images.load(p);bs=t.nodes['Principled BSDF'];t.links.new(x.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=1.6;bs.inputs['Base Color'].default_value=(0,0,0,1);o.data.materials.append(m)
    hand((.085,-.10,-.012),(1.25,-.25,.6),skin((.56,.35,.26)),curl=30,s=.95,sleeve=cloth((.035,.06,.13)));light('AREA',(0,.02,.25),.35,(.6,.7,1),to=(0,0,0),size=.1);light('AREA',(.5,-.5,.8),.8,MO,to=(0,0,0),size=.3);cam((-.03,-.19,.30),(0,-.005,.03),42,f=5);take('e13')
if want('e17','e18'):
    s=start();box((-1,.6,0),(1,.65,2.4),tex('dark_planks',.8,tint=(.5,.45,.4)));k=dict(pose={**STAND,'head':(14,0,10),'neck01':(8,0,8)},stretch={},height=1.35,age='child');h=thing((0,0,0),0,**k);p=h['head'];r=light('AREA',tuple(p+Vector((.5,.3,.3))),3,MO,to=tuple(p),size=.2);cam(tuple(p+Vector((-.05,-.62,.02))),tuple(p+Vector((0,0,-.02))),40);take('e17');hide(h['root'])
    h=human(sex='female',pose={**STAND,'jaw':(40,0,0),'head':(4,0,-9),'neck01':(6,0,-5)},stretch={'jaw':1.75},skin=skin(pale=.95,wet=.8),top=cloth((.02,.02,.02)),hair=('wet',BLK),eyes=(.03,.0,.0));p=h['head'];r.data.energy=5;r.location=p+Vector((.5,.3,.3));light('SPOT',tuple(p+Vector((-.1,-.5,-.25))),13,(.8,.9,1),to=tuple(p),size=.4,ang=75);cam(tuple(p+Vector((.01,-.36,-.08))),tuple(p+Vector((0,0,-.06))),30);take('e18')
if want('e20','e21'):
    s=start();room(-1.1,1.1,0,4,2.5,tex('decrepit_wallpaper',1.6,tint=(1,.85,.75)),tex('floor_tiles_06',1.4),skip='N');wl=tex('decrepit_wallpaper',1.6,tint=(1,.85,.75));box((-1.1,4,0),(-.5,4.1,2.5),wl);box((.5,4,0),(1.1,4.1,2.5),wl);box((-.5,4,2.1),(.5,4.1,2.5),wl);gd=mat((.05,.13,.1),.3);gl=mat((.9,.95,1),.28,trans=1)
    for a,b in(((-.5,4,0),(.5,4.05,.95)),((-.5,4,.95),(-.36,4.05,2.1)),((.36,4,.95),(.5,4.05,2.1)),((-.36,4,1.9),(.36,4.05,2.1))):box(a,b,gd)
    box((-.36,4.02,.95),(.36,4.03,1.9),gl);box((.38,3.95,1.0),(.43,4,1.06),mat((.7,.55,.25),.2,1));model('ClassicNightstand_01',(-.8,2.9,0),math.pi/2);light('SPOT',(.6,8,3.4),2200,(1,.72,.4),to=(0,4,1.3),size=3,ang=50);light('AREA',(-.5,.4,2.2),4,(1,.75,.5),to=(0,3,.8),size=.5);world((.02,.03,.06),.4)
    b=boy((.02,4.5,0),0);cam((0,.7,1.4),(0,4,1.25),30);take('e20');hide(b['root']);h=thing((.02,4.42,-.1),0,pose={**STAND,'head':(6,0,34),'neck01':(6,0,20)},stretch={'neck02':1.6,'neck01':1.5},height=1.85);cam((0,2.3,1.42),(0,4,1.45),32);take('e21')
