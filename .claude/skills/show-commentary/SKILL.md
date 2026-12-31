---
name: show-commentary
description: Make a long TV-show commentary video (Breaking Bad style, "something you missed") for the commentary channel, from idea to finished video and thumbnail. Use for any new long-form show video. Not for the horror Shorts; those follow maker/DAILY.md.
---
# Show commentary video

Worked example: `longform/combo-full.json` + `longform/combo-full.js` (joins `combo-part1` and `combo-part2`).

## What the owner wants
- Real things from the show that went under the radar. **No "what if" stories**: tried, found boring.
- Bold-claim title. Thumbnail: one character picture, 2-3 words, a red box.
- Glowing frame over a blurred background, big white captions, real pictures over drawn scenes "just here and there".
- Audience is teens: short sentences, one idea per line, say who each person is and how they connect.
- Clear pauses between sentences. A character's quote gets its own voice (`[quote]`), never the narrator's.
- Show the video first. **Never post one until the owner has watched it and said to post it.**

## Before writing: outcome, context, limits
Settle these from what is already known; ask only for what is missing, in one message.
1. Outcome: which event, and the one-line claim the video proves.
2. Context: which characters appear, and which pictures the owner can supply.
3. Limits: length, one video or parts, deadline.
Aim high: look for the chain of consequences nobody talks about, not a plot summary.

## Script
1. Hook (first 20 s): the forgotten thing, the big claim, the question that hangs over the video.
2. Subscribe scene (`PIC.sub`) straight after the title, about 8 s.
3. Numbered chapters. Tell viewers early what they will get, and return to the same visual (dominoes, chain) so they can see progress.
4. A new picture every 2-6 s. Put the key word on screen as it is said.
5. End by answering the opening question, then ask viewers one question for the comments.
- Look up every plot fact. List any that could not be confirmed when handing over.
- No gore or guns on screen.
- Check the title with the `yt-package` skill and the pacing with `yt-retention`.

## Make it
1. `longform/NAME.json` (scenes) and `longform/NAME.js` (drawings). Reuse helpers in `maker/kit-long.js`; `include` loads another video's drawings.
2. Pictures go in `longform/photos/`. They are copyrighted: **never commit them**. Improve quality only; do not change the person. Start this early, it is the slowest step.
3. Voice: `/opt/ytmaker/venv/bin/python maker/audio.py longform/NAME.json build-NAME`
4. Preview: `NODE_PATH=$(npm root -g) node maker/render.js longform/NAME.json build-NAME --sheet`. Look for cut-off heads and labels, and text over faces.
5. Same command without `--sheet` for the full video. Check length, sound level, black sections and sample frames.
6. Captions: `python3 maker/srt.py build-NAME/timeline.json transcripts/NAME.srt`
7. Send the video, thumbnail, title and description, with unconfirmed facts listed.

Mirroring pictures does not prevent copyright claims; say so if asked.
