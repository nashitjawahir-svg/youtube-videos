# Blocky story Shorts with a horror turn: our system

**How sure is each thing?**
- **[M]** measured by someone else (the open guide `laSenu/roblox-in-this-town`, Nov 2026: about 12 hits against 5 weak videos, mostly TikTok). Small sample, not checked by us.
- **[C]** claimed by tool sellers or blogs, no proof shown.
- **[S]** seen in search results (titles, view counts). We have **not watched** these videos: YouTube's search pages open for us, but the one video page we tried sent us to its robot check.
- **[O]** our own decision or estimate. Test it, then change it.

## 1. Reference library
| Short | What we know | What we don't |
|---|---|---|
| KitBen, "NOBUDY BELEEVZ ME" | ~2.7M views, channel average ~180K [S] | shots, sounds, pauses |
| KitBen, "Everyone Has A Hole" #inthistown | ~3.7M, average ~147K [S] | same |
| TopRushBlox, "In This World, You Can Only Say 100 WORDS A DAY!" | versions at ~4.5M and ~7.2M, averages ~123K and ~287K [S] | same |
| "In This Town, If You Get Hurt, You Die" | the rule is the title [S] | same |
| "LILY IS NOT WHAT SHE SEEMS", "THATS NOT AUNTIE" (Ending 2) | identity horror with familiar people; more than one ending [S] | same |

**Our own count, 1 Jan 2027 [S]:** 248 Shorts from 11 YouTube searches. 49 had 1M+ views, 155 had under 100K. YouTube picks what search shows, so this is a hint, not proof.

| In the title | 1M+ views | under 100K |
|---|---|---|
| "In this town / world / school" | 24% | 25% |
| horror, scary, creepy | 14% | 27% |
| never, don't, can't, must, only | 10% | 24% |
| part 1, part 2, ending | 2% | 10% |
| family word (mum, sister...) | 14% | 28% |
| hide, seek, tag, game | 10% | 13% |

What we take from it: the "In this town" wording gives no edge on its own. Don't label the video as horror and don't split it into parts. Big ones name one strange, clear idea: "The Boy Who Could Borrow People's Talent" 15M, "HIDE AND SEEK IS DEADLY" 14M, "In This Town, Never Tell It Your Name" 10M, "In This Town, Walking Alone Is DEADLY" 8M, "My Hair Drops Coal When I'm Sad" 7M, "A Game Of Tag Is Deadly" 5.6M, "In This Town, Everyone Gets a Doll of Themselves" 2.6M in 6 days, "There Were TWO Moms In The KITCHEN" 1.1M.

**Originality watch:** hide and seek is a proven topic but others have done it, so our story A leans on its own twist (the game exists to keep track of him). "The Monster That Always Asks First" (1.9M in 2 days) has a top hat emoji in its title, so compare Mr Crumb with it before he's used.

To fill in per video once we can watch it: hook, first frame, first sentence, when the story starts, structure, dialogue, number of characters, personalities, animation, camera, transitions, rhythm, sound effects, music, silences, talking speed, emotions, comedy, suspense, ending, loop. Leave a box empty rather than guess.

**What separates hits from weak videos**
- The story decides. One channel with one look got 140K likes on one story and 5.5K on the next [M].
- First line: an impossible rule said as if it's normal, often with "except me" [M].
- A character big and readable by 1.5 s: 11 of 12 hits, 0 of 5 weak ones [M].
- Early details come back at the end [M].
- Few places, revisited: 49-83% of cuts stay in the same place, weak videos 18-33% [M].
- Typical shot 1.4-2.6 s. Nothing stands still over 3 s unless the stillness is the point [M].
- One recurring hero with one signature look; shock faces about twice a video [M].
- Never fully silent in those hits, and no narrator pause over 0.8 s [M]. We break this on purpose, once, at the scare [O].
- The "In this town" wording has been flooded with quick AI copies since Nov 2026 [M]. So we use a **house rule** ("In my house...") more than "In this town" [O].

## 2. Editing blueprint, 55-60 s [O]
| Time | Job | Cuts | Camera | Sound |
|---|---|---|---|---|
| 0-2 | The rule, said like it's normal. Milo big in frame | 1 | close, pulls back | voice on frame 1, one soft hit |
| 2-8 | Show the rule working, one funny example | 3 | wide then medium | light plucky tune, small foley |
| 8-20 | Fun escalates, plant 2 clues in plain sight | 6-7 | player-height camera, moving | tune, one comic hit per joke |
| 20-30 | First wrong thing. Nobody reacts but Milo | 4 | slow push in | tune loses its drums, low hum starts |
| 30-38 | An explanation that makes sense. Relax | 3 | wide, warm | tune comes back, slightly out of tune |
| 38-47 | The explanation breaks | 3 | longest shot, 3-4 s | music gone, room sound only |
| 47-52 | The reveal | 1-2 | hold | 0.8-1.2 s of near silence, then ONE sound |
| 52-58 | Last line changes what the start meant | 2 | same framing as 0 s | one long low note, cut dead for the loop |

About 24 cuts, close to one every 2.4 s. Blogs say 25-45 [C]; a scare needs room.

**Pauses:** between sentences 0.15-0.3 s. Before a punchline 0.3-0.5 s. Something's wrong 0.5-0.8 s. Before the reveal 0.8-1.2 s, once only.
**Silence** means voice and music stop and room sound stays at about -45 dB, so nobody thinks the video broke.
**Transitions:** hard cuts. One whip pan at most. Match cuts when a clue returns. No fades before the end.
**Captions:** 1-3 words, lower middle, on the exact word, one yellow word per line. Never over a face.
**Sound:** everything is made by us or CC0. No Roblox "oof", no meme sounds, no chart music. Music 8-12 dB under the voice [M]; about -14 LUFS overall [O].

## 3. Look
- **Our own blocky 3D models**, made in `cast.py`. No Roblox models, logo or items. The rules we could find say the Roblox name, logo and classic avatars can't go on commercial content without a licence; how that applies to ad money on YouTube is **not confirmed**. Until it is, no Roblox logo, and don't put the name in the channel name.
- **Camera:** wide lens above head height for normal life, so the place and its people are always in shot. Horror lowers the camera to Milo's height and stops it moving.
- **Animation:** every pose has a small wind-up and settles. Blink every 2-5 s, tiny breathing always. Head turns first, body 3-6 frames later. Reactions start 6-8 frames after the event.
- **The horror trick:** the wrong thing doesn't breathe or blink. Viewers feel it before they notice it.
- **Light:** warm lamp against blue night. Comedy is warm. As things go wrong the warm lamp shrinks; we don't just make it dark.
- Faces stay readable on a phone in every shot.

## 4. Story shapes
1. **The rule has a reason.** Silly rule > fun > somebody breaks it > now we know why it exists.
2. **Wrong person.** Someone is off > innocent reason > the odd one was the real one.
3. **It's me.** Milo notices things are wrong with everyone > he's the thing that's wrong.
4. **Running joke.** Same gag three times > the fourth time nobody in the room made it.
5. **Kind monster.** We're scared of it > it was guarding us > from what's here now.
6. **Two truths.** Two people each say "don't trust the other one". Comments pick a side, next Short answers.
7. **Backwards clue.** The last line makes the first line mean something else, and it loops.

**Checks before we build:** Does it pass the feeling test in 4b? Would it still be fun with the horror taken out? Can you say the twist in one sentence? Are two clues plainly visible on a second watch? Does the rule read with the sound off? If any answer is no, rewrite.

**Eight kinds of horror, rotated, never the same twice running:** mind, reality, identity, place, behaviour, time, feelings, sudden reveal. At most one jumpscare in four videos.

## 4b. Idea rule from the owner (1 Jan 2027): start with a feeling people know
Every idea must be something viewers have **felt, done or daydreamed about**, then pushed out of proportion until only animation could show it. Silly is good.

**Formula:** everyday feeling + one impossible rule + it keeps getting bigger + a price or twist.

Seen on the owner's reference channel (two screenshots, views as shown; videos not watched):
| Title | Views | The feeling underneath |
|---|---|---|
| What If Your GRANDMA Had Been Secretly Training You for 10 YEARS... | 47M, 12 days | secretly being special |
| What If You Could Choose Your SPEED Every Morning? | 28M, 3 weeks | being late |
| What If You Were the MAFIA BOSS but PRETENDED to Be a NORMAL STUDENT? | 20M, 6 days | wishing people knew who you really are |
| Everyone Thinks You're WEAK... But You're the STRONGEST Kid in SCHOOL! | 16M, 7 days | being underestimated |
| What If You Could Understand EVERY Language? | 15M, 2 weeks | wondering if people are talking about you |
| What If You Earned $1 for Every STEP You Took? | 9.2M, 4 days | wanting easy money |
| In This City, It's ILLEGAL to DRINK... | 6.1M, 1 day | being told no to something basic |

Patterns visible: "you" in most titles; one idea you get in a second; ordinary places (school, home, bus); the hero looks calm while something absurd happens; a number on the thumbnail; a winning idea is made again with one thing changed (grandma, grandpa, mum). All 12 run 15-23 minutes, so this works long as well as short.
Take the thinking, never the white-headed character, drawing style, titles or stories.

**Test before scripting:** (1) finish "you know when you..." in one line; if you can't, drop it. (2) Would someone tag a friend? (3) Is the silly version clear from one picture? (4) Does it grow at least three times?

Ideas bank:
- **On My Way:** lying "I'm on my way" from bed now teleports you there, exactly as you are.
- **I'll Do It Later:** everything you put off turns up in your room, and it's getting full.
- **The Wave:** you wave back at someone who wasn't waving at you. So who were they waving at?
- **Five More Minutes:** snooze really stops time for everyone else. Each time, something has moved.
- **Shower Arguments:** the comeback you thought of too late gets one more go, and the other person has been practising too.
- **Read at 21:04:** you can see what they're really doing when they leave you on read.

## 4c. Measured from the owner's reference recording (1 Jan 2027)
About 2 minutes: the openings of two "What if you..." videos, English voice. We measured these ourselves. Tone can't be judged by us, only measured.

| | Measured |
|---|---|
| Picture | a new shot every 1.4-2.1 s on average, typical shot 1.3-1.5 s, longest about 4 s (one 10 s gap may be missed cuts) |
| Talking | voice on about 76% of the time |
| Pauses | typical 0.36-0.39 s, a quarter are over 0.5 s, longest 0.8-0.9 s |
| Voice | moves about 4.8 semitones around its middle note: lively, never flat |
| Hook | the title idea is the first sentence; the story has started by about 6 s |

**How it's written**
- Always "you", always happening now.
- Very short sentences. One action each, and each gets its own shot.
- The narrator never laughs at the joke. Absurd things are said like facts.
- Exact small numbers make it funny ("not even 8 minutes old", "three and a half seconds").
- A joke or odd detail about every 8-10 s, in three kinds: (1) the dry add-on after a normal sentence, (2) somebody else reacting wrongly calmly, (3) the picture shows what the words leave out.
- Set up a small thing, then pay it off within 20 s (a nickname, a watch, a tape).
- Side characters want something too, and a rival gets beaten without the hero trying.
- After the big opening it jumps back to explain how this started.

Use the method, never their lines, characters or stories.

## 5. The cast
| | Look | Who they are | Voice | How they move |
|---|---|---|---|---|
| **Milo**, 13, hero | dark hair with one spike, blue striped top | Notices everything, explains it away. Brave for other people, useless for himself. Jokes when scared | the channel's boy voice | eyes move before his head; spike droops when scared |
| **Jaz**, 13, best mate | red hoodie, gold headphones | Loud, sure, always wrong. Loyal. Misses clues because of the headphones | quick and bouncy | big arms, leans into everything |
| **Pip**, 7, sister | yellow raincoat indoors, red bobbles | Says terrifying things calmly. Always right, nobody listens | flat, polite | hardly moves, looks just past you |
| **Mum** | green jumper, cream apron, bun | Warm, funny, hides things. Changes the subject | soft, slightly too cheerful | keeps hands busy; stops when a question gets close |
| **Mr Crumb**, neighbour | very tall, top hat, grin | Always outside. Always polite. Looks like the villain, usually isn't | slow, kind | never blinks, hat never moves |

- Running gags: Milo says "that's probably normal". Jaz's plans have a number ("plan nine"). Mr Crumb has always moved a bit closer between shots.
- Milo matches the boy viewers already know from the channel.
- Milo's weakness drives plots: he doesn't tell anyone until it's too late.

## 6. First three stories
### A. Hide and Seek (shape 1, behaviour)
Clues: white eyes in the dark of three earlier shots; Pip always finds Tom first.
1. In my house, we have to play hide and seek every single night.
2. Mum won't tell us why.
3. My sister Pip counts. And she's weirdly good.
4. Jaz hid in the washing machine. Found.
5. Jaz hid in a smaller washing machine. Found.
6. But she always finds someone else first.
7. [girl] Found you, Tom.
8. We don't have a Tom.
9. Mum said it's her imaginary friend. So that's probably normal.
10. Tonight, I got the best spot. Back of the wardrobe. Pitch black.
11. The door opened. Pip looked right at me. Then a bit higher.
12. [girl] Found you, Tom.
13. And she shut the door.
14. So I asked Mum one more time. Why do we have to play?
15. [mum] Because, love, this way we always know where he is.
16. Then Pip came downstairs, crying.
17. [girl] I can't find him.
18. [monster] My turn to count.

| Line | Sound |
|---|---|
| 1 | soft door knock on "have to", tune starts |
| 4-5 | drum tumble, comic pop on each "Found" |
| 7-8 | tune stops for 0.5 s, fridge hum |
| 9 | tune returns a touch flat |
| 10 | tune fades, coat hangers tick, close breathing |
| 11 | door creak; 1.0 s near silence before line 12. The breathing carries on after Milo holds his |
| 13 | door clicks shut, a second breath |
| 15 | single low note |
| 16-17 | small footsteps, a sniff, clock stops |
| 18 | whisper, very close; cut to black on the last sound |

### B. The Echo (shape 2, identity)
There's a tunnel where your echo answers back. Milo and Jaz shout jokes at it. Jaz's echo starts answering *before* he shouts. Jaz says somebody's hiding in there, pranking them. Then the echo says, in Jaz's voice, "Milo, run." Milo turns to Jaz. Jaz is smiling. **Twist:** the real Jaz is the one in the tunnel. **Clue:** the Jaz next to Milo only ever speaks after the echo, and his headphones are on the wrong way round.
Sound: tunnel reverb on everything, and the false Jaz has none. That missing reverb is the clue you can hear.

### C. Lost Things Come Back (shape 3, feelings and identity)
In Milo's house, anything you lose comes back by morning, slightly wrong. A sock with six toes. Jaz's hat, tiny. All funny. Milo remembers getting lost in the woods last week. Mum has been extra nice ever since, and won't quite look at him. **Twist:** the front door opens and the real Milo walks in, muddy. **Clue:** our Milo's top has one stripe too many in every shot.
Sound: a music box that plays one extra note each time something comes back. It plays when Milo sits down to breakfast.

## 7. Making one
Pick story > checks in section 4 > script > user sees the video > yes or no > book. **Nothing is posted before the user has seen it and said yes.** After 48 hours compare "stayed to watch", average watched and comments with our own last ten, since YouTube publishes no official target.

Sources: github.com/laSenu/roblox-in-this-town; tubestats.io (search results only); tryclico.com, bloxdevguides.com, hohjd.com, clippie.ai (claims); falconvid.ai, vidiq.com (Shorts stats); Roblox "Name and Logo" help page (search summary only, the page blocks automated reading).
