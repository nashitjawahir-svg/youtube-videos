---
name: yt-retention
description: Find where viewers stop watching, from a YouTube Studio audience-retention CSV. Use when the owner sends a retention file or asks why people stop watching.
---
Adapted from github.com/Jakeschincariol/youtube-agent-skill (MIT, see LICENSE).

`python3 .claude/skills/yt-retention/retention.py FILE.csv --duration SECONDS --transcript transcripts/NAME.srt`

The owner downloads the CSV from YouTube Studio: the video, Analytics, Engagement, the retention chart, download. Transcripts are saved in `transcripts/` for each story.

- CLIFFS are the useful part: which line was playing when people left.
- The "hook leak" covers 30 seconds, which is about half a Short, so its healthy/severe label does not apply. For Shorts, read the first 3-5 seconds of the CSV directly.
- With few views the chart is noise. Say so, and do not change the format because of one video.

Report the single biggest drop and one change for the next story, in plain words. Write a lesson into `maker/DAILY.md` only when several videos show the same thing.
