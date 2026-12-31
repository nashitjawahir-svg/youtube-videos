"""timeline.json -> .srt, one cue per sentence: python3 maker/srt.py build/timeline.json transcripts/X.srt"""
import json, sys
def ts(t):
    ms = round(t * 1000)
    return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
cues, cur = [], []
for w in (w for group in json.load(open(sys.argv[1]))["words"] for w in group):
    cur.append(w)
    if w[0].rstrip("\"'”’")[-1:] in ".!?":
        cues.append(cur); cur = []
if cur: cues.append(cur)
with open(sys.argv[2], "w") as f:
    for i, c in enumerate(cues, 1):
        f.write(f"{i}\n{ts(c[0][1])} --> {ts(c[-1][2])}\n{' '.join(w[0] for w in c)}\n\n")
print(len(cues), "cues")
