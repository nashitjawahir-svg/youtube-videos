"""say(voice_id, text, out.mp3): one ElevenLabs line. The key is added by the network, never stored here. Costs about 1 credit per character."""
import json,subprocess,sys
def say(v,t,out,model='eleven_v3',settings=None):
    r=subprocess.run(['curl','-s','-m','120','-o',out,'-w','%{http_code}','-H','Content-Type: application/json','-d',json.dumps({'text':t,'model_id':model,**({'voice_settings':settings} if settings else {})}),f'https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128'],capture_output=True,text=True)
    if r.stdout!='200':
        print('FAILED',r.stdout,open(out,'rb').read()[:300]);return False
    return True
