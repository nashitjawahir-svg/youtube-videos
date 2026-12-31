---
name: yt-package
description: Check a YouTube title and thumbnail text as a pair before posting. Use when writing or changing a title or thumbnail for this channel.
---
Adapted from github.com/Jakeschincariol/youtube-agent-skill (MIT, see LICENSE).

`python3 .claude/skills/yt-package/title.py --title "..." --thumb "..."` (leave emojis out)

1. Write 5 titles for the finished story and check each with its thumbnail text. Pick the one that says the scary idea most plainly; the score only breaks ties.
2. Fix: over 40 characters (phones cut it), thumbnail repeating words from the title, more than 3-4 thumbnail words, vague words such as "insane".
3. Ignore "no-number". It suits tutorials, not horror stories. Never invent a number.
4. The title must be true to the video and must not give away the ending.

Do not ask the owner to approve the choice; they asked for posting without approval.
