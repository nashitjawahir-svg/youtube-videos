from kit import *
SUN=(1,.86,.66)
def kitchen(dark=0):
    s=start();room(-2.4,2.4,-2.4,2.6,2.5,tex('yellow_plaster',2.2,tint=(1,.97,.86)),tex('wood_floor_deck',2),tex('white_plaster_02',2));cb=mat((.62,.66,.58),.45,bump=.1);tp=tex('oak_wood_planks',1.2)
    for i in range(6):box((-2.35+i*.79,2.05,.1),(-2.35+i*.79+.77,2.6,.88),cb);box((-2.35+i*.79+.6,2.02,.7),(-2.35+i*.79+.7,2.05,.72),mat((.7,.6,.4),.25,1))
    box((-2.4,2.0,.88),(2.4,2.6,.93),tp)
    for i in(0,1,4,5):box((-2.35+i*.79,2.28,1.5),(-2.35+i*.79+.77,2.6,2.2),cb)
    box((-.72,2.55,1.15),(.72,2.59,2.1),mat((.95,.97,1),.3,emit=0 if dark else 5));[box((x-.02,2.5,1.15),(x+.02,2.6,2.1),mat((.8,.8,.78))) for x in(-.72,0,.72)]
    model('vintage_electric_kettle',(-1.3,2.3,.93),.6);model('tea_set_01',(1.3,2.3,.93),0);model('potted_plant_04',(.5,2.35,.93),0);model('vintage_microwave',(1.95,2.3,.93),0);model('round_wooden_table_01',(-.5,0,0));model('painted_wooden_chair_01',(-1.4,.1,0),-1.57);model('painted_wooden_chair_01',(.45,.2,0),1.5);model('ceramic_vase_01',(-.55,.15,.77 if 1 else 0),0,.6)
    if not dark:light('AREA',(.1,2.4,1.9),110,SUN,to=(-.3,-1,.3),size=1.3,sy=.9);light('AREA',(-2.2,-2,2.2),40,(1,.95,.88),to=(0,1,1),size=1.5)
    return s
MP={'upperarm01.L':(-10,34,0),'upperarm01.R':(-10,-34,0),'lowerarm01.L':(-55,0,0),'lowerarm01.R':(-55,0,0)}
if want('d4','d4b','d5','d9'):
    kitchen();m=mum((.55,1.45,0),0,{**MP,'head':(0,0,0)});h=m['head'];cam((-1.5,-2.1,1.5),(.3,1.4,1.1),28);take('d4');cam(tuple(h+Vector((-.1,-1.05,.02))),tuple(h+Vector((0,0,-.05))),50,f=2.8);take('d5')
    cam((-1.9,-2.2,1.55),(-.1,1,1.15),26);hide(m['root']);m=mum((.1,-.05+.75,0),math.atan2(-2.0,2.95),{**STAND,'head':(4,0,12)});take('d9')
if want('d15','d15b'):
    kitchen(1);world((.15,.2,.4),.03);m=mum((.55,1.45,0),0,{**MP},eyes=(.95,.95,.9),face=dict(smile=2.3));h=m['head'];light('SPOT',(-1.4,-1.8,.7),26,(.55,.7,1),to=tuple(h),size=1,ang=38,blend=1);cam((-1.3,-2.0,1.45),(.35,1.4,1.2),30);take('d15');cam(tuple(h+Vector((.05,-.72,-.02))),tuple(h+Vector((0,0,-.045))),50,f=2.8);take('d15b')
if want('d1','d2','d3','d6'):
    s=start();room(-2,2,-2,2.2,2.5,tex('white_plaster_02',2,tint=(.86,.93,1)),tex('laminate_floor_02',2));model('vintage_day_bed',(-1.0,1.2,0),0);model('classic_laptop',(1.25,1.75,.76),0);ds=model('WoodenTable_01',(1.2,1.75,0),0);model('wall_clock',(.35,2.17,1.7),0);model('painted_wooden_nightstand',(.35,1.9,0),0);model('alarm_clock_01',(.35,1.85,.6),.2);light('AREA',(-1.9,-.6,1.7),120,SUN,to=(.6,1.6,.8),size=1,sy=1.3);light('AREA',(1,-1.8,2.3),25,(.85,.92,1),to=(0,1,1),size=1.5)
    bl=mat((.03,.03,.04),.8);pp=mat((.9,.89,.84),.8);rd=mat((.6,.05,.04),.8);box((1.0,2.18,1.25),(1.55,2.199,1.95),pp);text('JANUARY',(1.275,2.178,1.87),.085,rd)
    for d in range(31):text(str(d+1),(1.05+(d+4)%7*.075,2.178,1.76-(d+4)//7*.075),.036,bl)
    text('dentist',(1.2,2.178,1.33),.05,mat((.05,.1,.5),.8));cam((.5,-1.7,1.5),(-.15,1.7,1.05),24);take('d1');cam((.3,.95,1.65),(.35,2.17,1.72),45,f=4);take('d2');cam((1.15,.95,1.55),(1.28,2.18,1.62),38,f=5);take('d3')
if want('d6'):
    s=start();box((-1,-1,.7),(1,1,.75),tex('oak_wood_planks',1.2));box((-.16,-.2,.75),(.16,.22,.753),mat((.92,.91,.86),.8));[text("I am fine. I am fine.",(0,.14-i*.05,.755),.03,mat((.04,.07,.35),.7),(0,0,.01*i)) for i in range(5)];light('AREA',(-1.2,.5,1.8),30,SUN,to=(0,0,.75),size=.6);hand((.16,-.13,.86),(.95,.3,.5),skin((.56,.35,.26)),curl=38,sleeve=cloth((.035,.06,.13)));pn=mat((.02,.05,.3),.25);bpy.ops.mesh.primitive_cylinder_add(radius=.004,depth=.15,location=(.055,-.02,.815),rotation=(.45,.35,0));bpy.context.object.data.materials.append(pn);cam((-.1,-.52,1.28),(.03,0,.76),40,f=4);take('d6')
def hall(N=5,dark=0):
    s=start();wl=tex('decrepit_wallpaper',1.8,tint=(1,.95,.8));fl=tex('herringbone_parquet',1.8);wt=mat((.8,.79,.74),.4)
    for i in range(N):
        y=i*4.6;room(-.95,.95,y,y+4.5,2.5,wl,fl,tex('white_plaster_02',2),skip='NS')
        for a,b in(((-.95,y+4.45,0),(-.45,y+4.6,2.5)),((.45,y+4.45,0),(.95,y+4.6,2.5)),((-.45,y+4.45,2.05),(.45,y+4.6,2.5))):box(a,b,wl)
        for a,b in(((-.52,y+4.42,0),(-.45,y+4.63,2.1)),((.45,y+4.42,0),(.52,y+4.63,2.1)),((-.52,y+4.42,2.05),(.52,y+4.63,2.12))):box(a,b,wt)
        o=box((-.45,y+4.6,0),(.45,y+4.645,2.03),wt);o.location=(.43,y+5.06,1.015);o.rotation_euler.z=math.pi/2-.12
        for x in(-.94,.94):box((x-.015,y,0),(x+.015,y+4.45,.12),wt)
        model('side_table_tall_01' ,(-.72,y+2.6,0),math.pi/2);model('hanging_picture_frame_01',(.93,y+2.4,1.5),-math.pi/2);model('ceramic_vase_02',(-.72,y+2.6,.78),0,.6);model('rubber_boots',(.7,y+3.7,0),-1.4)
        if not dark:light('AREA',(0,y+2.2,2.4),26 if i<3 else 9,(1,.84,.62),to=(0,y+2.2,0),size=.4)
    return s
if want('d7','d8'):hall();cam((0,.2,1.5),(0,9,1.25),24);take('d7');cam((.1,.5,1.35),(0,9,1.35),17,roll=5);take('d8')
def bath(lit=1):
    s=start();room(-1.5,1.5,0,3,2.5,tex('long_white_tiles',1.4),tex('blue_floor_tiles_01',1.6),tex('white_plaster_02',2));wt=mat((.8,.8,.77),.3);box((.35,2.95,0),(1.2,3.02,2.05),wt);box((-1.45,1.0,0),(-.75,2.95,.55),mat((.9,.9,.9),.12));box((-1.38,1.08,.5),(-.82,2.87,.56),mat((.55,.57,.58),.2));box((-1.4,2.9,.55),(-.7,2.94,2.1),cloth((.35,.5,.55)))
    if lit:light('AREA',(0,.1,2.15),26,(1,.97,.92),to=(0,1.4,1.2),size=.9,sy=.1);light('AREA',(0,1.5,2.45),22,(1,.96,.9),to=(0,1.5,0),size=.6)
    return s
UP={'upperarm01.L':(-20,-8,0),'lowerarm01.L':(-20,-118,0)}
HU={'upperarm01.L':(-28,22,0),'lowerarm01.L':(-118,0,0),'wrist.L':(-25,0,0)}
if want('d10','d11','d12','d13','d14','d16','d17','d18'):
    bath();BR={'upperarm01.R':(-50,-12,0),'lowerarm01.R':(-85,0,-45)};c=lambda z=1.5,y=.06:cam((0,y,z),(.02,1.1,1.47),26);b=boy((.02,.95,0),0,BR);c();take('d10');hide(b['root']);b=boy((.02,.95,0),0,HU);c();take('d11');cam((.16,.3,1.5),(.1,1,1.5),38);take('d12');hide(b['root']);b=boy((.02,.78,0),0,{**HU,'head':(6,0,0)},eyes=(.95,.95,.92));c();take('d13');hide(b['root'])
    b=boy((.02,.74,0),0,{'head':(10,0,4),'neck01':(4,0,0)});cam((.02,.12,1.6),(.03,.78,1.58),38,f=3);take('d18');hide(b['root']);b=boy((.02,1.0,0),.25,BR);cam((-.25,.06,1.35),(.1,1.1,1.45),28);take('d16');hide(b['root'])
if want('d14'):
    bath(0);world((.1,.14,.3),.05);o=box((.42,3.03,.0),(1.15,3.05,2.0),mat((1,.8,.55),.3,emit=1.2));light('AREA',(.78,2.9,1.2),30,(1,.8,.55),to=(.3,0,1),size=.5,sy=1.6);boy((.72,2.45,0),math.pi,{'upperleg01.L':(-18,0,0),'upperleg01.R':(14,0,0)});cam((0,.06,1.5),(.25,2,1.3),24);take('d14')
if want('d17'):
    bath(0);light('AREA',(0,.1,2.15),9,(.75,.85,1),to=(0,1.0,1.2),size=.9,sy=.1);boy((.02,.8,0),0,{**HU,'head':(12,0,0)},eyes=(.95,.95,.92),face=dict(smile=1.3));cam((0,.1,1.5),(.03,.85,1.52),30);take('d17')
