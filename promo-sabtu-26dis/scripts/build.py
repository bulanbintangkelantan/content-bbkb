import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));VD=26.9;END=29.6
# segmen: mula, tamat, zoom mula, zoom tamat, pusat muka x,y (dari face detector), pusat-y sasaran
CAM=[(0,2.7667,1.12,1.2,540,812,925),(2.7667,5.9333,1.04,1.08,556,970,1000),(5.9333,7.6667,1.14,1.18,535,835,925),(7.6667,9.7,1.03,1.08,540,800,800),
(9.7,12.95,1.04,1.1,545,830,835),(12.95,15.8333,1.06,1.14,545,835,850),(15.8333,18.7333,1.16,1.24,530,815,950),(18.7333,20.8,1.0,1.06,520,855,880),(20.8,23.2,1.12,1.16,560,840,935),(23.2,26.9,1.08,1.16,535,850,930)]
def tr(z,fx,fy,ty):
    x=min(0,max(1080*(1-z),520-z*fx));y=min(0,max(1920*(1-z),ty-z*fy));return dict(x=round(x,1),y=round(y,1),scale=z)
cams=[dict(t=a,d=round(b-a,4),f=tr(z0,x,y,t),to=tr(z1,x,y,t)) for a,b,z0,z1,x,y,t in CAM]
CAP="""Buy .08 one .32|free .60 one .82|untuk 1.16 warga 1.58|*Kelantan 2.12 / 2.74
*26 2.80 hari 3.72 bulan 4.18 12 4.58|hari 5.24 *Sabtu 5.52 / 5.92
Antara 6.00 hadiah-hadiah 6.44|*Buy 7.05 *one 7.2 *free 7.33 *one 7.48 / 7.66
Kita 7.72 ada 8.14|baju 8.46 *batik 8.92 / 9.66
And 9.72 kita 9.97 ada 10.39 *sampin 10.77|from 11.6 *Bulan 11.97 *Bintang 12.41 / 12.95
Last 12.98 sekali 13.06 kita 13.31 ada 13.47|*tumbler 13.67|yang 14.15 berbentuk 14.35|*blind 15.12 *box 15.42 / 15.82
Kita 15.88 buat 16.26 kempen 16.44 ni 16.83|hari 17.04 *Sabtu 17.4 *sahaja 18.0 / 18.72
So 18.80 yang 18.96 mana 19.14|nak 19.76 mari 19.92 beli 20.30|baju 20.86 *family 21.34|baju 21.90 untuk 22.26|diri 22.46 *sendiri 22.64 / 23.2
Boleh 23.26 mari 23.54|hari 23.80 *Sabtu 24.10 ni 24.54|dekat 24.74 butik 25.08|*Bulan 25.54 *Bintang 25.76|*Wakaf 26.04 *Che 26.28 *Yeh 26.4 / 26.75"""
G=[]
for l in CAP.splitlines():
    l,e=l.split(" / ");gs=[[(t[i],float(t[i+1])) for i in range(0,len(t),2)] for t in (g.split() for g in l.split("|"))]
    for i,g in enumerate(gs): G.append((g,gs[i+1][0][1] if i+1<len(gs) else float(e)))
cap="";ct=[]
for i,(g,e) in enumerate(G):
    a=0.0 if i==0 else g[0][1]
    cap+=f'<div class="clip cap" id="c{i}" data-start="{a}" data-duration="{round(e-a,3)}" data-track-index="5" data-track-kind="captions"><div class="lb" id="c{i}l">'+"".join(f'<span id="c{i}w{j}">{w.lstrip("*")}</span>' for j,(w,_) in enumerate(g))+'</div></div>\n'
    ct.append([a,[[t,w[0]=="*"] for w,t in g]])
def clip(id,a,b,h,k=4): return f'<div class="clip g" id="{id}" data-start="{a}" data-duration="{round(b-a,4)}" data-track-index="{k}" data-track-kind="graphics">{h}</div>\n'
def pat(id,w,h,c="#e3b04b"):  # motif tenun songket (wajik + tampuk)
    return f'<svg class="pat" width="{w}" height="{h}"><defs><pattern id="{id}" width="68.5" height="96" patternUnits="userSpaceOnUse"><g fill="none" stroke="{c}" stroke-width="3"><path d="M34.25 4L64 48 34.25 92 4.5 48Z"/><path d="M34.25 22L52 48 34.25 74 16.5 48Z"/></g><path d="M34.25 36L42 48 34.25 60 26.5 48Z M0 -8L6 0 0 8Z M68.5 -8L62.5 0 68.5 8Z M0 88L6 96 0 104Z M68.5 88L62.5 96 68.5 104Z" fill="{c}"/></pattern></defs><rect width="100%" height="100%" fill="url(#{id})"/></svg>'
page=lambda i,n,d,x="":f'<div class="pg" id="{i}"><div class="hd">DISEMBER</div><div class="nb fr">{n}</div>{x}<div class="dy">{d}</div></div>'
def tag(id,n,a,b): return f'<div class="tagw big" id="{id}"><div class="str" style="left:328px;top:-200px;height:540px"></div><div class="tag"><div class="st"></div><div class="hole" style="left:317px;top:26px"></div><div class="no fr it">{n}</div><div class="ln"></div><div class="t1 fr" id="{id}a">{a}</div><div class="t2" id="{id}b">{b}</div></div></div>'
def shirt(i,x,w,c,long=0):
    h=300 if long else 225
    return f'<div class="sh" id="sh{i}" style="left:{x}px;top:308px;width:200px;height:400px"><svg width="200" height="400" viewBox="0 0 200 400"><path d="M100 46V26a13 13 0 1 1 13-13" fill="none" stroke="#a87722" stroke-width="6" stroke-linecap="round"/><g transform="translate(100 44) scale({w}) translate(-100 0)"><path d="M78 0L30 16 0 92 34 106 46 74V{h}H154V74L166 106 200 92 170 16 122 0Q100 20 78 0Z" fill="{c}" stroke="#f6d88a" stroke-width="5" stroke-linejoin="round"/><path d="M100 14V{h if not long else 90}" stroke="#f6d88a" stroke-width="4"/><path d="M46 {h-34}H154M46 {h-22}H154" stroke="#f6d88a" stroke-width="4"/></g></svg></div>'
import math
star="".join(f'<rect x="-300" y="-300" width="600" height="600" transform="rotate({r})" fill="#7a1630" stroke="#e3b04b" stroke-width="9"/>' for r in(0,45))+"".join(f'<rect x="-270" y="-270" width="540" height="540" transform="rotate({r})" fill="none" stroke="#e3b04b" stroke-width="3"/>' for r in(0,45))+"".join(f'<path d="M0 -410l10 14-10 14-10-14z" fill="#f6d88a" transform="rotate({k*22.5+11.25})"/>' for k in range(16))
H=clip("hook",0,2.7667,f'<div id="arch">{pat("p1",780,800)}<div class="in"></div><div class="in2"></div></div><div class="fr" id="h1">BUY 1</div><div class="fr" id="h2o">FREE 1</div><div class="fr" id="h2">FREE 1</div>')
H+=clip("kal",2.7667,5.9333,'<div id="cal">'+page("pg3",26,"SABTU",'<div id="sat"></div>')+page("pg2",25,"JUMAAT")+page("pg1",24,"KHAMIS")+'<div class="ring" style="left:120px"></div><div class="ring" style="left:398px"></div></div>')
H+=clip("misteri",5.9333,7.6667,"".join(f'<div class="tagw sm3" id="m{i}" style="left:{x}px"><div class="str" style="left:106px;top:-200px;height:556px"></div><div class="tag"><div class="st"></div><div class="hole" style="left:95px;top:22px"></div><div class="q fr it">?</div></div></div>' for i,x in enumerate((166,412,658))))
H+=clip("h01",8.2,9.7,tag("t1","1","Baju Batik","Bulan Bintang"))+clip("h02",10.6,12.95,tag("t2","2","Sampin","Bulan Bintang"))+clip("h03",13.5,15.8333,tag("t3","3","Tumbler","dalam Blind Box"))
H+=clip("sabtu",16.95,18.7333,f'<div id="med"><svg width="900" height="900" viewBox="-450 -450 900 900" id="medr">{star}</svg></div><div class="fr c" id="sb1">SABTU</div><div class="fr c it" id="sb2">sahaja</div>')
H+=clip("baju",20.5,23.2,'<div id="hp"><div></div></div><div id="rail"></div>'+shirt(0,150,1.0,"#0b1736")+shirt(1,336,.92,"#7a1630",1)+shirt(2,505,.72,"#1f6f78")+shirt(3,650,.58,"#c2703d")+'<div class="lbl" id="lb1" style="left:330px;top:690px;width:0;height:0"></div><div class="fr it" id="ds" style="left:420px;top:400px;font-size:112px;color:#7a1630">Diri<br>sendiri</div>'.replace('<div class="lbl" id="lb1" style="left:330px;top:690px;width:0;height:0"></div>',''))
pin='<svg viewBox="0 0 100 127"><path d="M50 3A46 46 0 0 0 4 49c0 33 46 75 46 75s46-42 46-75A46 46 0 0 0 50 3z" fill="#e3b04b"/><path d="M50 22l7 18 19 1-15 12 5 19-16-11-16 11 5-19-15-12 19-1z" fill="#0b1736"/></svg>'
H+=clip("lokasi",24.0,26.9,f'<div id="loc"><svg viewBox="0 0 750 440" fill="none" stroke="#e3b04b" stroke-opacity=".16" stroke-width="12"><path d="M-20 380C160 330 180 230 330 220S560 120 780 60M120 -20L210 460M480 -20L590 460M-20 120L780 330"/></svg><div class="bd"></div><div id="pin">{pin}</div><div id="l0">Sabtu ni, 26 Dis</div><div id="l1">Butik Bulan Bintang</div><div id="l2" class="fr">Wakaf Che Yeh</div></div>')
E_=26.58
H+=f'<div class="clip" id="end" data-start="{E_}" data-duration="{round(END-E_,3)}" data-track-index="6" data-track-kind="graphics">'+"".join(f'<div class="band" id="b{i}" style="left:{i*135-1}px">{pat("q%d"%i,137,1920)}</div>' for i in range(8))+'<div id="eb"><div class="c" id="e0">WARGA KELANTAN</div><div class="fr c" id="e1">BUY 1</div><div class="fr c" id="e2">FREE 1</div><div id="e3"></div><div class="fr c it" id="e4">Sabtu, 26 Dis</div><div class="c" id="e5">Butik Bulan Bintang<br><b>Wakaf Che Yeh</b></div></div></div>'
# bunyi: (fail, masa, volume)
SFX=[("impact",0,.5),("till",.52,.75),("paper",3.0,.6),("paper",3.3,.6),("impact2",3.42,.4),("snap2",5.5,.5),("swoosh",5.9,.55),("harm",6.0,.35),
("swoosh",8.12,.55),("wood",8.5,.45),("swoosh",10.5,.55),("wood",10.85,.45),("swoosh",13.4,.55),("wood",13.72,.45),("roll",14.4,.28),("bell",15.12,.6),
("air",16.1,.3),("impact",17.38,.5),("ghe",18.0,.5),("snap",20.86,.5),("snap2",21.02,.4),("snap",21.18,.5),("snap2",21.34,.4),("paper",21.95,.5),
("swoosh",23.95,.55),("wood",25.1,.5),("bell",26.04,.5),("dark",25.5,.25),("boom",26.75,.4),("till",27.1,.6),("cym",26.85,.4)]
D=dict(impact=1.1,impact2=.85,till=2,paper=.26,swoosh=.62,air=1.6,snap=.3,snap2=.17,bell=2.6,harm=2.4,roll=.75,ghe=1.6,wood=.4,dark=2,boom=2.4,cym=.95)
A=f'<audio id="muzik" src="assets/music.mp3" data-start="0" data-duration="{END}" data-volume="1" data-track-index="40"></audio>\n'+"".join(f'<audio id="s{i}" src="assets/sfx/{f}.mp3" data-start="{t}" data-duration="{round(min(D[f],END-t),3)}" data-volume="{v}" data-track-index="{50+i%4}"></audio>\n' for i,(f,t,v) in enumerate(SFX))
html=f'''<!doctype html><html lang="ms" data-resolution="portrait"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><title>Promo Sabtu 26 Dis</title>
<script src="assets/gsap.min.js"></script><style>{open(R+"/scripts/style.css").read()}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div class="cam" id="camA"><video id="aroll" src="assets/aroll.mp4" data-start="0" data-duration="{VD}" data-track-index="0" data-has-audio="true" playsinline></video></div>
{H}<div class="cam" id="camB" data-layout-allow-occlusion><video id="cutout" src="assets/cutout.webm" data-start="0" data-duration="{VD}" data-track-index="1" muted playsinline data-layout-allow-occlusion></video></div>
{cap}{A}</div>
<script>const CAM={json.dumps(cams)},CT={json.dumps(ct)},E={E_};
{open(R+"/scripts/anim.js").read()}</script></body></html>'''
open(R+"/index.html","w").write(html)
