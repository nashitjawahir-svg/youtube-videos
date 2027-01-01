"""Records one scene as an acted conversation (Text to Dialogue, eleven_v4) and returns each line as its own clip.
act(lines, out) with lines = [(voice_id, '[feeling] words')]; saves out.mp3 and out.json once, so it is never paid for twice."""
import json,subprocess,os,base64
def act(D,out,stability=0.0):
    if not os.path.exists(out+'.json'):
        body=json.dumps({'model_id':'eleven_v4','inputs':[{'voice_id':v,'text':t} for v,t in D],'settings':{'stability':stability}})
        c=subprocess.run(['curl','-s','-m','110','-D',out+'.h','-o',out+'.r','-w','%{http_code}','-H','Content-Type: application/json','-d',body,'https://api.elevenlabs.io/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128'],capture_output=True,text=True).stdout
        if c!='200':raise SystemExit(c+' '+open(out+'.r').read()[:300])
        d=json.load(open(out+'.r'));open(out+'.mp3','wb').write(base64.b64decode(d.pop('audio_base64')));json.dump(d,open(out+'.json','w'))
        print(os.path.basename(out),'cost',[l.split(':')[1].strip() for l in open(out+'.h') if l.lower().startswith('character-cost')])
    return json.load(open(out+'.json'))['voice_segments']
