#!/usr/bin/env python3
"""Build a Dxstroy-style Spoit short. Usage: spoit.py config.json"""
import json, sys, subprocess, os, re

cfg = json.load(open(sys.argv[1]))
name = cfg['name']
sys.path.insert(0, '/home/claude/sp4')
from walign import align_seg
ROOT = cfg.get('root', '/home/claude/sp4')
SRC = ROOT + '/src/%s.mp4'
OUT = f'{ROOT}/out/{name}'
os.makedirs(OUT, exist_ok=True)
PROF = re.compile(r"^(fuck\w*|shit\w*|ass|bitch\w*|damn|retard\w*|gimp)$", re.I)
KEY = set(w.lower() for w in cfg.get('key', []))
FONT = '/home/claude/sp/fonts'

def run(a):
    subprocess.run(a, check=True)

CAM_H = cfg.get('cam_h', 545)
TFS = cfg.get('title_fs', 84)
V2 = cfg.get('v2', False)
GPAD = cfg.get('gpad')
GAME_H = 1920 - CAM_H

segs = []
tpos = 0.0
caps = []
plan = []
OFF = 0.0
EXPW = []
PUNW = []
if cfg.get('teaser'):
    tz = cfg['teaser']
    plan.append(dict(clip=tz['clip'], t0=tz['t0'], t1=tz['t1'], cx=tz.get('cx', 940), cam=tz.get('cam', cfg.get('cam')), **({'text': tz['text']} if tz.get('text') else {})))
    m0 = cfg['segments'][0]
    rw0 = tz.get('rw0', m0['t0']); rw1 = tz['t1']
    plan.append(dict(clip=tz['clip'], t0=rw0, t1=rw1, cx=tz.get('cx', 940), rewind=True, cam=tz.get('cam', cfg.get('cam'))))
    OFF = (tz['t1'] - tz['t0']) + 0.45
plan += cfg['segments']
for i, s in enumerate(plan):
    clip, t0, t1 = s['clip'], s['t0'], s['t1']
    if s.get('cam') is None: s.pop('cam', None)
    cam = s.get('cam', cfg.get('cam', [0, 262, 478, 241]))
    cx = s.get("cx", 940)
    gw = round(1080 / GAME_H * 1080 / 2) * 2  # source width for game crop (~848)
    gx = max(0, min(1920 - gw, int(cx - gw / 2)))
    o = 0.0
    words = []
    for tt in ([s['text']] if isinstance(s.get('text'), str) else s.get('text', [])):
        pass
    if s.get('words'):
        words = [{'text': a, 'start': b, 'end': c} for a, b, c in s['words']]
    elif s.get('text'):
        rec = json.load(open(f'{ROOT}/r{clip}.json'))
        ta, tb = s.get('talk', [t0, t1])
        import falign
        fa = falign.chunk_align(SRC % clip, ta, tb, s['text'])
        words = [{'text': a, 'start': b, 'end': c} for a, b, c in fa] if fa else align_seg(s['text'], rec, SRC % clip, ta, tb)
        print('align', clip, ta, 'forced' if fa else 'fallback', file=sys.stderr)
    mutes = []
    for w in words:
        clean = re.sub(r"[^\w']", '', w['text'])
        lt = w['start'] - o - t0
        if PROF.match(clean) or clean.lower() in [x.lower() for x in s.get('mute', [])]:
            mutes.append((max(0, lt - 0.03), w['end'] - o - t0 + 0.03))
            continue
        if clean.lower() in [x.lower() for x in cfg.get('hide', [])]:
            continue
        tx = cfg.get('replace', {}).get(clean, w['text'])
        caps.append((tpos + lt, tpos + (w['end'] - o - t0), tx))
    af = ['aresample=48000']
    for a, b in mutes:
        af.append(f"volume=enable='between(t,{a:.2f},{b:.2f})':volume=0")
    for a, b in s.get('mute_ranges', []):
        af.append(f"volume=enable='between(t,{a - t0:.2f},{b - t0:.2f})':volume=0")
    g = s.get('game')
    gin = []
    if g:
        gin = ['-ss', str(g['t0']), '-t', str(t1 - t0), '-i', SRC % g['clip']]
        gcx = g.get('cx', 940)
        gx = max(0, min(1920 - gw, int(gcx - gw / 2)))
        fc = (f"[0:v]crop={cam[2]}:{cam[3]}:{cam[0]}:{cam[1]},hqdn3d=1:1:2:2,scale=1080:{CAM_H}:flags=lanczos,unsharp=5:5:1.1:5:5:0,fps=60[c];"
              f"[1:v]crop={gw}:1080:{gx}:0,scale=1080:{GAME_H}:flags=lanczos,unsharp=5:5:0.55:5:5:0,fps=60[g];[c][g]vstack,setsar=1,format=yuv420p[v];"
              f"[0:a]{','.join(af)}[aa]")
    else:
        fc = (f"[0:v]split[a][b];[a]crop={cam[2]}:{cam[3]}:{cam[0]}:{cam[1]},hqdn3d=1:1:2:2,scale=1080:{CAM_H}:flags=lanczos,unsharp=5:5:1.1:5:5:0[c];"
              + ((lambda G: f"[b]crop={G[2]}:{G[3]}:{G[0]}:{G[1]},")(s.get('gcrop', cfg.get('gcrop'))) if s.get('gcrop', cfg.get('gcrop')) else f"[b]crop={gw}:1080:{gx}:0,") + (f"scale=1080:-2:flags=lanczos,unsharp=5:5:0.4:5:5:0,pad=1080:{GAME_H}:0:{GPAD[1]}:color={GPAD[0]}[g];" if GPAD else f"scale=1080:{GAME_H}:flags=lanczos,unsharp=5:5:0.55:5:5:0[g];") + f"[c][g]vstack,setsar=1,fps=60,format=yuv420p[v];"
              f"[0:a]{','.join(af)}[aa]")
    # --- reaction cam (reference B/F): face punch-in, then cam panel expands, hard cuts ---
    REACT = cfg.get('react', [])
    dur = t1 - t0
    wins = []
    for r in REACT:
        rt = r['t'] if isinstance(r, dict) else r
        pd = (r.get('punch', 0.45) if isinstance(r, dict) else 0.45)
        ed = (r.get('expand', 1.3) if isinstance(r, dict) else 1.3)
        a0, a1, a2 = rt - tpos, rt - tpos + pd, rt - tpos + pd + ed
        if a2 > 0 and a0 < dur:
            wins.append((max(0, a0), max(0, a1), min(dur, a2)))
    if wins and not g and not s.get('rewind'):
        FZ = cfg.get('face', [0.5, 0.42]); Z = cfg.get('react_zoom', 1.45); H2 = cfg.get('react_h', 1010)
        cxw, cyw = cam[2] / Z, cam[3] / Z
        pxx = max(cam[0], min(cam[0] + cam[2] - cxw, cam[0] + cam[2] * FZ[0] - cxw / 2))
        pyy = max(cam[1], min(cam[1] + cam[3] - cyw, cam[1] + cam[3] * FZ[1] - cyw / 2))
        ew = min(cam[2], int(cam[3] * 1080 / H2)) // 2 * 2
        ex = max(cam[0], min(cam[0] + cam[2] - ew, int(cam[0] + cam[2] * FZ[0] - ew / 2)))
        gh2 = int(gw * (1920 - H2) / 1080) // 2 * 2
        pe = '+'.join(f"between(t,{a:.3f},{b:.3f})" for a, b, _ in wins)
        ee = '+'.join(f"between(t,{b:.3f},{c:.3f})" for _, b, c in wins)
        fc = fc.replace("[0:v]split[a][b];", "[0:v]split=4[a][b][rp][re];").replace("[c][g]vstack,setsar=1,fps=60,format=yuv420p[v];", "[c][g]vstack,setsar=1,fps=60[n0];")
        fc = fc.replace(f"[0:a]{','.join(af)}[aa]", "") + (
            f"[rp]crop={int(cxw)//2*2}:{int(cyw)//2*2}:{int(pxx)}:{int(pyy)},scale=1080:{CAM_H}:flags=lanczos,unsharp=5:5:0.9:5:5:0,fps=60,setsar=1[cp];"
            f"[re]split[rc][rg];[rc]crop={ew}:{cam[3]}:{ex}:{cam[1]},scale=1080:{H2}:flags=lanczos,unsharp=5:5:0.9:5:5:0[ce];"
            f"[rg]crop={gw}:{gh2}:{gx}:{(1080 - gh2) // 2},scale=1080:{1920 - H2}:flags=lanczos,unsharp=5:5:0.5:5:5:0[ge];[ce][ge]vstack,setsar=1,fps=60[ev];"
            f"[n0][cp]overlay=0:0:enable='{pe}'[n1];[n1][ev]overlay=0:0:enable='{ee}',format=yuv420p[v];"
            f"[0:a]{','.join(af)}[aa]")
        for a, b, c in wins:
            EXPW.append((tpos + b, tpos + c)); PUNW.append((tpos + a, tpos + b))
    seg = f'{OUT}/seg{i}.mp4'
    if s.get('rewind'):
        K = max(2, int(round((t1 - t0) * 60 / 27)))
        fcr = (f"[0:v]split[a][b];[a]crop={cam[2]}:{cam[3]}:{cam[0]}:{cam[1]},scale=1080:{CAM_H}[c];"
               f"[b]crop={gw}:1080:{gx}:0,scale=1080:{GAME_H}[g];[c][g]vstack,fps=60,select='not(mod(n\\,{K}))',reverse,setpts=N/60/TB,"
               f"eq=saturation=0.5:contrast=1.1,fade=in:st=0:d=0.1:color=white,setsar=1,format=yuv420p,trim=duration=0.45[v]")
        run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', SRC % clip,
             '-f', 'lavfi', '-t', '0.45', '-i', 'anullsrc=channel_layout=stereo:sample_rate=48000',
             '-filter_complex', fcr, '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-crf', '13', '-preset', 'medium',
             '-r', '60', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', '0.45', seg + '.tmp.mp4'])
        os.rename(seg + '.tmp.mp4', seg); segs.append(seg); tpos += 0.45
        continue
    run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', SRC % clip] + gin + [
         '-filter_complex', fc, '-map', '[v]', '-map', '[aa]', '-c:v', 'libx264', '-crf', '13', '-preset', 'medium',
         '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', seg + '.tmp.mp4'])
    os.rename(seg + '.tmp.mp4', seg)
    segs.append(seg)
    tpos += t1 - t0
total = tpos

with open(f'{OUT}/list.txt', 'w') as f:
    for s in segs:
        f.write(f"file '{s}'\n")
run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-c', 'copy', f'{OUT}/cat.mp4'])

def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       ("Style: Cap,Komika Title,%d,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,128,100,0,0,1,%d,4,5,40,40,0,1" % (cfg.get("cap_fs", 94), cfg.get("cap_bord", 11)) if V2 else "Style: Cap,Luckiest Guy,82,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,1,0,0,100,100,1,0,1,9,4,5,40,40,0,1"),
       ("Style: T1,Komika Title,%d,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,135,100,0,0,1,12,5,5,30,30,0,1" % TFS if V2 else "Style: T1,Luckiest Guy,74,&H00F7BE5B,&H00FFFFFF,&H00000000,&H90000000,0,1,0,0,100,100,1,0,1,8,5,5,30,30,0,1"),
       ("Style: T2,Komika Title,%d,&H00FFFC64,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,135,100,0,0,1,12,5,5,30,30,0,1" % TFS if V2 else "Style: T2,Luckiest Guy,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,1,0,0,100,100,1,0,1,8,5,5,30,30,0,1"),
       "Style: T3,Luckiest Guy,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,1,0,0,100,100,1,0,1,5,3,5,30,30,0,1",
       ("Style: Tag,Komika Title,%d,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,120,100,0,0,1,9,4,5,30,30,0,1" % int(cfg.get("cap_fs", 94) * 0.82)),
       "Style: Cr,Luckiest Guy,34,&H30FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,4,0,7,24,24,0,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
tend = cfg.get('title_end', 5.0)
for _i, _l in enumerate(ass):
    if cfg.get('title_box') and (_l.startswith('Style: T1,') or _l.startswith('Style: T2,')):
        ass[_i] = _l.split(',')[0] + ',Poppins,%d,&H00000000,&H00FFFFFF,&H00FFFFFF,&H00FFFFFF,-1,0,0,0,100,100,0,0,3,16,0,5,30,30,0,1' % cfg.get('box_fs', 60)
for _i, _l in enumerate(ass):
    if _l.startswith('Style: T1,') and cfg.get('t1c'): ass[_i] = _l.replace('&H00FFFFFF,&H00FFFFFF', cfg['t1c'] + ',&H00FFFFFF', 1)
    if _l.startswith('Style: T2,') and cfg.get('t2c'): ass[_i] = _l.replace('&H00FFFC64,&H00FFFFFF', cfg['t2c'] + ',&H00FFFFFF', 1)
for tg in cfg.get('tags', []): tg['t0'] += OFF; tg['t1'] += OFF
for sx in cfg.get('sfx', []): sx['t'] += OFF
import header as _hd
_hp = f"{OUT}/header.png"; _hd.make(cfg['title'][0], cfg['title'][1], _hp, tuple(cfg.get('accent', [232, 36, 52])))
if cfg.get('card_header'): cfg.setdefault('inserts', []).insert(0, {'img': _hp, 't0': 0.0, 't1': tend, 'yc': 0, 'w': 900, '_hdr': True})
for ins in cfg.get('inserts', []):
    if not ins.get('_hdr'): ins['t0'] += OFF; ins['t1'] += OFF
from PIL import Image as _I
for ins in cfg.get('inserts', []):
    _im = _I.open(ins['img']); _h = _im.height * ins.get('w', 880) / _im.width
    yc = ins.get('yc', 1250)
    yc = yc if ins.get('free') else max(CAM_H + 40 + _h / 2, min(1920 - 250 - _h / 2, yc))
    ins['_yc'] = yc; ins['_top'] = yc - _h / 2; ins['_bot'] = yc + _h / 2
if OFF: cfg.setdefault('sfx', []).append({'name': 'rewind', 't': OFF - 0.47, 'vol': 0.5})
ty = cfg.get('title_y', CAM_H - 4)
l1, l2 = cfg['title']
SX = 1.35 if V2 else 1.0
B = TFS if V2 else 74
def _fit(t, n=(19 if V2 else 22)):
    k = min(B, int(B * n / max(n, len(t))))
    return (r"{\fs%d}" % k) if k < B else ''
f1, f2 = _fit(l1), _fit(l2)
def _x(v): return int(round(v * SX))
pop = r"{\fax-0.09\fscx%d\fscy60\t(0,140,\fscx%d\fscy106)\t(140,220,\fscx%d\fscy100)}" % (_x(60), _x(106), _x(100))
pop2 = r"{\fax-0.09\fscx%d\fscy40\alpha&HFF&\t(110,111,\alpha&H00&)\t(110,260,\fscx%d\fscy108)\t(260,340,\fscx%d\fscy100)}" % (_x(40), _x(108), _x(100))
if cfg.get('title_box'):
    pop = r"{\fad(60,0)}"
    pop2 = r"{\alpha&HFF&\t(100,101,\alpha&H00&)}"
    f1 = f2 = ''
band = r"{\an7\pos(0," + str(ty - 70) + r")\1c&H000000&\1a&H70&\bord0\shad0\blur12\p1}m 0 0 l 1080 0 l 1080 210 l 0 210{\p0}"
pass
TE = tend if V2 else total
ass.append(f"Dialogue: 2,{ts(0)},{ts(TE)},T1,,0,0,0,,{{\\pos(540,{ty})}}{pop}{f1}{l1}")
ass.append(f"Dialogue: 2,{ts(0)},{ts(TE)},T2,,0,0,0,,{{\\pos(540,{ty + (cfg.get('title_gap', 62) if V2 else 70)})}}{pop2}{f2}{l2}")
if cfg.get('sub'): ass.append(f"Dialogue: 2,{ts(0)},{ts(TE)},T3,,0,0,0,,{{\\pos(540,{ty + 122})}}{pop2}{cfg['sub']}")
ass.append(f"Dialogue: 1,{ts(0)},{ts(total)},Cr,,0,0,0,,{{\\pos(22,{CAM_H - 52})}}{cfg.get('credit', 'twitch.tv/itsSpoit')}")
cy = cfg.get('cap_y', ty + 35 if V2 else 1010)
if cfg.get('phrase'):
    # 2-3 word phrases like the reference clips
    _g=[]; _mx=cfg.get('phrase_chars',15); _mw=cfg.get('phrase',3)
    for a,b,t in caps:
        t2=t.strip()
        if _g and a-_g[-1][1]<0.32 and len(_g[-1][2])+1+len(t2)<=_mx and len(_g[-1][2].split())<_mw and _g[-1][2][-1] not in '.!?,':
            _g[-1]=(_g[-1][0],b,_g[-1][2]+' '+t2)
        else: _g.append((a,b,t2))
    caps[:]=_g
for k, (a, b, t) in enumerate(caps):
    nxt = caps[k + 1][0] if k + 1 < len(caps) else b + 0.4
    end = min(max(b, a + 0.25), nxt) if nxt - b < 0.7 else b + 0.25
    txt = t.upper().replace('-', '').strip().rstrip('.,;:')
    if not txt:
        continue
    if V2 and a < tend - 0.05 and not cfg.get('caps_always'):
        continue
    _ck = re.sub(r"[^a-z0-9']", '', txt.lower())
    col = (r"{\1c&H%s&}" % cfg.get('key_col', 'FFFC64')) if (_ck in KEY) else ''
    p = r"{\fax-0.09\fscx%d\fscy75\t(0,90,\fscx%d\fscy112)\t(90,150,\fscx%d\fscy100)}" % (_x(75), _x(112), _x(100))
    yy = cy
    for ins in cfg.get('inserts', []):
        if a < ins['t1'] + OFF * 0 and end > ins['t0']:
            top, bot = ins['_top'], ins['_bot']
            if top - 60 < yy < bot + 60:
                yy = top - 75 if top - 75 > ty + 200 else bot + 75
    if any(e0 - 0.02 <= a < e1 for e0, e1 in EXPW): yy = cfg.get('react_h', 1010) + 75
    ass.append(f"Dialogue: 0,{ts(a)},{ts(end)},Cap,,0,0,0,,{{\\pos(540,{yy})}}{p}{col}{txt}")
for tg in cfg.get('tags', []):
    tp = r"{\fscx40\fscy40\t(0,120,\fscx108\fscy108)\t(120,200,\fscx100\fscy100)}"
    ass.append(f"Dialogue: 3,{ts(tg['t0'])},{ts(tg['t1'])},Tag,,0,0,0,,{{\\pos(540,{tg.get('y', cfg.get('tag_y', ty + 230))})}}{tp}{tg['text']}")
open(f'{OUT}/subs.ass', 'w').write('\n'.join(ass))

# animated popups
import fx
inputs = ['-i', f'{OUT}/cat.mp4']
fc = []
last = '[0:v]'
aud = ['[0:a]']
ins_list = cfg.get('inserts', [])
if True:
    fx.whoosh(f'{OUT}/whoosh.wav')
n_in = 1
for j, ins in enumerate(ins_list):
    d = ins['t1'] - ins['t0']
    CH = fx.popup_frames(ins['img'], f'{OUT}/pop{j}', d, max_w=ins.get('w', 880))
    inputs += ['-framerate', '60', '-i', f'{OUT}/pop{j}/%04d.png']
    vi = n_in; n_in += 1
    yc = ins['_yc']
    fc.append(f"[{vi}:v]setpts=PTS-STARTPTS+{ins['t0']}/TB[p{j}]")
    fc.append(f"{last}[p{j}]overlay=0:{int(yc - CH / 2)}:eof_action=pass[o{j}]")
    last = f'[o{j}]'
    inputs += ['-i', f'{OUT}/whoosh.wav']
    ai = n_in; n_in += 1
    ms = int(ins['t0'] * 1000)
    fc.append(f"[{ai}:a]adelay={ms}|{ms}[w{j}]")
    aud.append(f'[w{j}]')
for k, sx in enumerate(cfg.get('sfx', [])):
    if sx.get('word'):
        _cw = lambda z: re.sub(r"[^a-z0-9]", "", z.lower())
        _hit = [c for c in caps if _cw(c[2]) == _cw(sx['word']) and max(3.5, sx.get('tmin', 0)) <= c[0] <= sx.get('tmax', 999)]
        if _hit: sx['t'] = round(_hit[-1][0] if sx.get('last', True) else _hit[0][0], 2)
        print('sfx', sx['name'], sx['word'], sx['t'], 'hit' if _hit else 'miss', file=sys.stderr)
    inputs += ['-i', f"/home/claude/sp/sfx/{sx['name']}.wav"]
    ai = n_in; n_in += 1
    ms = int(sx['t'] * 1000)
    fc.append(f"[{ai}:a]volume={sx.get('vol', 0.35)},adelay={ms}|{ms}[x{k}]")
    aud.append(f'[x{k}]')
GRADE = cfg.get('grade', 'eq=contrast=1.07:saturation=1.28:gamma=0.97,unsharp=5:5:0.25:5:5:0' if V2 else '')
if cfg.get('swish', V2):
    inputs += ['-i', '/home/claude/sp/sfx/swish_in.wav']; ai = n_in; n_in += 1
    fc.append(f"[{ai}:a]volume={cfg.get('swish_vol', 0.9)}[sw]"); aud.append('[sw]')
def _lufs(args):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats'] + args + ['-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)
    return float(m[-1]) if m else -20.0
if cfg.get('music'):
    v_I = _lufs(['-i', f'{OUT}/cat.mp4', '-vn'])
    m_I = _lufs(['-stream_loop', '-1', '-ss', str(cfg.get('music_ss', 0)), '-t', f'{total:.2f}', '-i', cfg['music']])
    MG = 10 ** (((v_I - cfg.get('music_under', 18)) - m_I) / 20)
    print('music level voice', v_I, 'music', m_I, 'gain', round(MG, 2), file=sys.stderr)
    inputs += ['-stream_loop', '-1', '-ss', str(cfg.get('music_ss', 0)), '-i', cfg['music']]; ai = n_in; n_in += 1
    fc.append(f"[{ai}:a]atrim=0:{total:.2f},volume={MG:.3f},afade=t=in:d=0.3,afade=t=out:st={max(0,total-0.8):.2f}:d=0.8[mu]"); aud.append('[mu]')
import numpy as _np
def _peaks(path, n=2, t_from=3.6, t_to=None):
    raw = subprocess.run(['ffmpeg','-v','error','-i',path,'-vn','-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    x = _np.frombuffer(raw, _np.int16).astype(float)
    B = 800; m = len(x)//B
    if m < 10: return []
    r = _np.sqrt((x[:m*B].reshape(m,B)**2).mean(1)) + 1
    db = 20*_np.log10(r); med = _np.median(db)
    t_to = t_to or (m/10 - 0.8)
    out = []
    for i in _np.argsort(db)[::-1]:
        t = i/10
        if t < t_from or t > t_to or db[i] < med + 9: continue
        if all(abs(t-o) > 3.0 for o in out): out.append(round(t,1))
        if len(out) >= n: break
    return sorted(out)
PUNCH = cfg.get('punch')
if PUNCH is None and V2 and cfg.get('auto_punch'): PUNCH = _peaks(f'{OUT}/cat.mp4', cfg.get('punch_n', 2), tend + 0.2, total - 0.8)
print('punch', PUNCH, file=sys.stderr)
if PUNCH:
    A = cfg.get('punch_amt', 0.13)
    terms = '+'.join(f"clip((t-{p-0.06:.2f})/0.06,0,1)*clip(({p+0.75:.2f}-t)/0.3,0,1)" for p in PUNCH)
    Z = f"(1+{A}*({terms}))"
    PY = cfg.get('punch_y', 0.16)
    fc.append(f"{last}scale=w='2*trunc(540*{Z})':h='2*trunc(960*{Z})':eval=frame:flags=bicubic,crop=1080:1920:(iw-1080)/2:(ih-1920)*{PY},setsar=1[pz]")
    last = '[pz]'
fc.append(f"{last}{GRADE + ',' if GRADE else ''}ass={OUT}/subs.ass:fontsdir={FONT}[v]")
if len(aud) > 1:
    fc.append(f"{''.join(aud)}amix={len(aud)}:normalize=0:duration=first,loudnorm=I={cfg.get('lufs',-14)}:TP=-1.5:LRA={cfg.get('lra',7)}[a]")
else:
    fc.append(f"[0:a]loudnorm=I={cfg.get('lufs',-14)}:TP=-1.5:LRA={cfg.get('lra',7)}[a]")
mid = f'{OUT}/mid.mp4'
run(['ffmpeg', '-y', '-loglevel', 'error'] + inputs + ['-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
     '-c:v', 'libx264', '-crf', str(cfg.get('crf', 13)), '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
     '-t', f'{total:.2f}', mid])
final = f'{ROOT}/out/{name}.mp4'
(fx.swoosh(mid, final + '.tmp.mp4', crf=str(cfg.get('crf2', 14))) if cfg.get('snap', True) else os.replace(mid, final + '.tmp.mp4'))
os.rename(final + '.tmp.mp4', final)
print(final, round(total, 2), 'captions', len(caps))
