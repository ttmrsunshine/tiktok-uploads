import sys,wave,numpy as np
v=sys.argv[1]; n=int(sys.argv[2]); w=wave.open(f'a_{v}.wav'); sr=16000; r=[]
while True:
    b=w.readframes(sr*600)
    if not b: break
    x=np.frombuffer(b,np.int16).astype(np.float32); m=len(x)//8000; x=x[:m*8000].reshape(m,8000)
    r.append(np.sqrt((np.diff(x,axis=1)**2).mean(1)))
e=20*np.log10(np.concatenate(r)+1); k=np.ones(5)/5; s=np.convolve(e,k,'same')
g=np.arange(0,len(e),20); med=np.array([np.median(e[max(0,i-240):i+240]) for i in g]); s=s-np.interp(np.arange(len(e)),g,med)
out=[]
for i in np.argsort(-s):
    t=i/2
    if all(abs(t-o)>45 for o,_ in out): out.append((t,s[i]))
    if len(out)>=n: break
for t,q in sorted(out): print(f'{t:.0f} {q:.1f}')
