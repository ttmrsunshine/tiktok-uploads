#!/usr/bin/env python3
"""zaehler.py Q6 : blendet den Ricci-Zaehler rechts im Spielbild ein (nach r9, vor mix9)"""
import subprocess,json,sys,os
from PIL import ImageFont
from fontTools.ttLib import TTFont
K=sys.argv[1]; KOM='/home/claude/sp/fonts/KOMIKAX_.ttf'; t=TTFont(KOM); LF=(t['OS/2'].usWinAscent+t['OS/2'].usWinDescent)/t['head'].unitsPerEm; PF=ImageFont.truetype(KOM,200); b=PF.getbbox('H'); CAPH=(b[3]-b[1])/200
fs=lambda cap: cap/CAPH*LF
c=json.load(open(f'cfg/{K}.json')); W=('SIGHT!','CHARMS!','BARREL?!','RELOAD','STRATS!','TECH!'); T=[];tp=0
for s in c['segs']:
    for x in s['w'].split():
        w,a=x.rsplit('@',1)
        if len(T)<len(W) and w==W[len(T)]: T.append(tp+float(a)-s['t0'])
    tp+=round((s['t1']-s['t0'])*60)/60
print([round(x,2) for x in T],round(tp,2)); assert len(T)==6
ts=lambda t:f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
A=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 2","","[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding","Style: T,Komika Axis,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,12,3,5,10,10,0,1","","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
X,Y=880,1130
A.append(f"Dialogue: 5,{ts(T[0])},{ts(tp)},T,,0,0,0,,{{\\pos({X},{Y})\\fs{fs(38):.1f}}}RICCI COUNTER")
for i,a in enumerate(T):
    e=T[i+1] if i+1<len(T) else tp
    A.append(f"Dialogue: 6,{ts(a)},{ts(e)},T,,0,0,0,,{{\\pos({X},{Y+118})\\1c&H2BFF5C&\\bord16\\fs{fs(118):.1f}\\fscx70\\fscy70\\t(0,70,\\fscx125\\fscy125)\\t(70,150,\\fscx100\\fscy100)}}{i+1}")
open('/tmp/cnt.ass','w').write('\n'.join(A)); o=f'out/{K}.mp4'
subprocess.run(['ffmpeg','-y','-v','error','-i',o,'-vf','ass=/tmp/cnt.ass:fontsdir=/home/claude/sp/fonts','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',o+'.t.mp4'],check=True); os.rename(o+'.t.mp4',o); print('ok')
