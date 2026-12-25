import onnxruntime as ort,numpy as np,cv2,subprocess,json,sys,time
so=ort.SessionOptions();so.intra_op_num_threads=4
s=ort.InferenceSession('raw/rvm_mobilenetv3_fp32.onnx',so,providers=['CPUExecutionProvider'])
c=cv2.VideoCapture('work/aroll.mp4');cuts={round(x['o']*30) for x in json.load(open('work/map.json'))['seg']}
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt gray -s 1080x1920 -r 30 -i - -c:v libx264 -crf 12 -preset ultrafast work/matte.mp4'.split(),stdin=subprocess.PIPE)
t=time.time();i=0;r=None
while 1:
    ok,f=c.read()
    if not ok:break
    x=f[:,:,::-1].transpose(2,0,1)[None].astype(np.float32)/255
    n=1
    if i in cuts: r=[np.zeros((1,1,1,1),np.float32)]*4;n=4
    for _ in range(n):
        _,a,*r=s.run(None,dict(src=x.copy(),r1i=r[0],r2i=r[1],r3i=r[2],r4i=r[3],downsample_ratio=np.array([.3],np.float32)))
    p.stdin.write((a[0,0]*255).astype(np.uint8).tobytes());i+=1
    if i==20:print('fps',20/(time.time()-t),flush=True)
p.stdin.close();p.wait();print(i,time.time()-t)
