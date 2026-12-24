import subprocess,sys,numpy as np,json,re
from PIL import ImageFont,Image,ImageDraw
from fontTools.ttLib import TTFont
KOM='/home/claude/sp/fonts/KOMIKAX_.ttf'; _t=TTFont(KOM); LF=(_t['OS/2'].usWinAscent+_t['OS/2'].usWinDescent)/_t['head'].unitsPerEm; PF=ImageFont.truetype(KOM,200); b=PF.getbbox('H'); CAPH=(b[3]-b[1])/200
size=lambda t,cap,mx: min(cap/CAPH,mx/PF.getlength(re.sub(r'[*#]','',t))*200)
WH,G,R,C='&HFFFFFF&','&H2BFF5C&','&H3A3AFF&','&HF0FF3C&'
S=json.load(open('out/starts.json')); T1,a1,a2,a3,a4,TOT=S[3],S[3],S[4],S[5],S[6],S[8]; D=S[7]   # D = Tod
print('Aufgaben ab',T1,'Tod',D,'Ende',TOT)
ts=lambda t:f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
A=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 2","","[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding","Style: T,Komika Axis,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,15,4,5,10,10,0,1","","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
pop=r"{\fscx82\fscy82\t(0,60,\fscx107\fscy107)\t(60,110,\fscx100\fscy100)}"
def line(a,b,t,y,cap,mx=965,lay=3,x=540,col=WH):
    z=size(t,cap,mx); q=re.sub(r'\*([^*]+)\*',lambda m:r'{\1c%s}%s{\1c%s}'%(G,m.group(1),col),t); q=re.sub(r'#([^#]+)#',lambda m:r'{\1c%s}%s{\1c%s}'%(R,m.group(1),col),q)
    A.append(f"Dialogue: {lay},{ts(a)},{ts(b)},T,,0,0,0,,{{\\pos({x},{y})\\1c{col}\\fs{z*LF:.1f}}}{pop}{q}"); return z
line(0,D,"DOOM SLAYER'S",318,96); line(0,D,"*FIRST DAY* IN SIEGE",446,112,lay=4)
TK=[(a1,a2,"TASK 1","REINFORCE WALLS",1),(a2,a3,"TASK 2","HIDE BEHIND A SHIELD",1),(a3,a4,"TASK 3","WATCH CAMERAS",1),(a4,D+1.0,"TASK 4","DON'T DIE",0)]
EM=[]
for a,e,t1,t2,ok in TK:
    line(a+.04,e-.01,t1,1245,66,lay=3,col=C); z=line(a+.04,e-.01,t2,1360,112,mx=800,lay=4,x=490); w=PF.getlength(t2)/200*z
    EM.append(((a+.04 if False else e-.62) if ok else D+.02,e-.01,int(490+w/2+14),1360-62,'\u2705' if ok else '\u274C'))
line(D+1.02,TOT,"SIEGE IS *HARDER*",330,112); line(D+1.02,TOT,"THAN #HELL#",470,130,lay=4)
EM.append((D+1.45,TOT,470,560,'\U0001F62D'))
open('out/t.ass','w').write('\n'.join(A))
f=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109); inp=[];fc=['[0:v]fps=60,ass=out/t.ass:fontsdir=/home/claude/sp/fonts[v0]'];last='v0'
for i,(a,e,x,y,c) in enumerate(EM):
    im=Image.new('RGBA',(136,128),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),c,font=f,embedded_color=True); im=im.resize((124,117) if i<4 else (140,132),Image.LANCZOS); im.save(f'out/em{i}.png')
    inp+=['-loop','1','-t',f'{TOT:.3f}','-i',f'out/em{i}.png']; fc.append(f"[{last}][{i+1}:v]overlay={x}:{y}:enable='between(t,{a:.3f},{e:.3f})'[v{i+1}]"); last=f'v{i+1}'
SR=48000
def pcm(p,ss=0,t=None): r=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}']+(['-t',f'{t:.3f}'] if t else [])+['-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True); return np.frombuffer(r.stdout,np.float32).reshape(-1,2).copy()
def lufs(x):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
M='/home/claude/clips/music/'; X='/home/claude/r5/sfx/'; Q='/home/claude/clips/w28/src/'; N=int(TOT*SR); mix=np.zeros((N,2),np.float32); db=lambda v:10**(v/20)
def add(x,t,l=None,g=0,fi=.004,fo=.02):
    if l is not None: x=x*db(l-lufs(np.tile(x,(max(1,int(np.ceil(1.2*SR/len(x)))),1))))
    a=int(fi*SR); x[:a]*=np.linspace(0,1,a)[:,None]; o=int(fo*SR); x[-o:]*=np.linspace(1,0,o)[:,None]; i=int(t*SR); x=x[:N-i]*db(g); mix[i:i+len(x)]+=x
add(pcm(M+'n_ultrametal.wav',11.43,T1),0,-12,fo=.012)
add(pcm(X+'swish.wav'),0,g=-9); add(pcm(X+'impact.wav',0,.7),S[1]+.24,g=-8,fo=.3); add(pcm(X+'explosion.wav',0,.5),S[2]+.36,g=-9,fo=.1)
u=pcm(M+'n_ukulele.wav',0,TOT-T1+.2); lv=lufs(u); u=u*db(-13-lv)
i0=int((D-.03-T1)*SR); add(u[:i0].copy(),T1); j=int((D+1.0-T1)*SR); add(u[j:j+int((TOT-D-1.0)*SR)].copy(),D+1.0,fi=.01,fo=.06)
from sr2 import SH
for k,a in enumerate((a1,a2,a3,a4,D)):
    c,t,d,_=SH[k]; g=pcm(Q+c+'.mp4',t,d); L=lufs(np.tile(g,(2,1))); add(g*db((-22 if k<3 else -17)-L),a,fi=.01,fo=.02)
for a in (a2,a3,a4): add(pcm(X+'ding.wav',0,.55),a-.6,g=-13,fo=.2)
add(pcm(X+'pipe.wav',0,1.6),D+.05,g=-5,fo=.3)
g=0
for _ in range(4):
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','alimiter=limit=0.84:attack=4:release=70:level=false:latency=1','-f','f32le','-'],input=(mix*db(g)).astype(np.float32).tobytes(),capture_output=True); y=np.frombuffer(r.stdout,np.float32); L=lufs(y)
    if abs(L+14)<.15: break
    g+=-14-L
fc.append(f'[{last}]format=yuv420p[v]')
subprocess.run(['ffmpeg','-y','-v','error','-i','out/bild.mp4']+inp+['-f','f32le','-ar',str(SR),'-ac','2','-i','-','-filter_complex',';'.join(fc),'-map','[v]','-map',f'{len(EM)+1}:a','-c:v','libx264','-crf','15','-preset','medium','-r','60','-c:a','aac','-b:a','224k','-movflags','+faststart','-t',f'{TOT:.3f}','out/E2.mp4'],input=y.tobytes(),check=True)
print('E2',TOT,'LUFS',L)
