# How to make and post a Short
The owner wants 4 public horror Shorts a week (Tue, Thu, Sat, Sun).

**Approval first (owner's rule, 1 January 2027; replaces the old "post without asking"):** show the finished video and thumbnail in the chat and wait. Book or publish it only after the owner says yes to that exact version. If they ask for changes, make them, show it again and wait again. No answer means no post, even if the 18:00 slot passes. A yes covers one video only.

**The main character never changes**: the boy with dark hair and a blue striped top. Always draw him with `"hero":1` on `person` (no other shirt/hair), and always narrate in the boy's own voice (the default, no `[name]`), first person. The owner picked this voice and the `[girl]` voice: never change them. Only the stories change. Side characters may appear but must look clearly different.

1. **Guard.** Metricool `getScheduledPosts` (brand 9447378, Europe/London) for today. If a YouTube post already exists today, pending or published, stop. Also note whether yesterday's post published; report failures.
2. `git pull`, then `bash maker/setup.sh`.
**Series format, from 3 January 2027 (owner's choice): the boy goes to other people's haunted homes and possessed relatives.** Every story from now on uses it, and it should be properly scary.
   - Someone he knows (friend, classmate, neighbour, cousin) asks for help: "Something is wrong with my uncle." Never a stranger from the internet, because teens could copy that.
   - Shape: 1) the message or the scariest moment as the hook, 2) he arrives and something is slightly off, 3) the one rule or warning, 4) night, and it gets worse in two or three clear steps, 5) he sees it properly, 6) one last scare, said and shown.
   - Rotate who or what it is: uncle, gran, dad, sister, twin, baby monitor, attic, basement, mirror, doll, old photo. Never the same one twice in a row.
   - The possessed person is frightening through wrong behaviour (standing still in the dark, smiling too long, talking in another voice, `blank` white eyes), not wounds. `[monster]` speaks through them in short lines. Nobody is killed.
   - Use quiet before each scare, filmed-on-his-phone or camera moments, darker rooms, and slow zooms.
   - Each Short is a full story on its own. Original stories only: do not copy any channel's episodes, characters or names.
3. **Write a new story**: `stories/YYYY-MM-DD-slug.json`. Read the titles and a few recent stories first; use a new premise, setting, wall colours and ending, with the same hero and voice. **about 60 s (55-65)**, about 110-140 words, original (no copied creepypasta, no real people, no brands or copyrighted characters). Hook in the first line, twist in the last. Spooky, never gore, self-harm, sexual content or violence to children.
   **Keep it easy to follow (owner's rule). Audience: teens, 13 and up. Not aimed at young children, so keep madeForKids false; if that ever changes, ask the owner:**
   - One simple idea you can say in one sentence ("a snowman moves closer every night"). One place or two, one monster, at most two other characters.
   - Tell it in time order, no flashbacks.
   - **Twists (owner's choice, January 2027): about one story in three gets a twist nobody sees coming**, the rest get a straight scare. A twist must be fair (the earlier scenes still make sense) and then said and shown outright in one plain line, never left for viewers to work out. Model: `stories/2027-01-03-her-dad.json`. Do not repeat a twist.
   - Say plainly who is talking and what just happened, and show the same thing on screen at that moment.
   - Short everyday words, about 10 words a sentence at most.
   - **The last line (owner's feedback):** the monster is on screen, close up, while it speaks, so nobody wonders who is talking. Its line must be a direct threat to the boy ("I don't like my face. I want yours."), never a flat statement of fact ("I made my own face" was rejected as lacklustre). The owner likes slow reveals where the boy finds it himself: a torch beam landing on a face on the ceiling (`stories/2026-12-31-snowman.json`).
   - The ending is one clear scare that is both said and shown. Test: could someone half paying attention retell the story after one watch? If not, rewrite it.
   - Scary, not gory: nobody is killed, and no real-life dangers to copy.
   **Title and thumbnail:** follow `.claude/skills/yt-package/SKILL.md` to pick them.
4. `bash maker/make.sh stories/X.json --sheet`, then LOOK at `build/sheet.jpg` and `build/thumbnail.jpg`. Fix cut-off text, overlaps, props floating or hidden, scenes not matching the words. Repeat until good.
5. `bash maker/make.sh stories/X.json` for `build/video.mp4`. Check it is 40-175 s with audio.
6. `python3 maker/srt.py build/timeline.json transcripts/X.srt`, then commit the story and transcript to `main`. Then `bash maker/publish.sh` puts the video and thumbnail on the throwaway `media` branch and prints two links.
7. **Send the video and thumbnail with SendUserFile (status proactive), give the title, and ask if it can go out. Stop here until the owner says yes.** Then run `bash maker/publish.sh` again if its links are old, and use Metricool `createScheduledPost`: today 18:00 Europe/London (if that has passed, 10 minutes from now), youtube, type short, privacy public, category ENTERTAINMENT, madeForKids false, isAiGeneratedContent false (stylised cartoon), title, description as `text`, tags, media link, videoThumbnailUrl link. Confirm the response's media URL is on static.metricool.com.
8. If anything fails, post nothing broken: say plainly what failed. Never post twice in a day.

**If the owner says stop:** stop work at once, turn off the scheduled task, and do not create or change any post. Tell them which posts are already booked, and ask whether those should still go out. Start again only when they say so.

## Story format
See existing stories. Scene: `say` (lines), `before/after/min` seconds, `sfx` [{name, at (negative = from scene end), vol}], `view`.
Sfx: slam knock creak sting heartbeat beep steps static whoosh ring drip bell engine.
View: `set` (room by default, `outside`, `none`), `wall`, `floor`, `dark` 0-1, `red` 0-1, `cam` {zoom,x,y,shake}, `props`.
Props are in `maker/draw.js` (`P`): door window bed desk monitor lamp poster wardrobe mirror phone panel text table stairs tree car house shadow hand person. All take x, y (floor = 1150), s, rot, alpha, from/to. Numbers can animate: `[from,to,startFrac,endFrac]`.
Close-up: person with s 2.5, y 1660. New props for one story: `stories/X.js` with `P.name=o=>{...}`.
Narrator: the built-in default (`hero` in `maker/audio.py`). Do not set `voice`, `speed` or `cast` in a story. The eerie string background is added by itself and goes silent just before every `sting` or `slam`; do not set `music`. The owner disliked loud, wobbly scare sounds: use `sting` once per video, for the reveal, and `slam` once at most, at the very end, with the screen cut to black (`{"type":"black","from":..}`) on the thud and `after` 1.5 so it rings out. Write speech the way a teenager talks, in full natural sentences; one- or two-word lines sound robotic.
**Cast (the owner asked for this in every video):** start a `say` line with `[name]` to change voice: `[monster]` deep and ominous, `[creepy]` the narrator slowed and lowered for unsettling lines, `[announcer]`/`[badannouncer]` speaker voice, `[intercom]` through a phone or doorbell, `[device]`, `[dad]`, `[mum]`, `[girl]`. Anything a character or monster says must be in its own voice on its own line, never read out by the narrator ("he said, ..."). Let the monster speak at least once, usually the last line; use `[creepy]` on 1-3 lines only. Natural, short speech with contractions.
**Pacing matters to the owner:** sentences must be clearly separate. The maker pauses after every . ! ? automatically. Write short full sentences with correct punctuation, one idea each, at most one comma; never end a scene mid-sentence. Before posting, check the pauses the maker prints are 0.35 s or more, except after a comma.
