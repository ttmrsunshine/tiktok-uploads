#!/usr/bin/env python3
"""E3 "10 Jahre Lord Tachanka": altes Modell -> Fleischwand reisst -> DOOM Slayer auf den Drop -> Heldenpose. 60 fps, kein Zoom."""
import subprocess,numpy as np,cv2,sys
W,H,FPS=1080,1920,60; A='/home/claude/clips/w28/src/'
TA,TB,TC,TD=1.62,1.62,1.06,1.95; S1=11.36; D0=TA+TB+TC          # Drop
def rd(c,t0,dur):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t0:.3f}','-t',f'{dur+.08:.3f}','-i',A+c+'.mp4','-vf','fps=60,format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(r,np.uint8).reshape(-1,1080,1920,3); n=int(round(dur*FPS)); return [F[min(len(F)-1,i)] for i in range(n)]
def rds(n,h=H):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'sr_{n}.mp4','-vf','format=bgr24','-f','rawvideo','-'],capture_output=True).stdout; return np.frombuffer(r,np.uint8).reshape(-1,h,W,3)
def sharp(b): g=cv2.GaussianBlur(b,(0,0),1.4); return cv2.addWeighted(b,1.45,g,-.45,0)
def grade(b,c=1.08,s=1.16,g=0):
    h=cv2.cvtColor(b,cv2.COLOR_BGR2HSV); h[:,:,1]=cv2.multiply(h[:,:,1],s); b=cv2.cvtColor(h,cv2.COLOR_HSV2BGR); return cv2.convertScaleAbs(b,alpha=c,beta=g-128*(c-1)*.6)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VG=((1-.58*np.clip((((xx-540)/800)**2+((yy-820)/1150)**2),0,1))*256).astype(np.uint16)[:,:,None]
def vig(b): return ((b.astype(np.uint16)*VG)>>8).astype(np.uint8)
def old(f):   # alter Tachanka: fast grau, dunkel, Vignette
    g=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); b=cv2.addWeighted(f,.32,g,.68,0); return vig(cv2.convertScaleAbs(b,alpha=1.32,beta=-22))
ramp=lambda n:(np.arange(n,dtype=np.float32)/max(1,n-1)); ST={}
rng=np.random.default_rng(11); SM=np.zeros((3400,W),np.float32)
for k,(gh,gw,am) in enumerate(((9,4,.34),(20,8,.26),(44,18,.18),(96,40,.12),(210,88,.07),(460,190,.03))): SM+=cv2.resize(rng.random((gh,gw),np.float32),(W,3400),interpolation=cv2.INTER_CUBIC)*am
SM=np.clip((SM-.33)/.42,0,1)**1.35
yk=np.array([0,420,900,1350,1920]); GR=np.stack([np.interp(np.arange(H),yk,v) for v in ((8,12,18,14,5),(4,8,17,12,3),(26,62,112,80,20))],1).astype(np.float32)[:,None,:]
GLOW=(np.exp(-(((xx-540)/560)**2+((yy-980)/520)**2)))[:,:,None]*np.array([14,44,128],np.float32)
def hell(i): m=SM[i*2:i*2+H][:,:,None]; return GR*(.55+.75*m)+GLOW*(.35+.75*m)
def sky(f,cx,cw,key,i):   # Vorschau-Bild unten; blasser Himmel wird durch Hoellen-Himmel ersetzt
    y0,y1=261,866; x0=int(round(cx-cw/2)); p=f[y0:y1,x0:x0+cw].copy()
    tx0,tx1=max(0,378-x0),540-x0   # Schriftzug "DOOM SLAYER" oben links
    if tx1>4:
        r=p[8:92,tx0:tx1]; g=r.min(2).astype(np.float32); bl=cv2.GaussianBlur(g,(0,0),12); m=((g-bl)>7).astype(np.uint8)*255; m=cv2.dilate(m,np.ones((5,5),np.uint8)); p[8:92,tx0:tx1]=cv2.inpaint(r.copy(),m,3,cv2.INPAINT_TELEA)
    e=int(cw*.13); L=np.median(f[y0+3:y0+60,560:700].reshape(-1,3),0); R=np.median(f[y0+3:y0+60,1180:1320].reshape(-1,3),0); v=np.stack([L,R]).astype(np.float32)
    BASE=np.array([[196,186,176]],np.float32); v=np.where(np.abs(v-BASE).max(1,keepdims=True)<34,v,BASE); v=ST[key]*.8+v*.2 if key in ST else v; ST[key]=v
    q=p.astype(np.float32); bg0=v.mean(0); Y=q.mean(2); C=q-Y[:,:,None]; Y0=bg0.mean(); C0=bg0-Y0
    s0=((np.abs(C-C0).max(2)<8)&(np.abs(Y-Y0)<34)).astype(np.uint8); s0=cv2.erode(cv2.morphologyEx(s0,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)),np.ones((3,3),np.uint8)).astype(np.float32)
    hh,ww=q.shape[:2]; sm=lambda x: cv2.GaussianBlur(cv2.resize(x,(ww//4,hh//4),interpolation=cv2.INTER_AREA),(0,0),20); wgt=sm(s0); num=sm(q*s0[:,:,None]); bgf=(num+bg0*.02)/(wgt[:,:,None]+.02); bgf=cv2.resize(bgf,(ww,hh),interpolation=cv2.INTER_LINEAR)
    dY=np.abs(Y-bgf.mean(2)); dC=np.abs(C-(bgf-bgf.mean(2,keepdims=True))).max(2); a=np.clip(1-(np.maximum(dY,dC*1.7)-8)/18,0,1)
    kb=cv2.morphologyEx((a>.45).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); nl,lb,stt,_=cv2.connectedComponentsWithStats(kb,connectivity=4); ed=np.unique(np.concatenate([lb[:6].ravel(),lb[:int(hh*.75),:4].ravel(),lb[:int(hh*.75),-4:].ravel()]))
    keep=np.zeros(nl,np.uint8); keep[ed]=1; keep[stt[:,4]>7000]=1; keep[0]=0; km=cv2.GaussianBlur(cv2.dilate(keep[lb],np.ones((7,7),np.uint8)).astype(np.float32),(0,0),1.2); a=a*km
    hs=cv2.cvtColor(p,cv2.COLOR_BGR2HSV); gm=((hs[:,:,0]>20)&(hs[:,:,0]<58)&(hs[:,:,1]>58)&(hs[:,:,2]<236)).astype(np.uint8); gm=cv2.morphologyEx(gm,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); near=cv2.GaussianBlur(cv2.dilate(gm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45))).astype(np.float32),(0,0),10)
    ash=cv2.GaussianBlur(cv2.dilate(a,np.ones((3,3),np.uint8)),(0,0),1.2); aso=cv2.GaussianBlur(a,(0,0),8); amd=cv2.GaussianBlur(a,(0,0),4.5); n2=cv2.GaussianBlur(cv2.dilate(gm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23))).astype(np.float32),(0,0),4); dk=cv2.GaussianBlur((Y<92).astype(np.float32),(0,0),2.0); n2=np.maximum(n2,np.clip(dk*1.4,0,1)*near); a=ash*n2+amd*np.maximum(near-n2,0)+aso*np.clip(1-np.maximum(near,n2),0,1)
    red=np.clip((q[:,:,2]-q[:,:,0]-14)/40,0,1); w_=(np.clip((hs[:,:,2].astype(np.float32)-110)/70,0,1)*np.maximum(1-near,red*.85*(1-cv2.GaussianBlur(cv2.dilate(gm,np.ones((9,9),np.uint8)).astype(np.float32),(0,0),4))))[:,:,None]; bl=(np.clip((q[:,:,0]-q[:,:,2]-2)/14,0,1)*(1-near))[:,:,None]; q=q*(1-bl)+q*np.array([.22,.28,.95],np.float32)*bl; p=np.clip(q*(1-w_)+q*np.array([.36,.64,1.04],np.float32)*w_,0,255).astype(np.uint8)
    det=cv2.GaussianBlur((np.abs(Y-cv2.GaussianBlur(Y,(0,0),2.5))>8.5).astype(np.float32),(0,0),5); n3=np.maximum(np.clip(n2,0,1),np.clip(det*5-.35,0,1))[:,:,None]; p=(p.astype(np.float32)*n3+cv2.GaussianBlur(p,(0,0),4.2).astype(np.float32)*(1-n3)).astype(np.uint8)
    s=W/cw; ph=int((y1-y0)*s); P=grade(sharp(cv2.resize(p,(W,ph),interpolation=cv2.INTER_LANCZOS4)),1.14,1.2,-6).astype(np.float32); a=cv2.resize(a,(W,ph),interpolation=cv2.INTER_CUBIC).clip(0,1); top=1650-ph
    k=np.ones(ph,np.float32); k[:200]=ramp(200)**1.2; k[-300:]*=np.clip(1-ramp(300)*1.0,0,1)**1.1; fg=((1-a)*k[:,None])[:,:,None]
    T=hell(i); T[top:top+ph]=P*fg+T[top:top+ph]*(1-fg); return vig(np.clip(T,0,255).astype(np.uint8))
PX=np.array([(7.27,930),(7.36,850),(7.46,700),(8.60,700),(8.63,690),(8.90,705),(9.05,790),(9.70,790),(10.20,760),(10.34,800),(10.85,740),(11.08,760),(11.25,900),(11.47,960),(11.88,1010)])
def hero(f,hf):   # Heldenpose unten, oben Platz fuer Text
    b=cv2.resize(f,(W//8,H//8),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(b,(0,0),9); b=cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC); b=cv2.convertScaleAbs(b,alpha=.42,beta=-4); y=H-hf; a=np.ones(hf,np.float32); a[:170]=ramp(170)**1.2; a=a[:,None,None]
    g=grade(f,1.1,1.2); b=b.copy(); b[y:]=(g*a+b[y:]*(1-a)).astype(np.uint8); return b
shots=[]
fa,fb,fc=rds('a'),rds('b'),rds('c'); fd=None
seq=[('a',int(round(TA*FPS))),('b',int(round(TB*FPS))),('c',int(round(TC*FPS))),('r',14),('s',int(round((S1-7.27)*FPS))),('d',int(round(TD*FPS)))]
n=sum(k for _,k in seq); print('Bilder',n,'Laenge',n/60,'Drop',D0,flush=True)
if len(sys.argv)>1: pick=[int(float(v)*60) for v in sys.argv[1:]]
else: pick=None; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','out/bild.mp4'],stdin=subprocess.PIPE)
FR=rd('D3',5.235,14/60); FS=rd('D3',7.27,11.88-7.27); i=0; prev=[]
for m,k in seq:
    for j in range(k):
        t=i/60; i+=1
        if pick is not None and (i-1) not in pick: continue
        if m in 'ab': F=fa if m=='a' else fb; b=old(F[min(len(F)-1,int(j/k*len(F)))])
        elif m=='c': b=vig(grade(fc[min(len(fc)-1,int(j/k*len(fc)))],1.12,1.15,2))
        elif m=='r': b=sky(FR[j],1050,560,'r',i)
        elif m=='s': ts=7.27+j/60; b=sky(FS[j],float(np.interp(ts,PX[:,0],PX[:,1])),620,'s',i)
        else:
            u=(S1-7.27)*60+j/k*(11.86-S1)*60; q_=int(u); w_=u-q_; f=cv2.addWeighted(FS[min(len(FS)-1,q_)],1-w_,FS[min(len(FS)-1,q_+1)],w_,0); ts=7.27+u/60; b=sky(f,float(np.interp(ts,PX[:,0],PX[:,1])),620,'s',i)
        fl=0
        if D0-1e-6<=t<D0+.12: fl=.85*(1-max(0,t-D0)/.12)
        if fl>0: b=cv2.addWeighted(b,1-fl,np.full_like(b,255),fl,0)
        if pick is None: p.stdin.write(b.tobytes())
        else: prev.append(cv2.resize(b,(270,480),interpolation=cv2.INTER_AREA)); (cv2.imwrite(f'out/v_{i-1}.jpg',b,[1,90]) if len(pick)<5 else None)
if pick is None: p.stdin.close(); p.wait(); print('fertig')
else:
    while len(prev)%8: prev.append(np.zeros((480,270,3),np.uint8))
    cv2.imwrite('out/prev.jpg',np.vstack([np.hstack(prev[q:q+8]) for q in range(0,len(prev),8)]),[1,86])
