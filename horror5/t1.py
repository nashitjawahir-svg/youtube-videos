from kit import *
s=reset((960,540),48)
room(-2.4,2.4,-4,4,2.9,tex('decrepit_wallpaper',1.6),tex('floor_tiles_06',1.5),tex('damaged_plaster',2))
model('old_bed_frame',(1.5,2.2,0),0);model('wheelchair_01',(-.9,1.4,0),.5);model('vintage_grandfather_clock_01',(-2.1,3.5,0),math.pi/2)
human(loc=(.2,3.2,0),rot=0,pose=STAND,skin=skin(pale=.5),top=cloth((.25,.27,.3)),legs=cloth((.05,.05,.06)),hair=mat((.02,.015,.01),.5))
light('AREA',(2.3,0,1.9),60,(.45,.6,1),to=(-1,1.5,.5),size=1,sy=1.5);light('SPOT',(-.4,-3.5,1.5),160,(1,.92,.78),to=(0,3,1.2),ang=42,blend=.7)
fog((5,8.2,3),.03,loc=(0,0,1.5));cam((-.3,-3.4,1.55),(0,3,1.15),26);shot('/tmp/claude-0/s/919141991373/scratchpad/t1.png')
