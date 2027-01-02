const FPS=24,NFR=Math.round(TM.shots[TM.shots.length-1][1]*FPS);
function drawShot(i,t){const s=SHOTS[i],[a,b]=TM.shots[i],d=b-a,T0=a+t;TT=t;TALK={};for(const id in TM.lines){const q=T0-TM.lines[id];if(q>=0&&q<TM.dur[id]){const w=TM.who[id];if(w.q)TALK[w.n]=((TM.env[id]||[])[Math.floor(q*12)]||0)}}
begin(s.o.l,s.o.b||{});if(s.o.b&&s.o.b.fc)FC=s.o.b.fc;s.fn(t,clamp(t/d));const W=.34;if(s.o.out=='tree'||s.o.out=='wolf'){const k=(t-(d-W))/W;if(k>0)wipe(s.o.out,k*.5,T0)}if((s.o.in=='tree'||s.o.in=='wolf')&&t<W)wipe(s.o.in,.5+.5*t/W,T0);if(s.o.in=='flash')flash('#fff',1-t*4)}
function drawFrame(f){const t=(f+.02)/FPS;let i=TM.shots.findIndex(q=>t<q[1]);if(i<0)i=TM.shots.length-1;drawShot(i,t-TM.shots[i][0])}
