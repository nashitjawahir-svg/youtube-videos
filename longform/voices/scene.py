import json,subprocess,sys
W='/tmp/claude-0/s/919141991373/scratchpad/act/'
N,G,M='rU18Fk3uSDhmg5Xh41o4','Fahco4VZzobUeiPqni1S','XjGYkUkzth8BPs29fmcV'
D=[(N,"[quiet, slow, like telling a secret in the dark] You're ten. And this is when it gets bad. [short pause] Because when you turn ten... your brain opens a museum."),
(N,"[hushed] It's only open at three in the morning. [dry, flat] Entry is free. [long pause] [low] You can't leave."),
(G,"[very polite, smug, savouring it] Good evening. On your left, we have... Waving Back At A Man Who Was Waving At His Dog."),
(M,"[exhausted, begging] Please. I've got school."),
(G,"[ignoring him, enjoying himself] In this room, Saying Happy Birthday To The Birthday Cake. [delighted] And here's a new one! You said \"what?\" three times, and then you just... laughed."),
(M,"[small, ashamed] He'd told me his hamster died."),
(G,"[flat, no sympathy] He had. [short pause] We've done it in marble."),
(N,"[gentle, slowing down, a little sad] You used to sing in the kitchen, and your mum used to turn the radio off so she could hear you. [short pause] And one day, she notices that the radio's been on for weeks.")]
body=json.dumps({'model_id':'eleven_v4','inputs':[{'voice_id':v,'text':t} for v,t in D],'settings':{'stability':0.0}})
print('letters',sum(len(t) for _,t in D))
for u in('with-timestamps',''):
    c=subprocess.run(['curl','-s','-m','100','-D',W+'h','-o',W+'o','-w','%{http_code}','-H','Content-Type: application/json','-d',body,'https://api.elevenlabs.io/v1/text-to-dialogue'+('/'+u if u else '')+'?output_format=mp3_44100_128'],capture_output=True,text=True).stdout
    print(u,c)
    if c=='200':
        if u:
            import base64;d=json.load(open(W+'o'));open(W+'v4.mp3','wb').write(base64.b64decode(d['audio_base64']));json.dump({k:v for k,v in d.items() if k!='audio_base64'},open(W+'v4.json','w'));print(list(d),json.dumps(d.get('voice_segments'))[:500])
        else:open(W+'v4.mp3','wb').write(open(W+'o','rb').read())
        break
    print(open(W+'o','rb').read()[:400])
print([l.strip() for l in open(W+'h') if 'cost' in l.lower()])
