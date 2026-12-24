import json,sys,math
S=sys.argv[1];M=json.load(open(S+"/work/map.json"));segs={x["n"]:x for x in M["seg"]}
def O(n,t): x=segs[n];return round(min(max(t,x["s"]),x["e"])-x["s"]+x["o"],3)
END=42.6
# (segment, word, start, end); | ends a caption group, * emphasises
W="""A Warga-warga .06 .46 *Kelantan .5 1.1|
A Sempena 1.32 1.66 produk 1.72 1.94 kita 1.98 2.18| sampai 2.26 2.68 dah 2.8 2.88 hari 2.94 3.08 ni 3.18 3.4|
A Kita 3.68 3.9 nak 3.94 4.06 buat 4.08 4.22| *promo 4.28 4.64 *special 4.76 5.3| untuk 5.4 5.62 warga 5.66 5.92 *Kelantan 5.96 6.44|
B Antara 8.58 8.88 item 8.92 9.22| yang 9.24 9.32 terpilih 9.36 9.7 untuk 9.76 9.94| *buy 9.98 10.06 *one 10.07 10.16 *free 10.22 10.38 *one 10.39 10.54 ni 10.64 10.72|
B Yang 10.78 10.9 pertama 10.96 11.32| kita 11.44 11.76 ada 11.92 12.18|
C *Baju 12.73 13.09 *Melayu 13.19 13.59 *Kids 13.9 14.25| Kita 14.41 14.58 ada 14.6 14.79| *slim 14.95 15.28 *fit 15.55 15.85|
D Kita 16.4 16.73 ada 16.85 17.05| *tailor 17.19 17.5 *fit 17.55 17.83|
E Yang 18.1 18.22 ni 18.24 18.36 adalah 18.4 18.6| item-item 18.7 19.1 yang 19.14 19.24 terpilih 19.26 19.58| untuk 19.64 19.86 *buy 19.92 20.05 *one 20.07 20.22| *free 20.28 20.46 *one 20.48 20.7|
F Antara 21.42 21.7 *hadiah 21.74 21.94| yang 21.98 22.08 kita 22.1 22.22 nak 22.28 22.38 bui 22.4 22.64| hari 22.82 22.96 *Sabtu 23.0 23.28 ni 23.32 23.48|
F Yang 23.66 23.78 pertama 23.8 24.08| kita 24.12 24.28 ada 24.34 24.5 *tumbler 24.62 25.02| yang 25.16 25.3 berbentuk 25.38 26.04| *blind 26.1 26.42 *box 26.45 26.8|
G Dan 27.26 27.38 yang 27.44 27.54 kedua 27.56 27.78| kita 27.82 27.96 ada 28.02 28.14 *sampin 28.2 28.7| *Bulan 28.82 29.2 *Bintang 29.32 29.9|
I And 30.92 31.08 yang 31.14 31.26 ketiga 31.32 31.6| kita 31.66 31.88 ada 31.96 32.14| *baju 32.26 32.72 *batik 32.88 33.38| from 33.48 33.76 *Bulan 33.88 34.26 *Bintang 34.4 34.88|
J Kalau 35.14 35.3 korang 35.32 35.47 nak 35.48 35.58 dapatkan 35.6 36.12| *buy 36.15 36.25 *one 36.26 36.42 *free 36.44 36.62 *one 36.63 36.8 ni 36.82 36.95| awak 37.2 37.34 kena 37.36 37.5 mari 37.54 37.8| dekat 37.82 38.0 *butik 38.06 38.44| *Bulan 38.48 38.68 *Bintang 38.7 38.94| *Wakaf 39.0 39.15 *Che 39.16 39.32 *Yeh 39.34 39.53|"""
groups=[]
for line in W.splitlines():
    seg,rest=line[0],line[2:]
    for g in rest.strip().strip("|").split("|"):
        t=g.split();ws=[(t[i].lstrip("*"),t[i][0]=="*",O(seg,float(t[i+1])),O(seg,float(t[i+2]))) for i in range(0,len(t),3)]
        groups.append(ws)
cap="";ct=[]
for i,ws in enumerate(groups):
    a=ws[0][2]; nxt=groups[i+1][0][2] if i+1<len(groups) else 99
    b=round(min(ws[-1][3]+.25,nxt),3)
    cap+=f'<div class="clip cap" id="c{i}" data-start="{a}" data-duration="{round(b-a,3)}" data-track-index="5"><div class="ci">'+" ".join(f'<span id="c{i}w{j}" class="{"em" if e else ""}">{w}</span>' for j,(w,e,_,_) in enumerate(ws))+"</div></div>\n"
    ct.append([f"c{i}",a,[w[2] for w in ws]])
def clip(id,a,b,html,z=20,cls=""): return f'<div class="clip g {cls}" id="{id}" data-start="{round(a,3)}" data-duration="{round(b-a,3)}" data-track-index="{z}" style="z-index:{z}">{html}</div>\n'
def burst(n=16,r1=50,r2=42):
    return '<svg class="burst" viewBox="-52 -52 104 104"><polygon points="'+" ".join(f"{(r1 if k%2==0 else r2)*math.cos(math.pi*k/n):.2f},{(r1 if k%2==0 else r2)*math.sin(math.pi*k/n):.2f}" for k in range(2*n))+'"/></svg>'
gift='<svg viewBox="0 0 100 100"><rect x="12" y="42" width="76" height="48" rx="6" fill="#c4168c"/><rect x="6" y="26" width="88" height="20" rx="5" fill="#e02aa4"/><rect x="42" y="26" width="16" height="64" fill="#ffe92e"/><path d="M50 26C30 26 22 6 36 6c10 0 14 12 14 20 0-8 4-20 14-20 14 0 6 20-14 20z" fill="none" stroke="#ffe92e" stroke-width="7"/></svg>'
pin='<svg viewBox="0 0 100 130"><path d="M50 4a44 44 0 0 0-44 44c0 32 44 78 44 78s44-46 44-78A44 44 0 0 0 50 4z" fill="#e0218a"/><circle cx="50" cy="48" r="19" fill="#fff"/></svg>'
star='<div class="b1f1">'+burst()+'<div class="bt"><b>BUY 1</b><i>FREE 1</i></div></div>'
G=""
hookend=O("A",1.15)
G+=clip("hook",0,hookend,'<div class="pill" id="hp">WARGA KELANTAN!</div><div class="big w" id="h1">BUY 1</div><div class="big y" id="h2">FREE 1</div>',30)
pa,pb=O("A",4.2),O("A",6.8)
G+=clip("promo",pa,pb,'<div class="tape" id="pr1">PROMO SPECIAL</div><div class="tape t2" id="pr2">KHAS WARGA KELANTAN</div>')
ba=O("A",6.88);bb=O("B",8.56)
G+=clip("bogo",ba,bb,'<div class="flash" id="bf"></div><div class="big w" id="b1">BUY ONE</div><div class="big y" id="b2">FREE ONE</div>',30)
G+=clip("badge",O("B",8.8),O("E",18.1),star,22)
ia=O("C",12.67);ie=O("E",20.76)
G+=clip("items",ia,ie,'<div class="lab" id="il">ITEM TERPILIH</div><div class="card pk" id="i1"><em>1</em>BAJU MELAYU KIDS</div><div class="card bl" id="i2"><em>2</em>SLIM FIT</div><div class="card pu" id="i3"><em>3</em>TAILOR FIT</div>',21)
G+=clip("stamp",O("E",19.88),ie,star,23)
ha=O("F",21.4)
G+=clip("gift",ha,O("F",23.62),f'<div class="ic" id="gi">{gift}</div><div class="big y sm" id="g1">HADIAH</div><div class="tape" id="g2">SABTU NI!</div>')
def prize(id,n,a,b,t1,t2,c): return clip(id,a,b,f'<div class="num {c}" id="{id}n">{n}</div><div class="pt" id="{id}a">{t1}</div><div class="ps {c}" id="{id}b">{t2}</div>')
pz=[("p1",O("F",24.55),O("F",26.83)),("p2",O("G",28.1),O("G",30.1)),("p3",O("I",32.2),O("I",34.93))]
G+=prize("p1",1,*pz[0][1:],"TUMBLER","BLIND BOX","pk")+prize("p2",2,*pz[1][1:],"SAMPIN","BULAN BINTANG","bl")+prize("p3",3,*pz[2][1:],"BAJU BATIK","BULAN BINTANG","pu")
la=O("J",37.9);lb=O("K",39.97)
G+=clip("loc",la,lb,f'<div class="ic pin" id="lp">{pin}</div><div class="pt" id="l1">BUTIK BULAN BINTANG</div><div class="ps pk" id="l2">WAKAF CHE YEH</div>')
card=O("K",41.12)
G+=clip("fast",lb,card+.3,'<div class="big w" id="k1">SIAPA CEPAT</div><div class="big y" id="k2">DIA DAPAT!</div>',30)
G+=clip("end",card,END,f'<div id="ebg"><div class="blob a"></div><div class="blob b"></div><div class="blob c"></div></div><div id="ec"><div class="pill" id="e0">KHAS WARGA KELANTAN</div><div class="big w" id="e1">BUY 1</div><div class="big y" id="e2">FREE 1</div><div class="et" id="e3">+ HADIAH MENARIK SABTU NI</div><div class="eloc" id="e4"><span class="ep">{pin}</span><span>BUTIK BULAN BINTANG<br><b>WAKAF CHE YEH</b></span></div></div>',40)
wipes=[(O("C",12.67),"#c4168c"),(ha,"#ffe92e"),(O("J",35.13),"#25409f")]
for i,(t,c) in enumerate(wipes): G+=clip(f"w{i}",t-.23,t+.27,f'<div class="wp" id="w{i}a" style="background:{c}"></div>',35)
# confetti: deterministic
cf=[]
for k,(pid,a,b) in enumerate(pz+[("e",card+.35,END)]):
    G+=clip(f"cf{k}",a,min(a+1.6,b),"".join(f'<i class="cf" id="cf{k}_{j}" style="background:{["#ffe92e","#e0218a","#4f7dff","#ffffff","#8a4dff"][j%5]}"></i>' for j in range(22)),45 if pid=="e" else 19)
    cf.append([k,a,[[round(math.cos(j*2.399)*(260+(j*97)%420)),round(math.sin(j*2.399)*(200+(j*53)%260)),(j*137)%720-360] for j in range(22)]])
# sfx: file,time,vol
sfx=[("impact-bass-1",0.03,.5),("whoosh-short",.5,.6),("impact-bass-2",.62,.32),("whoosh",hookend-.15,.5),
("pop",pa+.02,1.4),("pop",O("A",5.4),1.4),("impact-bass-1",ba,.42),("sparkle",O("B",7.72),.4),("pop",O("B",8.8),1.2),
("whoosh",wipes[0][0]-.25,.7),("pop",O("C",12.75),1.5),("pop",O("C",14.95),1.5),("pop",O("D",17.19),1.5),("impact-bass-1",O("E",19.92),.28),
("whoosh",ha-.25,.7),("chime",ha+.15,1.2),("whoosh-short",pz[0][1]-.05,.6),("sparkle",pz[0][1]+.05,.35),("whoosh-short",pz[1][1]-.05,.6),("sparkle",pz[1][1]+.05,.35),("whoosh-short",pz[2][1]-.05,.6),("sparkle",pz[2][1]+.05,.35),
("whoosh",wipes[2][0]-.25,.7),("ping",la+.1,1.8),("pop",la+.32,1.2),("impact-bass-1",lb+.02,.35),("whoosh-short",O("K",40.6),.6),("whoosh",card-.1,.8),("impact-bass-2",card+.15,.3),("notification",card+1.0,.9)]
D=json.load(open(S+"/work/sfxman.json"))
au="".join(f'<audio id="s{i}" data-audio-group="sfx" src="assets/sfx/{f}.mp3" data-start="{round(max(t,0),3)}" data-duration="{round(min(D[f]["duration"],1.9,END-t),3)}" data-fade-out="0.25" data-volume="{v}" data-track-index="{50+i%4}"></audio>\n' for i,(f,t,v) in enumerate(sfx))
cam=[(x["o"],z) for x,z in zip(M["seg"],[1.42,1.6,1.12,1.3,1.1,1.18,1.08,1.3,1.1,1.1,1.28,1.3])]
cam=[[s,z,(cam[i+1][0] if i+1<len(cam) else M["dur"])] for i,(s,z) in enumerate(cam)]
T=dict(ct=ct,cam=cam,cf=cf,hookend=hookend,pa=pa,pr2=O("A",5.4),ba=ba,b2=O("B",7.72),bb=bb,badge=O("B",8.8),ia=ia,i2=O("C",14.95),i3=O("D",17.19),e0=O("E",18.03),st=O("E",19.88),ha=ha,sab=O("F",22.9),pz=pz,la=la,l2=O("J",39.0),lb=lb,k2=O("K",40.62),card=card,wipes=[w[0] for w in wipes],h2=.6,zoom=[O("A",4.76),O("B",10.0),O("F",22.9)])
css=open(S+"/work/style.css").read();js=open(S+"/work/anim.js").read()
html=f'''<!doctype html><html lang="ms" data-resolution="portrait"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><title>Buy 1 Free 1</title>
<script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="cam"><video id="aroll" src="assets/aroll.mp4" data-start="0" data-duration="{round(M["dur"],3)}" data-track-index="0" data-has-audio="true" playsinline></video></div>
<div id="shade"></div>
{G}{cap}{au}</div>
<script>const T={json.dumps(T)};
{js}</script></body></html>'''
open(S+"/hf/proj/index.html","w").write(html)
def ts(t): return f"{int(t//3600):02}:{int(t%3600//60):02}:{int(t%60):02},{int(round(t%1*1000))%1000:03}"
L=[(0,1.3,"Buy one free one!")]+[(g[0][2],g[-1][3]+.2," ".join(w[0] for w in g)) for g in groups]+[(ba,bb,"Buy one free one!"),(lb,card,"Siapa cepat dia dapat!")]
L.sort();open(S+"/work/sub.srt","w").write("\n".join(f"{i+1}\n{ts(a)} --> {ts(min(b,L[i+1][0] if i+1<len(L) else b))}\n{x}\n" for i,(a,b,x) in enumerate(L)))
print({k:v for k,v in T.items() if k not in("ct","cf")})
