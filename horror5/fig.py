import sys
from kit import *
w=sys.argv[1];reset((480,540),20);box((-4,-4,-.1),(4,4,0),tex('concrete_floor',2));box((-4,1.6,0),(4,1.7,4),tex('plastered_wall',2))
light('AREA',(2,-2,2.6),55,(1,.93,.85),to=(0,0,1),size=.8);light('AREA',(-2.5,-1,1.6),12,(.5,.65,1),to=(0,0,1),size=1)
bk=mat((.02,.015,.012),.5)
if w=='coat':human(pose={**STAND,'neck01':(8,0,7),'head':(6,0,5)},rot=math.pi,skin=skin(),top=cloth((.045,.04,.04)),legs=cloth((.03,.03,.035)),skirt=cloth((.045,.04,.04)),hair=None,height=1.88);cam((0,-3.6,1.5),(0,0,1.0),40)
if w=='mum':h=human(sex='female',pose=STAND,skin=skin((.6,.38,.29)),top=cloth((.5,.2,.18)),skirt=cloth((.1,.1,.2)),hair=mat((.05,.025,.012),.4),face=dict(smile=1.3));cam(tuple(h['head']+Vector((.05,-.75,0))),tuple(h['head']+Vector((0,0,-.03))),50)
if w=='scream':h=human(sex='female',pose={**STAND,'jaw':(34,0,0),'head':(-4,0,6)},stretch={'jaw':1.5},skin=skin(pale=.9,wet=.6),hair=mat((.01,.01,.01),.3),eyes=(.9,.9,.85));cam(tuple(h['head']+Vector((0,-.5,-.05))),tuple(h['head']+Vector((0,0,-.05))),40)
if w=='crawl':human(pose={'root':(78,0,0),'upperleg01.L':(-95,0,-25),'upperleg01.R':(-95,0,25),'lowerleg01.L':(75,0,0),'lowerleg01.R':(75,0,0),'upperarm01.L':(-65,40,-20),'upperarm01.R':(-50,-40,10),'lowerarm01.L':(-15,0,0),'lowerarm01.R':(-10,0,0),'neck01':(-35,0,0),'head':(-35,0,35)},stretch={'upperarm01.L':1.5,'upperarm01.R':1.5,'lowerarm01.L':1.6,'lowerarm01.R':1.6,'neck02':1.5},skin=skin(pale=.8,wet=.5),hair=bk);cam((.8,-3.2,1),(0,-.2,.6),35)
if w=='sheet':seated(-.5,0,.3,cloth((.6,.6,.57)),1);lying(.9,0,.5,cloth((.6,.6,.57)),2);box((.43,-1,0),(1.37,1,.5),cloth((.3,.3,.28)));cam((.3,-3,1.5),(.3,0,.6),35)
if w=='hand':
    h=human(pose={},skin=skin(),top=None,hair=None);M=h['body'];P=[v.co for v in M.data.vertices];hx=max(P,key=lambda v:v.x);print(hx);cam((hx.x+.02,hx.y-.45,hx.z+.12),tuple(hx-Vector((.07,0,-.02))),45)
shot(f'/tmp/claude-0/s/919141991373/scratchpad/f_{w}.png')
