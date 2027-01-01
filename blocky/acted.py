"""Directed narrator: every line gets its own tune, so no two sentences sound the same.
Each line: text, height (semitones), tune (start,middle,end), speed, pause after."""
import sys,json,os,subprocess
O='out/narr/';sys.argv=['x',O+'s.json',O]
T=open('narr3.py').read();exec(T[:T.index('for n,v,sp,up,w in')])
SC=[("What if saying, I'm on my way, actually worked?",2.2,(-1,1,3.2),1.06,.5),
("It's nine in the morning.",0,(.5,0,.6),1.08,.10),("You're in bed.",-2,(0,-.3,-.6),.96,.42),
("Jaz texts.",1.5,(-.5,.5,1.5),1.08,.12),("Where are you?",3,(0,.5,3),1.12,.3),
("You type: on my way.",-.5,(0,.3,.2),1.0,.5),
("And now,",1.5,(0,.5,1.5),.94,.3),("you're on your way.",.5,(2,.5,-2.5),1.0,.45),
("Still in your pyjamas,",.8,(-.6,0,1.8),1.1,.12),("still holding the toast.",-1,(.4,0,-.2),1.0,.5),
("The bus driver looks at you.",1,(-.5,.6,1.4),1.06,.3),("You look at the toast.",-.6,(.3,.3,.1),.98,.55),("You offer him some.",-2,(0,.4,-.5),.92,0)]
def tune(a,mid,base,plan,keep=.75):
    s=pm.Sound(a,SR);m=call(s,'To Manipulation',.01,65,400);p=call(m,'Extract pitch tier');n=call(p,'Get number of points')
    if n<4:return a
    P=np.array([(call(p,'Get time from index',i),call(p,'Get value at index',i)) for i in range(1,n+1)]);t=P[:,0];st=12*np.log2(P[:,1]/np.median(P[:,1]));st=np.clip(st,-8,8);u=(t-t[0])/(t[-1]-t[0])
    loc=st-np.polyval(np.polyfit(u,st,2),u);loc=np.clip(loc,-3,3)*keep;from scipy.interpolate import PchipInterpolator as C
    new=base+C([0,.5,1],plan)(u)+loc;call(p,'Remove points between',0,len(a)/SR)
    for x,y in zip(t,new):call(p,'Add point',float(x),float(mid*2**(y/12)))
    call([p,m],'Replace pitch tier');return call(m,'Get resynthesis (overlap-add)').values[0]
def act_line(v,sp,mid):
    Z=even([tune(clean(l,v,sp*s),mid,b,pl) for l,b,pl,s,g in SC]);return np.concatenate([y for a,(l,b,pl,s,g) in zip(Z,SC) for y in(a*10**(b*.35/20),np.zeros(int(max(0,g-.07)*SR)))])
if __name__=='__main__':
    for n,v,sp,mid in(('2','am_puck',.95,128),('3','am_fenrir',.95,135),('1','am_michael',1.05,122),('5','af_heart',1.0,200)):
        x=act_line(v,sp,mid);print(n,v,round(len(x)/SR,1),'clear',round(hnr(x),1),fin(x,'Acted-'+n),flush=True)
