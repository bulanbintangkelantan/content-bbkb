window.__timelines=window.__timelines||{};
const tl=gsap.timeline({paused:true});
const slam=(s,t,r=0)=>tl.fromTo(s,{scale:2.4,opacity:0,rotation:r},{scale:1,opacity:1,rotation:r,duration:.2,ease:"power4.in",immediateRender:true},Math.max(0,t-.12));
const pop=(s,t,r=0)=>tl.fromTo(s,{scale:0,rotation:r-14},{scale:1,rotation:r,duration:.42,ease:"back.out(2.2)"},t);
const slide=(s,t,x,r=0)=>tl.fromTo(s,{x:x,rotation:r},{x:0,rotation:r,duration:.4,ease:"back.out(1.3)"},t);
const out=(s,t)=>tl.to(s,{y:-260,opacity:0,duration:.18,ease:"power2.in",stagger:.02},t-.24);
const shake=(t,a=16)=>{[[a,-a],[-a,a*.6],[a*.6,a*.4],[-a*.3,-a*.3],[0,0]].forEach((p,i)=>tl.to("#cam",{x:p[0],y:p[1],duration:.045,ease:"none"},t+i*.045))};
// camera: punch-in per cut with slow push
T.cam.forEach(([s,z,e])=>{tl.fromTo("#cam",{scale:z},{scale:z+.06,duration:e-s-.002,ease:"none",immediateRender:s===0},s)});
// hook
tl.set("#hp",{rotation:-3},0);
tl.fromTo("#h1",{scale:1.25,rotation:-4},{scale:1,rotation:-4,duration:.16,ease:"power3.out"},0);
slam("#h2",T.h2,-4);shake(T.h2+.06,22);
tl.to("#h2",{scale:1.07,duration:.12,yoyo:true,repeat:1},T.h2+.75);
out(["#hp","#h1","#h2"],T.hookend);
// promo
slide("#pr1",T.pa,-1100,-4);slide("#pr2",T.pr2,1100,-4);out(["#pr1","#pr2"],6.8+T.cam[2][0]);
// bogo
tl.fromTo("#bf",{opacity:.75},{opacity:0,duration:.25},T.ba);
slam("#b1",T.ba+.1,-4);shake(T.ba+.1);slam("#b2",T.b2+.06,-4);shake(T.b2+.12,22);out(["#b1","#b2"],T.bb);
// badge
pop("#badge .b1f1",T.badge,10);
tl.to("#badge .burst",{rotation:200,transformOrigin:"50% 50%",duration:T.e0-T.badge,ease:"none"},T.badge);
tl.to("#badge .b1f1",{scale:0,duration:.18,ease:"back.in(2)"},T.e0-.15);
// items
slide("#il",T.ia+.05,-700);slide("#i1",T.ia+.1,-900);slide("#i2",T.i2,-900);slide("#i3",T.i3,-900);
tl.to(["#i1","#i2","#i3"],{scale:1.06,duration:.13,yoyo:true,repeat:1,stagger:.12,ease:"power2.out"},T.e0+.65);
slam("#stamp .b1f1",T.st+.06,12);shake(T.st+.1,14);
tl.to("#stamp .burst",{rotation:40,transformOrigin:"50% 50%",duration:1,ease:"none"},T.st);
// gift
pop("#gi",T.ha+.12);tl.to("#gi",{rotation:9,duration:.09,yoyo:true,repeat:5,ease:"sine.inOut"},T.ha+.7);
pop("#g1",T.ha+.25,-3);pop("#g2",T.sab,-3);out(["#gi","#g1","#g2"],T.pz[0][1]-.93);
T.pz.forEach(([p,a,b])=>{pop("#"+p+"n",a,-8);slide("#"+p+"a",a+.06,900);slide("#"+p+"b",a+.2,900);out(["#"+p+"n","#"+p+"a","#"+p+"b"],b)});
// location
tl.fromTo("#lp",{y:-600},{y:0,duration:.5,ease:"bounce.out"},T.la);slide("#l1",T.la+.1,1000);slide("#l2",T.la+.3,1000);out(["#lp","#l1","#l2"],T.lb);
// closing line
slam("#k1",T.lb+.1,-4);shake(T.lb+.1);slam("#k2",T.k2+.04,-4);shake(T.k2+.1,20);
// end card
tl.fromTo("#ebg",{clipPath:"circle(0% at 50% 60%)"},{clipPath:"circle(120% at 50% 60%)",duration:.4,ease:"power2.inOut"},T.card);
pop("#e0",T.card+.3,-3);slam("#e1",T.card+.42,-4);slam("#e2",T.card+.56,-4);
tl.fromTo("#e3",{y:60,opacity:0},{y:0,opacity:1,duration:.3},T.card+.8);
tl.fromTo("#e4",{y:700},{y:0,duration:.5,ease:"back.out(1.4)"},T.card+.95);
tl.to("#e2",{scale:1.06,duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"},T.card+1.5);
tl.to(".blob.a",{x:140,y:90,duration:2.8,ease:"none"},T.card);tl.to(".blob.b",{x:-160,y:-110,duration:2.8,ease:"none"},T.card);
// wipes
T.wipes.forEach((t,i)=>tl.fromTo("#w"+i+"a",{x:-2100,skewX:-14},{x:2100,skewX:-14,duration:.5,ease:"power1.inOut"},t-.23));
// confetti
T.cf.forEach(([k,a,ps])=>ps.forEach(([x,y,r],j)=>{const s="#cf"+k+"_"+j;
 tl.fromTo(s,{x:0,y:0,scale:0,rotation:0},{x:x,y:y,scale:1,rotation:r,duration:.55,ease:"power3.out"},a+.03);
 tl.to(s,{y:y+420,opacity:0,rotation:r*1.8,duration:.95,ease:"power1.in"},a+.58)}));
// captions
T.ct.forEach(([id,a,ws])=>{tl.fromTo("#"+id+" .ci",{y:26,scale:.9},{y:0,scale:1,duration:.14,ease:"back.out(2)"},a);
 ws.forEach((t,j)=>{tl.fromTo("#"+id+"w"+j,{scale:1},{scale:1.13,duration:.07,yoyo:true,repeat:1,ease:"power1.out",immediateRender:false},t)})});
window.__timelines["main"]=tl;
