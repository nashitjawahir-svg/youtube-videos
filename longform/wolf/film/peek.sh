# peek.sh <out.jpg> <firstshot> <lastshot> [pics per shot=2] [cols=6] : small pictures of each shot
O=$1;A=$2;B=$3;N=${4:-2};C=${5:-6};cd "$(dirname "$0")";P=/home/user/youtube-videos/build/peek;mkdir -p $P
F=($(node -e "const fs=require('fs');eval(fs.readFileSync('timing.js','utf8').replace('const TM','var TM'));const n=$N,o=[];for(let i=$A;i<=Math.min($B,TM.shots.length-1);i++){const[a,b]=TM.shots[i];for(let k=0;k<n;k++)o.push(Math.round((a+(b-a)*(n==1?.5:n==2?[.3,.85][k]:(k+.5)/n))*12))}console.log(o.join(' '))"))
for k in 0 1 2 3;do M=();for((i=k;i<${#F[@]};i+=4));do M+=(${F[i]});done;[ ${#M[@]} -gt 0 ]&&timeout 115 node film.cjs list $P 640 ${M[@]}& done;wait
/opt/b3d/v/bin/python - "$O" $C $A $N ${F[@]} <<'Q'
import sys
from PIL import Image,ImageDraw
o,c,a,n,*f=sys.argv[1:];c=int(c);n=int(n);w=1920//c;h=w*9//16;I=Image.new('RGB',(c*w,-(-len(f)//c)*h))
for i,k in enumerate(f):
    try:I.paste(Image.open(f'/home/user/youtube-videos/build/peek/{int(k):05d}.jpg').resize((w,h)),(i%c*w,i//c*h))
    except Exception as e:print('no',k)
    ImageDraw.Draw(I).text((i%c*w+4,i//c*h+3),str(int(a)+i//n),fill='white',stroke_width=1,stroke_fill='black')
I.save(o,quality=88)
Q
