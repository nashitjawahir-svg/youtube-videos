# finishing looks. usage: python post.py <style> <in.png> <out.jpg>
import sys,cv2,numpy as np
sty,i,o=sys.argv[1:4];a=cv2.imread(i)[:,:,:3].astype(np.float32)/255;h,w=a.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);rs=np.random.RandomState(int(sys.argv[4]) if len(sys.argv)>4 else 2)
L=lambda x:x@np.array([.114,.587,.299],np.float32)
def bloom(a,t,k,s):
    b=a*np.clip((a.max(2)-t)/(1-t),0,1)[...,None];return 1-(1-a)*(1-np.clip(cv2.GaussianBlur(b,(0,0),s)*k,0,1))
def sat(a,k):l=L(a)[...,None];return np.clip(l+(a-l)*k,0,1)
def vig(a,k):r=np.hypot((xx-w/2)/w,(yy-h/2)/h);return a*(1-k*np.clip(r-.28,0,1)**1.3*2.4)[...,None]
def kuwahara(a,r):
    q=[];g=L(a)
    for dx,dy in((-1,-1),(1,-1),(-1,1),(1,1)):
        sh=np.float32([[1,0,dx*r/2],[0,1,dy*r/2]]);k=(r+1,r+1);m=cv2.warpAffine(cv2.blur(a,k),sh,(w,h),borderMode=2);v=cv2.warpAffine(cv2.blur(g*g,k)-cv2.blur(g,k)**2,sh,(w,h),borderMode=2);q.append((m,v))
    V=np.stack([v for _,v in q]);W=np.power(np.maximum(V,1e-6),-3);W/=W.sum(0);return sum(m*W[n][...,None] for n,(m,_) in enumerate(q))
def speed(a,c,al,n=120,r0=.44):
    m=np.zeros((h,w),np.float32);C=np.array([w*.5,h*.42])
    for _ in range(n):
        t=rs.uniform(0,6.283);d=np.array([np.cos(t),np.sin(t)]);p=np.array([-d[1],d[0]]);e=C+d*w*.9;s=C+d*w*(r0+rs.uniform(0,.16));b=rs.uniform(1,7);cv2.fillPoly(m,[np.int32([s,e+p*b,e-p*b])],1,16)
    return a*(1-m[...,None]*al)+np.array(c,np.float32)*m[...,None]*al
if sty=='anime':a=bloom(sat(a,1.12),.72,.5,16);a=speed(a,(1,1,1),.55)
elif sty=='cinema':a=bloom(a,.55,.9,22);a=np.clip(a*1.25,0,1)**.78;a=vig(sat(a,1.3),.7);a=np.clip(a+rs.normal(0,.014,(h,w,1)),0,1)
elif sty=='vinyl':a=vig(bloom(sat(a,1.12),.82,.5,14),.3)
elif sty=='paint':
    a=np.clip(a*1.5,0,1)**.66;a=np.clip((a-.2)/.8,0,1)**.92;raw=a.copy();u=cv2.resize(a,(w*2,h*2),interpolation=cv2.INTER_CUBIC);H0,W0=h,w;h,w=h*2,w*2
    u=kuwahara(np.clip(u,0,1),6);u=kuwahara(u,6);h,w=H0,W0;p=cv2.resize(u,(w,h),interpolation=cv2.INTER_AREA)
    keep=np.clip((cv2.GaussianBlur((raw.min(2)>.9).astype(np.float32),(0,0),2.5))*3,0,1)*(yy<h*.62)*(np.hypot(xx-w*.56,yy-h*.49)>h*.0);p=p*(1-keep[...,None])+raw*keep[...,None]
    g=cv2.GaussianBlur(L(raw),(0,0),1);e=np.hypot(cv2.Sobel(g,5,1,0),cv2.Sobel(g,5,0,1));ln=cv2.GaussianBlur(np.clip((e-.35)*1.6,0,1),(0,0),.9);p=p*(1-.5*ln*(1-keep))[...,None]
    n=sum(cv2.GaussianBlur(rs.normal(0,1,(h,w)).astype(np.float32),(0,0),sx,sigmaY=sy)*k for sx,sy,k in((9,1,9),(1,7,7)));n/=n.std();p=np.clip(p*(1+.05*n[...,None]),0,1)
    a=vig(bloom(sat(p,1.3),.72,.5,18),.35)
elif sty=='comic':
    a=np.clip(a*1.55+np.array([.05,.0,.03],np.float32)*(a.max(2)>.03)[...,None],0,1)**.9;l=L(a);th=np.deg2rad(38);p=9.0;u=(xx*np.cos(th)+yy*np.sin(th))/p;v=(-xx*np.sin(th)+yy*np.cos(th))/p;d=np.hypot(u-np.round(u),v-np.round(v))
    g=cv2.GaussianBlur(l,(0,0),2);r=np.clip(.62*(1-g/.62),0,.62);dot=np.clip((r-d)*9,0,1)*(g>.045);a=a*(1-.42*dot[...,None])
    hi=np.clip((.33*np.clip((g-.55)/.4,0,1)-np.hypot(u+.5-np.round(u+.5),v+.5-np.round(v+.5)))*9,0,1);a=a+(1-a)*.5*hi[...,None]
    a=sat(a,1.25);e=np.hypot((xx-w*.46)/w,(yy-h*.4)/h);k=np.clip((e-.20)*16,0,7);b=a.copy();b[...,2]=cv2.remap(a[...,2],xx-k,yy,1,borderMode=1);b[...,0]=cv2.remap(a[...,0],xx+k,yy,1,borderMode=1);a=speed(b,(.02,0,.05),.9,70,.47)
cv2.imwrite(o,np.clip(a*255,0,255).astype(np.uint8),[1,93])
