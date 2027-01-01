import sys,re;sys.path.insert(0,'/home/user/youtube-videos/longform/voices')
from scene import act
from tags import T
from concurrent.futures import ThreadPoolExecutor as E
W='/tmp/claude-0/s/919141991373/scratchpad/zero/all/'
V={'YOU':'8IbUB2LiiCZ85IJAHNnZ','JUDGE':'yl2ZDV1MzN4HbQJbMihG','TEACHER':'Xb7hH8MSUJpSbSDYk0k2','DAD':'JBFqnCBsd6RMkjVDRZzb','BEE':'MkTSSXNgnBULS6ek4pon','OLLIE':'XjGYkUkzth8BPs29fmcV','DENTIST':'g14YnDYCsy3k7XLlcKlO','GRAN':'kkPJzQOWz2Oz9cUaEaQd','REFEREE':'UgBBYS2sOqTuMpoF3BR0','HOST':'6OzrBCQf8cjERkYgzSg8','WOMAN':'54Cze5LrTSyLgbO6Fhlc','SINGING MAN':'Sun6GPdivU7N4kTmYtDw','ASTRONAUT':'rU18Fk3uSDhmg5Xh41o4','PRIME MINISTER':'Fahco4VZzobUeiPqni1S','CUSTOMER':'emSmWzY0c0xtx5IFMCVv','CHEESE MAN':'ujcXHLWtGPYXnqBoMBgg'}
L=[(m[1],m[2].replace('"','')) for l in open('/home/user/youtube-videos/longform/scripts/zero.md') if (m:=re.match(r'\*\*([A-Z ]+):\*\* (.*)',l.strip()))]
R=range;C={'A':[5,8,9,10,13,16,17,19,20,21,22],'B':R(24,44),'C':R(44,60),'D':R(60,81),'E':R(81,101),'F':R(101,113),'G':R(113,126),'H':R(126,149),'I':[i for i in R(149,176) if i!=156],'J':R(176,192),'K':R(192,220),'L':R(220,238)}
def lines(k):return[(V[L[i][0]],T.get(i,'')+L[i][1]) for i in C[k]]
if __name__=='__main__':
    assert len(L)==238;ks=sys.argv[1];print(sum(len(t) for k in C for _,t in lines(k)))
    with E(2) as p:
        for k,f in [(k,p.submit(act,lines(k),W+k)) for k in ks]:
            try:s=f.result();print(k,len(s),'lines',round(s[-1]['end_time_seconds'],1))
            except BaseException as e:print(k,'FAILED',e)
