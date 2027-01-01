"""Drawn (cartoon) thumbnail of story 5: thumb.py -> ../out/thumbnail-drawn.png"""
import math,random,subprocess
random.seed(4);L='#0b0d14'
def P(d,f,s=None,w=0,x=''):return f'<path d="{d}" fill="{f}"'+(f' stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if s else '')+f' {x}/>'
o=[]
# wardrobe: dark boards, slats with cold moonlight coming through
o.append('<rect width="1280" height="720" fill="#0d1420"/>')
for i in range(6):
    y=-20+i*128;o.append(f'<rect x="0" y="{y}" width="1280" height="64" fill="url(#moon)"/><rect x="0" y="{y+64}" width="1280" height="64" fill="#141b2a"/><rect x="0" y="{y+64}" width="1280" height="7" fill="#2c3b57"/><rect x="0" y="{y+122}" width="1280" height="6" fill="#070a11"/>')
o.append('<rect width="1280" height="720" fill="url(#dark)"/>')
# ---- creature: hair behind, face, grin
o.append(P('M690 720 C640 470 650 170 800 60 C900 -14 1060 -10 1150 80 C1270 210 1262 500 1290 720 Z','#05060b',L,8))
o.append(P('M770 300 C768 160 850 76 965 76 C1085 76 1160 170 1156 310 C1152 440 1120 560 1050 628 C1000 674 930 672 884 622 C812 548 774 430 770 300 Z','#cfd8dc',L,9))
o.append(P('M1010 78 C1100 92 1160 176 1156 310 C1152 440 1120 560 1050 628 C1028 648 1000 658 975 658 C1060 560 1092 420 1086 300 C1082 200 1056 120 1010 78 Z','#8fa0ad'))
for x,y,rx,ry,r in((880,300,62,50,10),(1052,292,58,48,-10)):
    o.append(f'<g transform="rotate({r} {x} {y})"><ellipse cx="{x}" cy="{y}" rx="{rx+16}" ry="{ry+18}" fill="#56606f"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#07070b" stroke="{L}" stroke-width="6"/></g>')
for x,y in((862,306),(1034,298)):o.append(f'<circle cx="{x}" cy="{y}" r="15" fill="#ff2b2b"/><circle cx="{x}" cy="{y}" r="30" fill="#ff2b2b" opacity=".25"/><circle cx="{x-4}" cy="{y-4}" r="5" fill="#fff"/>')
o.append(P('M812 228 C842 206 884 208 926 240','none',L,8)+P('M1000 236 C1040 202 1084 202 1116 226','none',L,8))
o.append(P('M950 372 L940 412 M978 372 L984 410','none','#56606f',7))
g='M806 430 C870 486 1060 486 1122 420 C1122 520 1066 600 972 604 C876 606 812 530 806 430 Z';o.append(P(g,'#1a0508',L,9));o.append('<clipPath id="m">'+P(g,'#000')+'</clipPath><g clip-path="url(#m)">')
for k in range(15):
    x=806+k*21.5;yt=430+46*math.sin(math.pi*(k+.5)/15);o.append(P(f'M{x:.0f} {yt-22:.0f} L{x+22:.0f} {yt-22:.0f} L{x+13+random.uniform(-3,3):.0f} {yt+46+random.uniform(-6,10):.0f} Z','#e9e4cf',L,4))
    yb=604-118*(abs(k-7)/8)**2.2;o.append(P(f'M{x:.0f} {yb+14:.0f} L{x+22:.0f} {yb+14:.0f} L{x+10+random.uniform(-3,3):.0f} {yb-40+random.uniform(-6,6):.0f} Z','#d3cdb6',L,4))
o.append('</g>'+P('M806 430 C796 420 790 410 790 398 M1122 420 C1134 410 1138 400 1138 388','none',L,8))
# front hair strands
for x1,c,w in((700,-150,46),(748,-120,34),(800,-92,18),(1120,120,20),(1164,150,34),(1212,180,46)):
    o.append(P(f'M985 22 C{985+c} 70 {x1+c*.12:.0f} 330 {x1} 720 L{x1+w} 720 C{x1+w+c*.12:.0f} 350 {985+c*.72:.0f} 110 985 22 Z','#080a11','#2f3b5c',2.5))
o.append(P('M985 20 C1004 170 956 250 972 366 C986 250 1014 160 991 20 Z M985 20 C930 150 946 210 926 262 C952 200 950 130 991 20 Z','#080a11'))
# ---- boy: body, neck, head
o.append('<g style="filter:saturate(.72) brightness(.86)">')
o.append(P('M10 720 C24 610 110 566 232 548 L430 548 C560 566 640 618 660 720 Z','#2456a8',L,9))
o.append(P('M470 556 C574 580 644 622 660 720 L520 720 C530 650 510 596 470 556 Z','#173a78'))
o.append(P('M252 470 L252 560 C290 602 382 602 424 560 L424 470 Z','#c98b68',L,8)+P('M238 548 C270 612 402 612 438 548 L452 570 C414 646 264 646 222 570 Z','#2f68c4',L,7))
o.append(P('M138 330 C104 306 88 340 102 382 C112 416 136 428 156 414 Z','#e3a983',L,8)+P('M532 322 C566 300 580 336 566 378 C556 410 534 420 514 408 Z','#c98b68',L,8))
f='M142 270 C140 150 220 92 338 92 C456 92 536 150 532 270 C530 400 480 520 342 532 C204 524 146 400 142 270 Z';o.append(P(f,'#f0b891',L,9))
o.append('<clipPath id="f">'+P(f,'#000')+'</clipPath><g clip-path="url(#f)">'+P('M452 80 C470 250 470 420 360 560 L600 560 L600 80 Z','#cf8f6c')+P('M120 200 L560 200 L540 236 C420 214 250 214 130 240 Z','#cf8f6c')+'</g>')
for x in(252,424):
    o.append(P(f'M{x-58} 352 C{x-30} 384 {x+30} 384 {x+56} 350 C{x+40} 402 {x-40} 402 {x-58} 352 Z','#c98b68'))
    o.append(f'<ellipse cx="{x}" cy="318" rx="50" ry="45" fill="#f4f6f8" stroke="{L}" stroke-width="7"/><path d="M{x-50} 316 A50 45 0 0 1 {x+50} 316 C{x+30} 292 {x-30} 292 {x-50} 316 Z" fill="#9fb3c8"/><circle cx="{x+27}" cy="320" r="17" fill="#3f6f95" stroke="{L}" stroke-width="5"/><circle cx="{x+27}" cy="320" r="6" fill="#05060b"/><circle cx="{x+21}" cy="313" r="5" fill="#fff"/>')
    o.append(P(f'M{x-53} 314 C{x-40} 264 {x+40} 264 {x+53} 314','none',L,11))
o.append(P('M184 262 C206 236 250 222 304 212 L306 232 C262 240 222 254 194 280 Z','#16110f',L,3)+P('M490 262 C468 236 426 222 374 212 L372 232 C416 240 454 254 482 280 Z','#16110f',L,3))
o.append(P('M322 246 L330 262 M352 246 L346 262','none','#a5644a',5))
o.append(P('M334 352 C326 384 322 398 332 404 C342 410 354 408 360 402','none','#a5644a',7))
o.append(P('M290 462 C304 440 326 448 342 444 C360 440 386 440 398 464 C404 490 376 500 344 498 C310 500 284 488 290 462 Z','#2a090c',L,7)+P('M304 458 C326 450 364 448 386 458 L382 468 C358 462 328 463 308 469 Z','#e8ecef')+P('M318 514 C334 520 352 520 366 513','none','#a5644a',5))
for x,y,s in((196,420,1),(478,436,.9),(168,300,.7),(226,150,.0)):
    if s:o.append(f'<g transform="translate({x} {y}) scale({s})">'+P('M0 -26 C12 -6 16 4 12 14 C8 24 -8 24 -12 14 C-16 4 -12 -6 0 -26 Z','#bfe4ff',L,4)+'</g>')
# spiky dark hair
o.append(P('M116 312 C76 190 118 78 220 52 C214 40 206 32 192 26 C232 20 258 26 282 38 C292 24 308 12 328 6 C322 22 326 32 334 40 C400 20 480 36 522 92 C572 150 578 226 556 306 C552 276 544 250 530 228 C528 244 522 256 512 266 C510 232 498 204 476 180 C476 198 470 212 460 222 C446 196 430 180 408 168 C404 188 394 204 376 214 C372 192 362 178 346 168 C336 190 318 208 292 218 C294 200 290 186 282 176 C266 204 246 222 218 232 C220 214 218 202 212 192 C196 212 184 236 176 264 C168 252 162 242 160 228 C136 250 122 278 116 312 Z','#12111a',L,8))
o.append(P('M178 132 C206 88 262 66 326 70 C268 86 222 112 192 160 Z M398 66 C458 78 510 120 530 182 C496 130 452 98 398 84 Z','#3a4c7c'))
o.append('</g>')
# ---- the hand on his shoulder: far too many fingers
o.append(P('M830 720 C770 650 700 606 636 612 C598 616 584 650 604 690 L620 740 L830 740 Z','#cfd8dc',L,9))
F=[((640,640),(600,520),(540,440),(462,470)),((630,650),(570,540),(500,490),(424,540)),((630,660),(550,570),(470,540),(398,610)),((630,672),(540,606),(460,594),(402,676)),((640,684),(560,640),(490,636),(456,716)),((650,696),(590,660),(540,670),(524,740))]
for a,b,c,d in F:
    dx=10
    for col,w in((L,40),('#dfe6e9',25)):o.append(P(f'M{a[0]} {a[1]} C{b[0]} {b[1]} {c[0]} {c[1]} {d[0]} {d[1]}','none',col,w))
    an=math.atan2(d[1]-c[1],d[0]-c[0]);tx,ty=d[0]+56*math.cos(an),d[1]+56*math.sin(an)+6;px,py=-math.sin(an)*15,math.cos(an)*15;bx,by=6*math.cos(an),6*math.sin(an)
    o.append(P(f'M{d[0]+px:.0f} {d[1]+py:.0f} Q{d[0]+bx*4+px:.0f} {d[1]+by*4+py:.0f} {tx:.0f} {ty:.0f} Q{d[0]+bx*4-px:.0f} {d[1]+by*4-py:.0f} {d[0]-px:.0f} {d[1]-py:.0f} Q{d[0]-bx*2:.0f} {d[1]-by*2:.0f} {d[0]+px:.0f} {d[1]+py:.0f} Z','#2a2430',L,5))
o.append(P('M826 740 C770 654 712 612 652 618 C612 622 600 660 620 740 Z','#dfe6e9')+P('M830 740 C800 690 760 650 716 628 C736 668 742 700 742 740 Z','#9fb0bb')+P('M830 720 C770 650 700 606 640 608','none',L,9)+P('M640 640 C656 634 668 636 678 644 M634 668 C650 662 664 666 674 676','none','#8fa0ad',5))
o.append('<ellipse cx="965" cy="330" rx="420" ry="420" fill="url(#red)"/><rect width="1280" height="720" fill="url(#vig)"/>')
svg='<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720"><defs><linearGradient id="moon" x1="0" x2="1"><stop offset="0" stop-color="#5f8fc4"/><stop offset=".5" stop-color="#3a5f93"/><stop offset="1" stop-color="#16233c"/></linearGradient><linearGradient id="dark" x1="0" x2="1"><stop offset="0" stop-color="#050810" stop-opacity=".15"/><stop offset=".55" stop-color="#050810" stop-opacity=".45"/><stop offset="1" stop-color="#050810" stop-opacity=".8"/></linearGradient><radialGradient id="vig" cx=".5" cy=".48" r=".72"><stop offset=".62" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient><radialGradient id="red"><stop offset="0" stop-color="#ff1a1a" stop-opacity=".16"/><stop offset="1" stop-color="#ff1a1a" stop-opacity="0"/></radialGradient></defs>'+''.join(o)+'</svg>'
open('t.html','w').write('<body style="margin:0;background:#000">'+svg)
open('r.js','w').write("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});await p.goto('file://'+__dirname+'/t.html');await p.screenshot({path:__dirname+'/../out/thumbnail-drawn.png'});await b.close()})()")
subprocess.run(['node','r.js'],check=True)
