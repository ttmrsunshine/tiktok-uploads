#!/usr/bin/env python3
"""Kampfszenen + Hasen-Nahaufnahme: Spieltext entfernen, hochrechnen (SR), als sr_<n>.mp4 ablegen"""
import subprocess,numpy as np,cv2,sys,os,time,onnxruntime as ort
A='/home/claude/clips/w28/src/D8m.mp4'; HB=.4255; W,H=1080,1920
def rd(t0,dur):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t0:.3f}','-t',f'{dur+.08:.3f}','-i',A,'-vf','fps=60,format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(r,np.uint8).reshape(-1,1080,1920,3); n=int(round(dur*60)); return [F[min(len(F)-1,i)] for i in range(n)]
K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)); K2=cv2.getStructuringElement(cv2.MORPH_RECT,(15,7)); T=cv2.getStructuringElement(cv2.MORPH_RECT,(13,13))
def clean(c,shot):
    m=np.zeros(c.shape[:2],np.uint8); r=c[655:812]; h=cv2.cvtColor(r,cv2.COLOR_BGR2HSV)
    wh=((r.min(2)>178)).astype(np.uint8)*255; pu=cv2.inRange(h,(136,150,120),(162,255,255))
    if shot==0:
        q=np.zeros_like(wh); q[0:80,80:366]=wh[0:80,80:366]; q[738-655:800-655,150:325]=255; m[655:812]=cv2.dilate(q,K)
    elif shot==1:
        q=np.zeros_like(wh); q[:85,0:70]=cv2.bitwise_or(wh,cv2.inRange(h,(0,0,150),(179,70,255)))[:85,0:70]; m[655:812]=cv2.dilate(q,K)
    else:
        q=np.zeros_like(wh); q[30:100]=pu[30:100]; q[112:152]=cv2.morphologyEx(cv2.cvtColor(r,cv2.COLOR_BGR2GRAY),cv2.MORPH_TOPHAT,T)[112:152]; q[112:152]=(q[112:152]>38)*255; m[655:812]=cv2.dilate(q,K)
    g=cv2.cvtColor(c[938:992],cv2.COLOR_BGR2GRAY); th=(cv2.morphologyEx(g,cv2.MORPH_TOPHAT,T)>16).astype(np.uint8)*255; bar=((c[938:992].min(2)>105)&(c[938:992].max(2).astype(np.int16)-c[938:992].min(2)<34)).astype(np.uint8)*255; bar[:22]=0; bar[46:]=0; bar[:,215:]=0; bar=cv2.morphologyEx(bar,cv2.MORPH_OPEN,np.ones((3,17),np.uint8)); m[938:992]=np.maximum(m[938:992],cv2.dilate(np.maximum(th,bar),K2))
    return cv2.inpaint(c,m,4,cv2.INPAINT_TELEA),m
MASK=np.zeros((752,423),np.uint8); MASK[238:286,315:423]=255; MASK[258:274,0:30]=255
SH=[(.575,1,1028),(1.15,2,1330),(2.95,2,704),(4.55,2,684),(5.60,2,690),(6.90,2,1080)]
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='test':
        row=[]
        for i,(t,d,cx) in enumerate(SH):
            for u in (.1,.75):
                f=rd(t+HB*d*u,.02)[0]; x0=int(min(1920-608,max(0,cx-304))); c=f[:,x0:x0+608]; k,m=clean(c,i); row.append(np.vstack([c[600:1040],k[600:1040]]))
        a=np.hstack(row[:6]); b=np.hstack(row[6:]); cv2.imwrite('out/clean.jpg',cv2.resize(np.vstack([a,b]),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),[1,88]); sys.exit()
    o=ort.SessionOptions(); o.intra_op_num_threads=2; S=ort.InferenceSession('/home/claude/r5/sr.onnx',o,providers=['CPUExecutionProvider'])
    jobs=[(i,)+s for i,s in enumerate(SH)]+[(6,11.34,None,None)]
    for i,t,d,cx in jobs:
        out=f'sr_{i}.mp4'
        if os.path.exists(out): continue
        F=rd(t,HB*d if d else .94); a=time.time(); last=None; ly=None
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-crf','8','-preset','veryfast','-pix_fmt','yuv444p',out+'.t.mp4'],stdin=subprocess.PIPE)
        for f in F:
            if cx is not None: x0=int(min(1920-608,max(0,cx-304))); c=clean(f[:,x0:x0+608],i)[0]; c=cv2.resize(c,(304,540),interpolation=cv2.INTER_AREA)
            else: c=cv2.inpaint(f[0:752,1172:1595],MASK,5,cv2.INPAINT_TELEA)
            if last is not None and np.abs(c.astype(np.int16)-last).mean()<.15: y=ly
            else:
                y=S.run(None,{'x':(c[:,:,::-1].transpose(2,0,1)[None]/255).astype(np.float32)})[0][0]; y=(y.clip(0,1).transpose(1,2,0)[:,:,::-1]*255).astype(np.uint8); y=cv2.resize(y,(W,H),interpolation=cv2.INTER_AREA); last=c.astype(np.int16); ly=y
            p.stdin.write(y.tobytes())
        p.stdin.close(); p.wait(); os.rename(out+'.t.mp4',out); print(out,len(F),'Bilder',round(time.time()-a),'s',flush=True)
    print('alles fertig',flush=True)
