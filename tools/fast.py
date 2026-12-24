# fast.py vod... -> f_<vod>.txt quick search transcript (110M CTC)
import sys,wave,numpy as np,time,sherpa_onnx
d='/home/claude/asr/sherpa-onnx-nemo-parakeet_tdt_ctc_110m-en-36000-int8/'
rec=sherpa_onnx.OfflineRecognizer.from_nemo_ctc(model=d+'model.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
for v in sys.argv[1:]:
    w=wave.open(f'/home/claude/tw/a_{v}.wav'); n=w.getnframes(); pos=0; o=open(f'/home/claude/tw/f_{v}.txt','w'); T=time.time()
    while pos<n:
        w.setpos(pos); x=np.frombuffer(w.readframes(16000*20),np.int16).astype(np.float32)/32768; r=float(np.sqrt((x**2).mean())) if len(x) else 0
        if r>.002:
            s=rec.create_stream(); s.accept_waveform(16000,x*min(8,.1/r)); rec.decode_stream(s); a=s.result; line='';ls=None;last=0
            for tok,ts in zip(a.tokens,a.timestamps):
                if ls is not None and ts-last>1.2: o.write(f'{pos/16000+ls:.0f}\t{line.strip()}\n'); line='';ls=None
                if ls is None: ls=ts
                line+=tok; last=ts
            if line: o.write(f'{pos/16000+ls:.0f}\t{line.strip()}\n')
            o.flush()
        pos+=max(len(x),1)
    o.write('END\n'); o.close(); print(v,round(time.time()-T),flush=True)
