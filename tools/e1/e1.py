#!/usr/bin/env python3
"""DOOM-Edit: 1993 (Pixel) -> Rache auf den Beat -> Hase zurueck. 60 fps, 1080x1920, kein Zoom."""
import subprocess,numpy as np,cv2,sys,os
W,H,FPS=1080,1920,60; A='/home/claude/clips/w28/src/'; HB=.4255
def rd(clip,t0,dur,step=1.0):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t0:.3f}','-t',f'{dur*step+.08:.3f}','-i',A+clip+'.mp4','-vf','fps=60,format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(r,np.uint8).reshape(-1,1080,1920,3); n=int(round(dur*FPS)); return [F[min(len(F)-1,int(i*step))] for i in range(n)]
def rds(i,n):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'sr_{i}.mp4','-vf','format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(r,np.uint8).reshape(-1,H,W,3); return [F[min(len(F)-1,j)] for j in range(n)]
def grade(b,c=1.08,s=1.16,g=0):
    h=cv2.cvtColor(b,cv2.COLOR_BGR2HSV); h[:,:,1]=cv2.multiply(h[:,:,1],s); b=cv2.cvtColor(h,cv2.COLOR_HSV2BGR); return cv2.convertScaleAbs(b,alpha=c,beta=g-128*(c-1)*.6)
def sharp(b): g=cv2.GaussianBlur(b,(0,0),1.4); return cv2.addWeighted(b,1.45,g,-.45,0)
scan=np.ones((H,W,1),np.float32); scan[::8]=.72; scan[1::8]=.72; scan[2::8]=.86
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); vig=1-.62*np.clip((((xx-540)/760)**2+((yy-900)/1150)**2),0,1)[:,:,None]
SV=(scan*vig*256).astype(np.uint16)
def retro(f,k):
    c=f[60:1020,1130:1670]; s=cv2.resize(c,(90,160),interpolation=cv2.INTER_AREA); g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY); s=cv2.addWeighted(s,.45,cv2.cvtColor(g,cv2.COLOR_GRAY2BGR),.55,0)
    s=cv2.convertScaleAbs(s,alpha=1.25,beta=-30); s=np.minimum(255,s.astype(np.int32)//26*26+12).astype(np.uint8); b=cv2.resize(s,(W,H),interpolation=cv2.INTER_NEAREST)
    r=min(1,max(0,(k-1.15)/1.0)); t=b.astype(np.uint16); t[:,:,0]=t[:,:,0]*int(256*(1-.62*r))>>8; t[:,:,1]=t[:,:,1]*int(256*(1-.62*r))>>8; t[:,:,2]=np.minimum(255,t[:,:,2]+int(46*r)); return np.minimum(255,(t*SV)>>8).astype(np.uint8)
def full(f,cx,g=True):
    x0=int(min(1920-608,max(0,cx-304))); b=cv2.resize(f[:,x0:x0+608],(W,H),interpolation=cv2.INTER_LANCZOS4); b=sharp(b); return grade(b) if g else b
ramp=lambda n:(np.arange(n,dtype=np.float32)/max(1,n-1))
ST={}
def sky(f,cx,cw,key):
    y0,y1=261,866; x0=int(cx-cw/2); p=f[y0:y1,x0:x0+cw]; s=W/cw; ph=int((y1-y0)*s); P=sharp(cv2.resize(p,(W,ph),interpolation=cv2.INTER_LANCZOS4))
    e=int(cw*.13); L=np.median(f[y0+3:y0+30,x0:x0+e].reshape(-1,3),0); R=np.median(f[y0+3:y0+30,x0+cw-e:x0+cw].reshape(-1,3),0); lo=np.median(f[y1-90:y1-15,545:640].reshape(-1,3),0)
    mi=(L+R)/2; lo=lo if np.abs(lo-mi).max()<26 else mi
    v=np.stack([L,R,lo]); v=ST[key]*.25+v*.75 if key in ST else v; ST[key]=v; L,R,lo=v
    row=(L[None]*(1-ramp(W)[:,None])+R[None]*ramp(W)[:,None]); top=1530-ph
    out=np.empty((H,W,3),np.float32); out[:]=row[None]; fog=lo*.55+np.array([235,232,228])*.45
    q=np.clip((np.arange(H,dtype=np.float32)-730)/900,0,1)[:,None,None]; out=out*(1-q)+fog*q
    a=np.ones(ph,np.float32); fe=150 if cw==620 and cx==1010 else 24; a[:fe]=ramp(fe)**1.2; a[-230:]*=np.clip(1-ramp(230)*1.02,0,1)**1.2; a=a[:,None,None]
    out[top:top+ph]=P*a+out[top:top+ph]*(1-a); return grade(np.clip(out,0,255).astype(np.uint8),1.05,1.14,4)
MASK=np.zeros((752,423),np.uint8); MASK[238:286,315:423]=255; MASK[258:274,0:30]=255
DARK=np.ones((H,1,1),np.float32); DARK[1560:]=np.linspace(1,.28,360)[:,None,None]; DARK=(DARK*256).astype(np.uint16)
T1=2.20; shots=[]
shots.append(('r',rd('D8m',11.02,T1,.5),None))
for i_,d in enumerate((1,2,2,2,2,2)): shots.append(('f',i_,int(round(HB*d*FPS))))
t3=T1+HB*11; k=11.72
for k,d,cx,cw in((11.72,.85,1010,620),(12.59,.57,922,790),(13.16,1.78,985,620),(14.94,1.44,1008,620)): shots.append(('s',rd('D3',k,d),(cx,cw)))
shots.append(('b',6,56))
n=sum(s[2] if isinstance(s[1],int) else len(s[1]) for s in shots); print('Bilder',n,'Laenge',n/60,'Teil 3 ab',t3)
o='out/bild.mp4'; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
i=0; cut=int(sys.argv[1]) if len(sys.argv)>1 else 0
for m,F,a in shots:
    if isinstance(F,int): F=rds(F,a)
    for j,f in enumerate(F):
        t=i/60
        if m=='r': b=retro(F[j//5*5],t)
        elif m=='f': b=grade(f)
        elif m=='b':
            b=grade(f,1.06,1.14,8); b=np.minimum(255,(b.astype(np.uint16)*DARK)>>8).astype(np.uint8)
        else: b=sky(f,a[0],a[1],a)
        fl=0
        if T1<=t<T1+.16: fl=.85*(1-(t-T1)/.16)
        if t3<=t<t3+.42: fl=.95*(1-(t-t3)/.42)
        if fl>0: b=cv2.addWeighted(b,1-fl,np.full_like(b,255),fl,0)
        p.stdin.write(b.tobytes()); i+=1
p.stdin.close(); p.wait(); print('fertig')
