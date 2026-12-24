#!/usr/bin/env python3
"""Standbilder/Clips fuer E3 hochrechnen: python3 sr3.py [test]"""
import subprocess,numpy as np,cv2,os,sys,time
A='/home/claude/clips/w28/src/'; W,H=1080,1920
# name, clip, t0, dauer, x0, y0, breite, hoehe (Quelle 1920x1080), Zielgroesse
SH=[('a','D9',15.86,.72,1335,256,360,640,1080,1920),('b','D5',14.44,.98,1415,262,285,507,1080,1920),('c','D3',4.18,.98,765,264,338,600,1080,1920),('d','D4',38.2,1.95,650,268,651,630,1080,1046)]
def fr(c,t,d,x,y,w,h,fps=30):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-t',f'{d+.1:.3f}','-i',A+c+'.mp4','-vf',f'fps={fps},crop={w}:{h}:{x}:{y},format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,h,w,3)
if __name__=='__main__':
    if len(sys.argv)>1:
        row=[]
        for n,c,t,d,x,y,w,h,W2,H2 in SH:
            for u in (0,.5,.97): f=fr(c,t+d*u,.05,x,y,w,h)[0]; row.append(cv2.resize(f,(270,480) if H2==1920 else (270,290)))
        row=[cv2.copyMakeBorder(r,0,480-r.shape[0],0,0,cv2.BORDER_CONSTANT) for r in row]; cv2.imwrite('out/test.jpg',np.vstack([np.hstack(row[:6]),np.hstack(row[6:])]),[1,88]); sys.exit()
    import onnxruntime as ort
    o=ort.SessionOptions(); o.intra_op_num_threads=2; S=ort.InferenceSession('/home/claude/r5/sr.onnx',o,providers=['CPUExecutionProvider'])
    for n,c,t,d,x,y,w,h,W2,H2 in SH:
        out=f'sr_{n}.mp4'
        if os.path.exists(out): continue
        F=fr(c,t,d,x,y,w,h); N=int(round(d*30)); last=None; a=time.time(); k=0
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W2}x{H2}','-r','30','-i','-','-c:v','libx264','-crf','8','-preset','veryfast','-pix_fmt','yuv444p',out+'.t.mp4'],stdin=subprocess.PIPE)
        for j in range(N):
            f=F[min(j,len(F)-1)].copy()
            if n=='c': q=np.zeros(f.shape[:2],np.uint8); q[489:524,0:26]=255; f=cv2.inpaint(f,q,3,cv2.INPAINT_TELEA)
            sc=min(1.0,(W2/4)*(1.35 if n in 'ab' else 1.0)/w); f=cv2.resize(f,(int(round(w*sc)),int(round(h*sc))),interpolation=cv2.INTER_AREA) if sc<1 else f
            if last is not None and np.abs(f.astype(np.int16)-last).mean()<.25: y_=ly
            else:
                y_=S.run(None,{'x':(f[:,:,::-1].transpose(2,0,1)[None]/255).astype(np.float32)})[0][0]; y_=(y_.clip(0,1).transpose(1,2,0)[:,:,::-1]*255).astype(np.uint8); y_=cv2.resize(y_,(W2,H2),interpolation=cv2.INTER_AREA); last=f.astype(np.int16); ly=y_; k+=1
            p.stdin.write(y_.tobytes())
        p.stdin.close(); p.wait(); os.rename(out+'.t.mp4',out); print(out,N,'Bilder,',k,'gerechnet',round(time.time()-a),'s',flush=True)
    print('alles fertig',flush=True)
