# tr.py vod... -> full transcript, 25 s chunks cut at quiet points
import sys,wave,numpy as np,time
sys.path.insert(0,'/home/claude/asr'); import pk
for v in sys.argv[1:]:
    w=wave.open(f'a_{v}.wav'); n=w.getnframes(); pos=5770*16000; o=open(f"trB_{v}.txt","w"); T=time.time()
    while pos<n:
        w.setpos(pos); x=np.frombuffer(w.readframes(16000*28),np.int16).astype(np.float32)/32768
        if len(x)>16000*24:
            y=x[16000*20:]; m=len(y)//1600; q=np.sqrt((y[:m*1600].reshape(m,1600)**2).mean(1)); cut=16000*20+int(np.argmin(q))*1600+800; x=x[:cut]
        r=float(np.sqrt((x**2).mean()))
        if r>.002:
            s=pk.rec.create_stream(); s.accept_waveform(16000,x*min(8,.1/r)); pk.rec.decode_stream(s); a=s.result; line='';ls=None;last=0
            for tok,ts in zip(a.tokens,a.timestamps):
                if ls is not None and ts-last>1.2: o.write(f'{pos/16000+ls:.1f}\t{line.strip()}\n'); line='';ls=None
                if ls is None: ls=ts
                line+=tok; last=ts
            if line: o.write(f'{pos/16000+ls:.1f}\t{line.strip()}\n')
            o.flush()
        pos+=len(x)
    o.write('END\n'); o.close(); print(v,round(time.time()-T),flush=True)
