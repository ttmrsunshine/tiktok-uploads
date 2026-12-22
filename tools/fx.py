#!/usr/bin/env python3
"""Effects: animated pop-up frames, swoosh intro, whoosh sfx."""
import os, sys, math, subprocess, glob
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

FPS = 60


def ease_out_back(x, s=1.9):
    x -= 1
    return x * x * ((s + 1) * x + s) + 1


def popup_frames(card_png, out_dir, dur, canvas_w=1080, max_w=900, rot=-3.0):
    """Render RGBA frames (canvas_w wide) of a card popping in, holding, popping out."""
    os.makedirs(out_dir, exist_ok=True)
    for f in glob.glob(out_dir + '/*.png'):
        os.remove(f)
    card = Image.open(card_png).convert('RGBA')
    w = max_w
    h = int(card.height * w / card.width)
    card = card.resize((w, h), Image.LANCZOS)
    # shadow
    pad = 60
    base = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    sh = Image.new('L', base.size, 0)
    sh.paste(card.split()[3], (pad, pad + 18))
    sh = sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * 0.65))
    base.paste(Image.new('RGBA', base.size, (0, 0, 0, 255)), (0, 0), sh)
    base.alpha_composite(card, (pad, pad))
    n = int(round(dur * FPS))
    tin, tout = int(0.32 * FPS), int(0.22 * FPS)
    CH = base.height + 160
    for i in range(n):
        if i < tin:
            x = i / tin
            s = 0.25 + 0.75 * ease_out_back(x)
            a = min(1, x * 2.2)
            r = rot - 10 * (1 - x) ** 2
            dy = 90 * (1 - x) ** 2
        elif i >= n - tout:
            x = (i - (n - tout)) / tout
            s = 1 - 0.25 * x * x
            a = 1 - x
            r = rot + 4 * x
            dy = 60 * x * x
        else:
            # gentle float while holding
            k = (i - tin) / FPS
            s = 1 + 0.012 * math.sin(k * 3.0)
            a = 1
            r = rot + 0.6 * math.sin(k * 2.2)
            dy = 0
        im = base.resize((max(1, int(base.width * s)), max(1, int(base.height * s))), Image.LANCZOS)
        im = im.rotate(r, resample=Image.BICUBIC, expand=True)
        if a < 1:
            al = im.split()[3].point(lambda v: int(v * a))
            im.putalpha(al)
        fr = Image.new('RGBA', (canvas_w, CH), (0, 0, 0, 0))
        fr.alpha_composite(im, ((canvas_w - im.width) // 2, max(0, (CH - im.height) // 2 + int(dy))) if im.height <= CH else ((canvas_w - im.width) // 2, 0))
        fr.save(f'{out_dir}/{i:04d}.png', compress_level=1)
    return CH


def swoosh(inp, out, crf='17', n=16, s0=0.10):
    """Snap-in intro: tiny frame on black grows to full screen in ~0.27s, cubic ease + motion blur."""
    tmp = out + '_sw'
    os.makedirs(tmp, exist_ok=True)
    for f in glob.glob(tmp + '/*.png'):
        os.remove(f)
    head = n / FPS
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', inp, '-frames:v', str(n), '-vf', f'fps={FPS}', tmp + '/s%04d.png'], check=True)
    frames = sorted(glob.glob(tmp + '/s*.png'))[:n]
    W, H = 1080, 1920

    def ease(x):  # cubic in-out
        return 4 * x * x * x if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2

    def st(i):
        x = i / (n - 1)
        e = ease(x)
        return s0 + (1 - s0) * e, (1 - e) * 140

    def place(src, s, dy):
        fw, fh = max(2, int(W * s)), max(2, int(H * s))
        im = src.resize((fw, fh), Image.BILINEAR)
        layer = Image.new('RGB', (W, H), (0, 0, 0))
        m = Image.new('L', (fw, fh), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, fw - 1, fh - 1], max(1, int(60 * (1 - s))), fill=255)
        layer.paste(im, ((W - fw) // 2, (H - fh) // 2 + int(dy)), m)
        return np.asarray(layer, dtype=np.float32)

    prev = st(0)
    for i, f in enumerate(frames):
        src = Image.open(f).convert('RGB')
        s, dy = st(i)
        if i == n - 1:
            acc = np.asarray(src, dtype=np.float32)
        else:
            ps, pdy = prev if i else (s, dy)
            K = 10
            acc = np.zeros((H, W, 3), np.float32)
            for k in range(K):
                t = (k + 1) / K
                acc += place(src, ps + (s - ps) * t, pdy + (dy - pdy) * t)
            acc /= K
        prev = (s, dy)
        Image.fromarray(acc.clip(0, 255).astype(np.uint8)).save(f'{tmp}/o{i:04d}.png', compress_level=1)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', tmp + '/o%04d.png', '-i', inp,
                    '-filter_complex',
                    f'[0:v]format=yuv420p,settb=AVTB,setpts=N/{FPS}/TB[h];[1:v]fps={FPS},trim=start_frame={n},setpts=PTS-STARTPTS,format=yuv420p,settb=AVTB[t];[h][t]concat=n=2:v=1:a=0,setsar=1[v]',
                    '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-crf', crf, '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
                    '-c:a', 'copy', '-shortest', out], check=True)


def whoosh(out, dur=0.45):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', f'anoisesrc=d={dur}:c=pink:a=0.6',
                    '-af', f"highpass=f=300,lowpass=f=5000,afade=t=in:d={dur*0.55},afade=t=out:st={dur*0.55}:d={dur*0.45},volume=0.22",
                    '-ar', '48000', '-ac', '2', out], check=True)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'swoosh':
        swoosh(sys.argv[2], sys.argv[3])
    elif cmd == 'whoosh':
        whoosh(sys.argv[2])
