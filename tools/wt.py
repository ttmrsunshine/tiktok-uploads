# Zweite Spracherkennung (Whisper turbo): python3 wt.py datei von bis [von bis ...]
import os; os.environ['SANDBOX_SHERPA_ONNX_WHISPER_FILES']='0'
import sys,subprocess,numpy as np,sherpa_onnx
D='/home/claude/asr/wt/sherpa-onnx-whisper-turbo/'
_R=None
def rec():
    global _R
    if _R is None: _R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'turbo-encoder.int8.onnx',decoder=D+'turbo-decoder.int8.onnx',tokens=D+'turbo-tokens.txt',language='en',task='transcribe',num_threads=2,tail_paddings=800)
    return _R
def text(f,a,b,af=None):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f]+(['-af',af] if af else [])+['-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s=rec().create_stream(); s.accept_waveform(16000,x); rec().decode_stream(s); return s.result.text.strip()
if __name__=='__main__':
    f=sys.argv[1]; z=[float(v) for v in sys.argv[2:]]
    for a,b in zip(z[::2],z[1::2]): print(f'{a}-{b}:',text(f,a,b))
