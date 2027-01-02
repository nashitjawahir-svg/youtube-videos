# real-sounding animal effects from ElevenLabs. python wolfsfx.py [name...]   -> sfx/<name>.mp3
import subprocess,json,sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/sfx/';os.makedirs(H,exist_ok=True)
P=dict(
howl=(6,'A single real grey wolf howling at night in a forest, close recording. Starts low, rises smoothly, holds one long mournful note, then slowly falls away, natural mountain echo. No music, no other animals.'),
howlbig=(7,'One huge powerful alpha wolf howl, very loud and close, starts low, rises and holds a very long strong note, then falls, with a giant echoing reverb. Epic, real wolf recording. No music.'),
howls=(7,'A real pack of many grey wolves howling together at night, different pitches overlapping in harmony, eerie and beautiful, echoing through a valley. No music.'),
growl=(3,'A real large wolf growling, deep low threatening snarl, close recording. No barking, no music.'),
yelp=(1,'A single short surprised yelp from a young wolf, close recording, dry.'),
bearroar=(4,'A real giant grizzly bear roaring with rage, very deep, loud and close. No music.'),
babycry=(3,'A newborn baby crying softly, close recording, dry. No music.'),
cheer=(5,'A huge stadium crowd suddenly erupting in a massive cheer, thousands of people. No music.'),
crowd=(12,'Excited stadium crowd ambience during a fight, constant chatter and cheering, thousands of people, steady level. No music, no announcer.'),
gaspc=(2,'A big theatre crowd gasping in shock all together, once.'),
laughc=(3,'A small group of teenagers bursting out laughing.'),
thunder=(5,'A close loud thunder crack followed by a long rolling rumble.'),
rain=(12,'Steady heavy rain in a forest at night, constant level, no thunder.'),
birds=(12,'Peaceful forest morning ambience, gentle birdsong, light breeze, steady level.'),
night=(12,'Quiet forest at night ambience, soft crickets, steady level, calm.'),
blizzard=(12,'Howling blizzard wind in the mountains, strong steady snow storm.'),
falls=(12,'Large waterfall close by, constant roaring water, steady level.'),
glass=(3,'Large glass windows shattering and falling in pieces.'),
bighit=(3,'Epic cinematic punch impact, deep bass boom, anime fight finishing blow.'),
hit=(1,'A single hard martial arts punch impact, action film, dry and punchy.'),
boom=(4,'Massive cinematic explosion impact with concrete debris falling.'),
power=(3,'Anime energy power-up charging, electric crackle rising in intensity.'),
gallop=(3,'A pack of wolves running fast through a forest, paws galloping on dirt and leaves, close.'),
dryer=(3,'A very loud public toilet hand dryer suddenly blasting on, roaring air, then stopping. Close recording, tiled echo.'),
drip=(3,'Slow water drips echoing in a tiled bathroom, plink, plink, plink, quiet and dry.'),
engine=(3,'An old car driving away fast, engine revving, tyres on wet road.'))
for n in sys.argv[1:] or P:
    s,t=P[n];f=H+n+'.mp3'
    r=subprocess.run(['curl','-s','-D','/tmp/h','-w','%{http_code}','-o',f,'-X','POST','https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128','-H','Content-Type: application/json','-d',json.dumps(dict(text=t,duration_seconds=s,prompt_influence=.5))],capture_output=True,text=True)
    print(n,r.stdout,open(f,'rb').read()[:250] if r.stdout!='200' else os.path.getsize(f),[l.strip() for l in open('/tmp/h') if 'cost' in l.lower()])
    if r.stdout!='200':os.remove(f);break
