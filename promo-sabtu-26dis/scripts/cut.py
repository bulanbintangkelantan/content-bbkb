import json,subprocess
# n, start, end (saat dalam video asal)
S=[("H",5.70,8.47),("A",1.10,4.27),("B",9.27,11.00),("C",11.66,13.70),("D",15.82,21.97),("E",22.62,25.52),("F",25.87,34.03)]
o=0;m=[];f=[];
for i,(n,a,b) in enumerate(S):
    a=round(a*30)/30;b=round(b*30)/30;d=b-a
    m.append(dict(n=n,s=round(a,4),e=round(b,4),o=round(o,4)));o+=d
    f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.02}:d=0.02[a{i}]")
n=len(S)
f=";".join(f)+";"+"".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][a0x];[a0x]highpass=f=80,afftdn=nr=8:nf=-45,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120,loudnorm=I=-15:TP=-1.5:LRA=7,aresample=48000[a]"
subprocess.run(["ffmpeg","-v","error","-y","-i","raw/v.mp4","-filter_complex",f,"-map","[v]","-map","[a]","-r","30","-c:v","libx264","-crf","15","-preset","veryfast","-g","15","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","work/aroll.mp4"],check=True)
json.dump(dict(dur=round(o,4),seg=m),open("work/map.json","w"));print(o,m)
