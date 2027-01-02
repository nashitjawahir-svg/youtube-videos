# How we work on this channel (read first)
The owner isn't technical: plain words, short messages, no code talk. London time.

## Rules the owner set
- **Show the finished video AND thumbnail first. Post or book nothing until the owner has seen that exact version and said yes.**
- Stop when told to stop.
- Show the script before recording voices.
- Search YouTube for an idea before writing it, and say what's already out there.
- Long videos: ElevenLabs voices (the key is saved in the environment; never ask for keys in chat). Shorts: free voices only.
- **Voice style for EVERY long video from now on (owner, 2 Jan 2027): like the wolf king recording.** Narrator = Don, lots of energy, clear full voices even in sad lines, whispering only when the story truly needs it. Animal sounds, crowds and big hits: real-sounding ones from ElevenLabs (`longform/voices/wolf/wolfsfx.py`, about 10 credits a second; owner loved the howls). How: notes in `longform/voices/wolf/tags.py`, recorded with `full.py`, checked with `whisper.py`.
- Long videos play at 24 pictures a second (owner found 12 "laggy", 2 Jan 2027). Any big story moment must be shown slowly and clearly enough that nobody has to guess what happened.
- Scene changes use smart hidden cuts (something passes the camera), see `cartoon-long`.
- Videos are for teens and up: "not made for kids". Keep them funny and family-friendly.
- Learn the method from other channels; never copy their characters, scripts, titles, jokes or pictures.
- This repo is public: no personal details, no photos or footage we don't own.
- Save new techniques into the skills.

## Which skill
- `video-ideas`: ideas bank and how the stories go. `cartoon-long`: writing, recording, animating and thumbnails for long videos. `blocky-short`: Shorts. `yt-package`: title and thumbnail check.

## Posting
- Through the Metricool connector (brand 9447378, Europe/London). Put the video (under 100 MB) and thumbnail on the `media` branch, use the raw.githubusercontent.com links with the commit id, and book at least 20 minutes ahead. Check afterwards that it says PUBLISHED, and never rebook without checking nothing went live.
- Shorts plan: 4 a week, Tue/Thu/Sat/Sun 6pm. Paused by the owner on 1 Jan 2027, apart from the snowman Short already booked for Sat 2 Jan 6pm.

## Where things are (2 Jan 2027)
- LIVE: "What If You Were the Only Person on Earth With ZERO Lies?" https://www.youtube.com/watch?v=5ZlFdfusoIk (17 min). First night: 699 impressions, 2.0% click-through, 32 views, 2:57 average watch.
- Live thumbnail is the owner's own: smug boy in a courtroom, everyone else with long lying noses. Great idea, readable in half a second. Aim for that: one visual joke, few words.
- NEXT long video (owner's plot, 2 Jan 2027): twins; parents throw YOU away over a birthmark line through your left eye; wolves raise you, you become their king; fight your strong twin Ace; parents beg, YOU NEVER FORGIVE THEM (owner changed this 2 Jan 2027: no happy-ever-after; you and Ace get along, then the third baby twist; new ending approved and recorded 2 Jan 2027). Script draft in longform/scripts/wolf.md, script approved by the owner 2 Jan 2027; voices approved by the owner 2 Jan 2027 ("its perfect"); animating in longform/wolf/film. Art style chosen by the owner 2 Jan 2027: day scenes = Anime look, night scenes = Movie Night look (longform/wolf/scene.py styles anime and cinema).
- Title for the wolf king video (owner, 2 Jan 2027): "What If You Were Raised by Wolves and Became Their King?" Owner is making the thumbnail. Final version (21.8 min, time-stop opening, pee/painting dad scene, Ace's blinking view of the pulled punch) sent to the owner 2 Jan 2027; don't post until the owner has watched it and said yes.
- Paused: respawn story (script and voices made), being late is illegal (script made).
