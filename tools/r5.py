#!/usr/bin/env python3
"""r5: reference-style streamer short. Usage: r5.py cfg.json
Styles: A = 2-line white/cyan title on the seam, captions on the seam after it (refs 38083/84/90)
        B = 3-line title with green key words, chat cards, inserts (refs 38085/86)
        C = plain TikTok text + emoji that stays, one-word captions (refs 38087/88/89)"""
import json, sys, subprocess, os, re
sys.path.insert(0, '/home/claude/sp4'); sys.path.insert(0, '/home/claude/r5')
import fx, face as facemod
from PIL import Image, ImageDraw, ImageFont, ImageFilter
cfg = json.load(open(sys.argv[1])); NAME = cfg['name']; ROOT = cfg['root']
SRC = lambda c: f'{ROOT}/src/{c}.mp4' if '/' not in c else c
OUT = f'{ROOT}/out/{NAME}'; os.makedirs(OUT, exist_ok=True)
KOM = '/home/claude/sp/fonts/KOMTIT__.ttf'
W, H = 1080, 1920
ST = cfg.get('style', 'A'); CH = cfg.get('cam_h', 640)
CAM = cfg.get('cam', [0, 0, 532, 298]); FACE = cfg.get('face', [0.45, 0.42])
PROF = re.compile(r"^(fuck\w*|shit\w*|ass|bitch\w*|damn|nigg\w*|retard\w*)$", re.I)
def run(a): subprocess.run(a, check=True)
def even(v): return int(v) // 2 * 2

def stepz(zk, base):
    """piecewise zoom: [[t,z],...] with a small push in each step"""
    e = f'{base}'
    for i, (t, z) in enumerate(zk):
        e = f"if(gte(t,{t:.3f}),{z}*(1+0.035*min(t-{t:.3f},2)),{e})"
    return e

segs = []; caps = []; tpos = 0.0; layouts = []
ENC = ['-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '60', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2']
for i, s in enumerate(cfg['segs']):
    out = f'{OUT}/s{i}.mp4'
    dur = round(s.get('freeze') or (s['t1'] - s['t0']), 3)
    lay = s.get('lay', 'split'); ch = {'split': CH, 'big': 1080}[lay]
    gh = H - ch
    cam = s.get('cam', CAM); face = s.get('face', FACE)
    cw = min(cam[2], even(cam[3] * W / ch)); cc = [even(max(cam[0], min(cam[0] + cam[2] - cw, cam[0] + cam[2] * face[0] - cw / 2))), cam[1], cw, even(cam[3])]
    chh = even(cw * ch / W)
    if chh < cc[3]: cc[1] += int((cc[3] - chh) * face[1]); cc[3] = chh
    zk = s.get('zk') or [[0, s.get('z', 1.0)]]
    Z = stepz(zk, zk[0][1])
    if s.get('eyes'):
        e0, e1, ez = s['eyes']; Z = f"({Z})*(1+{ez - 1}*pow(clip((t-{e0})/({e1}-{e0}),0,1),2))"
    fcx, fcy = s.get('zf', [0.5, 0.42])
    # follow the face: keep it near the middle whenever the zoom leaves room
    src_t = s['t0']; tr = [] if s.get('zf') else facemod.track(SRC(s['clip']), src_t, max(dur if not s.get('freeze') else 0.2, 0.2), cc)[0]
    def pw(idx, dflt):
        if not tr: return str(dflt)
        pts = tr[::3] + ([tr[-1]] if (len(tr) - 1) % 3 else [])
        e = f"{pts[-1][idx]:.3f}"
        for (ta, *a), (tb, *b) in reversed(list(zip(pts, pts[1:]))):
            va, vb = a[idx - 1], b[idx - 1]
            e = f"if(lt(t,{tb:.2f}),{va:.3f}+({vb - va:.3f})*clip((t-{ta:.2f})/{max(tb - ta, .01):.2f},0,1),{e})"
        return e
    FX, FY = pw(1, fcx), pw(2, fcy)
    camf = (f"crop={cc[2]}:{cc[3]}:{cc[0]}:{cc[1]},hqdn3d=1:1:2:2,scale=w='2*trunc({W}*({Z})/2)':h='2*trunc({ch}*({Z})/2)':eval=frame:flags=bicubic,"
            f"crop={W}:{ch}:'clip({W}*({Z})*({FX})-{W / 2},0,{W}*({Z})-{W})':'clip({ch}*({Z})*({FY})-{ch * 0.46:.0f},0,{ch}*({Z})-{ch})',unsharp=5:5:0.9:5:5:0,setsar=1,fps=60")
    g = s.get('game') or {}
    gcx = g.get('cx', s.get('cx', 990)); gcy = g.get('cy', s.get('cy', 540)); gz = g.get('gz', s.get('gz', 1.0))
    gwid = min(1920, 1080 * W / 1280 / gz); ghei = gwid * gh / W
    if ghei > 1080: ghei = 1080; gwid = ghei * W / gh
    gx = even(max(0, min(1920 - gwid, gcx - gwid / 2))); gy = even(max(0, min(1080 - ghei, gcy - ghei / 2)))
    GZ = f"1+{g.get('push', s.get('push', 0.0))}*t/{max(dur, .1)}"
    for p in s.get('gp', []): GZ += f"+0.14*clip((t-{p - 0.05:.2f})/0.05,0,1)*clip(({p + 0.7:.2f}-t)/0.3,0,1)"
    gamf = (f"crop={even(gwid)}:{even(ghei)}:{gx}:{gy},scale=w='2*trunc({W}*({GZ})/2)':h='2*trunc({gh}*({GZ})/2)':eval=frame:flags=bicubic,crop={W}:{gh}:'{W}*({GZ}-1)/2':'{gh}*({GZ}-1)/2',unsharp=5:5:0.5:5:5:0,setsar=1,fps=60")
    words = [(x.rsplit('@', 1)[0].replace('_', ' '), float(x.rsplit('@', 1)[1])) for x in s.get('w', '').split()]
    mutes = [(a - s['t0'], b - s['t0']) for a, b in s.get('mute', [])] if not s.get('freeze') else []
    for k, (t, a) in enumerate(words):
        nx = words[k + 1][1] if k + 1 < len(words) else a + 0.5
        b = min(nx, a + 0.55); clean = re.sub(r"[^\w']", '', t)
        if PROF.match(clean):
            mutes.append((a - s['t0'] - 0.04, b - s['t0'])); continue
        caps.append([tpos + a - s['t0'], tpos + b - s['t0'], t, s.get('capy', ch)])
    af = ['aresample=48000', f"volume={s.get('vol', 1)}"] + [f"volume=enable='between(t,{max(0, a):.2f},{b:.2f})':volume=0" for a, b in mutes]
    if s.get('freeze'):
        run(['ffmpeg', '-y', '-v', 'error', '-ss', str(s['t0']), '-i', SRC(s['clip']), '-frames:v', '1', f'{OUT}/fz{i}.png'])
        inp = ['-loop', '1', '-framerate', '60', '-t', str(dur), '-i', f'{OUT}/fz{i}.png', '-f', 'lavfi', '-t', str(dur), '-i', 'anullsrc=r=48000:cl=stereo']
        amap = '1:a'; afx = None; gin = '[0:v]'
        gamf += ',eq=contrast=1.25:saturation=0.35:brightness=0.03'
    else:
        inp = ['-ss', str(s['t0']), '-t', str(dur), '-i', SRC(s['clip'])]; amap = '[a]'; gin = '[0:v]'
        if g.get('clip'): inp += ['-ss', str(g['t0']), '-t', str(dur), '-i', SRC(g['clip'])]; gin = '[1:v]'
        elif g.get('img'): inp += ['-loop', '1', '-framerate', '60', '-t', str(dur), '-i', g['img']]; gin = '[1:v]'
    if s.get('aud'):
        ai = inp.count('-i'); inp += ['-ss', str(s['aud']['t0']), '-t', str(dur), '-i', SRC(s['aud']['clip'])]
    if g.get('img'):
        gamf = f"scale={W * 2}:{gh * 2}:force_original_aspect_ratio=increase,crop={W * 2}:{gh * 2},scale=w='2*trunc({W}*({GZ})/2)':h='2*trunc({gh}*({GZ})/2)':eval=frame:flags=bicubic,crop={W}:{gh},setsar=1,fps=60"
    if gin == '[0:v]': fc = f"[0:v]split[q1][q2];[q1]{camf}[c];[q2]{gamf}[g];"
    else: fc = f"[0:v]{camf}[c];{gin}{gamf}[g];"
    fc += "[c][g]vstack,format=yuv420p[v]"
    if amap == '[a]': fc += f";[{ai if s.get('aud') else 0}:a]{','.join(af)}[a]"
    run(['ffmpeg', '-y', '-v', 'error'] + inp + ['-filter_complex', fc, '-map', '[v]', '-map', amap] + ENC + ['-t', str(dur), out])
    segs.append(out); layouts.append((tpos, tpos + dur, ch)); tpos += dur
TOT = tpos
open(f'{OUT}/l.txt', 'w').write(''.join(f"file '{x}'\n" for x in segs))
run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/l.txt', '-c', 'copy', f'{OUT}/cat.mp4'])

# ---------- text ----------
def ts(t): t = max(0, t); return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
def tw(txt, fs, sx): return ImageFont.truetype(KOM, 200).getlength(txt) / 200 * fs * sx
SX = 1.30
def fit(txt, fs, mx):
    w = tw(txt, fs, SX); return int(fs if w <= mx else fs * mx / w)
ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "", "[V4+ Styles]",
 "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
 "Style: T,Komika Title,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H70000000,-1,0,0,0,130,100,0,0,1,11,5,5,20,20,0,1",
 "Style: Cr,Luckiest Guy,32,&H40FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,3,0,7,20,20,0,1",
 "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
TE = cfg.get('title_end', 3.2)
GREEN = '&H2BFF5C&'; CY = '&HF0FF3C&'; WHT = '&HFFFFFF&'
def pop(sx=130): return r"{\fax-0.09\fscx%d\fscy62\t(0,90,\fscx%d\fscy110)\t(90,160,\fscx%d\fscy100)}" % (int(sx * .62), int(sx * 1.1), sx)
png_over = []
if ST in 'AB':
    lines = cfg['title']; base = cfg.get('title_fs', 82 if ST == 'A' else 104); mx = 900 if ST == 'A' else 985
    fss = [fit(re.sub(r'[*]', '', l), base, mx) for l in lines]
    y = CH + (4 if ST == 'A' else -fss[0] * 0.35) + cfg.get('title_dy', 0)
    for k, l in enumerate(lines):
        col = (WHT if k == 0 else CY) if ST == 'A' else WHT
        t = re.sub(r'\*([^*]+)\*', lambda m: r'{\1c%s}%s{\1c%s}' % (GREEN if ST == 'B' else CY, m.group(1), WHT), l)
        d = 60 * k
        ass.append(f"Dialogue: 3,{ts(0)},{ts(TE)},T,,0,0,0,,{{\\pos(540,{int(y)})\\fad(0,90)\\fs{fss[k]}\\1c{col}}}{pop()}{t}")
        if k + 1 < len(lines): y += (fss[k] + fss[k + 1]) / 2 * (0.86 if ST == 'A' else 0.98)
else:
    import emo
    p = f'{OUT}/ct.png'; emo.text_png(cfg['title'], p, fs=cfg.get('title_fs', 58), maxw=940)
    png_over.append((p, 0, cfg.get('title_end', TOT), CH + cfg.get('title_dy', 105)))
ass.append(f"Dialogue: 1,{ts(0)},{ts(TOT)},Cr,,0,0,0,,{{\\pos(20,20)}}{cfg.get('credit', 'twitch.tv/ricci')}")
# captions
mw, mc = (cfg.get('words', 1 if ST == 'C' else 3), cfg.get('chars', 16))
grp = []
for a, b, t, ch in caps:
    if grp and a - grp[-1][1] < 0.3 and len(grp[-1][2].split()) < mw and len(grp[-1][2]) + 1 + len(t) <= mc and grp[-1][2][-1] not in '.!?,' and grp[-1][3] == ch:
        grp[-1][1] = b; grp[-1][2] += ' ' + t
    else: grp.append([a, b, t, ch])
KEY = {w.lower() for w in cfg.get('key', [])}
for k, (a, b, t, ch) in enumerate(grp):
    nx = grp[k + 1][0] if k + 1 < len(grp) else b + 0.5
    e = nx if nx - b < 0.5 else b + 0.3
    if ST in 'AB' and a < TE - 0.25: continue
    if ST in 'AB' and a < TE: a = TE
    txt = t.upper().strip().rstrip('.,')
    fs = fit(txt, 86 if ST != 'C' else 112, 980)
    yy = (ch + 6) if ST != 'C' else ch + cfg.get('cap_dy', 400)
    col = CY if re.sub(r"[^a-z0-9']", '', txt.lower()) in KEY else WHT
    ass.append(f"Dialogue: 2,{ts(a)},{ts(e)},T,,0,0,0,,{{\\pos(540,{yy})\\fs{fs}\\1c{col}}}{pop()}{txt}")
for tg in cfg.get('tags', []):
    ass.append(f"Dialogue: 4,{ts(tg['t0'])},{ts(tg['t1'])},T,,0,0,0,,{{\\pos({tg.get('x', 540)},{tg.get('y', CH + 420)})\\fs{tg.get('fs', 72)}\\frz{tg.get('r', 4)}\\1c{CY if tg.get('cy') else WHT}}}{pop()}{tg['text']}")
open(f'{OUT}/t.ass', 'w').write('\n'.join(ass))

# ---------- final pass ----------
inputs = ['-i', f'{OUT}/cat.mp4']; n = 1; fc = []; last = '[0:v]'; aud = ['[0:a]']
IN = cfg.get('intro', 0.10)
pz = f"(1+{IN}*pow(clip(1-t/0.22,0,1),2)" + ''.join(f"+0.10*clip((t-{p - 0.05:.2f})/0.05,0,1)*clip(({p + 0.6:.2f}-t)/0.3,0,1)" for p in cfg.get('punch', [])) + ")"
fc.append(f"{last}scale=w='2*trunc(540*{pz})':h='2*trunc(960*{pz})':eval=frame:flags=bicubic,crop=1080:1920:'540*({pz}-1)':'1920*({pz}-1)*0.3',setsar=1,{cfg.get('grade', 'eq=contrast=1.08:saturation=1.18:gamma=0.98,colorbalance=rm=0.04:bm=-0.04:rh=0.02:bh=-0.03')}[b0]"); last = '[b0]'
for j, t in enumerate(cfg.get('flash', [])):
    fc.append(f"color=white:s=1080x1920:r=60:d=0.3,format=rgba,fade=out:st=0:d=0.28:alpha=1,colorchannelmixer=aa=0.85,setpts=PTS+{t}/TB[fl{j}];{last}[fl{j}]overlay=0:0:eof_action=pass[f{j}]"); last = f'[f{j}]'
for j, ins in enumerate(cfg.get('inserts', [])):
    pch = fx.popup_frames(ins['img'], f'{OUT}/p{j}', ins['t1'] - ins['t0'], max_w=ins.get('w', 800), rot=ins.get('rot', -2.0))
    inputs += ['-framerate', '60', '-i', f'{OUT}/p{j}/%04d.png']
    fc.append(f"[{n}:v]setpts=PTS-STARTPTS+{ins['t0']}/TB[i{j}];{last}[i{j}]overlay=0:{int(ins['yc'] - pch / 2)}:eof_action=pass[j{j}]"); last = f'[j{j}]'; n += 1
    cfg.setdefault('sfx', []).append(dict(name='pop', t=ins['t0'], vol=0.35))
for j, (p, a, b, y) in enumerate(png_over):
    inputs += ['-loop', '1', '-t', f'{TOT:.2f}', '-i', p]
    fc.append(f"{last}[{n}:v]overlay=(W-w)/2:{y}:enable='between(t,{a},{b})':shortest=0[c{j}]"); last = f'[c{j}]'; n += 1
for k, sx in enumerate(cfg.get('sfx', [])):
    inputs += ['-i', f"/home/claude/sp/sfx/{sx['name']}.wav"]; ms = max(0, int(sx['t'] * 1000))
    fc.append(f"[{n}:a]aresample=48000,volume={sx.get('vol', .35)},adelay={ms}|{ms}[x{k}]"); aud.append(f'[x{k}]'); n += 1
inputs += ['-i', '/home/claude/sp/sfx/swish_in.wav']; fc.append(f"[{n}:a]aresample=48000,volume=0.8[sw]"); aud.append('[sw]'); n += 1
def lufs(a):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats'] + a + ['-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r); return float(m[-1]) if m else -20.0
if cfg.get('music'):
    M = '/home/claude/clips/music/' + cfg['music'] + '.wav'; ss = str(cfg.get('music_ss', 0))
    v = lufs(['-i', f'{OUT}/cat.mp4', '-vn']); m = lufs(['-stream_loop', '-1', '-ss', ss, '-t', f'{TOT:.2f}', '-i', M])
    G = 10 ** ((v - cfg.get('music_under', 7) - m) / 20)
    inputs += ['-stream_loop', '-1', '-ss', ss, '-i', M]
    fc.append(f"[{n}:a]aresample=48000,atrim=0:{TOT:.2f},volume={G:.3f},afade=t=in:d=0.2,afade=t=out:st={max(0, TOT - .5):.2f}:d=0.5[mu]"); aud.append('[mu]'); n += 1
fc.append(f"{last}ass={OUT}/t.ass:fontsdir=/home/claude/sp/fonts,format=yuv420p[v]")
fc.append(f"{''.join(aud)}amix={len(aud)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=7[a]")
fin = f'{ROOT}/out/{NAME}.mp4'
run(['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
     '-pix_fmt', 'yuv420p', '-r', '60', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-t', f'{TOT:.2f}', fin + '.tmp.mp4'])
os.rename(fin + '.tmp.mp4', fin); import shutil; shutil.rmtree(OUT)
print(NAME, round(TOT, 2), 'caps', len(grp))
