"""Records a whole script, one clip per line. Finished lines are kept and never paid for twice.
python record.py <script.md> <work folder> [first] [last]"""
import sys,re,json,os,hashlib
from concurrent.futures import ThreadPoolExecutor
from timed import timed
V=dict(NARRATOR='rU18Fk3uSDhmg5Xh41o4',MILO='XjGYkUkzth8BPs29fmcV',JAZ='yBXjgyIwt8fF3slvxWZi',RUBY='54Cze5LrTSyLgbO6Fhlc',MILLY='XJ2fW4ybq7HouelYYGcL',DENNIS='ujcXHLWtGPYXnqBoMBgg',GARY='Sun6GPdivU7N4kTmYtDw',KEITH='UgBBYS2sOqTuMpoF3BR0',WAITER='g14YnDYCsy3k7XLlcKlO',MUM='Xb7hH8MSUJpSbSDYk0k2')
V.update({'LITTLE MILO':'XjGYkUkzth8BPs29fmcV','LITTLE JAZ':'fBD19tfE58bkETeiwUoC','MUSEUM GUIDE':'Fahco4VZzobUeiPqni1S','MR BELL':'JBFqnCBsd6RMkjVDRZzb','HEAD TEACHER':'yl2ZDV1MzN4HbQJbMihG','TV MAN':'6OzrBCQf8cjERkYgzSg8'})
TAG=[('You have called your teacher Mum','[deadpan] '),("It's the same time.",'[matter-of-fact] '),('That thing','[curious] '),('The whole room stops','[hushed] '),("Nobody ever asked how you knew",'[curious] '),("You're ten. And this",'[dry] '),('You used to sing in the kitchen','[warmly] '),('It takes you a week to work out','[matter-of-fact] '),('One of those rules','[mysteriously] '),("None of them were yours",'[hushed] '),("That one wasn't yours",'[hushed] '),('Three. Four.','[tense] '),('One more click, and this','[tense] '),('The next morning','[warmly] '),('You never looked inside','[curious] '),('You save him','[warmly] '),
('I did it louder','[proudly] '),('FALSE START','[shouting] '),('I DO IT LOUDER','[shouting] '),("DON'T!",'[shouting] '),("said don't",'[annoyed] '),('Mummy, can I have','[sweetly] '),('LEFT!','[shouting] '),('mmmister','[nervous] '),('Please. I','[tired] '),("Don't do it",'[worried] '),('a hen','[panicking] '),('Forty-one.','[quietly] '),("She's seven",'[softly] '),("We're back",'[delighted] '),('So, Milo','[cheerful presenter] '),("What's your",'[cheerful presenter] '),('Is Daddy','[curious] '),('Bye. Love you','[absent-minded] '),('You did','[hushed] ')]
NEW={'MILO':'MILO Teddy'}  # changed voices get a new name so old clips are not reused
def parse(p):
    L=[];beat=0
    for l in open(p):
        l=l.strip();m=re.match(r'\*\*([A-Z ]+):\*\* (.*)',l)
        if m:L.append(dict(who=m[1],text=m[2],beat=beat));beat=0
        elif re.match(r'\*[^*].*\*$',l):beat+=1
        elif l.startswith('## ') and L:beat+=1
    for i,x in enumerate(L):x['i']=i
    return L
def one(x,W):
    t=next((g for k,g in TAG if k in x['text']),'')+x['text'];h=hashlib.md5((NEW.get(x['who'],x['who'])+t).encode()).hexdigest()[:8];x['file']=f"{W}/{x['i']:03d}_{h}.wav"
    try:x['sec'],_=timed(V[x['who']],t,x['file'],gap=.36)
    except BaseException as e:x['sec']=0;x['err']=str(e)[:200]
    return x
if __name__=='__main__':
    L=parse(sys.argv[1]);W=sys.argv[2];os.makedirs(W,exist_ok=True);a=int(sys.argv[3]) if len(sys.argv)>3 else 0;b=int(sys.argv[4]) if len(sys.argv)>4 else len(L)
    miss={x['who'] for x in L}-set(V);assert not miss,miss
    with ThreadPoolExecutor(3) as p:R=list(p.map(lambda x:one(x,W),L[a:b]))
    print(len(R),'lines',round(sum(x['sec'] for x in R)/60,2),'min;',sum(len(x['text']) for x in R),'letters; total lines',len(L));[print('PROBLEM',x['i'],x['who'],x['err']) for x in R if 'err' in x]
    json.dump(R,open(f'{W}/lines_{a}.json','w'))
