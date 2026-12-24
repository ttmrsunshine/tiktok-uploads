import sys,numpy as np,subprocess,glob,os
SR=22050;H=128
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def on(x,lo,hi):
    W=np.hanning(1024); f=np.fft.rfftfreq(1024,1/SR); b=(f>=lo)&(f<hi); n=(len(x)-1024)//H
    P=np.array([np.log1p(50*np.abs(np.fft.rfft(x[i*H:i*H+1024]*W))[b]) for i in range(n)]); d=np.maximum(0,P[3:]-P[:-3]).sum(1); return np.r_[0,0,0,d]
for p in sys.argv[1:]:
    x=load(p); fps=SR/H; L=on(x,25,160); A=on(x,160,9000); o=L/L.std()+A/A.std(); o=o-o.mean(); best=(-1,0,0)
    for b in np.arange(55,175,.25):
        T=60/b*fps; n=int(len(o)/T)
        for ph in np.arange(0,T,2):
            idx=(ph+np.arange(n)*T).astype(int); idx=idx[idx<len(o)]; s=o[idx].mean()*np.exp(-.5*(np.log2(b/95)/.6)**2)
            if s>best[0]: best=(s,b,ph)
    s,b,ph=best; T=60/b*fps; idx=(ph+np.arange(int(len(o)/T))*T).astype(int); idx=idx[idx<len(o)]
    bar=[L[idx[k::4]].mean() for k in range(4)]; k=int(np.argmax(bar)); downs=idx[k::4]/fps+512/SR
    r=np.array([np.sqrt((x[i:i+SR//2]**2).mean()) for i in range(0,len(x)-SR//2,SR//2)]); dbv=20*np.log10(r+1e-5)
    hits=np.argsort(-L); H_=[]
    for h in hits:
        t=h/fps+512/SR
        if all(abs(t-q)>1.5 for q in H_): H_.append(t)
        if len(H_)==7: break
    print(f"{os.path.basename(p)[:-4]:13} {len(x)/SR:5.1f}s bpm {b:6.2f} Takt1 {downs[0]:.2f} Taktlaenge {4*60/b:.3f} bar {np.round(bar,1)} | harte Schlaege {sorted(round(h,2) for h in H_)}")
