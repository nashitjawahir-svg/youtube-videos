from kit import *
g=random.Random(5)
def rack(x,y,rot=0,L=1.5,seed=0):
    q=random.Random(seed);ch=mat((.6,.6,.62),.2,1);R=bpy.data.objects.new('rack',None);bpy.context.collection.objects.link(R);O=[box((-L/2,-.015,1.42),(L/2,.015,1.45),ch)]+[box((s*L/2-.015,-.015,0),(s*L/2+.015,.015,1.45),ch) for s in(-1,1)]+[box((s*L/2-.02,-.28,.02),(s*L/2+.02,.28,.05),ch) for s in(-1,1)]
    pal=[(.05,.06,.09),(.3,.28,.25),(.12,.03,.03),(.5,.48,.44),(.03,.03,.03),(.1,.14,.12),(.35,.25,.15)];n=int(L/.06)
    for i in range(n):
        c=cloth(pal[q.randrange(7)] if i%4==0 or i==0 else c0);c0=pal[q.randrange(7)] if i%4==0 else c0;xx=-L/2+.05+i*(L-.1)/n;h=q.uniform(.75,1.0);u=np.linspace(-1,1,16);v=np.linspace(0,1,14);U,V=np.meshgrid(u,v);wd=.10+.14*np.minimum(1,V*7)+.03*V;Y=U*wd;Z=1.4-V*h-.05*np.abs(U)*(V<.2);X=xx+.022*np.sin(U*7+V*3+i)*(.3+V)+q.uniform(-.01,.01);O.append(surf(np.stack([X,Y,Z],-1),c,'cl',1,.012))
    for o in O:o.parent=R
    R.location=(x,y,0);R.rotation_euler.z=rot;return R
def shop():
    s=start();room(-5,5,0,16,3,tex('white_plaster_02',2.5,tint=(.8,.82,.8)),tex('large_grey_tiles',2.4),tex('grey_plaster',2,tint=(.6,.6,.6)));R=dict(rows=[[],[],[]],d=[]);tu=mat((.86,.95,1),.3,emit=9);hs=mat((.5,.5,.5),.4)
    for r,ys in enumerate(((1.8,4.2),(6.8,9.2),(11.6,14))):
        for y in ys:
            for x in(-2.5,2.5):box((x-.16,y-.66,2.93),(x+.16,y+.66,3),hs);R['rows'][r]+=[box((x-.05,y-.6,2.89),(x+.05,y+.6,2.93),tu),light('AREA',(x,y,2.87),42,(.84,.95,1),to=(x,y,0),size=.2,sy=1.2)]
    for i,(x,y,a) in enumerate([(-3.4,2.8,0),(3.4,3.2,0),(-3.2,6.4,.2),(3.3,7.2,-.2),(-1.5,10.6,1.57),(3.2,11.5,0),(-3.4,13.5,0),(.9,13.8,0)]):rack(x,y,a,1.7,i)
    for x in(-4.6,4.6):
        for y in(5,9.5):model('wooden_display_shelves_01',(x,y,0),-math.copysign(math.pi/2,x))
    model('CashRegister_01',(-4.1,1.0,1.0));box((-4.9,.6,0),(-3.3,1.4,1.0),tex('dark_planks',1.5));model('cardboard_box_01',(2.2,1.4,0),.4);gl=mat((.72,.71,.68),.22)
    pal=[((.05,.06,.1),(.02,.02,.02)),((.3,.05,.05),(.05,.05,.07)),((.4,.38,.33),(.1,.08,.06)),((.08,.12,.1),(.03,.03,.03))]
    PO=[{},{'upperarm01.R':(0,5,-10),'lowerarm01.R':(-70,0,0),'head':(0,0,18)},{'upperarm01.L':(15,42,0),'upperleg01.L':(-12,0,0),'head':(0,0,-20)},{'upperarm01.L':(0,10,10),'lowerarm01.L':(-60,0,0),'head':(-4,0,10)}]
    B=[human(sex=('female','male')[i%2],pose={**STAND,**PO[i]},skin=gl,top=cloth(pal[i][0]),legs=cloth(pal[i][1]),eyes=(.72,.71,.68),iris=None,height=1.8,loc=(0,-30,0))['root'] for i in range(4)]
    SP=[(-1.9,4.6,.3),(1.8,5.4,-.3),(-2.2,8.2,.2),(2.0,9.0,-.2),(-.9,11.6,.1),(1.5,12.4,-.1),(-3.9,11,.5),(3.9,13.3,-.5),(-2.1,14.6,.2),(2.6,15.0,-.2),(.2,15.2,0)]
    R['d']=[dup(B[i%4],(x,y,0),a) for i,(x,y,a) in enumerate(SP)];hide(*B)
    R['she']=lambda loc,rot,**k:human(sex='female',pose={**STAND,**k.pop('pose',{})},skin=mat((.62,.60,.56),.25,bump=.15,bs=300),top=cloth((.55,.54,.5)),legs=cloth((.55,.54,.5)),skirt=cloth((.55,.54,.5)),eyes=(.62,.6,.56),iris=None,height=k.pop('height',2.02),loc=loc,rot=rot,hair=k.pop('hair',None),**k)
    return s,R
V=('o1','o4','c2','c3','c6','c5','c9','c12','c14','c15','c16a','c16b','c16c','c20','c21','cdark')
if want(*V):
    s,R=shop();A=lambda r:show(*[x for i in r for x in R['rows'][i]])or hide(*[x for i in range(3) if i not in r for x in R['rows'][i]]);f=cam((0,.35,1.6),(0,11,1.15),22);take('o1')
    a=R['she']((.55,10.2,0),.05,pose={'head':(0,0,0)});take('o4');cam((-3.6,.5,2.5),(1.5,10,.7),22);take('c2');hide(a['root']);take('c3')
    b=R['she']((1.1,8.0,0),math.pi*.86);cam((-.5,2.6,1.55),(1.0,8,1.25),35,f=4);take('c6');hide(b['root']);boy((-.9,1.9,0),math.pi,{'upperarm01.R':(0,65,0)});cam((.1,.3,1.65),(-.5,8,1.25),24);take('c5')
    for o in list(bpy.data.objects):
        if o.name.startswith('human') and abs(o.location.x+.9)<.01 and abs(o.location.y-1.9)<.01:hide(o)
    c=R['she']((.5,5.2,0),.04,pose={'head':(8,0,0)});cam((-.1,1.3,1.5),(.5,5.2,1.35),35,f=4);take('c9');A(());world((.3,.5,.45),.02);cam((0,.35,1.6),(0,11,1.15),22);hide(c['root']);take('cdark')
    A((0,1,2));world((0,0,0),0);cam((3.2,.7,1.2),(-1.2,8,1.2),24);take('c12');hide(*R['d'][:3]);A((2,));cam((0,.35,1.6),(0,11,1.15),22);take('c14')
    d=R['she']((.35,12.9,0),0);take('c15');hide(d['root']);d=R['she']((.3,9.3,0),0,pose={'upperleg01.L':(-22,0,0),'upperleg01.R':(15,0,0),'head':(6,0,8)});A((1,2));take('c16a');hide(d['root']);d=R['she']((.2,5.0,0),0,pose={'upperleg01.R':(-22,0,0),'upperleg01.L':(15,0,0),'head':(10,0,-14)});A((0,1,2));take('c16b')
    hide(d['root']);d=R['she']((.1,2.6,0),0,pose={'head':(12,0,16),'neck01':(6,0,8)});cam((0,.35,1.6),(.05,5,1.55),24);take('c16c');hide(d['root']);show(*R['d'])
    cam((-3.7,.35,2.75),(1.2,9,.3),20);k=dup(R['d'][0],(.3,4.2,0),.1);take('c20')
    e=boy((0,3.2,0),0,{'head':(0,0,0)},skin=mat((.72,.71,.68),.22),hair=None,eyes=(.72,.71,.68),iris=None,top=cloth((.05,.06,.1)));hide(k);text('SAM',(.11,3.2-.187,1.349),.028,mat((.03,.03,.04)));text('here to help',(.11,3.2-.187,1.367),.009,mat((.5,.05,.05)));bd=box((.07,3.2-.185,1.335),(.15,3.2-.15,1.375),mat((.95,.95,.9),.3));cam((.15,2.05,1.52),(.02,3.2,1.47),45,f=3.5);take('c21')
if want('c18'):
    s=start();box((-3,3,0),(3,3.1,3),mat((.02,.02,.02)));h=human(sex='female',pose={**STAND,'jaw':(40,0,0),'head':(9,0,11),'neck01':(4,0,4)},stretch={'jaw':2.0},skin=mat((.6,.58,.54),.22,sss=.05,bump=.3,bs=260),top=cloth((.4,.39,.36)),eyes=(.004,.004,.004),iris=None);p=h['head']
    for sx in(-1,1):pass
    light('SPOT',tuple(p+Vector((.12,-.55,-.22))),14,(1,.96,.9),to=tuple(p),size=.5,ang=75);cam(tuple(p+Vector((0,-.37,-.10))),tuple(p+Vector((0,0,-.07))),30);take('c18')
