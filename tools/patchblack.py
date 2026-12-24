# patchblack.py <quelle> <von> <bis> <ziel> [schwelle] : schwarze Uebergangsbilder im Spielbild durch das letzte gute Bild ersetzen (Zeit 0 = <von>)
import subprocess,sys,numpy as np,cv2
q,S,E,z=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; th=float(sys.argv[5]) if len(sys.argv)>5 else 16; W,H=1920,1080
r=subprocess.Popen(['ffmpeg','-v','error','-ss',str(S),'-t',str(E-S),'-i',q,'-vf','fps=60,scale=1920:1080,format=bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=W*H*3)
w=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-an','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',z],stdin=subprocess.PIPE)
last=None;n=0;bad=[]
while True:
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3); m=cv2.resize(f[80:950,620:1500],(44,44),interpolation=cv2.INTER_AREA).mean()
    if last is not None and m<th: bad.append(round(S+n/60,2)); f=last
    else: last=f
    w.stdin.write(f.tobytes()); n+=1
w.stdin.close(); w.wait(); print(z,n,'Bilder, ersetzt',len(bad),bad[:1],bad[-1:])
