import subprocess,numpy as np,cv2,time,onnxruntime as ort
A='/home/claude/clips/w28/src/D8m.mp4'
def fr(t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',A,'-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(1080,1920,3)
o=ort.SessionOptions(); o.intra_op_num_threads=2; S=ort.InferenceSession('/home/claude/r5/sr.onnx',o,providers=['CPUExecutionProvider'])
print([ (i.name,i.shape,i.type) for i in S.get_inputs()],[ (i.name,i.shape) for i in S.get_outputs()])
row=[]
for t,cx in((.80,1028),(1.55,1330),(4.75,684),(7.3,1080)):
    f=fr(t); x0=int(min(1920-608,max(0,cx-304))); c=f[:,x0:x0+608]
    h=cv2.resize(c,(304,540),interpolation=cv2.INTER_AREA)
    x=h[:,:,::-1].astype(np.float32).transpose(2,0,1)[None]/255; t0=time.time(); y=S.run(None,{S.get_inputs()[0].name:x})[0][0]; d=time.time()-t0
    y=(np.clip(y.transpose(1,2,0),0,1)*255).astype(np.uint8)[:,:,::-1]; print(y.shape,round(d,2),'s')
    a=cv2.resize(c,(540,960),interpolation=cv2.INTER_LANCZOS4); b=cv2.resize(y,(540,960),interpolation=cv2.INTER_AREA); row.append(np.vstack([a,b]))
cv2.imwrite('/home/claude/clips/e1/out/sr.jpg',np.hstack(row),[1,88])
