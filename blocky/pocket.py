"""Natural narrator (Kyutai pocket-tts, CC-BY-4.0: credit it in the description). Guided only by our own computer voices, never a real person without their OK.
Several takes per line; keeps takes where a speech checker hears every word. pocket.py <ref.mp3> <name> [lines.json]"""
import sherpa_onnx as so,numpy as np,soundfile as sf,sys,subprocess,re,json,difflib,os
M='/opt/ytmaker/pocket/sherpa-onnx-pocket-tts-2026-01-26/';c=so.OfflineTtsConfig();p=c.model.pocket
for k in('lm_flow','lm_main','encoder','decoder','text_conditioner'):setattr(p,k,M+k+'.onnx')
p.vocab_json=M+'vocab.json';p.token_scores_json=M+'token_scores.json';c.model.num_threads=int(os.environ.get('TH',1));t=so.OfflineTts(c)
d=os.environ.get('WH','/opt/ytmaker/pocket/sherpa-onnx-whisper-base.en');W=so.OfflineRecognizer.from_whisper(encoder=d+'/base.en-encoder.int8.onnx',decoder=d+'/base.en-decoder.int8.onnx',tokens=d+'/base.en-tokens.txt',num_threads=1)
ref,name=sys.argv[1:3];r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',ref,'-t','14','-f','f32le','-ac','1','-ar','24000','-'],capture_output=True).stdout,np.float32)
L=json.load(open(sys.argv[3])) if len(sys.argv)>3 else ["What if saying I'm on my way, actually worked? It's nine in the morning, and you're in bed.","Your friend Jaz texts you, where are you? You type, on my way.","And now, you're on your way. Still in your pyjamas, still holding the toast.","The bus driver looks at you. You look at the toast. You offer him some."]
NUM={'9':'nine','jazz-texts':'jaz','pajamas':'pyjamas','jazz':'jaz','jas':'jaz',"what's":'what'}
n=lambda s:[NUM.get(w,w) for w in re.sub(r"[^a-z0-9' ]",' ',s.lower()).split()]
def hear(y):s=W.create_stream();s.accept_waveform(24000,np.pad(y,(4800,7200)).astype(np.float32));W.decode_stream(s);return s.result.text
# say 2-3 sentences together: one at a time, every line gets the same tune. pick.py then chooses between the good takes.
T=f'out/narr/takes-{name}/';os.makedirs(T,exist_ok=True);R=[]
for k in range(int(os.environ.get('TAKES',6))):
    for i,x in enumerate(L):
        g=so.GenerationConfig();g.reference_audio=r;g.reference_sample_rate=24000;g.num_steps=5;g.extra={'max_reference_audio_len':'14','seed':str(1000*i+k+7),'temperature':os.environ.get('TEMP','0.8')};a=np.array(t.generate(x,g).samples)
        z=np.flatnonzero(np.abs(a)>.012*np.abs(a).max());a=a[max(0,z[0]-1500):z[-1]+2600];h=hear(a);q=difflib.SequenceMatcher(None,n(x),n(h)).ratio();f=T+f'{i}-{k}.wav';sf.write(f,a,24000,subtype='FLOAT');R.append((i,k,round(q,3),h.strip()));json.dump(R,open(T+'r.json','w'))
