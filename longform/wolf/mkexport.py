# builds export.py from scene.py: bakes an 8-step run cycle once, then writes where everything is in each frame, for fast.cjs to draw.
# usage: python export.py <anime|cinema> <outdir>
s=open('scene.py').read()
def R(a,b,n=1):
    global s
    assert a in s,a[:70]; s=s.replace(a,b,n)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
R("def nt(m):","MATS={}\ndef nt(m):")
R("def emit(name,c,k=1):\n","def emit(name,c,k=1):\n    MATS[name]=dict(t='emit',c=h2(c)[:3],k=k)\n")
R("def mat(name,c,rough=.6,rim=.0,bump=0,rimc=None):\n","def mat(name,c,rough=.6,rim=.0,bump=0,rimc=None):\n    MATS[name]=dict(t='mat',c=h2(c)[:3],rough=rough,rim=rim,bump=bump)\n")
R("XF=Matrix.Identity(4)\ndef mesh(","""XF=Matrix.Identity(4);GRP='';PH=0;PK=0;OBS=[]
MOVE={'legs','shins','feet','body','h1','h2','wr','fl','cloak'}
def chain(p,segs,angs,out=(0,0,0)):
    o=[V(p)]
    for l,a,x in zip(segs,angs,out):a=math.radians(a);o.append(o[-1]+V((x*l,-math.sin(a)*l,-math.cos(a)*l)))
    return o
def leg(ph):
    a=2*math.pi*ph;r=max(0,-math.sin(a));th=16+44*math.cos(a);k=14+95*r**1.2+16*max(0,math.cos(a));return th,th-k,r
def mesh(""")
R("def mesh(name,v,f,m,smooth=True,sub=0,inkw=1):\n","def mesh(name,v,f,m,smooth=True,sub=0,inkw=1):\n    if GRP[:1]=='h' and PK and name not in MOVE:return bpy.data.objects.new('x',bpy.data.meshes.new('x'))\n")
R("COL.objects.link(ob);d.materials","COL.objects.link(ob);OBS.append((ob,GRP,name,PK));d.materials")
# arms that pump
R("tubev([q(.17,-.20,1.48),q(.36,-.02,1.36),q(.42,.02,1.20),q(.50,-.24,1.14)],[.095,.088,.078,.066])","tubev(AL,[.095,.088,.078,.066])")
R("else [q(-.17,-.20,1.48),q(-.34,-.30,1.36),q(-.42,-.48,1.26),q(-.34,-.70,1.34)]","else AR")
R("  q=lambda x,y,z:(x,y,z+Z)\n","""  q=lambda x,y,z:(x,y,z+Z)
  def arm(sd,ph):
      a=-14+46*math.cos(2*math.pi*ph);o=chain(q(sd*.17,-.20,1.48),(.17,.19,.17,.17),(a,a,a+92,a+98),(sd*.75,sd*.35,-sd*.1,-sd*.45));d=(o[4]-o[3]).normalized();return [o[0],o[1],o[2],o[3]*.25+o[4]*.75],o[4]+d*.05,d
  AL,HL,DL=arm(1,PH+.5);AR,HR,DR=arm(-1,PH)
""")
i=s.index("  mesh('h1',");j=s.index("  if KING:\n    # fur mantle",i)
s=s[:i]+"""  up=V((0,0,1))
  if KING:
      if not PK:mesh('h1',*fist(q(-.535,-.43,2.06),(0,-1,.1),(-.12,-.1,1)),M['skin'])
  else:mesh('h1',*fist(HR,DR,up-DR*up.dot(DR)),M['skin'])
  mesh('h2',*fist(HL,DL,up-DL*up.dot(DL)),M['skin'])
  mesh('wr',*join([tubev([q(-.525,-.385,1.95),q(-.535,-.41,2.01)] if KING else [HR-DR*.11,HR-DR*.05],[.071,.066]),tubev([HL-DL*.11,HL-DL*.05],[.071,.066])]),M['wrap'])
  A=[ball(q(0,.0,.915),(.205,.20,.15),16)];B=[];C=[]
  for sd,ph in((1,PH),(-1,PH+.5)):
      a,b,r=leg(ph);o=chain(q(sd*.095,.02,.97),(.33,.33,.31,.24,.08),(a,a,b,b,b),(sd*.14,sd*.05,0,0,0));kn=o[2]
      A.append(tubev([o[0],o[1],kn,o[3],o[4]],[.13,.12,.10,.088,.078],14,5));B.append(tubev([o[3]*.25+o[4]*.75,o[5]],[.066,.056]));fa=math.radians(b+(-34*r if r>.2 else 6))
      C.append(ball(o[5]+V((0,-math.cos(fa)*.07,-.02+math.sin(fa)*.07)),(.06,.145,.052),14,Matrix.Rotation(-fa,3,'X')))
  mesh('legs',*join(A),MP);mesh('shins',*join(B),M['wrap']);mesh('feet',*join(C),M['skin'])
"""+s[j:]
R(".10*math.sin(t*5.2+u*1.3)",".13*t*math.sin(t*5.2+u*1.3-2*math.pi*PH)");R("math.cos(u*9+t*5)","math.cos(u*9+t*5-2*math.pi*PH)")
R("        fl=[]\n","        fl=[];random.seed(900+PK)\n")
R("    TD=V((-.12,-.12,1))","    sv=random.getstate();TD=V((-.12,-.12,1))")
cut("human(True,'wind'","T=lambda vf,MM","""HUM=[(True,'wind',M['hair'],M['hood'],M['pants'],(0,-.55,-.02),(1.1,1.1,1.1),0,5),(False,'pony',M['hr2'],M['jk2'],M['jean'],(1.02,.75,-.10),(.95,.95,.95),-10,21),(False,'beanie',M['hr3'],M['jk3'],M['pants'],(-1.02,1.05,-.12),(1.28,1.18,1.12),12,31)]
for n,h in enumerate(HUM):
    for PK in range(8):PH=PK/8;GRP='h%d'%n;human(*h)
""")
i=s.index("    if ph:lg=");j=s.index("    for k,l in enumerate(lg):",i)
s=s[:i]+"""    lg=[]
    for sd,o in((1,0),(-1,.13)):
        a=2*math.pi*(PH+o);r=max(0,-math.sin(a));th=6+52*math.cos(a);lg.append(chain((sd*.14,-.42,.8),(.38,.27,.14),(th,th-12-80*r,th-20-95*r),(0,0,0)))
    for sd,o in((1,.45),(-1,.58)):
        a=2*math.pi*(PH+o);r=max(0,-math.sin(a));th=24+44*math.cos(a);lg.append(chain((sd*.13,.7,.82),(.33,.30,.27),(th,th-58-35*r,th-12-25*r),(0,0,0)))
"""+s[j:]
i=s.index("wolf((-1.85");j=s.index("\n",i)
s=s[:i]+"""for PK in range(8):PH=PK/8;GRP='W';wolf((0,0,0),0,1,0,0,1)
GRP='env';PK=0
WV=[((-1.85,.05,.02),13,1.14,0),((1.92,-.05,-.02),-15,1.18,1),((2.95,2.1,.05),-14,1.12,0),((-3.0,2.2,.05),14,1.12,1),((.45,3.9,.1),-4,1.05,0),((-.9,5.0,.1),3,1.05,0),((4.4,4.4,.1),-14,1.1,1),((-4.6,4.7,.1),14,1.1,0)]"""+s[j:]
# ground long enough to run over, flatter down the middle
R("N=90\nfor j in range(N+1):\n    for i in range(N+1):x=(i/N-.5)*44;y=-9+j/N*46;","N=90;NJ=170\nfor j in range(NJ+1):\n    for i in range(N+1):x=(i/N-.5)*44;y=-48+j/NJ*86;")
R("noise.noise(V((x*.35,y*.35,0)))*.32+noise.noise(V((x*1.4,y*1.4,3)))*.07","(noise.noise(V((x*.35,y*.35,0)))*.32+noise.noise(V((x*1.4,y*1.4,3)))*.07)*(.3+.7*min(1,abs(x)/4.5))")
R("for j in range(N):\n    for i in range(N):a=j*(N+1)+i;","for j in range(NJ):\n    for i in range(N):a=j*(N+1)+i;")
i=s.index("disc(8.0,42,1.0,12.5")
s=s[:i]+'''# big trunk used only for hidden cuts: it slides past the lens and covers the join
random.seed(77);v=[];f=[];n=40
for j in range(13):
    for i in range(n):a=2*math.pi*i/n;r=1+.10*(i%3==0)+.05*noise.noise(V((i*.9,j*.8,0)))+R(-.02,.02);v.append(V((math.cos(a)*r,math.sin(a)*r,-3+j*.5)))
for j in range(12):
    for i in range(n):a=j*n+i;b=j*n+(i+1)%n;f.append((a,b,b+n,a+n))
mesh('wipe',v,f,mat('bark','#24123c' if STY=='anime' else '#3a6272',.95,bump=.6),smooth=False,inkw=0)
'''+s[i:]
i=s.index("S.render.engine='CYCLES'")
m=open('mkanim.py').read();a=m.index("mix=lambda a,b,t");b=m.index("base={o.name",a)
s=s[:i]+m[a:b].replace("(5.0,-2.9,.55),(4.0,-3.9,.9)","(4.9,-3.0,1.25),(3.9,-4.1,1.05)").replace("(.3,-.4,1.35),(-.2,-.5,1.6)","(.2,-.5,1.55),(-.1,-.6,1.65)")+"SH={'anime':[24,16],'cinema':[16,18]}[STY]\n"+r"""
import numpy as np,json
BUF=bytearray();GEO=[];GI={}
def put(a):
    i=len(BUF);BUF.extend(a.astype('<f4' if a.dtype.kind=='f' else '<u4').tobytes());return [i,int(a.size)]
for o,g,n,k in OBS:
    d=o.data;d.calc_loop_triangles();c=len(d.vertices);P=np.empty(c*3,'f4');d.vertices.foreach_get('co',P);NV=np.empty(c*3,'f4');d.vertex_normals.foreach_get('vector',NV);t=np.empty(len(d.loop_triangles)*3,'i4');d.loop_triangles.foreach_get('vertices',t)
    q=dict(tris=len(t)//3,y=float(P.reshape(-1,3)[:,1].mean()),x=float(P.reshape(-1,3)[:,0].mean()))
    if not d.polygons[0].use_smooth:
        P=P.reshape(-1,3)[t];H=NV.reshape(-1,3)[t];w=P.reshape(-1,3,3);fn=np.cross(w[:,1]-w[:,0],w[:,2]-w[:,0]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-9;q.update(p=put(P.ravel()),n=put(np.repeat(fn,3,0).ravel().astype('f4')),h=put(H.ravel()))
    else:q.update(p=put(P),n=put(NV),i=put(t.astype('u4')))
    mk=[m for m in o.modifiers if m.name=='ink'];q['ink']=mk[0].thickness if mk else 0;q['m']=d.materials[0].name.split('.')[0];q['two']=n=='cloak';GI[o.name]=len(GEO);GEO.append(q)
I4=Matrix.Identity(4);FR=[];DUR=8
fl=lambda m:[round(x,5) for r in m.transposed() for x in r]
for f in range(sum(SH)):
    T=f/12;L=[];SIDE=STY=='anime' and f>=24
    for o,g,n,k in OBS:
        gi=GI[o.name];q=GEO[gi]
        if n in('sky','wipe'):continue
        if g[0]=='h':
            hn=int(g[1]);off=(0,3,6)[hn];pk=(f+off)%8
            if n in MOVE and not(n=='h1' and hn==0) and k!=pk:continue
            ph=pk/8;b=.11*math.cos(2*math.pi*ph)**2-.03;c=V(HUM[hn][5])+V((0,0,1.3));L.append([gi,q['m'],fl(Matrix.Translation(c+V((0,0,b)))@Matrix.Rotation(.045*math.sin(2*math.pi*ph),4,'Y')@Matrix.Rotation(.07+.03*math.cos(4*math.pi*ph),4,'X')@Matrix.Translation(-c))])
        elif g=='W':
            for w,(p,yw,sc,dk) in enumerate(WV):
                pk=(f+w*3)%8
                if k!=pk:continue
                a=2*math.pi*pk/8;D=Matrix.Translation(V(p)+V((0,1.9 if SIDE and w==1 else 0,0))+V((0,.10*math.sin(a),.03+.09*max(0,math.cos(a+.5)))))@Matrix.Rotation(math.radians(yw),4,'Z')@Matrix.Translation((0,0,.8))@Matrix.Rotation(.10*math.sin(a+.6),4,'X')@Matrix.Translation((0,0,-.8))@Matrix.Scale(sc,4)
                L.append([gi,'wolfd' if dk and q['m']=='wolf' else q['m'],fl(D)])
        elif n in('pine','rock'):
            if SIDE and n=='pine' and 1.5<q['x']<8:continue
            LL=29;y=((q['y']+9.5+T*8.5)%LL)-9.5;L.append([gi,q['m'],fl(Matrix.Translation((0,y-q['y'],-max(0,y-15.5)*(2.4 if n=='pine' else .2))))])
        elif n=='grass':
            for z in range(3):y=((z*9+T*8.5)%27)-5;L.append([gi,q['m'],fl(Matrix.Translation((0,y,0)))])
        elif n=='ground':L.append([gi,q['m'],fl(Matrix.Translation((0,T*8.5,0)))])
        elif n=='emb':
            for z in(0,1):L.append([gi,q['m'],fl(Matrix.Translation((.2*math.sin(T*2),((T*3.2+z*4.5)%9)-4.5,.15*math.sin(T*3)))) ])
        else:L.append([gi,q['m'],fl(I4)])
    p,t,ln,ro=cam_at(f);sh=V((noise.noise(V((T*6,0,1))),noise.noise(V((T*6,5,1))),noise.noise(V((T*6,9,1)))))*.07
    c=p+sh;cm=Matrix.Translation(c)@((t+sh*.5-c).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(math.radians(ro),3,'Z')).to_4x4()
    half=18/ln
    # hidden cut 1: a black wolf runs right across the lens at the end of day shot 1 and the start of day shot 2
    if STY=='anime' and 20<=f<28:
        u=(f-23.5)/4;dp=.95
        for o,g,n,k in OBS:
            if g=='W' and k==f%8:q=GEO[GI[o.name]];L.append([GI[o.name],'wolfd' if q['m']=='wolf' else q['m'],fl(cm@Matrix.Translation((u*3.9,-1.72,-dp-.42))@Matrix.Rotation(math.radians(90),4,'Y')@Matrix.Rotation(math.radians(-90),4,'X')@Matrix.Scale(2.05,4))])
    # hidden cut 2: a tree trunk passes the lens, day on one side, night on the other
    w=(f-39.5) if STY=='anime' else (f+.5)
    if (STY=='anime' and f>=35) or (STY=='cinema' and f<5):
        for o,g,n,k in OBS:
            if n=='wipe':rd=half*1.75;L.append([GI[o.name],'bark',fl(cm@Matrix.Translation((w/4.2*half*3.3,0,-1.0-rd*.55))@Matrix.Rotation(math.radians(-86),4,'X')@Matrix.Rotation(w*.10,4,'Z')@Matrix.Scale(rd,4))])
    FR.append(dict(cam=fl(cm),lens=ln,focus=(t-p).length,o=L))
open(OUT+'/%s.bin'%STY,'wb').write(BUF)
json.dump(dict(sty=STY,pal=PAL,mats=MATS,geo=GEO,frames=FR,top=list(top)),open(OUT+'/%s.json'%STY,'w'))
print('tris a frame',sum(GEO[x[0]]['tris'] for x in FR[0]['o']),'things',len(FR[0]['o']))
"""
s=s.replace("STY,OUT=sys.argv[1],sys.argv[2];W=int(sys.argv[3]) if len(sys.argv)>3 else 1280;SMP=int(sys.argv[4]) if len(sys.argv)>4 else 48","STY,OUT=sys.argv[1],sys.argv[2]")
open('export.py','w').write(s)
