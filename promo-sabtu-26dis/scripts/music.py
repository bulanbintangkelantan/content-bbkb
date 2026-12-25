# Muzik asal: dirender dgn soundfont FluidR3 + sampel perkusi sebenar (Sonic Pi, CC0)
import mido,subprocess,random,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
random.seed(4);SP="/usr/share/sonic-pi/samples/"
BAR=26.75/11;Q=BAR/4;bpm=60/Q;TPQ=480;SR=48000;N=int(29.8*SR)
ch={"D":[50,57,62,66,69],"A":[45,57,61,64,69],"Bm":[47,54,62,66,71],"G":[43,55,59,62,67],"Em":[40,55,59,64,67]}
prog=["D","A","Bm","G","D","A","Bm","G","Em","G","A","D"]
def render(name,prog_no,notes,chan=0):
    m=mido.MidiFile(ticks_per_beat=TPQ);t=mido.MidiTrack();m.tracks.append(t)
    t.append(mido.MetaMessage("set_tempo",tempo=int(60e6/bpm)));t.append(mido.Message("program_change",program=prog_no,channel=chan))
    ev=[]
    for b,d,p,v in notes:
        ev+= [(int(b*TPQ),1,p,v),(int((b+d)*TPQ),0,p,0)]
    last=0
    for k,on,p,v in sorted(ev):
        t.append(mido.Message("note_on" if on else "note_off",note=p,velocity=v,channel=chan,time=k-last));last=k
    m.save(f"work/{name}.mid")
    subprocess.run(["fluidsynth","-ni","-q","-g","0.7","-r",str(SR),"-F",f"work/{name}.wav","/usr/share/sounds/sf2/FluidR3_GM.sf2",f"work/{name}.mid"],check=True,capture_output=True)
    a,_=sf.read(f"work/{name}.wav");o=np.zeros((N,2));n=min(N,len(a));o[:n]=a[:n];return o
gt=[];ma=[];ba=[];st=[]
h=lambda x:x+random.uniform(-.012,.02)
for i,c in enumerate(prog):
    b=i*4;n=ch[c]
    if i==11:
        for k,p in enumerate(n): gt.append((b+k*.06,4,p,88))
        ba.append((b,4,n[0]-12 if n[0]>45 else n[0],95)); ma+=[(b,3,n[-1]+12,80),(b+.5,3,n[-2]+12,70),(b+1,3,n[-1]+17,74)];continue
    pat=[0,2,3,4,1,3,4,2]
    for k,s in enumerate(pat): gt.append((max(0,h(b+k*.5)),.9,n[s],[86,58,70,62,78,60,72,56][k]+random.randint(-5,5)))
    r=n[0]-12 if n[0]>=45 else n[0]
    ba+=[(b,1.2,r,96),(b+1.5,.45,r,74),(b+2,.9,r+7,84),(b+3.5,.45,r+12,72)]
    if i>=1:
        for off,s,v in [(0.75,4,66),(1.5,3,60),(2.75,4,68),(3.25,2,58)] if i%2 else [(0.5,3,62),(1.25,4,68),(2.5,2,58)]: ma.append((h(b+off),.5,n[s]+12,v))
    for p in n[1:4]: st.append((b,4,p+12,44+(i>=8)*8))
mix=render("g",24,gt)*1.0+render("m",12,ma)*.8+render("b",32,ba)*1.0+render("s",48,st)*.4
def smp(f):
    a,r=sf.read(SP+f+".flac",always_2d=True)
    if r!=SR: a=resample_poly(a,SR,r)
    return np.repeat(a,2,1) if a.shape[1]==1 else a
S={k:smp(k) for k in ["bd_haus","perc_snap","drum_cymbal_closed","tabla_ghe5","tabla_na","tabla_te1","tabla_ke1","drum_cymbal_soft","drum_tom_lo_soft"]}
dr=np.zeros((N,2))
def put(k,beat,g,pan=0):
    i=int(beat*Q*SR);a=S[k];n=min(len(a),N-i)
    if n>0: dr[i:i+n]+=a[:n]*g*np.array([1-pan,1+pan])
for i in range(11):
    b=i*4
    if i in(0,): 
        put("drum_cymbal_soft",0,.35)
    put("bd_haus",b,.55);put("bd_haus",b+2.5,.4)
    put("perc_snap",b+1,.32,.15);put("perc_snap",b+3,.32,.15)
    for k in range(8): put("drum_cymbal_closed",b+k*.5+(.03 if k%2 else 0),[.10,.18][k%2]*random.uniform(.8,1.1),-.3)
    for t,k,g in [(0,"tabla_ghe5",.42),(.75,"tabla_na",.25),(1.5,"tabla_te1",.24),(2,"tabla_ghe5",.32),(2.75,"tabla_na",.27),(3.25,"tabla_ke1",.26),(3.5,"tabla_na",.24)]: put(k,b+t,g*(1 if i else .8),.25)
    if i in(3,7,10):
        for k in range(4): put("drum_tom_lo_soft",b+3+k*.25,.16+.05*k)
put("bd_haus",44,.7);put("drum_cymbal_soft",44,.5);put("tabla_ghe5",44,.5)
def nz(x): return x/np.sqrt((x**2).mean())
mix=nz(mix)*.1+nz(dr)*.055
sos=butter(2,70,"hp",fs=SR,output="sos");mix=sosfilt(sos,mix,axis=0)
mix[-int(.9*SR):]*=np.linspace(1,0,int(.9*SR))[:,None]**1.5
mix=np.tanh(mix*1.5)/1.5;mix*=.8/np.abs(mix).max();sf.write("work/music.wav",mix,SR);print(bpm)
