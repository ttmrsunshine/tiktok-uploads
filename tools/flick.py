# einzelne schwarze/fremde Bilder (Flackern) und Standbilder in beiden Bildhaelften finden
import subprocess,sys,numpy as np
for k in sys.argv[1:]:
    r=subprocess.run(['ffmpeg','-v','error','-i',f'out/{k}.mp4','-vf','scale=54:96,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(r,np.uint8).reshape(-1,96,54).astype(float); T=[]
    for n,(a,b) in dict(cam=(2,34),game=(56,94)).items():
        G=F[:,a:b]; m=G.mean((1,2)); d=np.abs(np.diff(G,axis=0)).mean((1,2)); i=1
        while i<len(m)-1:
            for w in(1,2,3,4,5):
                if i+w<len(m) and abs(G[i-1]-G[i+w]).mean()<9 and abs(G[i-1]-G[i]).mean()>26: T.append(f'{n} Flackern {i/60:.2f}s ({w} Bilder, Helligkeit {m[i-1]:.0f}->{m[i]:.0f}->{m[i+w]:.0f})'); i+=w; break
            i+=1
        s=0
        for j,v in enumerate(list(d)+[99]):
            if v<.12: s+=1
            else:
                if s>36: T.append(f'{n} steht {s/60:.1f}s ab {(j-s)/60:.1f}s')
                s=0
        dk=np.where(m<14)[0]
        if len(dk): T.append(f'{n} dunkel {len(dk)} Bilder ab {dk[0]/60:.2f}s')
    print(k,len(F),'|',' ; '.join(T) or 'sauber')
