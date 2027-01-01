from kit import *
W=tex
def corridor(states=()):
    s=start();room(-1.3,1.3,-2,22,2.7,tex('peeling_painted_wall',2.2),tex('old_linoleum_flooring_01',2),tex('damaged_plaster',2));dr=mat((.16,.2,.17),.5,bump=.15)
    for y in(2,6,10,14,18):
        for x in(-1.3,1.3):box((x-.03,y,0),(x+.03,y+1,2.05),dr);box((x-.05,y-.08,0),(x+.05,y,2.13),mat((.3,.3,.27)))
    for x in(-1.25,1.25):box((x-.02,-2,.85),(x+.02,22,.98),mat((.2,.14,.09),.4))
    model('wheelchair_01',(.55,7.5,0),2.6);model('wooden_crate_02',(-.9,4.6,0),.4);model('metal_trash_can',(.95,11.2,0))
    light('AREA',(-1.1,16.5,1.6),45,(.4,.6,1),to=(1,15,0),size=1,sy=1.6);light('AREA',(0,21.9,1.6),60,(.45,.62,1),to=(0,10,.5),size=1.2);return s
if want('b1','b2','b15','b15b'):
    corridor();t=light('SPOT',(.15,-1.6,1.3),150,(1,.9,.74),to=(0,9,.9),size=1,ang=40,blend=.9);cam((0,-1.7,1.5),(0,9,1.2),24);take('b1');cam((-.5,3.2,1.2),(.5,8.5,.9),30);t.location=(-.4,3.3,1.4);aim(t,(.5,8,.8));take('b2')
    sh=cloth((.5,.5,.47));g=seated(0,17,0,sh,3,0,h=1.75);g.scale=(1.15,.9,1);cam((.1,4,1.3),(0,17,1.1),30,roll=5);t.location=(.3,4,1.3);aim(t,(0,17,1));t.data.energy=420;take('b15');cam((-.2,1,1.0),(.3,12,1.5),22,roll=-9);take('b15b')
BY=(2.6,6.2,9.8)
def ward():
    s=start();room(-3.5,3.5,0,12.5,3.1,tex('blue_plaster_weathered',2.4),tex('worn_tile_floor',2.2),tex('damaged_plaster',2.5));R=dict(call=[],empty=[],body=[],sit=[],bed=[])
    fr=model('old_bed_frame',(0,-30,0));mt=cloth((.36,.34,.27));sh=cloth((.55,.55,.5));ns=model('painted_wooden_nightstand',(0,-30,0))
    bb=[o for o in fr.children_recursive if o.type=='MESH'];bpy.context.view_layer.update();cs=[o.matrix_world@Vector(c)-fr.location for o in bb for c in o.bound_box];R['dim']=[(min(c[i] for c in cs),max(c[i] for c in cs)) for i in range(3)];print('bed',R['dim'])
    for i,(sd,y) in enumerate([(a,b) for b in BY for a in(-1,1)]):
        r=-sd*math.pi/2;dup(fr,(sd*2.3,y,0),r);box((sd*2.3-.98,y-.44,.5),(sd*2.3+.98,y+.44,.64),mt);dup(ns,(sd*3.2,y-.85,0),r)
        R['body'].append([lying(sd*2.3,y,.645,sh,i,rot=r)]);R['empty'].append([lying(sd*2.3,y,.645,sh,i+20,body=0,rot=r)] if i in(1,4) else []);R['sit'].append([seated(sd*2.45,y,.6,sh,i+5,rot=math.atan2(-sd*2.45,(y-1.2)) ,h=.95,lean=.25)])
        e=box((sd*3.5-.04,y-.05,1.95),(sd*3.5+.04,y+.05,2.05),mat((1,.06,.03),.3,emit=25));l=light('POINT',(sd*3.3,y,2.0),26,(1,.08,.04),size=.05);R['call'].append([e,l])
    for y in(4.4,8):
        for k in range(1):box((3.44,y-.6,1.1),(3.49,y+.6,2.5),mat((.25,.4,.65),.3,emit=.5));box((3.42,y-.02,1.1),(3.5,y+.02,2.5),mat((.5,.5,.48)));box((3.42,y-.6,1.78),(3.5,y+.6,1.82),mat((.5,.5,.48)));R.setdefault('win',[]).append(light('AREA',(3.3,y,1.8),75,(.42,.6,1),to=(-2,y,.3),size=1.2,sy=1.4))
    model('wheelchair_01',(-.5,7.8,0),.7);model('standing_picture_frame_01',(3.15,8.95,.62),-math.pi/2+.3);model('wooden_crate_01',(-3.0,11.8,0),.2)
    R['t']=light('SPOT',(.2,.5,1.35),170,(1,.9,.74),to=(0,8,.7),size=1,ang=52,blend=.9);hide(*[x for k in('call','body','sit') for g in R[k] for x in g]);return s,R
V=('b3','b4','b5','b6','b7','b8a','b8b','b10','b11','b12','b13','b14','b14b')
if want(*V):
    s,R=ward();N=lambda k:[x for g in R[k] for x in g];t=R['t']
    cam((0,.25,1.55),(0,9,.9),22);take('b4');t.data.energy=0;take('b3')
    show(*R['call'][5]);cam((-.9,4.2,1.5),(2.7,10.2,1.1),30);t.data.energy=60;t.location=(-.9,4.2,1.3);aim(t,(2.5,9.8,.7));take('b5');cam((1.1,8.9,1.35),(3.3,9.6,1.25),30,f=4);take('b6');hide(*R['call'][5])
    show(*R['call'][0]);cam((.9,9.2,1.5),(-2.6,2.6,1.1),28);t.location=(.9,9.2,1.3);aim(t,(-2.2,3,.6));take('b7');show(*N('call'));cam((0,.25,1.9),(0,9,1.0),20,roll=-4);t.data.energy=0;take('b8a');cam((0,11.9,1.1),(0,2,1.2),18,roll=7);take('b8b')
    hide(*N('call'),*N('empty'));show(*N('body'));t.location=(.2,.5,1.35);t.data.energy=170;aim(t,(0,8,.7));cam((0,.25,1.55),(0,9,.9),22);take('b10');cam((1.2,4.9,1.05),(2.5,6.3,.78),35,f=4);t.location=(.8,4.6,1.4);aim(t,(2.3,6.2,.7));t.data.energy=45;take('b11')
    cam((-.5,8.6,.95),(3.0,9.8,.72),35,f=3);t.location=(-.5,8.3,1.3);aim(t,(2.6,9.8,.7));take('b12');cam((.1,3.4,1.5),(-2.3,9.8,.8),28);t.data.energy=0;take('b13')
    hide(*N('body'));show(*N('sit'));t.location=(.1,.4,1.5);aim(t,(0,7,1));t.data.energy=330;cam((0,.5,1.45),(0,8,1.0),21);take('b14');cam((.2,4.3,1.35),(2.45,6.2,1.25),32);t.location=(-.6,3.9,.5);aim(t,(2.45,6.2,1.35));t.data.energy=120;take('b14b')
if want('b16','b18'):
    s=start();room(-3,3,0,6,3,skip='S',wall=tex('painted_plaster_wall',2.2,tint=(.9,.9,.8)),floor=tex('old_linoleum_flooring_01',2));light('AREA',(.4,-.2,2.4),170,(1,.97,.9),to=(0,4,1),size=.5);world((.5,.5,.5),.2);fr=model('old_bed_frame',(-2,5,0),0);dup(fr,(2,5,0),0)
    ms=lambda c:cloth(c);old=dict(age='old');gz=[(.6,.55,.6),(.35,.4,.5),(.55,.5,.4),(.4,.42,.42),(.5,.38,.4)];P=[(-1.35,3.2,'female'),(-.72,3.35,'male'),(.72,3.3,'male'),(1.35,3.2,'female'),(-.25,4.0,'male')]
    model('wheelchair_01',(0,2.9,0),0);human('old','female',pose={**SIT,'upperarm01.L':(-20,40,0),'upperarm01.R':(-20,-40,0)},loc=(0,3.05,.05),skin=skin((.6,.42,.34)),top=cloth((.62,.55,.6)),legs=cloth((.62,.55,.6)),hair=('short',(.6,.6,.58)),height=1.55,face=dict(smile=1.2))
    for i,(x,y,sx) in enumerate(P):human('old',sx,pose={**STAND,'head':(2,0,(-5,3,6,-3,2)[i])},loc=(x,y,0),skin=skin((.58,.41,.33)),top=ms(gz[i]),legs=ms(gz[i]) if sx=='male' else ms(gz[i]),skirt=ms(gz[i]) if sx=='female' else None,hair=('short',(.5,.5,.48)),height=(1.56,1.68,1.72,1.52,1.76)[i],face=dict(smile=.5))
    boy((.42,4.75,0),0,{'head':(4,0,0)},height=1.86);cam((0,-.5,1.35),(0,3.6,1.05),38);take('b16');cam((.3,2.55,1.62),(.45,4.75,1.66),60);take('b18')
