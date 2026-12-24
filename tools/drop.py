# drop.py TRACK a b : genaue Einsaetze (Spektralfluss, 5 ms) in einem Abschnitt, staerkste zuerst
import sys,subprocess,numpy as np
f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f'/home/claude/clips/music/{f}.wav','-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(r,np.float32); h=110; n=1024
S=np.array([np.abs(np.fft.rfft(x[i:i+n]*np.hanning(n))) for i in range(0,len(x)-n,h)]); L=np.log1p(20*S)
fl=np.maximum(L[4:]-L[:-4],0); lo=fl[:,2:12].mean(1); al=fl.mean(1); sc=al/al.max()+lo/lo.max()
o=[]; s=sc.copy()
for _ in range(8):
    i=int(s.argmax()); o.append((round(a+(i+4)*h/22050+n/2/22050-.01,3),round(float(sc[i]),2))); s[max(0,i-30):i+30]=0
print(f,o)
