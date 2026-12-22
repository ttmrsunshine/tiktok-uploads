import cv2, subprocess, numpy as np
def track(path,t0,dur,cc,fps=6):
    """face centre (fractions of the cam crop) over time, smoothed; [(t,x,y)]"""
    w,h=cc[2],cc[3]; w-=w%2; h-=h%2
    det=cv2.FaceDetectorYN.create('/home/claude/r5/yunet.onnx','',(w,h),0.45,0.3,50)
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(dur),'-i',path,'-vf',f'crop={w}:{h}:{cc[0]}:{cc[1]},fps={fps},format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
    n=len(raw)//(w*h*3); out=[]
    for i in range(n):
        im=np.frombuffer(raw[i*w*h*3:(i+1)*w*h*3],np.uint8).reshape(h,w,3).copy()
        r,f=det.detect(im)
        if f is None: continue
        f=[q for q in f if not (q[0]+q[2]/2>w*.68 and q[1]<h*.25 and q[3]<h*.22)]  # santa figure
        if not f: continue
        q=max(f,key=lambda q:q[2]*q[3]); out.append((i/fps,(q[0]+q[2]/2)/w,(q[1]+q[3]/2)/h))
    if not out: return [],n
    T=np.array(out)
    for j in (1,2):
        v=T[:,j].copy()
        for i in range(len(v)): T[i,j]=np.median(v[max(0,i-3):i+4])
        v=T[:,j].copy()
        for i in range(len(v)): T[i,j]=v[max(0,i-2):i+3].mean()
    return [tuple(float(z) for z in r) for r in T],n
if __name__=='__main__':
    for k,a,d in (('B1',31.8,8.5),('B4',52,10),('B5',8.7,10),('B7',19,7),('B8',51,8),('B9',36,12),('D3',7.7,7)):
        r,n=track(f'/home/claude/clips/w24/src/{k}.mp4',a,d,[14,0,502,298]); print(k,len(r),'/',n,[(round(x[0],1),round(x[1],2),round(x[2],2)) for x in r[::5]])
