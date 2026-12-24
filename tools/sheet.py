import subprocess,sys
from PIL import Image,ImageDraw
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def sheet(p,out,n=16,cols=8,w=236):
    d=dur(p); T=[0.0,.25]+[(i+.5)*(d-.6)/(n-3)+.5 for i in range(n-3)]+[d-.08]; h=int(w*16/9); im=Image.new('RGB',(cols*w,((n+cols-1)//cols)*h))
    for k,t in enumerate(T[:n]):
        r=subprocess.run(['ffmpeg','-v','error','-ss',f'{min(t,d-.05):.3f}','-i',p,'-frames:v','1','-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        if len(r)<w*h*3: continue
        f=Image.frombytes('RGB',(w,h),r[:w*h*3]); ImageDraw.Draw(f).text((4,4),f'{t:.1f}s',fill=(255,255,0)); im.paste(f,((k%cols)*w,(k//cols)*h))
    im.save(out,quality=88)
for k in sys.argv[1:]: sheet(f'out/{k}.mp4',f'qc/{k}_sheet.jpg')
