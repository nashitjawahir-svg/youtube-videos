# acting notes for the wolf story. Owner, 2 Jan 2027: enthusiasm, NO whispering unless the story needs it.
# Never use: whispering, hushed, quiet, soft, breathy. Sad = "voice cracking" or "holding it together", at full voice.
X='''0 excited, big, daring you to keep watching
1 hyped, like a fight commentator
2 stunned, loud
3 shocked, out loud
4 shouting, ring announcer
5 determined, building energy
6 lively storyteller, cheerful
7 alarmed
8 stern, powerful
9 pleading, upset
10 angry, final
11 lively, outraged, funny
12 cold, commanding
13 voice breaking
14 gruff, delighted
15 exasperated, motherly
16 gruff, hopeful
17 fierce, powerful
18 baffled
19 proud, matter-of-fact
20 deadpan
21 cheerful
22 gruff, scoffing
23 fierce, confident
24 energetic, comic
25 fast, comic, building
26 cheeky, loud
27 gruff, blunt
28 offended, lively
29 cheerful, obviously lying
30 warm, amused
31 clear, engaging storyteller
32 strict, sharp
33 hopeful
34 strict, barking
35 upset, clear voice
36 warm, honest
37 upset, clear voice
38 warm, strong, encouraging
39 curious, eager
40 quick, firm, avoiding the question
41 excited, adventurous
42 cranky, sharp
43 determined, loud
44 cackling, blunt
45 proud, showing off
46 smug, sharp
47 energetic, comic
48 frustrated, shouting
49 blunt, wise
50 warm, strong
51 triumphant, cheeky
52 grumpy, secretly proud
53 lively, comic
54 gruff, dismissive
55 determined
56 gruff, mocking
57 gruff, annoyed
58 firm, cheeky
59 gruff, giving in
60 screaming, panicking
61 shouting back
62 deadpan
63 energetic, proud, building
64 gruff
65 gentle, clear voice
66 gruff, holding it together
67 gruff, voice cracking
68 strong, realising it, moved
69 strong, rousing, like a coach
70 gruff, choked up, pretending he isn't
71 engaging, teasing
72 proud, inspiring
73 baffled, loud
74 knowing, warm
75 defensive
76 wry, punchy
77 tense, exciting, clear voice
78 honest, clear voice
79 kind, clear voice
80 unsure
81 warm, steady
82 rueful, clear voice
83 screaming
84 dramatic, powerful, tense
85 roaring over a storm
86 tense, fast, breathing hard
87 panicking, screaming
88 angry at himself, strong
89 honest, clear voice
90 kind, awkward
91 touched, a bit amused
92 sincere, simple
93 earnest, encouraging, a bit silly
94 upset, voice cracking
95 lively, comic
96 rising, determined, powerful
97 shouting, apologising
98 yelling
99 impressed, loud
100 triumphant, rousing
101 grim, loud
102 worried
103 brave, strong
104 building, intense
105 roaring, full power
106 calm, commanding, strong
107 gruff, tender
108 grumpy, comic
109 gruff, awkward, moved
110 proud, loud, ceremonial
111 joyful, triumphant
112 comic timing, flat
113 screaming
114 overjoyed
115 reading out a poster, grand
116 outraged, amazed
117 embarrassed, gruff
118 fired up, building
119 gruff, doubtful
120 cocky
121 gruff, worried, comic
122 urgent, caring
123 suspicious
124 terrible liar, flustered
125 amused, fond
126 bored, loud
127 lively, comic
128 bored, loud
129 proud
130 confused, deadpan
131 bubbly, loud, cocky
132 cocky, flat
133 delighted, fired up
134 fast, sharp, like a detective
135 amazed, out of breath
136 firm, sincere
137 curious, direct
138 warm, smiling
139 annoyed, demanding
140 excited gossip
141 bored champion, cocky
142 puzzled, clear voice
143 shocked, clear voice
144 stern
145 horrified, out loud
146 angry, sarcastic
147 defensive, raised voice
148 hurt, building to anger
149 furious
150 sharp, demanding
151 cold
152 cold, businesslike
153 biting, sarcastic, strong
154 proud, sneering
155 strong, proud, defiant
156 puzzled, calling out
157 snapping, tense
158 shocked, angry
159 daring him, strong
160 bellowing, panicking
161 roaring battle cry
162 shouting, ring announcer
163 wry, gearing up
164 shouting, ring announcer
165 building, urgent
166 firm, echoing, proud
167 gruff, powerful
168 brave, warm
169 shouting, ring announcer
170 shouting, then astonished
171 cocky, smiling
172 amazed, out of breath
173 shouting proudly
174 thrilled, out of breath
175 grinning, out of breath
176 roaring battle cry, full power
177 straining, desperate, loud
178 overwhelmed, rising with pride
179 warm, strong, echoing
180 powerful, emotional, building
181 awestruck, impressed
182 out of breath, confused
183 kind, strong
184 honest, voice cracking
185 struck, clear voice
186 kind, strong
187 honest, opening up
188 crying, heartfelt, out loud
189 broken, ashamed, clear voice
190 ashamed, heartfelt, pleading
191 tearful
192 kind, plain
193 outraged, strong, building, laying it all out
194 powerful, final, angry
195 desperate, shocked
196 proud, strong, certain
197 snapping, commanding
198 finally standing up to him, angry, then warm and hopeful
199 gruff, demanding, comic
200 laughing, giving in
201 bossy, enjoying this
202 cheeky, comic, deadpan at the end
203 shouting, cheerful
204 overjoyed, shouting
205 warm, smiling
206 uplifting, strong, energetic
207 cheeky, fast, comic
208 excited, intrigued
209 cheerful, unbothered
210 intrigued, dramatic
211 curious, tense
212 playful storyteller, energetic
213 comic, building, determined
214 shouting, amused, cheeky
215 warm, amazed, building
216 stubborn, strong, amused
217 dramatic, building
218 triumphant, comic
219 thrilled, fast, like a fight commentator
220 shouting, laughing, out of breath
221 excited, building, then a calm clear finish
222 out of breath, amazed
223 serious, heartfelt, clear voice
224 determined, strong, building
225 excited, like a fight announcer
226 sobbing, heartbroken, crying out loud
227 kind, steady, reassuring, clear voice
228 gruff, proud, loud and ceremonial
229 triumphant, epic, full of pride
230 angry, outraged, strong
231 determined, excited, building
232 stunned, gripping, clear voice
233 dramatic, then comically urgent
234 confident, playful, matter of fact
235 energetic, frustrated, comedic
236 curious, intrigued
237 confused, shocked, loud
238 gripping, building, amazed
239 stunned, powerful, building
240 proud, then comically deflated'''
T={int(l.split(' ',1)[0]):'['+l.split(' ',1)[1]+'] ' for l in X.split('\n')}
