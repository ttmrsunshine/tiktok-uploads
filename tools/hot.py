# hot.py vod n -> hot_<vod>.txt : loudest reaction moments (5-min local contrast), accurate transcript of 26 s around each
import sys,wave,numpy as np; sys.path.insert(0,'/home/claude/asr')
v=sys.argv[1]; N=int(sys.argv[2]); w=wave.open(f'/home/claude/tw/a_{v}.wav'); n=w.getnframes(); E=[]
while True:
    b=w.readframes(16000*60)
    if not b: break
    x=np.frombuffer(b,np.int16).astype(np.float32)/32768; m=len(x)//8000
    if m==0: break
    E+=list(np.sqrt((x[:m*8000].reshape(m,8000)**2).mean(1)+1e-9))
E=20*np.log10(np.array(E)); from numpy.lib.stride_tricks import sliding_window_view as sw
k=601; P=np.pad(E,(k//2,k//2),mode='edge'); med=np.concatenate([np.median(sw(P,k)[i:i+2000],1) for i in range(0,len(E),2000)])
D=np.convolve(E-med,np.ones(3)/3,'same'); D[E<-38]=-9; pk=[]
while len(pk)<N:
    i=int(np.argmax(D)); 
    if D[i]<=-9: break
    pk.append((i/2,float(D[i]))); D[max(0,i-40):i+40]=-99
import pk as P2
o=open(f'hot_{v}.txt','w')
for t,d in sorted(pk):
    w.setpos(int(max(0,t-15)*16000)); x=np.frombuffer(w.readframes(16000*26),np.int16).astype(np.float32)/32768
    s=P2.rec.create_stream(); s.accept_waveform(16000,x*min(8,.1/(np.sqrt((x**2).mean())+1e-6))); P2.rec.decode_stream(s); o.write(f'{t:.0f} (+{d:.0f}) {s.result.text}\n'); o.flush()
o.write('END\n')
