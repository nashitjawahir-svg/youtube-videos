# 10-minute horror compilation: 5 stories (owner's brief, 1 January 2027)
Brief: 5 completely different stories, ~2 min each, ~10 min total, realistic cinematic look (not cartoon), own look and sound for each, each more intense than the last, hook in first 10 s, strategic jumpscares, real silence, twists. Teens: no gore. **Show the owner first; post only after a yes.** Narrator = the chosen `hero` voice; kid voice = chosen `girl`.

Look: Blender (bpy 5.3.1, `/opt/b3d/v/bin/python`), Cycles CPU, ~5 s per 960x540 frame at 32 samples. Poly Haven CC0 models/textures/HDRIs (allowed hosts dl.polyhaven.org, api.polyhaven.com), MakeHuman CC0 people (`/opt/b3d/h`). Method: one high-quality still per shot plus depth, and a second still with other lights or a moved figure; `comp.py` adds handheld camera with depth parallax, moving torch beams (mask between lit and unlit), flicker, grain, lens effects, captions. True frame-by-frame animation only for dashcam driving and short figure moves.

1. THE MAN ON THE B-ROAD (unexplained) - dashcam, sodium orange night road. He passes the same man, back turned, again and again. Then the lamp is empty. The cabin camera shows him in the back seat, still facing away.
2. WARD 12 (paranormal) - closed care home, cold dusk blue, dust, old beds. The call bell rings with no power. Shapes under the sheets. "You're in my bed."
3. TWELVE (jumpscare) - shop after closing, white and green strip lights on a motion timer. Eleven mannequins, he counts twelve. Fake scare, silence, phone, then the face.
4. THE OTHER SIDE (psychological) - bright warm morning home. Everything slowly turns backwards: clock, writing, his own hand. He is the reflection, and the real him walks away from the mirror.
5. HOLD MY HAND (most terrifying) - power cut in an old house, near black, phone light and lightning. Hiding with his little sister from the thing that copies voices. She rings him: she is at Nan's. "You said you wouldn't let go."
Opening: "Count them." Eleven shop dummies, lights blink, "Now count again." Twelve. (No spoiler for the twists.)
Files: kit.py (3D kit), script.py (words, pauses, sounds), sound.py (audio + timeline), s1..s5.py (pictures), comp.py (camera, light, edit).
