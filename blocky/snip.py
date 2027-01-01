"""10 second test clip: Pip's small pet. snip.py <first> <last> [step] -> out/snip/f/####.png (24 fps)"""
import sys,json,os,math
a=sys.argv[1:];sys.argv=['x'];from cast import *
from mathutils import Vector
J=json.load(open(D+'out/snip/t.json'));Mk=J['marks'];lev=J['lev'];Q,BK,END=J['quack'],J['bonk'],J['end'];LM=max(lev)
W_=int(os.environ.get('W',720));s=reset((W_,W_*16//9),int(os.environ.get('SPP',10)));s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.render.threads_mode='FIXED';s.render.threads=int(os.environ.get('TH',2));s.cycles.adaptive_threshold=.1;s.view_settings.look='AgX - High Contrast';s.view_settings.exposure=.05
world((.16,.48,1),.85)
sun=bpy.data.lights.new('sun','SUN');so=bpy.data.objects.new('sun',sun);bpy.context.collection.objects.link(so);so.rotation_euler=(math.radians(48),0,math.radians(-34));sun.energy=3.7;sun.color=(1,.92,.78);sun.angle=.05
G=lambda c,r=.8:mat(c,r)
# garden and house
box((-60,-30,-.2),(60,90,0),G((.13,.42,.07)));R0=emp(None)
for i in range(7):B(R0,(-3.3+.12*math.sin(i*2),3.4-i*1.15,.01),(1.25,.95,.08),G((.55,.50,.45)),.04)
wall=G((.93,.70,.42));box((-7,5.2,0),(-.4,9.5,3.5),wall);rf=G((.60,.10,.08))
for sg in(-1,1):B(R0,(-3.7,7.35+sg*1.3,4.45),(7.4,3.3,.22),rf,.05,(-sg*-38*-1 if False else sg*-38,0,0))
B(R0,(-3.7,7.35,3.9),(6.5,2.6,1.3),wall,.02)
B(R0,(-3.3,5.17,1.25),(1.35,.12,2.5),G((.95,.95,.92)),.02);B(R0,(-3.3,5.10,1.2),(1.1,.1,2.3),G((.07,.30,.42)),.03);B(R0,(-2.9,5.02,1.15),(.1,.1,.1),mat((.9,.7,.2),.3,1),.04);B(R0,(-3.3,4.9,.06),(1.7,.8,.14),G((.6,.58,.55)),.03)
for x in(-5.6,-1.35):
    B(R0,(x,5.17,1.75),(1.35,.12,1.45),G((.95,.95,.92)),.02);B(R0,(x,5.12,1.75),(1.1,.1,1.2),mat((.22,.45,.62),.15),.01);B(R0,(x,5.05,1.75),(.07,.1,1.2),G((.95,.95,.92)),.01);B(R0,(x,4.95,.95),(1.4,.3,.22),G((.45,.2,.1)),.03)
    for j in range(5):B(R0,(x-.5+j*.25,4.92,1.13),(.17,.17,.17),G(((.9,.1,.25),(.95,.7,.1),(.9,.35,.7))[j%3]),.06)
for i in range(-9,14):B(R0,(i*1.1,10.5,.65),(.9,.12,1.3),G((.94,.93,.9)),.05)
for x,y,h in((-9,13,1.2),(-1,15,1.5),(6.8,13,1.3),(11,16,1.7),(3,19,1.6)):
    B(R0,(x,y,h),(.7,.7,2*h),G((.28,.14,.06)),.05);B(R0,(x,y,2.6*h+.6),(3.1,3,2.4),G((.09,.36,.09)),.3);B(R0,(x+.2,y,2.6*h+2.2),(2.1,2,1.4),G((.12,.43,.10)),.25)
cl=mat((1,1,1),1,emit=.35)
for x,y,z in((-9,40,17),(7,46,23),(15,40,12),(-1,50,29)):
    for j,(u,w) in enumerate(((0,5),(2.4,3.6),(-2.4,3.2))):B(R0,(x+u,y,z+(.7 if j==0 else 0)),(w,2.4,2.2),cl,.5)
for x,y in((-2.3,1.4),(-2.6,-3),(-.1,2.6),(4.9,-1.6),(-4.6,1.2),(1.9,-3.4)):
    for j in range(3):B(R0,(x+j*.22,y+.1*(j%2),.12),(.035,.035,.3),G((.1,.35,.07)),.01);B(R0,(x+j*.22,y+.1*(j%2),.29),(.13,.13,.1),G(((.95,.9,.9),(.95,.75,.1),(.85,.3,.6))[j]),.04)
# the small pet
Y=G((.98,.66,.02),.7);O_=G((.95,.27,.02),.5);DK=emp(None,(2.6,3.2,0));DB=emp(DK,(0,0,1.1))
B(DB,(0,.2,1.9),(5,5.4,3.7),Y,.95);B(DB,(0,3,3.2),(2.4,1.3,1.5),Y,.4,(-28,0,0));DW=[]
for x in(-1,1):w=emp(DB,(x*2.5,-.6,2.9));DW.append(w);B(w,(x*.12,1.0,-.9),(.45,3.3,2),G((.93,.55,.01),.7),.2)
for x in(-1.1,1.1):B(DK,(x,-.2,.6),(.5,.5,1.2),O_,.1);B(DK,(x,-1,.14),(1.5,2.1,.28),O_,.1)
DH=emp(DB,(0,-1.5,3.5));B(DH,(0,0,1.4),(3,2.9,3),Y,.75)
for j,(x,r) in enumerate(((-.25,-16),(0,0),(.27,18))):B(DH,(x,.1,3.05),(.2,.25,.75),Y,.09,(0,r,0))
B(DH,(0,-1.95,1.12),(1.75,1.35,.36),O_,.15);JW=emp(DH,(0,-1.4,.92));B(JW,(0,-.48,-.08),(1.5,1.1,.24),mat((.80,.16,.02),.5),.1);DE=[]
for x in(-.85,.85):
    ev=emp(DH,(x,-1.43,1.95));DE.append(ev);B(ev,(0,0,0),(.50,.14,.72),mat((.01,.01,.015),.15),.24);B(ev,(.10,-.07,.18),(.17,.05,.2),mat((1,1,1),.4,emit=1),.08)
mi=milo((-.9,-1.2,0));mu=mum((-3.3,4.2,0));pi=pip((1.4,-2.2,0),s=.72)
IM={};ALL={'milo':'rabks','mum':'rabk','pip':'rabk'};C=dict(milo=mi,mum=mu,pip=pi)
for c,ks in ALL.items():
    for k in ks:IM[c,k]=facemat(f'{c}_{k}')
def rot(o,x=0,y=0,z=0):o.rotation_euler=[math.radians(q) for q in(x,y,z)]
ss=lambda x:(lambda u:u*u*(3-2*u))(min(1,max(0,x)))
def pop(t,t0,d=.28): # wind-up, overshoot, settle
    u=(t-t0)/d
    return 0 if u<=0 else 1+math.exp(-4.2*u)*(-math.cos(6.5*u)) if u<3 else 1
mix=lambda a,b,k:a+(b-a)*k
BL=dict(milo=(.75,2.6,4.95,6.95),mum=(2.35,4.7),pip=(1,3.95,5.8))
def face_(c,t):
    who=dict(milo='hero',mum='mum',pip='girl')[c];k='r'
    for w,a_,b_ in Mk:
        if w==who and a_<=t<b_:
            l=lev[min(len(lev)-1,int(t*12)*2)]/LM;k='r' if l<.10 else 'a' if l<.42 else 'b'
    if any(0<=t-x<.11 for x in BL[c]):k='k'
    if c=='milo' and (Q-.35<t<Mk[3][1]-.02 or t>BK-.3) :k='s'
    if c=='milo' and BK<=t<BK+.3:k='k'
    C[c]['F'].material_slots[0].material=IM[c,k]
cm=cam((0,-5,2),(0,0,1),40);S2,S3,S5=Mk[1][1]-.06,Mk[2][1]-.07,Mk[3][1]-.12;CR=Mk[2][2]-.02
def put(l,to,mm,roll=0):
    cm.location=l;cm.rotation_euler=(Vector(to)-Vector(l)).to_track_quat('-Z','Y').to_euler();cm.rotation_euler.rotate_axis('Z',math.radians(roll));cm.data.lens=mm
def pose(f):
    t=f/24;br=lambda p,a=.012:1+a*math.sin(2*math.pi*(t/1.9+p))
    for c,p in(('milo',0),('mum',.3),('pip',.6)):C[c]['T'].scale=(1,1,br(p));face_(c,t)
    sh=math.exp(-(t-Q)*5)*math.sin((t-Q)*52) if t>=Q else 0;jolt=max(0,pop(t,Q+.04,.2)) if t>Q else 0;wind=ss((t-Q)/.08)*(1-ss((t-Q-.55)/.3))
    # Milo
    mi['R'].location=(-.9 if t<S3 or t>=S5 else -.55,-1.2,0);tk=.5*math.sin(t*7.5) if t<1.5 else 0
    if t<S3:
        g=pop(t,.12)*(1-ss((t-1.25)/.3));rot(mi['R'],0,0,18);rot(mi['N'],-3*g+3*tk,-5+3*math.sin(t*3),4*math.sin(t*2.3));rot(mi['A'][1],-78*g+7*tk,0,-22*g);rot(mi['A'][0],-52*g-6*tk,0,18*g);rot(mi['T'],0,2*math.sin(t*3),0)
    elif t<S5:
        k=pop(t,CR+.34,.3);rot(mi['R'],8*wind,0,22*k+14);rot(mi['N'],-26*k-5*wind,0,30*k);rot(mi['A'][0],-30*wind,35*wind+4,0);rot(mi['A'][1],-30*wind,-35*wind-4,0);rot(mi['T'],-4*k+9*wind,0,0)
    else:
        u=t-S5;k=pop(t,S5+.12,.3);b=math.exp(-(t-BK)*6)*math.cos((t-BK)*17) if t>=BK else 0;rot(mi['R'],0,0,0);rot(mi['N'],2*math.sin(u*9)*(t<BK-.2)+(6*b if t>BK else 0),7*k,-6*k);rot(mi['T'],0,0,0)
        rot(mi['A'][0],-12,8+20*k-16*ss((u-.95)/.25),0);rot(mi['A'][1],-12,-8-20*k+16*ss((u-.95)/.25),0)
        q=(1-.17*ss((t-BK)/.05)+.05*b*(t>BK+.05)) if t>=BK-.02 else 1;mi['R'].scale=(1+(1-q)*.5,1+(1-q)*.5,q)
    if t<S5:mi['R'].scale=(1,1,1)
    # Mum
    if t<S3:
        mu['R'].location=(-3.3,4.2,0);w=pop(t,S2+.1,.3);wg=math.sin((t-S2)*15)*w if S2+.25<t<Mk[1][2] else 0
        rot(mu['R'],0,0,8);rot(mu['N'],4*math.sin((t-S2)*6)*w,5*w,10*w);rot(mu['A'][1],-98*w,0,-10*w+15*wg);rot(mu['A'][0],0,34*w,0);rot(mu['T'],3*w,0,4*w)
        if t<S2:rot(mu['A'][1],0,-150+16*math.sin(t*11),0)
    else:
        k=pop(t,CR+.42,.3);mu['R'].location=(-1.95,.6,0);rot(mu['R'],9*wind,0,40*k);rot(mu['N'],-28*k,0,22*k);rot(mu['A'][0],-150*ss((t-Q-.25)/.2),0,24);rot(mu['A'][1],-150*ss((t-Q-.25)/.2),0,-24);rot(mu['T'],8*wind,0,0)
    # Pip barely moves, points behind her
    k=pop(t,Mk[2][2]-.28,.3);rot(pi['R'],2*wind,0,0);rot(pi['N'],-3+2*math.sin(t*2),3*math.sin(t*1.3),0);rot(pi['A'][0],0,4,0);rot(pi['A'][1],0,-4-118*k,0)
    # duck
    DK.location=(2.6,3.2,0);DB.scale=(1+.01*math.sin(t*2.6),1,1+.014*math.sin(t*2.6+1));rot(DB);qk=ss((t-Q)/.05)*(1-ss((t-Q-.5)/.16));pre=ss((t-Q+.42)/.25)*(1-ss((t-Q)/.06))
    look=pop(t,CR+.45,.35);rot(DH,18*look-14*pre+12*qk,9*look*(1-qk),-9*look);rot(JW,34*qk);fl=qk*abs(math.sin((t-Q)*22))
    for o,x in zip(DW,(-1,1)):rot(o,0,x*-46*fl,0)
    bl=1
    for x in(CR+.95,Q+.95,S5+.45,S5+1.25):
        if 0<=t-x<.16:bl=.1
    if t>=S5:
        u=t-S5;dn=ss((t-BK+.34)/.3);DK.location=(-.74,mix(4.7,2.5,dn),mix(-2.95,-2.35,ss((t-BK+.42)/.24))-.74*ss((t-BK+.12)/.12));mu['R'].location=(-9,0,0);rot(DB);rot(DH,4+5*dn,8*math.sin(u*2.1)*(1-dn),0);rot(JW,20*(BK+.16<=t<BK+.3))
    for o in DE:o.scale=(1,1,bl)
    # camera
    if t<S2:k=ss(t/S2);put((.55,mix(-4.5,-4.95,k),1.62),(-.95,-1.2,1.6),48)
    elif t<S3:k=ss((t-S2)/(S3-S2));put((mix(-2.3,-2.45,k),mix(-.7,-.25,k),1.75),(-3.28,4.2,1.72),50)
    elif t<S5:
        k=ss((t-CR)/.85);z=ss((t-S3)/(CR-S3+.01))*.12;put((mix(1.45,.5,k),mix(-4.75+z,-12.0,k)-.25*max(0,t-CR-.85),mix(1.15,1.75,k)),(mix(1.42,.95,k)+.10*sh,mix(-2.2,1.2,k),mix(1.20,3.45,k)+.16*sh),mix(44,34,k),.8*sh)
    else:k=ss((t-S5)/(END-S5));b=math.exp(-(t-BK)*9)*math.sin((t-BK)*50) if t>BK else 0;put((-.8,mix(-6.1,-5.75,k),1.5),(-.75,-1.2,2.12+.03*b),42)
if __name__=='__main__':
    os.makedirs(D+'out/snip/f',exist_ok=True);A=[int(x) for x in a[0].split(',')] if ',' in a[0] else range(int(a[0]),int(a[1]),int(a[2]) if len(a)>2 else 1)
    for f in A:
        p=D+f'out/snip/f/{f:04d}.png'
        if os.environ.get('FORCE') or not os.path.exists(p):pose(f);bpy.context.view_layer.update();shot(p+'.tmp.png');os.replace(p+'.tmp.png',p)
