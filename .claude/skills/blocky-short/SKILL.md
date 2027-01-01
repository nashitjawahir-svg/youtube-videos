---
name: blocky-short
description: Make an animated blocky 3D story Short (Milo, Jaz, Pip, Mum, Mr Crumb) with voices, tune, sound effects and captions. Use when the owner asks for a blocky or Roblox-style clip, story or Short, or a change to one.
---
Everything is in `blocky/`. Read `blocky/GUIDE.md` first for story shapes, editing times, sound rules and the cast.

**Owner's rules:** show the finished video and wait for a yes before booking or posting. Same cast and voices every time. Tight pauses, sound running all the way through, no gore. No Roblox models, logo or items. Show the clip before asking for opinions on it.

**Ideas:** relatable first, silly or scary second. This applies to long videos too.

**Story standard** (owner, 1 Jan 2027: no "he finds out he has powers", nothing anyone could have thought of, the viewer should say "that was sick"): open in the middle of it, never on a discovery scene. Make the early jokes secretly the clues. Turn it over at least twice, with the last turn in the final 30 seconds. Every clue must be visible on a second watch. Model: `longform/scripts/respawn.md`.

**Jokes:** the owner wants jokes dropped in here and there, in the way the characters talk as well as in what happens (a throwaway aside, a deadpan reply), about one every 10 seconds. Never a joke in the last few seconds before a scare. Reference for delivery: the "secretly training you" videos; measure one once the owner sends a recording.

**Storyteller style** (GUIDE 4c, measured): "you", present tense, short sentences, dry facts, a new shot about every 1.5-2 s, pauses about 0.38 s. Narrator voice, see below.

**Who does the voices** (owner, 1 Jan 2027): Shorts are made entirely here with our own free voices. ElevenLabs is for the LONG videos only (10, 15 or 20 minutes, "what if you..." and "in this town..." stories), with a clearly different voice for each character. For long videos: Write the script in short numbered blocks in `blocky/scripts/`, give the blocks to paste, and time the animation to the files they send back. Label every line with who says it. For Shorts, use the method below.

**Old narrator method** (owner, 1 Jan 2027: every sentence went up, peaked and fell, so they all sounded the same and viewers would get bored). Measured "same tune" score: the creator about 0.2, our old voice 0.84. Aim for under 0.25, with about 60% of sentences falling at the end.
1. New machine: `bash blocky/setup_voice.sh`.
2. `acted.py` directs each line: its own height, tune, speed and pause. It makes the guide voice.
3. `pocket.py <guide.mp3> <name> <lines.json>` records several takes. Put 2-3 sentences in each group: one at a time brings the same tune back. Avoid starting a group with a weak word ("You") or using "...".
4. `pick.py <name>` keeps takes where every word is heard right, then picks the most varied mix.
5. `blend.py <takes> <k,k,k,k> <kokoro voice> <speed> <pitch> <out>` (owner: liked the earlier clear voices better, but the new delivery better): our clear voice follows the natural take's tune and timing, with a real gap after every sentence so none run together. Options sent: Mix-2 am_puck, Mix-3 am_fenrir, Mix-5 af_heart. Run jobs with different out names. If the owner still isn't happy, move to ElevenLabs.
Never use heavy squashing or a vocoder (buzz). Never guide it with a real person's voice without their OK. Put "Narration voice: Kyutai Pocket TTS (CC BY 4.0)" in the description. Voice not picked yet: the options are Natural-guy and Natural-woman.

**Talking speed:** the owner found the first clip a little too fast. Everyone now speaks 7% slower (the `*.93` line in `snip_sound.py`); keep that line in every copy. Pauses stay tight. Count about 17 words per 10 seconds.

## Steps
1. New machine: `bash horror5/setup.sh` (3D), `bash maker/setup.sh` (voices), ffmpeg.
2. **Story.** Start from a feeling everyone knows, blown out of proportion (GUIDE 4b: finish "you know when you..." in one line or drop it). Hook in the first line, something to see in every line, a payoff, one small button at the end. About 17 words fills 10 seconds with its pauses.
3. **Sound first**, because the picture is timed to it. Copy `snip_sound.py`; change the lines `L`, the effects and the silences. Run with `/opt/ytmaker/venv/bin/python`. It writes `out/snip/audio.wav` and `t.json` (word times, beats, loudness for the mouths). Transcribe it to check every word.
4. **Scene.** Copy `snip.py`. Keep the helpers (`rot`, `pop` = wind-up and settle, `ss` = ease, `face_` = talking and blinking, `put` = camera). Change the set, `pose(f)` and the camera per shot. Characters come from `cast.py` and face -y. New expressions go in `faces.py` as `<who>_<letter>`.
5. **Test frames** before the full render: `FORCE=1 W=360 TH=1 /opt/b3d/v/bin/python snip.py 20,62,118`, three groups at once. Look at them with `sheet.py`. Then delete `out/snip/f`.
6. **Full render:** `./snip.sh` in the background, four workers, resumes if stopped. Change 227 in it to the new frame count (seconds x 24).
7. `python3 snip_join.py` adds captions, colour and sound -> `out/snip/clip.mp4`. Check frames from every shot, the length and the loudness, then send it.

## Learned the hard way
- Four single-thread workers finish about 1 frame every 4-5 s at 576x1024; one worker takes about 16 s a frame. A minute-long Short is about 1,440 frames, so roughly 1h45 on one machine: split it between helper sessions if the owner agrees.
- In bash, `a; b &` only backgrounds `b`. Check that four workers are really running.
- The fast renderer (EEVEE) is slower than Cycles here because there is no graphics card.
- Outdoor sun scenes render clean at 8 samples. Dark indoor ones need about 40, so they cost far more.
- Keep `view_settings.exposure` near 0 or skin and sky wash out.
- Hide a big reveal from earlier shots with camera angle; cuts hide characters being moved.
- Anything resting on a head: put it above the squashed height, and centre it on the character.
- Flat brows read as deadpan. Brows sloping in read as angry.
- Put a character's feet at z=0, or they float in front of steps.
