import subprocess,sys,numpy as np
sys.path.insert(0,'/home/claude/r5'); sys.path.insert(0,'/home/claude/sp4')
from PIL import ImageFont,Image,ImageDraw
from fontTools.ttLib import TTFont
KOM='/home/claude/sp/fonts/KOMIKAX_.ttf'; _t=TTFont(KOM); LF=(_t['OS/2'].usWinAscent+_t['OS/2'].usWinDescent)/_t['head'].unitsPerEm; PF=ImageFont.truetype(KOM,200); b=PF.getbbox('H'); CAPH=(b[3]-b[1])/200
def size(t,cap,mx): return min(cap/CAPH,mx/PF.getlength(t)*200)
WH,G,R='&HFFFFFF&','&H2BFF5C&','&H3A3AFF&'
import re
TA,TB,TC=1.62,1.62,1.06; D0=TA+TB+TC; TE=D0+14/60+4.09; TOT=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','out/bild.mp4'],capture_output=True,text=True).stdout)
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
A=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 2","","[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding","Style: T,Komika Axis,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,15,4,5,10,10,0,1","","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
pop=r"{\fscx82\fscy82\t(0,60,\fscx107\fscy107)\t(60,110,\fscx100\fscy100)}"
def line(a,b,t,y,cap,mx=965,lay=3,fo=0,x=540):
    z=size(re.sub(r'[*#]','',t),cap,mx); t=re.sub(r'\*([^*]+)\*',lambda m:r'{\1c%s}%s{\1c%s}'%(G,m.group(1),WH),t); t=re.sub(r'#([^#]+)#',lambda m:r'{\1c%s}%s{\1c%s}'%(R,m.group(1),WH),t)
    A.append(f"Dialogue: {lay},{ts(a)},{ts(b)},T,,0,0,0,,{{\\pos({x},{y})\\fad(0,{fo})\\fs{z*LF:.1f}}}{pop}{t}")
line(0,TA-.01,"FOR *10 YEARS*",1190,118); line(0,TA-.01,"WE CALLED HIM LORD",1335,96,lay=4)
line(TA,TA+TB-.01,"EVERYONE THOUGHT",1190,100); line(TA,TA+TB-.01,"IT WAS A #JOKE#",1335,118,lay=4)
line(TA+TB,D0-.01,"UBISOFT",255,122); line(TA+TB,D0-.01,"*DIDN'T*",420,146,lay=4)
line(D0+1.8,D0+2.14,"#RIP#",380,215); line(D0+2.15,D0+3.04,"AND",380,190); line(D0+3.05,TE-.01,"#TEAR#",380,235,1000)
line(TE+.1,TOT,"ALL HAIL",360,122); line(TE+.1,TOT,"*LORD TACHANKA*",525,130,975,lay=4)
open('out/t.ass','w').write('\n'.join(A))
SR=48000
def pcm(p,ss=0,t=None): r=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}']+(['-t',f'{t:.3f}'] if t else [])+['-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True); return np.frombuffer(r.stdout,np.float32).reshape(-1,2).copy()
def lufs(x):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
M='/home/claude/clips/music/'; S='/home/claude/r5/sfx/'; N=int(TOT*SR); mix=np.zeros((N,2),np.float32); db=lambda v:10**(v/20)
def add(x,t,l=None,g=0,fi=.004,fo=.02):
    if l is not None: x=x*db(l-lufs(np.tile(x,(max(1,int(np.ceil(1.2*SR/len(x)))),1))))
    a=int(fi*SR); x[:a]*=np.linspace(0,1,a)[:,None]; o=int(fo*SR); x[-o:]*=np.linspace(1,0,o)[:,None]; i=int(t*SR); x=x[:N-i]*db(g); mix[i:i+len(x)]+=x
add(pcm(M+'n_finallevel.wav',24.60-D0,D0+.004),0,-17,fo=.006)
add(pcm(M+'n_finallevel.wav',24.60,TOT-D0),D0,-11.5,fi=.002,fo=.18)
add(pcm(S+'bell.wav',0,1.6),0,g=-7,fo=.5)
add(pcm(S+'metalriser.wav'),D0-1.5,g=2)
add(pcm(S+'impact.wav',0,1.2),D0,g=-9,fo=.4); add(pcm(S+'explosion.wav',0,1.2),D0+14/60+(8.13-7.27),g=-12,fo=.4)
g=0
for _ in range(4):
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','alimiter=limit=0.84:attack=4:release=70:level=false:latency=1','-f','f32le','-'],input=(mix*db(g)).astype(np.float32).tobytes(),capture_output=True); y=np.frombuffer(r.stdout,np.float32); L=lufs(y)
    if abs(L+14)<.15: break
    g+=-14-L
subprocess.run(['ffmpeg','-y','-v','error','-i','out/bild.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-filter_complex',"[0:v]ass=out/t.ass:fontsdir=/home/claude/sp/fonts,format=yuv420p[v]",'-map','[v]','-map','1:a','-c:v','libx264','-crf','16','-preset','medium','-r','60','-c:a','aac','-b:a','224k','-movflags','+faststart','-t',f'{TOT}','out/E3.mp4'],input=y.tobytes(),check=True)
print('E3',TOT,'LUFS',L)
