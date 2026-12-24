import subprocess,sys,numpy as np
sys.path.insert(0,'/home/claude/r5'); sys.path.insert(0,'/home/claude/sp4')
from PIL import ImageFont,Image,ImageDraw
from fontTools.ttLib import TTFont
KOM='/home/claude/sp/fonts/KOMIKAX_.ttf'; _t=TTFont(KOM); LF=(_t['OS/2'].usWinAscent+_t['OS/2'].usWinDescent)/_t['head'].unitsPerEm; PF=ImageFont.truetype(KOM,200); b=PF.getbbox('H'); CAPH=(b[3]-b[1])/200
def size(t,cap,mx): return min(cap/CAPH,mx/PF.getlength(t)*200)
WH,G,R='&HFFFFFF&','&H2BFF5C&','&H3A3AFF&'
import re
HB=.4255;T1=2.2;T3=T1+11*HB;TOT=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','out/bild.mp4'],capture_output=True,text=True).stdout)
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
A=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 2","","[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding","Style: T,Komika Axis,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,15,4,5,10,10,0,1","","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
pop=r"{\fscx82\fscy82\t(0,60,\fscx107\fscy107)\t(60,110,\fscx100\fscy100)}"
def line(a,b,t,y,cap,mx=965,lay=3,fo=0,x=540):
    z=size(re.sub(r'[*#]','',t),cap,mx); t=re.sub(r'\*([^*]+)\*',lambda m:r'{\1c%s}%s{\1c%s}'%(G,m.group(1),WH),t); t=re.sub(r'#([^#]+)#',lambda m:r'{\1c%s}%s{\1c%s}'%(R,m.group(1),WH),t)
    A.append(f"Dialogue: {lay},{ts(a)},{ts(b)},T,,0,0,0,,{{\\pos({x},{y})\\fad(0,{fo})\\fs{z*LF:.1f}}}{pop}{t}")
line(0,T1,"IN *1993* DEMONS",300,100); line(0,T1,"#KILLED# HIS BUNNY",432,112,lay=4)
for k,(w,a,e) in enumerate((("SO HE",0,1),("#KILLED#",1,3),("EVERY",3,5),("SINGLE",5,7),("#DEMON#",7,9),("FOR 33 YEARS",9,11))): line(T1+a*HB,T1+e*HB-.01,w,1285,170,940)
line(T3+.18,TOT,"THEN SIEGE GAVE HIM",330,92); L2="HIS BUNNY BACK"; Z2=size(L2,118,845); W2=PF.getlength(L2)/200*Z2; X2=540-68; EX=int(X2+W2/2+16); line(T3+1.32,TOT,"HIS *BUNNY* BACK",458,118,845,lay=4,x=X2)
open('out/t.ass','w').write('\n'.join(A))
# Emoji
f=ImageFont.truetype(__import__('emo').E if hasattr(__import__('emo'),'E') else '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109); im=Image.new('RGBA',(136,128),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),'\U0001F62D',font=f,embedded_color=True); im=im.resize((120,113),Image.LANCZOS); im.save('out/em.png')
SR=48000
def pcm(p,ss=0,t=None): r=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}']+(['-t',f'{t:.3f}'] if t else [])+['-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True); return np.frombuffer(r.stdout,np.float32).reshape(-1,2).copy()
def lufs(x):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
M='/home/claude/clips/music/'; S='/home/claude/r5/sfx/'; N=int(TOT*SR); mix=np.zeros((N,2),np.float32); db=lambda v:10**(v/20)
def add(x,t,l=None,g=0,fi=.004,fo=.02):
    if l is not None: x=x*db(l-lufs(np.tile(x,(max(1,int(np.ceil(1.2*SR/len(x)))),1))))
    a=int(fi*SR); x[:a]*=np.linspace(0,1,a)[:,None]; o=int(fo*SR); x[-o:]*=np.linspace(1,0,o)[:,None]; i=int(t*SR); x=x[:N-i]*db(g); mix[i:i+len(x)]+=x
add(pcm(M+'n_doomgroove.wav',12.115,T1),0,-15)
add(pcm(S+'metalriser.wav'),T1-1.5,g=3.5)
add(pcm(M+'n_uberpunch.wav',54.672,T3-T1),T1,-11.5,fo=.012)
add(pcm(S+'impact.wav',0,1.6),T1,g=-9,fo=.5); add(pcm(S+'explosion.wav',0,1.3),T1+3*HB,g=-11,fo=.4)
add(pcm(M+'n_piano2.wav',0.03,TOT-T3-.32),T3+.32,-15.5,fo=.22)
g=0
for _ in range(4):
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','alimiter=limit=0.84:attack=4:release=70:level=false:latency=1','-f','f32le','-'],input=(mix*db(g)).astype(np.float32).tobytes(),capture_output=True); y=np.frombuffer(r.stdout,np.float32); L=lufs(y)
    if abs(L+14)<.15: break
    g+=-14-L
e0=T3+1.7
subprocess.run(['ffmpeg','-y','-v','error','-i','out/bild.mp4','-loop','1','-t',f'{TOT}','-i','out/em.png','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-filter_complex',f"[0:v]ass=out/t.ass:fontsdir=/home/claude/sp/fonts[a];[a][1:v]overlay={EX}:400:enable='gte(t,{e0:.2f})',format=yuv420p[v]",'-map','[v]','-map','2:a','-c:v','libx264','-crf','16','-preset','medium','-r','60','-c:a','aac','-b:a','224k','-movflags','+faststart','-t',f'{TOT}','out/E1.mp4'],input=y.tobytes(),check=True)
print('E1',TOT,'LUFS',L)
