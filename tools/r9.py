#!/usr/bin/env python3
"""r6: no zooms, dead-air-free jump cuts, one clean sound per moment (level relative to the voice), face super-resolution.
cfg: name root style A/B/C title title_end cam segs[{clip,t0,t1,w,cam,cx,cy,gz,game,aud,mute}] flash[[clip,src_t]|t] sfx[{n,at:[seg,src_t]|t,db}] inserts music"""
import json, sys, subprocess, os, re, hashlib, shutil
sys.path.insert(0,'/home/claude/sp4'); sys.path.insert(0,'/home/claude/r5')
import numpy as np, cv2, fx, face, emo
from PIL import ImageFont
cfg=json.load(open(sys.argv[1])); NAME=cfg['name']; ROOT=cfg['root']; OUT=f'{ROOT}/out/{NAME}'; os.makedirs(OUT,exist_ok=True)
SRC=lambda c:f'{ROOT}/src/{c}.mp4'; W,H=1080,1920; ST=cfg.get('style','A'); CH=cfg.get('cam_h',760); GH=H-CH
KOM='/home/claude/sp/fonts/KOMIKAX_.ttf'; PROF=re.compile(r"^(fuck\w*|shit\w*|ass|bitch\w*|damn|nigg\w*|retard\w*)$",re.I)
def run(a): subprocess.run(a,check=True)
ev=lambda v:int(v)//2*2
SESS=None
def sess():
    global SESS
    if SESS is None:
        import onnxruntime as ort
        o=ort.SessionOptions(); o.intra_op_num_threads=2; SESS=ort.InferenceSession('/home/claude/r5/sr.onnx',o,providers=['CPUExecutionProvider'])
    return SESS
def cam_panel(clip,t0,dur,cc):
    """1080x640 cam panel, 30 fps, face region super-resolved; cached"""
    key=hashlib.md5(f'{clip}{t0:.3f}{dur:.3f}{cc}{CH}v3'.encode()).hexdigest()[:12]; out=f'{ROOT}/sr/{key}.mp4'
    if os.path.exists(out): return out
    w,h=cc[2],cc[3]
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{t0:.3f}','-t',f'{dur:.3f}','-i',SRC(clip),'-vf',f'crop={w}:{h}:{cc[0]}:{cc[1]},fps=30,format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(raw,np.uint8).reshape(-1,h,w,3); tr,_=face.track(SRC(clip),t0,dur,cc)
    sx,sy=W/w,CH/h
    roi=None
    if tr and w<620:
        X=[p[1]*w for p in tr]; Y=[p[2]*h for p in tr]; fw=min(h,298*.30 if h<330 else h*.30)
        x0=max(0,int(min(X)-fw*1.0)); x1=min(w,int(max(X)+fw*1.0)); y0=max(0,int(min(Y)-fw*1.05)); y1=min(h,int(max(Y)+fw*0.95)); roi=(x0,y0,x1,y1)
        rw,rh=x1-x0,y1-y0; TX0,TY0,TX1,TY1=[int(round(v)) for v in (x0*sx,y0*sy,x1*sx,y1*sy)]
        m=np.ones((TY1-TY0,TX1-TX0),np.float32); fe=36
        rampx=np.minimum(1,np.minimum(np.arange(m.shape[1])+1+(1e3 if x0==0 else 0),m.shape[1]-np.arange(m.shape[1])+(1e3 if x1==w else 0))/fe)
        rampy=np.minimum(1,np.minimum(np.arange(m.shape[0])+1+(1e3 if y0==0 else 0),m.shape[0]-np.arange(m.shape[0])+(1e3 if y1==h else 0))/fe)
        m=(m*rampx[None]*rampy[:,None])[:,:,None]*0.8
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{CH}','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    for f in F:
        b=cv2.resize(f,(W,CH),interpolation=cv2.INTER_LANCZOS4); g=cv2.GaussianBlur(b,(0,0),1.6); b=cv2.addWeighted(b,1.35,g,-.35,0)
        if roi:
            x0,y0,x1,y1=roi; y=sess().run(None,{'x':(f[y0:y1,x0:x1,::-1].transpose(2,0,1)[None]/255).astype(np.float32)})[0][0]
            u=(y.clip(0,1).transpose(1,2,0)[:,:,::-1]*255).astype(np.uint8); u=cv2.resize(u,(TX1-TX0,TY1-TY0),interpolation=cv2.INTER_AREA)
            b[TY0:TY1,TX0:TX1]=(u*m+b[TY0:TY1,TX0:TX1]*(1-m)).astype(np.uint8)
        p.stdin.write(b.tobytes())
    p.stdin.close(); p.wait(); os.rename(out+'.tmp.mp4',out); return out

CEN={};segs=[];caps=[];tpos=0.0;starts=[]
ENC=['-c:v','libx264','-crf','11','-preset','veryfast','-pix_fmt','yuv420p','-r','60','-c:a','pcm_s16le','-ar','48000','-ac','2']
for i,s in enumerate(cfg['segs']):
    dur=round((s['t1']-s['t0'])*60)/60; out=f'{OUT}/s{i}.mov'; cam=s.get('cam',cfg.get('cam',[0,0,532,298])); fc_=s.get('face',cfg.get('face',.45))
    cc=[0,0,0,0]; cc[2]=ev(min(cam[2],cam[3]*W/CH)); cc[3]=ev(cam[3]); 
    if not s.get('full'):
        k=(s['clip'],tuple(cam)); fr=s.get('cw',cfg.get('cw',.67)); w_=ev(cam[2]*fr); h_=ev(w_*CH/W)
        if h_>cam[3]: h_=ev(cam[3]); w_=ev(h_*W/CH)
        if k not in CEN:
            P=[]
            for q in cfg['segs']:
                if q['clip']==s['clip'] and not q.get('full'): P+=face.track(SRC(q['clip']),q['t0'],q['t1']-q['t0'],list(cam))[0]
            CEN[k]=(np.median([p[1] for p in P]),np.median([p[2] for p in P])) if P else (fc_,.42)
        own=face.track(SRC(s['clip']),s['t0'],dur,list(cam))[0]; X0,Y0=CEN[k]
        if own:
            mx=np.median([p[1] for p in own]); my=np.median([p[2] for p in own])
            if abs(mx-X0)*cam[2]>w_*.13: X0=mx
            if abs(my-Y0)*cam[3]>h_*.13: Y0=my
        cc=[ev(cam[0]+max(0,min(cam[2]-w_,X0*cam[2]-w_/2))),ev(cam[1]+max(0,min(cam[3]-h_,Y0*cam[3]-h_*.50))),w_,h_]
    if s.get('full'): cc=[cam[0],cam[1],cam[2],ev(cam[2]*CH/W)]
    panel=cam_panel(s['clip'],s['t0'],dur,cc)
    g=s.get('game') or {}; gc=g.get('clip',s['clip']); gt=g.get('t0',s['t0']); gz=g.get('gz',s.get('gz',1.3)); gw=1080*W/1280/gz; gh=gw*GH/W
    gx=ev(max(0,min(1920-gw,g.get('cx',s.get('cx',960))-gw/2))); gy=ev(max(0,min(1080-gh,g.get('cy',s.get('cy',566))-gh/2)))
    a=s.get('aud') or {}; ac=a.get('clip',s['clip']); at=a.get('t0',s['t0'])
    words=[(x.rsplit('@',1)[0].replace('_',' '),float(x.rsplit('@',1)[1])) for x in s.get('w','').split()]; mut=list(s.get('mute',[]))
    for k,(t,ta) in enumerate(words):
        nx=words[k+1][1] if k+1<len(words) else ta+.5; b=min(nx,ta+.55,at+dur)
        if PROF.match(re.sub(r"[^\w']",'',t)): mut.append((ta-.04,min(nx,ta+.45))); continue
        if ta<at-.02: continue
        caps.append([tpos+ta-at,tpos+b-at,t,s.get('capy')])
    lr=subprocess.run(['ffmpeg','-hide_banner','-nostats','-ss',f'{at:.3f}','-t',f'{max(dur,.6):.3f}','-i',SRC(ac),'-vn','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    L=float((re.findall(r'I:\s+(-?[\d.]+) LUFS',lr) or ['-18'])[-1]); L=-18 if L<-60 else L
    lg=float(np.clip(.75*(-16-L),-8,15)) if words else float(np.clip(.4*(-16-L),-6,5)); lg=s.get('gain',lg)
    af=['aresample=48000',f'volume={lg:.1f}dB','alimiter=limit=0.8:level=false']+[f"volume=enable='between(t,{max(0,x-at):.2f},{y-at:.2f})':volume=0" for x,y in mut]+['afade=t=in:d=0.012',f'afade=t=out:st={max(0,dur-.015):.3f}:d=0.015']
    cg=cfg.get('camgrade'); cgc=','+cg if cg else ''; cgg=','+cg if cg and s.get('full') else ''
    fc=(f"[0:v]fps=60,trim=duration={dur},setpts=PTS-STARTPTS{cgc}[c];[1:v]fps=60,crop={ev(gw)}:{ev(gh)}:{gx}:{gy},scale={W}:{GH}:flags=lanczos,cas=0.35,trim=duration={min(dur,g.get('hold',dur))},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=1.5,trim=duration={dur},setpts=PTS-STARTPTS{cgg}[g];[c][g]vstack,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=1[v];[2:a]{','.join(af)},apad[a]")
    run(['ffmpeg','-y','-v','error','-i',panel,'-ss',f'{gt:.3f}','-t',f'{dur+.05:.3f}','-i',SRC(gc),'-ss',f'{at:.3f}','-t',f'{dur:.3f}','-i',SRC(ac),'-filter_complex',fc,'-map','[v]','-map','[a]']+ENC+['-t',f'{dur:.4f}',out])
    segs.append(out); starts.append((tpos,at,dur)); tpos+=dur
TOT=tpos; open(f'{OUT}/l.txt','w').write(''.join(f"file '{x}'\n" for x in segs))
run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{OUT}/l.txt','-c','copy',f'{OUT}/cat.mov'])
def T(v): return v if not isinstance(v,list) else starts[v[0]][0]+v[1]-starts[v[0]][1]
# ---- text
def ts(t): t=max(0,t); return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
from fontTools.ttLib import TTFont
_t=TTFont(KOM); LF=(_t['OS/2'].usWinAscent+_t['OS/2'].usWinDescent)/_t['head'].unitsPerEm; PF=ImageFont.truetype(KOM,200); CAPH=(lambda b:(b[3]-b[1])/200)(PF.getbbox('H'))
def size(t,cap,mx):   # em size for a wanted cap height, limited by width
    return min(cap/CAPH,mx/PF.getlength(t)*200)
A=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 2","","[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding","Style: T,Komika Axis,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,14,4,5,10,10,0,1","","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
TE=min(cfg.get('title_end',2.6),TOT); G,C,WH='&H2BFF5C&','&HF0FF3C&','&HFFFFFF&'
mw,mc=(3,15) if ST=='C' else (4,19); grp=[]; LS=-9
for a,b,t,cy in caps:
    if grp and a-grp[-1][1]<.3 and a-LS<.62 and len(grp[-1][2].split())<mw and len(grp[-1][2])+1+len(t)<=mc and grp[-1][2][-1] not in '.!?,' and not (ST in 'AB' and grp[-1][0]<TE<=a): grp[-1][1]=b; grp[-1][2]+=' '+t
    else: grp.append([a,b,t,cy])
    LS=a
if ST in 'AB':
    q=[k_ for k_,g_ in enumerate(grp) if g_[0]<TE-.05]
    if q:
        k_=q[-1]; e_=grp[k_+1][0] if k_+1<len(grp) and grp[k_+1][0]-grp[k_][1]<.55 else grp[k_][1]+.3
        if TE-.05<e_<=TE+1.2: TE=min(TOT,e_)
pop=r"{\fscx82\fscy82\t(0,60,\fscx107\fscy107)\t(60,110,\fscx100\fscy100)}"; pngs=[]; tb=CH
if ST in 'AB':
    L=cfg['title']; Z=[size(l.replace('*',''),100 if ST=='B' else 88,965) for l in L]; hs=[z*CAPH for z in Z]; y=CH-(hs[0]*.45+45 if ST=='B' else 38)
    for k,l in enumerate(L):
        y+=hs[k]/2
        col=(WH if k==0 else C) if ST=='A' else WH; t=re.sub(r'\*([^*]+)\*',lambda m:r'{\1c%s}%s{\1c%s}'%(G if ST=='B' else C,m.group(1),WH),l)
        A.append(f"Dialogue: {3+k},{ts(0)},{ts(TE)},T,,0,0,0,,{{\\pos(540,{int(y)})\\fad(0,80)\\fs{Z[k]*LF:.1f}\\1c{col}}}{pop}{t}"); y+=hs[k]/2; tb=y; y+=30 if ST=='B' else 22
else:
    fsC=cfg.get('tfs',88); fT=ImageFont.truetype(emo.F,200); wT=max(sum(1.1*200 if emo.EM.fullmatch(p) else fT.getlength(p) for p in emo.EM.split(l) if p) for l in cfg['title'])/200
    fsC=int(min(fsC,960/wT)); emo.text_png(cfg['title'],f'{OUT}/ct.png',fs=fsC,maxw=1000); pngs.append((f'{OUT}/ct.png',CH+8)); CAPY=CH+8+30+len(cfg['title'])*int(fsC*1.22)+58
for k,(a,b,t,cy) in enumerate(grp):
    nx=grp[k+1][0] if k+1<len(grp) else TOT; e=nx if nx-b<.55 else b+.3; x=t.upper().strip().rstrip('.,')
    x=re.sub(r'\b1\b','ONE',x)
    if ST in 'AB': yy=(cy or tb+82) if a<TE-.05 else (cy or CH+4); z=size(x,56,980)
    else: yy=cy or CAPY; z=size(x,54,980)
    A.append(f"Dialogue: 2,{ts(a)},{ts(max(e,a+.12))},T,,0,0,0,,{{\\pos(540,{int(yy)})\\fs{z*LF:.1f}}}{pop}{x}")
open(f'{OUT}/t.ass','w').write('\n'.join(A))
# ---- final
inp=['-i',f'{OUT}/cat.mov'];n=1;fc=[];last='[0:v]';aud=['[va]']
fc.append(f"{last}{cfg.get('grade','eq=contrast=1.05:saturation=1.12:gamma=1.0,colorbalance=rm=0.015:bm=-0.015')}[b0]"); last='[b0]'
for j,t in enumerate(cfg.get('flash',[])):
    fc.append(f"color=white:s=1080x1920:r=60:d=0.2,format=rgba,colorchannelmixer=aa=0.7,fade=out:st=0.03:d=0.15:alpha=1,setpts=PTS+{T(t):.3f}/TB[fl{j}];{last}[fl{j}]overlay=0:0:eof_action=pass[f{j}]"); last=f'[f{j}]'
for j,ins in enumerate(cfg.get('inserts',[])):
    t0=T(ins['t0']); t1=T(ins['t1']); ph=fx.popup_frames(ins['img'],f'{OUT}/p{j}',t1-t0,max_w=ins.get('w',800),rot=-2.0); inp+=['-framerate','60','-i',f'{OUT}/p{j}/%04d.png']
    fc.append(f"[{n}:v]setpts=PTS-STARTPTS+{t0:.3f}/TB[i{j}];{last}[i{j}]overlay=0:{int(ins['yc']-ph/2)}:eof_action=pass[j{j}]"); last=f'[j{j}]'; n+=1
for j,(p,y) in enumerate(pngs):
    inp+=['-loop','1','-t',f'{TOT:.2f}','-i',p]; fc.append(f"{last}[{n}:v]overlay=(W-w)/2:{y}[c{j}]"); last=f'[c{j}]'; n+=1
def lufs(a):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats']+a+['-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; m=re.findall(r"I:\s+(-?[\d.]+) LUFS",r); return float(m[-1]) if m else -20.
V=lufs(['-i',f'{OUT}/cat.mov','-vn']); vg=-16-V; fc.append(f"[0:a]volume={vg:.2f}dB[va]")   # voice to -16 LUFS first, so every sound level below is comparable
fxs=([] if cfg.get('noswish') else [dict(n='swish',at=0.0,db=-9)])+cfg.get('sfx',[]); used=[]
for k,x in enumerate(fxs):
    t=max(0,T(x['at'])); used.append((round(t,2),x['n']))
    inp+=['-i',f"/home/claude/r5/sfx/{x['n']}.wav"]; ms=int(t*1000); d=f",atrim=0:{x['len']},afade=t=out:st={max(0,x['len']-.15)}:d=0.15" if x.get('len') else ''
    fc.append(f"[{n}:a]aresample=48000{d},volume={x.get('db',-3)}dB,adelay={ms}|{ms}[x{k}]"); aud.append(f'[x{k}]'); n+=1
used.sort(); bad=[(a,b) for a,b in zip(used,used[1:]) if b[0]-a[0]<.9]
if bad: print('WARN sounds too close',bad)
if cfg.get('music'):
    M='/home/claude/clips/music/'+cfg['music']+'.wav'; ss=str(cfg.get('music_ss',0)); m=lufs(['-stream_loop','-1','-ss',ss,'-t',f'{TOT:.2f}','-i',M]); inp+=['-stream_loop','-1','-ss',ss,'-i',M]
    fc.append(f"[{n}:a]aresample=48000,atrim=0:{TOT:.2f},volume={-16-cfg.get('music_under',9)-m:.2f}dB,afade=t=in:d=0.1,afade=t=out:st={max(0,TOT-.04):.2f}:d=0.04[mu]"); aud.append('[mu]'); n+=1
fc.append(f"{last}ass={OUT}/t.ass:fontsdir=/home/claude/sp/fonts,format=yuv420p[v]"); fc.append(f"{''.join(aud)}amix={len(aud)}:normalize=0:duration=first,volume=2dB,alimiter=limit=0.84:level=false[a]")
fin=f'{ROOT}/out/{NAME}.mp4'
run(['ffmpeg','-y','-v','error']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-r','60','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-t',f'{TOT:.3f}',fin+'.tmp.mp4'])
os.rename(fin+'.tmp.mp4',fin); shutil.rmtree(OUT); print(NAME,round(TOT,2),'V',V,'sfx',used)
