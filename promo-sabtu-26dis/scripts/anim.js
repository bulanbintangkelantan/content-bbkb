const tl=gsap.timeline({paused:true});
const seen={};const ft=(s,a,b,t)=>{const f=!seen[s];seen[s]=1;tl.fromTo(s,a,{...b,immediateRender:f},t)};
CAM.forEach(c=>ft(".cam",c.f,{...c.to,duration:c.d,ease:"power1.out"},c.t));
// hook: frame 0 dah ada BUY 1
ft("#h1",{scale:1.05},{scale:1,duration:.45,ease:"expo.out"},0);
ft("#arch",{scale:.94,transformOrigin:"50% 100%"},{scale:1,duration:.7,ease:"power3.out"},0);
ft("#h2",{scale:1.45,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.in"},.38);
tl.to("#h2",{scale:1.05,duration:.1,yoyo:true,repeat:1},.64);
tl.to("#h1",{y:-14,duration:.12,yoyo:true,repeat:1,ease:"power2.out"},.72);
ft("#arch .pat",{y:0},{y:-60,duration:2.76,ease:"none"},0.001);
// kalendar koyak ke 26
ft("#cal",{y:60,scale:.92},{y:0,scale:1,duration:.35,ease:"power3.out"},2.7667);
tl.to("#pg1",{rotation:-24,x:-420,y:620,duration:.5,ease:"power2.in"},2.98);tl.set("#pg1",{opacity:0},3.48);
tl.to("#pg2",{rotation:26,x:460,y:620,duration:.5,ease:"power2.in"},3.26);tl.set("#pg2",{opacity:0},3.76);
ft("#pg3 .nb",{scale:.7},{scale:1,duration:.5,ease:"back.out(2.4)"},3.4);
ft("#sat",{scaleX:0,transformOrigin:"0 50%"},{scaleX:1,duration:.3,ease:"power3.out"},5.46);
ft("#cal",{scale:1},{scale:1.05,duration:.16,yoyo:true,repeat:1},5.52);
const swing=(s,t,a)=>{ft(s,{y:-660,rotation:a},{y:0,duration:.42,ease:"power3.out"},t);
 tl.to(s,{keyframes:[{rotation:-a*.6,duration:.3},{rotation:a*.35,duration:.32},{rotation:-a*.18,duration:.32},{rotation:a*.06,duration:.32},{rotation:0,duration:.3}],ease:"sine.inOut"},t+.1)};
[0,1,2].forEach(i=>swing("#m"+i,5.95+i*.12,i%2?9:-9));
swing("#t1",8.22,-10);swing("#t2",10.62,9);swing("#t3",13.52,-9);
ft("#t3b",{opacity:0,y:24},{opacity:1,y:0,duration:.3,ease:"power3.out"},15.12);
ft("#t3",{scale:1},{scale:1.05,duration:.14,yoyo:true,repeat:1},15.14);
// sabtu sahaja
ft("#med",{scale:.3,opacity:0},{scale:1,opacity:1,duration:.5,ease:"back.out(1.5)"},16.96);
ft("#medr",{rotation:-14},{rotation:26,duration:1.78,ease:"none",transformOrigin:"50% 50%"},16.95);
ft("#sb1",{y:300,scale:.7,opacity:0},{y:0,scale:1,opacity:1,duration:.38,ease:"back.out(1.8)"},17.32);
ft("#sb2",{y:160,opacity:0},{y:0,opacity:1,duration:.35,ease:"power3.out"},17.96);
// rel baju
ft("#hp",{y:-760},{y:0,duration:.45,ease:"power3.out"},20.5);
ft("#rail",{scaleX:0,transformOrigin:"0 50%"},{scaleX:1,duration:.45,ease:"power3.out"},20.6);
[0,1,2,3].forEach(i=>{const t=20.8+i*.16;ft("#sh"+i,{y:-760,rotation:12},{y:0,duration:.34,ease:"power3.out"},t);
 tl.to("#sh"+i,{keyframes:[{rotation:-7,duration:.24},{rotation:4,duration:.24},{rotation:0,duration:.24}],ease:"sine.inOut"},t+.12)});
[1,2,3].forEach(i=>tl.to("#sh"+i,{x:1100,duration:.42,ease:"power2.in"},21.88+(3-i)*.05));
tl.to("#sh0",{x:22,duration:.45,ease:"power3.inOut"},22.0);
ft("#ds",{x:120,opacity:0},{x:0,opacity:1,duration:.35,ease:"power3.out"},22.42);
// lokasi
ft("#loc",{y:-780,rotation:-5},{y:0,rotation:0,duration:.5,ease:"back.out(1.2)"},24.02);
ft("#pin",{y:-260,opacity:0},{y:0,opacity:1,duration:.4,ease:"bounce.out"},24.75);
ft("#l1",{x:60,opacity:0},{x:0,opacity:1,duration:.3,ease:"power3.out"},25.06);
ft("#l2",{y:120,opacity:0},{y:0,opacity:1,duration:.35,ease:"back.out(1.6)"},26.02);
// kapsyen
CT.forEach(([a,w],i)=>{if(i)ft(`#c${i}l`,{y:22,opacity:0},{y:0,opacity:1,duration:.12,ease:"power2.out"},a);
 w.forEach(([t,em],j)=>{const s=`#c${i}w${j}`;ft(s,{color:"#f8f0e0"},{color:"#f0bd55",duration:.06},Math.max(t,.02));
 if(em)ft(s,{y:0},{y:-7,duration:.1,yoyo:true,repeat:1},t);
 else if(w[j+1])tl.to(s,{color:"#f8f0e0",duration:.08},w[j+1][0])})});
// penutup: jalur songket ditenun
for(let i=0;i<8;i++)ft("#b"+i,{y:i%2?1930:-1930},{y:0,duration:.24,ease:"power3.out"},E+i*.01);
ft("#e1",{y:120,opacity:0},{y:0,opacity:1,duration:.4,ease:"back.out(1.7)"},E+.26);
ft("#e2",{y:120,opacity:0},{y:0,opacity:1,duration:.4,ease:"back.out(1.7)"},E+.36);
ft("#e0",{opacity:0,y:-20},{opacity:1,y:0,duration:.3},E+.3);
ft("#e3",{scaleX:0},{scaleX:1,duration:.4,ease:"power3.out"},E+.45);
ft("#e4",{opacity:0,y:30},{opacity:1,y:0,duration:.3},E+.5);
ft("#e5",{opacity:0,y:30},{opacity:1,y:0,duration:.3},E+.6);
window.__timelines=window.__timelines||{};window.__timelines["main"]=tl;
