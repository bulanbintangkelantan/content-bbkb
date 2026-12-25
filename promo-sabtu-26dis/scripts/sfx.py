import soundfile as sf,numpy as np,subprocess,json
from scipy.signal import resample_poly
P="/home/user/content-bbkb/promo-sabtu-26dis/assets/sfx/";SP="/usr/share/sonic-pi/samples/"
# nama: (sampel, panjang, potong-ke-onset)
L=dict(impact=("perc_impact1",1.1,1),impact2=("perc_impact2",.85,1),till=("perc_till",2.0,1),paper=("perc_swash",.32,1),swoosh=("perc_swoosh",.62,0),air=("ambi_swoosh",1.6,0),snap=("perc_snap",.3,1),snap2=("perc_snap2",.3,1),bell=("perc_bell2",2.6,1),harm=("guit_harmonics",2.4,1),roll=("drum_roll",2.0,0),ghe=("tabla_ghe5",1.6,1),wood=("elec_wood",.4,1),dark=("ambi_dark_woosh",2.0,0),boom=("misc_cineboom",2.4,1),cym=("drum_cymbal_soft",.95,1))
for k,(f,d,o) in L.items():
    a,r=sf.read(SP+f+".flac",always_2d=True);a=resample_poly(a,48000,r) if r!=48000 else a
    if a.shape[1]==1:a=np.repeat(a,2,1)
    e=np.abs(a).max(1)
    if o:
        i=int(np.argmax(e>.25*e.max()));a=a[max(0,i-200):]
    a=a[:int(d*48000)].copy();n=min(len(a)//3,24000);a[-n:]*=np.linspace(1,0,n)[:,None]
    a*=.7/np.abs(a).max();pk=np.argmax(np.abs(a).max(1))/48000
    sf.write("work/t.wav",a,48000);subprocess.run(["ffmpeg","-v","error","-y","-i","work/t.wav","-b:a","192k",P+k+".mp3"],check=True)
    print(k,round(len(a)/48000,2),"peak@",round(pk,2),"rms",round(20*np.log10(np.sqrt((a**2).mean())),1))
