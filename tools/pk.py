# pk.py src.mp4 t0 t1 -> word timestamps
import sys, subprocess, numpy as np, sherpa_onnx, json
d='/home/claude/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',model_type='nemo_transducer',num_threads=2)
def words(f,t0,t1):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0),'-i',f,'-ac','1','-ar','16000','-af','highpass=f=120,dynaudnorm','-f','f32le','-'],capture_output=True).stdout
    a=np.frombuffer(raw,dtype=np.float32); s=rec.create_stream(); s.accept_waveform(16000,a); rec.decode_stream(s); r=s.result
    out=[]
    for tok,ts in zip(r.tokens,r.timestamps):
        if tok.startswith(' ') or tok.startswith('▁') or not out: out.append([tok.strip().strip('▁'),t0+ts,t0+ts+0.2])
        else: out[-1][0]+=tok; out[-1][2]=t0+ts+0.15
    return out
if __name__=='__main__':
    f=sys.argv[1]
    for i in range(2,len(sys.argv),2):
        w=words(f,float(sys.argv[i]),float(sys.argv[i+1])); print(' '.join(f"{x[0]}@{x[1]:.1f}" for x in w)); print()
