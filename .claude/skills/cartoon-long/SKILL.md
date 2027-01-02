---
name: cartoon-long
description: Make the long (10-20 minute) "What if you..." cartoon videos in our own 2D style. Use for long story videos, their scripts, frames and characters.
---
# Long cartoon videos
1. Idea: something everyone has felt or daydreamed, blown out of proportion. See `blocky/GUIDE.md` 4b.
2. Script: `longform/scripts/`. Lines are `**NAME:** words`; what we see is in *italics*. About 2,400 words is 16-17 minutes with pauses. Open mid-action, then go back to childhood. Plant clues early and pay them off late. "You", present tense, short sentences, dry jokes. No "he finds out he has a power" scene. The story must work alone; a part 2 is only an open door.
3. Frames first: draw about 10 frames, show them, and wait for a yes before voices or animation.
4. Voices: ElevenLabs, one clearly different voice each. Keys only through the secure form, never in chat.
5. Nothing is posted until the user has seen that exact video and said yes.

## Drawing
- `longform/art/lib.js`: cast (`C`), `man(who,x,y,size,options)`, `bubble`, `glow`, `beam`, `vig`. Options: `eye` open/wide/tear/happy/shut/squeeze/half, `mouth`, `brow`, `look`, `arms`, `legs`, `phones`, `red`.
- `longform/art/scenes.js`: one function per frame. `node draw.cjs 2 f01` draws to `out/`.
- Look: thick dark outlines, big square heads, big eyes, bright tops, one strong light per scene, dark edges.
- Ghosted copies of Milo mean a repeated go. The red light on the headphones means a click.
- Look at every frame: bubbles must not cover faces or words, and headphones go over the hair.
- Characters are ours. Never copy another channel's.

## ElevenLabs
- Connected. `longform/voices/say.py` makes one line; the network adds the key. About 1 credit per character.
- Look voices up by name, never type an ID. Library voices need a paid plan through the key.
- Keep each finished clip so no line is paid for twice. Transcribe to check the words.
- Make a short voice test and let the user pick the narrator first.

## 3D rooms with flat characters (test)
- `longform/art3d/cut.cjs` saves characters as see-through cutouts; `museum.py <outdir> <first> <step> <total>` renders the room. Run 4 workers (first 0-3, step 4).
- About 30 seconds a picture per worker, so keep 3D for the big moments and the rest 2D.
- Narrator style the owner wants: like their reference creator (GUIDE 4c): dry, lively, quick, pauses about 0.38 s. Match the style, never clone the person. `direct.py` directs, evens the pauses and measures it.
- The free plan blocks designing new voices (`design.py`) and allows 2 requests at once.

## How a strong 20 minute story is built (studied from the reference creator, method only, never their words or events)
- Dense: about 4,000 words in 20 minutes, typical sentence 8 words. Aim for 3,000+ in ours.
- First line is the whole idea. Then climb through the ages, one new place and one visual joke per age, each bigger than the last.
- The viewer spots the secret before the hero does. Keep one extra secret for the climax and one tiny last one for the final line.
- Plant 6-10 small things early (an object, a habit, a silly line). Bring nearly all of them back in the big scene, where each one helps.
- The hero gives up winning to help somebody. That is the heart.
- After the emotional scene, finish on a joke. Mirror the very first scene near the end.
- Side characters have running jokes. Put the subscribe line inside the story as a joke, about 2-4 minutes in.
- From a second story of theirs: set the rule in the first seconds, then show funny loopholes. A nobody in the background keeps turning up. Somebody makes a small promise early, and the last scene keeps it. Clues to the answer sit in plain sight. The big moment is a quiet line between two people, not the action.
- Tone (owner, 1 Jan 2027): funny and kid-friendly like the reference creator, not heavy. Silly picture jokes all the way through, and only one or two soft moments, each followed by a joke. No grief, no crying scenes dragging on.
- Starter plan is on (1 Jan 2027, 30,000 credits a month). Library voices and voice design now work. Use `timed.py` for final lines: it puts a real 0.38 s gap after every sentence (Alex runs them together without it).

## Recording a whole script (worked 1 Jan 2027: 264 lines in about 5 minutes)
1. `record.py script.md <work>`: one clip per line, with the cast and acting notes at the top of the file. Finished lines are kept.
2. `check.py <work> <lines json>` compares every line with the script. Very short lines often fail only because the checker is bad at them: listen again inside the joined track before paying for a retake.
3. `join.py <work> script.md` evens the volume and makes `master.wav` and `times.json` (use these times to animate).
4. `listen.py <full path to work> out.mp4` makes a simple listening copy. Get a yes before animating.
Backups of the clips are in `longform/voices/respawn/` (sound plus letter timings).
- Kids must sound like kids: a voice around 250-300 Hz, not 170 Hz. When comparing voices, show ONE character, the SAME words, and a big letter for each voice.

## Acting (owner, 1 Jan 2027: line-by-line recording had "no soul" and never changed)
- Record a whole scene as one conversation with `scene.py` (Text to Dialogue, `eleven_v4`, stability 0), so characters react to each other. 940 letters cost 376 credits on Starter.
- Every line gets its own acting note: creepy is quiet, jokes are flat and serious, sad is slow, big moments are big. NOT lively all the time and never silly where the scene isn't.
- Don't even out the volume line by line: it squashes the feeling. Only set the overall loudness.

## The narrator IS you (owner, 1 Jan 2027)
- No separate narrator plus a named hero. The hero is "you", with no name, and the narrator's voice also says everything "you" say out loud.
- Other people (mum, dad, best mate, police) keep their own voices and talk to "you".
- Start inside a normal day in a world with one silly rule, then let it snowball.

## What a hit story of this kind does (studied 1 Jan 2027; learn the shape, never copy story, lines or objects)
1. Open on the PROOF, not the set-up: a scene where the secret or rule already causes something amazing. Say the big idea in one plain sentence by about 0:35.
2. Two to four minutes of fast wins, each bigger than the last (home, school, town, country, world), about 20 seconds each, with exact odd numbers.
3. Hide one open question early and don't answer it until the last quarter.
4. Plant small ordinary things in the fun part (a habit, a mark, an object) and make every one matter later. Nothing is there only for decoration.
5. Around a third in, somebody is clearly hiding something. Halfway, the truth comes out and it HURTS: it changes what the fun part meant.
6. "You" make a bad choice and become someone you don't like. A small scene at home shows what it cost.
7. The ending is won with the planted thing, not luck, and "you" choose people over the prize.
8. After the climax, quickly pay off every side character, then end on a tiny joke that repeats an early moment. Last line asks the viewer: would you want this?
9. Short concrete sentences. Show feelings through what people do, never "you feel sad".
Ours stays funnier: keep a joke every few lines, but give it one real hurt. That is the "soul".

Second hit studied the same day, same shape. What both share:
- "You" have a SECRET the viewer knows by 0:35 and nobody else does. Most of the jokes come from people not knowing.
- The world reacts to the secret and gets sillier, then turns nasty.
- The person who loves you most gets hurt by it, without knowing it was you.
- At the biggest moment, in front of everybody, one small lie would save you, and you tell the truth.
- Winning doesn't fix it. You have to make it up to one person, slowly, in small funny steps.

## Sound effects (owner, 1 Jan 2027)
- A sound NEVER lands before or on top of the words it belongs to. Let the person finish, wait about 0.3 s, play it, then carry on.
- Clapping, crowds and noise never cover somebody talking. Leave a gap for them.
- ElevenLabs' line times from scene recordings drift 1-2 s early. Always cut with `real_cuts()` in `scene.py`, then transcribe each cut line to prove no words spill into the next one.

## Full recording, the good way (17 min in about 4 minutes, 6,500 credits)
Files in `longform/voices/zero/`: `tags.py` (one short feeling per line), `full.py` (records each scene as one conversation), `cut.py` (finds real word ends and checks every line), `final.py` (pauses, sounds, music by mood, and a check that no sound touches talking), `show.py` (listening copy).
- Tease then replay (owner's idea): show a strange reaction first without the reason, then replay the scene from a new angle with the reveal.

## Animating (2D, worked 1 Jan 2027)
Files in `longform/anim/`: `cast.js` (the new characters), `court.js` (`frame(t)` draws the picture for any second), `render.cjs` (frames at 24 a second, 3 workers), `env.json` (loudness of the voices for the mouths).
- Time every shot from `voices/zero/scenes/times.json`. Change the shot every 2 to 5 seconds, and keep something moving in each one.
- Before the full render: make a sheet of about 25 moments and look for cut-off numbers, floating bodies with no bench, empty edges when the camera moves, and bubble tails over words.
- "You" in this story: messy brown hair, orange hoodie. Not Milo.

## The look the owner wants: "just a little 3D" (1 Jan 2027, replaces flat 2D)
Owner: cartoony 3D, not too much, NOT like the Blender horror video. Reference: the TOI-Histoire screen recording they sent. Copy the method only, never their white-headed character, rooms or jokes.
- People stay DRAWN (thick dark outline, soft airbrush shading) and stand as cut-outs in a real 3D world. The world has no outlines: wood floors with grain, patterned wallpaper, curtains, bright daylight, soft shadows, plants, props.
- Close-ups: blurry background. Wide shots: a blurry head in front for depth. Smug half-closed eyes are funnier than wide eyes all the time.
- Files in `longform/toon/`: `kit.js` (cut-out characters, 3D numbers, textures), `sets.js` (rooms and shots), `render.cjs` (`node render.cjs <outdir> <part> <parts> 0-18 90.4-110.7`), `three.bundle.js` (three.js 0.170).
- About 1.2 s a frame for each worker. No ElevenLabs credits used.

## Building a whole film in the "just a little 3D" look (longform/toon)
- `tl.json` = [start, end] of every spoken line. Each shot is one line: `at(startSeconds,(t,k)=>{room('kitchen');who(...);thing(...);look(...)})`. Shots last until the next `at`.
- `rooms.js` has the toolbox: `defroom`, `who` (character), `thing` (prop), `numb` (floating number), poses (`AR`, `pnt`, `wave`, `walkP`), `sp(t,line)` for lips, `POST` for flat words on top. `s1.js`-`s4.js` are worked examples of every kind of scene.
- Rooms with `night:1` get real night: moon in the window, blue light, tinted characters. Never fake night by darkening the whole picture; it goes gloomy.
- Keep signs and banners well above head height or the floating numbers land on them. Leave air above the tallest hat in close-ups.
- Jokes about things that do not exist (the microwave) go in a thought bubble, never in the room.
- Check with a contact sheet of one still per shot (about 45 stills a minute) BEFORE rendering. Read the script line beside every still.
- Render 4 workers in the background, `node render.cjs <out> <part> 4 <from>-<to>`; about 380 frames a minute, so a 17 minute film takes a bit over an hour. It skips frames already made, so delete only the changed seconds and run again.
- Anyone on a chair, bench, sofa or step MUST use the sitting pose: `who(key,char,x,floorY,z,{sit:seatHeight,...})`, with z just in front of the seat's front edge. It draws bent knees and puts the feet on the floor. The owner noticed straight away when people stood through their chairs.
- Nothing floats: cakes, mugs and phones need a table or a hand under them.

## Thumbnails (the owner's chosen look)
- Draw thumbnails in the hand-inked comic style, NOT the film's blocky style, but with the film's own characters. Kit: `longform/thumb/inklib.js`; example scene `zero.ink.js`; render with `node longform/thumb/ink.cjs <scene.js> <out.png>`. Export 1920x1080 jpg under 2 MB.
- One calm or odd character big in the middle, everyone around them losing it: bulging eyes, separate teeth, real hands, tears, sweat.
- Every character owns a different bright colour (green, blue, orange, purple, yellow, pink). Busy background slightly blurred, bright yellow-green glow behind the middle character, thin white edge round each character.
- One yellow sign with 1-2 words. Keep the bottom-right corner free of text for the time stamp. Keep all text inside the frame.
- Take only the method from reference thumbnails; never copy another creator's character, scene or wording.
- Look at it at 250 px wide before sending. Show the owner first; never swap a live thumbnail without a yes.

## Pace and camera (owner's feedback, 2 Jan 2027: the lies video started flat, mellowed out, and looked too kiddy)
Measured from the owner's reference (a "secret lair school trip" video by What If Hours). Use the method, never its story, characters or yellow hoodie:
- A cut about every 2 seconds in the first 45 seconds. No shot sits still: slow push-in, sideways slide, or a fast fly-through.
- 0-3 s one huge exciting picture. By 4 s we're with the characters and someone's causing trouble. By 15 s the first hit. By 20 s the big reveal.
- Hits: freeze for 1-2 frames as a black-and-white drawing with speed lines, then a hard push.
- Change of place = fast fly-through with motion blur, not a fade.
- Something close to the camera in most shots (a seat, a shoulder, a tree). Low camera for power. Big crowd shots for scale.
- Spoken lines also appear in speech bubbles, typed out word by word.
- Fix the middle: a new problem, place or reveal at least every 45 seconds.

## Characters from 2 Jan 2027
Everyone is a solid black figurine with plain white glowing eyes and a white mouth. Tell them apart by hair, hat or beard, clothes, colour, height and build. Older, taller proportions, not toddler-sized. Main character: spiky brown hair, blue hoodie, NO yellow hoodie (that's another channel's character). Scene and five test looks: `longform/wolf/scene.py` + `post.py` (Blender, `/opt/b3d/v/bin/python`).

## Fast 3D method (2 Jan 2027, `longform/wolf/`)
`python3 mkexport.py` (makes export.py from scene.py) -> `/opt/b3d/v/bin/python export.py <anime|cinema> <dir>` (bakes shapes, an 8-step run cycle and every frame's positions) -> `node fast.cjs <style> <dir> <outdir> 1920 <part> <parts>` (draws them; 4 at once) -> `animpost.py <outdir> <out.mp4>` (cuts, hit flash, sound).
- Full HD takes about 0.2 s a frame with 4 running, so 20 minutes at 12 pictures a second is about an hour of drawing. The old Blender rendering took several seconds a frame at under half the width.
- People run towards -y, so the ground, trees, rocks and sparks must move towards +y. The owner spotted them going backwards once. Always check direction in a side shot.
- In side shots remove trees between the camera and the hero, and keep big wolves from covering him.
- Main character has a line down through his left eye; twin Ace has it on the right.

## Smart cuts (owner's request, 2 Jan 2027)
Whenever we change place, time or age, hide the join. Something passes right across the lens, covers the whole screen for the join, and the new scene is behind it, still moving the same way at the same speed. Both sides must be fully covered at the join. The thing passing must face the way it's moving.
Ways to do it, don't use the same one twice in a row: tree trunk, running wolf, cloak swish, falling tree, smoke or snow burst, diving into an eye and out of another, moon becoming an arena light, a fist filling the screen, splash of water, jump down and land a year older, door or poster, lightning flash.
Use them for scene changes and big moments (about 1 or 2 a scene). Inside fights and jokes, keep plain fast cuts so it stays punchy. Working examples: the wolf and trunk in `longform/wolf/mkexport.py` ("hidden cut").

## Voice energy (owner, 2 Jan 2027: "a little enthusiasm and less of the whispering")
- Don't use the notes whispering, hushed, quiet, soft or breathy unless the story truly needs it. They leak into the lines around them. For sad lines use "voice cracking", "honest, clear voice" or "holding it together". Give nearly every line some drive.
- `longform/voices/wolf/whisper.py` scores every line: under about 0.2 is a whisper, 0.7 is normal talking. The zero video had several lines near 0.05.
- `wolf/cut.py` is the better line cutter (it also uses how long each line should last). Use it instead of the one in `zero/`.
- Check each voice's loudness. Turn a quiet voice up by one fixed amount for the whole film.
- Before recording, add up the cost (about 0.3 credits a letter) and remember the ElevenLabs key has its own cap as well as the plan's.

## The film engine (wolf king, 2 Jan 2027) - use this for the next long video
Everything is in `longform/wolf/film/`. Black figurines with white eyes, anime look by day, Movie Night look by night.
1. Script with `**NAME:** line` -> record with `full.py` -> `cut.py` -> `mouth.py` (mouths) -> write the shots -> `node times.cjs` (works out all the timing).
2. Shots: one file a part (`s01.js`...). `S_([2.1,'158',.3],{l:look,s:[[time,sound,volume]],m:music mood,a:background},(t,u)=>{...})`. Numbers are seconds of silence, text is a line number; `'158:0-.5'` is half a line, so one long line can have two or three cameras.
3. `bash peek.sh out.jpg first last` draws small pictures of every shot on one sheet. Look at every shot before the big run.
4. Big run: four copies of `node film.cjs shots <folder> 1920 k 4 0 <frames>` in the background, 24 pictures a second, about 2.5 hours for 19 minutes of film. Stopping and restarting keeps finished pictures; changes near the end don't touch what comes before.
5. `sound.py` makes the whole sound: voices, effects, backgrounds, music by mood; everything drops when somebody talks. Real-sounding effects come from `voices/wolf/wolfsfx.py` (ElevenLabs, about 10 credits a second, so very cheap). Animals, crowds, thunder and big hits must be real ones, never made-up tones.
6. Thumbnail: a scene in `test.js`, then `thumb.py` for the words.
Lessons:
- Anything red in a red scene disappears. Put the one important colour in a world of the opposite colour.
- Nobody may face away or hide their face behind a hand in a close-up. Glows hide faces, keep them small.
- The owner doesn't like sloppy happy-ever-after endings. Let wrongs stay wrong, keep the friendship, end on a twist.
- To change a few lines later, record only those as an extra scene (see scene 16 in `full.py`); nothing else is paid for again.

## Before sending a finished film (learned 2 Jan 2027)
- If the length of any scene changes after pictures are drawn, work out the shift PER SHOT from the old and new `timeline.json`; never assume one number. A wrong guess put 11,000 pictures 1/12 s late and made 60 cuts flash.
- Always run `film/flicker.py` (finds single pictures out of order) and compare about 20 saved pictures with fresh ones, then `film/join.sh`.
- Redraw hidden cuts with the running wolf after any shift; its legs follow the overall clock.
- Thumbnail words must never cover a face.
- **Redrawing after an edit:** keep a copy of the old film folder and its timeline.json, then `node remap.cjs <old film> <old timeline.json> <old pictures> <new pictures>` links every unchanged picture at its new number; `film.cjs shots` draws only the gaps. `join.sh` works out the length itself.
- **Clear storytelling (owner, 2 Jan 2027):** show learning in steps with DAY 1 / DAY 30 / DAY 365 in the top left corner (never over a face), AGE captions at every jump in time, a narrator line whenever the place or plan changes, big title cards for big moments (THE WOLF KING), and if someone is hurt, have a character say they're okay.
- **Suspense trick (owner loved it, 2 Jan 2027):** for a hit that gets stopped, cut to black just before it lands, then show the view from that person's eyes: eyelids open a little, blink, open more, blink, open fully on the frozen fist (`lids()` in `s13.js`). Only then cut to the side view.
- **Big discoveries need a silly reason to be there** (needing a pee, getting lost), then a side-by-side comparison with words on screen, then the narrator says the truth out loud ("That man was your dad").
- **Opening narration over a fight (owner asked, 2 Jan 2027):** never have someone walking or running on the spot behind the talking. Stop time instead: the attacker leaps and freezes in mid-air, colours go blue, bits hang still, music drops, and YOU turn to the viewer and say the line with your mouth moving. Then time restarts and the hit lands (`leap1`, `hang1` in `s01.js`).
