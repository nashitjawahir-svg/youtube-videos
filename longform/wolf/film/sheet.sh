# sheet.sh <out.jpg> <cols> <cellwidth> name... : draw test pictures (4 at once) and tile them
O=$1;C=$2;W=$3;shift 3;B=/home/user/youtube-videos/build/t;mkdir -p $B;cd "$(dirname "$0")"
L=($@);for k in 0 1 2 3;do M=();for((i=k;i<${#L[@]};i+=4));do M+=(${L[i]});done;[ ${#M[@]} -gt 0 ]&&timeout 110 node film.cjs test $B 960 ${M[@]}& done;wait
/opt/b3d/v/bin/python - "$O" $C $W "$@" <<'P'
import sys,os
from PIL import Image,ImageDraw
o,c,w,*n=sys.argv[1:];c=int(c);w=int(w);h=w*9//16;r=-(-len(n)//c);I=Image.new('RGB',(c*w,r*h))
for i,k in enumerate(n):
    f='/home/user/youtube-videos/build/t/'+k+'.jpg'
    if os.path.exists(f):I.paste(Image.open(f).resize((w,h)),(i%c*w,i//c*h))
    ImageDraw.Draw(I).text((i%c*w+5,i//c*h+4),k,fill='white')
I.save(o)
P
