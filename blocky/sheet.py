"""Contact sheet to check motion: sheet.py <out.png> <frame> <frame> ..."""
import sys
from PIL import Image
F=sys.argv[2:];S=Image.new('RGB',(300*6,533*((len(F)+5)//6)))
for i,f in enumerate(F):S.paste(Image.open(f'out/snip/f/{int(f):04d}.png').convert('RGB').resize((297,528)),(300*(i%6),533*(i//6)))
S.save(sys.argv[1])
