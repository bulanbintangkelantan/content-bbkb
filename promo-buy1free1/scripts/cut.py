import subprocess,json,sys
S=sys.argv[1]
seg=[("H1",6.85,7.47),("H2",7.70,8.46),("A",0.0,7.47),("B",7.70,12.23),("C",12.67,15.93),("D",16.24,17.87),("E",18.03,20.77),("F",21.4,26.83),("G",27.2,30.1),("I",30.9,34.93),("J",35.12,39.55),("K",39.97,41.97)]
fc="";t=0;out=[]
for i,(n,s,e) in enumerate(seg):
    a=round(s*30);b=round(e*30);d=(b-a)/30
    fc+=f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a/30:.5f}:{b/30:.5f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-.02:.4f}:d=0.02[a{i}];"
    out.append(dict(n=n,s=a/30,e=b/30,o=round(t,4)));t+=d
fc+="".join(f"[v{i}][a{i}]" for i in range(len(seg)))+f"concat=n={len(seg)}:v=1:a=1[v][ac];[ac]highpass=f=85,acompressor=threshold=-24dB:ratio=3.5:attack=4:release=120:makeup=3,loudnorm=I=-15:TP=-1.5:LRA=7,aresample=48000[a]"
json.dump(dict(seg=out,dur=t),open(S+"/work/map.json","w"));print(t,out)
subprocess.run(["ffmpeg","-v","error","-y","-i",S+"/dl/in.mp4","-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-preset","veryfast","-crf","15","-g","15","-pix_fmt","yuv420p","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-r","30","-c:a","aac","-b:a","256k","-movflags","+faststart",S+"/hf/proj/assets/aroll.mp4"],check=True)
