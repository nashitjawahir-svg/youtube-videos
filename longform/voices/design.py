"""design(name, description, text): ElevenLabs makes 3 brand new voices from words alone. Describe qualities, never a real person."""
import json,subprocess,sys,base64,os
def design(name,desc,text,out):
    os.makedirs(out,exist_ok=True);j=f'{out}/{name}.json'
    if not os.path.exists(j):
        r=subprocess.run(['curl','-s','-m','100','-D',f'{out}/{name}.h','-o',j+'.part','-w','%{http_code}','-H','Content-Type: application/json','-d',json.dumps({'voice_description':desc,'text':text,'model_id':'eleven_ttv_v3'}),'https://api.elevenlabs.io/v1/text-to-voice/design'],capture_output=True,text=True)
        if r.stdout!='200':print(name,'FAILED',r.stdout,open(j+'.part').read()[:400]);return
        os.rename(j+'.part',j)
    for i,p in enumerate(json.load(open(j))['previews']):
        open(f'{out}/{name}{i+1}.mp3','wb').write(base64.b64decode(p['audio_base_64']));print(name,i+1,p['generated_voice_id'],p.get('duration_secs'))
    print([l.strip() for l in open(f'{out}/{name}.h') if 'cost' in l.lower() or 'character' in l.lower()])
if __name__=='__main__':
    T="You have called your teacher Mum eleven times today. It's the same time. Now, you're ten. And this is when it gets bad. Because when you turn ten, your brain opens a museum. It's only open at three in the morning. Entry is free. You can't leave. By the time you're twelve, the safest thing you can be is quiet."
    Q="Man in his mid twenties. Clear, smooth, close microphone, perfect studio audio. Storyteller for funny animated videos. Dry and deadpan: says ridiculous things like plain facts and never laughs. Lively melody that changes from sentence to sentence, quick steady pace, short pauses, curious and warm. Never a movie trailer, never an advert."
    import concurrent.futures as c
    O=sys.argv[1]
    with c.ThreadPoolExecutor(2) as x:list(x.map(lambda a:design(a[0],a[1]+Q,T,O),[('us','Neutral American accent. '),('uk','Modern southern English accent. ')]))
