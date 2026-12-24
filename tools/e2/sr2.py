#!/usr/bin/env python3
import subprocess,numpy as np,cv2,os,time,onnxruntime as ort
A='/home/claude/clips/w28/src/'; W,H=1080,1920
SH=[('D8',71.2,2.95,960),('D5',141.0,2.1,960),('D5',144.1,2.6,960),('D5',203.6,1.55,960),('D5',205.15,3.3,880)]
if __name__=='__main__':
    o=ort.SessionOptions(); o.intra_op_num_threads=2; S=ort.InferenceSession('/home/claude/r5/sr.onnx',o,providers=['CPUExecutionProvider'])
    for i,(c,t,d,cx) in enumerate(SH):
        out=f'sr_{i}.mp4'
        if os.path.exists(out): continue
        n=int(round(d*30)); x0=min(1920-608,max(0,cx-304))
        r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-t',f'{d+.1:.3f}','-i',A+c+'.mp4','-vf',f'fps=30,crop=608:1080:{x0}:0,format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
        F=np.frombuffer(r,np.uint8).reshape(-1,1080,608,3); a=time.time(); last=None
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','8','-preset','veryfast','-pix_fmt','yuv444p',out+'.t.mp4'],stdin=subprocess.PIPE)
        for j in range(n):
            f=cv2.resize(F[min(j,len(F)-1)],(304,540),interpolation=cv2.INTER_AREA)
            if last is not None and np.abs(f.astype(np.int16)-last).mean()<.2: y=ly
            else:
                y=S.run(None,{'x':(f[:,:,::-1].transpose(2,0,1)[None]/255).astype(np.float32)})[0][0]; y=(y.clip(0,1).transpose(1,2,0)[:,:,::-1]*255).astype(np.uint8); y=cv2.resize(y,(W,H),interpolation=cv2.INTER_AREA); last=f.astype(np.int16); ly=y
            p.stdin.write(y.tobytes())
        p.stdin.close(); p.wait(); os.rename(out+'.t.mp4',out); print(out,n,round(time.time()-a),'s',flush=True)
    print('alles fertig',flush=True)
