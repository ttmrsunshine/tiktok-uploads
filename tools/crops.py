# crops.py out.jpg cols W file:t:cx:cy:gz ... (gz=0 -> Facecam oben links 532x298, 'f' -> ganzes Bild)
import subprocess,sys
out,cols,W=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=sys.argv[4:]; H=None
for i,a in enumerate(L):
    f,t,cx,cy,gz=a.split(':'); gz=float(gz)
    if gz==0: vf=f'crop=532:298:0:0,scale={W}:-2'
    elif gz<0: vf=f'scale={W}:-2'
    else:
        h=int(1080/gz)//2*2; w=int(h*1080/1160)//2*2; x=min(1920-w,max(0,int(float(cx)-w/2))); y=min(1080-h,max(0,int(float(cy)-h/2))); vf=f'crop={w}:{h}:{x}:{y},scale={W}:-2'
    subprocess.run(['ffmpeg','-y','-v','error','-ss',t,'-i',f+'.mp4','-frames:v','1','-vf',vf,f'/tmp/cr_{i}.png'])
rows=[L[i:i+cols] for i in range(0,len(L),cols)]; n=len(L)
import json
sz=[tuple(map(int,subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height','-of','csv=p=0',f'/tmp/cr_{i}.png'],capture_output=True,text=True).stdout.strip().split(','))) for i in range(n)]
y=0; lay=[]
for r in range(len(rows)):
    for c in range(len(rows[r])): lay.append(f'{c*W}_{y}')
    y+=max(sz[r*cols+c][1] for c in range(len(rows[r])))
subprocess.run(['ffmpeg','-y','-v','error']+sum([['-i',f'/tmp/cr_{i}.png'] for i in range(n)],[])+['-filter_complex',''.join(f'[{i}]' for i in range(n))+f'xstack=inputs={n}:fill=black:layout='+'|'.join(lay),'-frames:v','1','-q:v','3',out])
