# panel.py K... : schwarze / fast leere obere oder untere Bildhaelfte finden
import subprocess,sys,numpy as np
for p in sys.argv[1:]:
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf','fps=30,scale=54:96,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(r,np.uint8).reshape(-1,96,54).astype(float); out=[]
    for nm,a,b in (('oben',2,34),('unten',46,94)):
        X=F[:,a:b]; m=X.mean((1,2)); s=X.std((1,2)); bad=np.where((m<9)|(s<3.2))[0]
        if len(bad):
            g=np.split(bad,np.where(np.diff(bad)>1)[0]+1); out+=[f"{nm} {x[0]/30:.2f}-{x[-1]/30:.2f}" for x in g if len(x)>=2]
    print(p.split('/')[-1],'|',', '.join(out) or 'ok')
