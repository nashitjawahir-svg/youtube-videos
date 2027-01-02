# records each scene as one acted conversation. python full.py 1 2 3 ...   (finished scenes are never paid for twice)
import sys,re;sys.path.insert(0,'/home/user/youtube-videos/longform/voices')
from scene import act
from tags import T
from concurrent.futures import ThreadPoolExecutor as E
W='/home/user/youtube-videos/longform/voices/wolf/scenes/'
V=dict(YOU='8IbUB2LiiCZ85IJAHNnZ',DEREK='4Vl3K2x290GidNvuaLm7',MUM='Xb7hH8MSUJpSbSDYk0k2',NAN='kkPJzQOWz2Oz9cUaEaQd',COLIN='ujcXHLWtGPYXnqBoMBgg',PUP='MkTSSXNgnBULS6ek4pon',MOTHER='emSmWzY0c0xtx5IFMCVv',FATHER='Fahco4VZzobUeiPqni1S',ACE='yBXjgyIwt8fF3slvxWZi',ROXY='kxdsPPnkOCHYadkxjdD1',GUARD='6OzrBCQf8cjERkYgzSg8',MASTER='y0SYydk17lMbUIUvSf3N')
L=[];C={};k=None
for l in open('/home/user/youtube-videos/longform/scripts/wolf.md'):
    l=l.strip()
    if l.startswith('## '):k=l[3:].split('.')[0];C[k]=[]
    elif m:=re.match(r'\*\*([A-Z ]+):\*\* (.*)',l):C[k].append(len(L));L.append((m[1],m[2].replace('"','')))
C['16']=[*range(193,203),206]  # new ending (owner, 2 Jan 2027): these lines replace the ones in 14 and 15
say=lambda t:re.sub(r'\*(.+?)\*',lambda m:m[1].upper(),t)
def lines(k):return[(V[L[i][0]],T[i]+say(L[i][1])) for i in C[k]]
if __name__=='__main__':
    assert len(L)==241 and set(T)==set(range(241));ks=sys.argv[1:] or list(C);print(sum(len(t) for k in ks for _,t in lines(k)),'letters')
    with E(2) as p:
        for k,f in [(k,p.submit(act,lines(k),W+k)) for k in ks]:
            try:s=f.result();print(k,len(s),'lines',round(s[-1]['end_time_seconds'],1))
            except BaseException as e:print(k,'FAILED',e)
