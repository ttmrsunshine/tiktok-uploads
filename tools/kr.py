# kr.py ausgabe.jpg SRC@t:cx,cy,gz ...  : zeigt den Bildausschnitt genau wie r9 ihn unten zeigt
import sys,subprocess,cv2,numpy as np
T=[]
for a in sys.argv[2:]:
    h,_,c=a.partition(':'); src,t=h.split('@'); v=[float(x) for x in c.split(',')] if c else [960,566,1.0]; cx,cy,gz=v
    r=subprocess.run(['ffmpeg','-v','error','-ss',t,'-i',f"/home/claude/clips/w28/src/{src}.mp4",'-frames:v','1','-vf','scale=1920:1080','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    im=np.frombuffer(r,np.uint8).reshape(1080,1920,3); gw=1080*1080/1280/gz; gh=gw*1160/1080; x=int(max(0,min(1920-gw,cx-gw/2))); y=int(max(0,min(1080-gh,cy-gh/2)))
    p=cv2.resize(im[y:y+int(gh),x:x+int(gw)],(320,344),interpolation=cv2.INTER_AREA); cv2.rectangle(p,(0,0),(320,16),(0,0,0),-1); cv2.putText(p,a[:44],(2,12),0,.38,(0,255,255),1); T.append(p)
n=6; T+=[np.zeros_like(T[0])]*((-len(T))%n); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[j:j+n]) for j in range(0,len(T),n)]),[1,88])
