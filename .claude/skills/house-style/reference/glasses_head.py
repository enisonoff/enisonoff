import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from evlib import *          # paper(), put(), mixed(), notebook(), write(), ease(), fonts, colors, W, H, M, r
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

import evlib as _L
_ANTON = lambda n: ImageFont.truetype(f'{FD}/anton/package/files/anton-latin-400-normal.woff', n)
_DOSIS = lambda n: ImageFont.truetype(f'{FD}/dosis/package/files/dosis-latin-600-normal.woff', n)
SERIF = lambda n: _ANTON(int(n * 0.92)); ITAL = lambda n: _ANTON(int(n * 0.92))   # headline words -> Anton (red parts stay red)
MONO = lambda n: _DOSIS(int(n * 1.35)); SANS = lambda n, w=400: _DOSIS(int(n * 1.15))
KEEP = {'AI', 'RSA', 'ML-KEM', 'NIST', 'ET', 'ANT', 'PM'}
_put0 = _L.put
def put(im, t, t0, s_, font, col, x, y, track=0):
    p = getattr(font, 'path', '') or ''
    if 'anton' in p or 'dosis' in p:      # lowercase, but keep acronyms readable
        import re as _re
        s_ = _re.sub(r"[A-Za-z][A-Za-z\-]*", lambda m: m.group(0) if m.group(0).upper() in KEEP else m.group(0).lower(), s_)
    return _put0(im, t, t0, s_, font, col, x, y, track)
_L.put = put
def mixed(im, t, t0, parts, size, y, x=M):
    size = int(size * 1.15)
    while sum(SERIF(size).getlength(p) for p, _ in parts) > W - x - M: size -= 2
    xx = x
    for p, red in parts:
        f = SERIF(size); put(im, t, t0, p, f, RED if red else INK, xx, y); import re as _re; xx += f.getlength(_re.sub(r'[A-Za-z][A-Za-z\\-]*', lambda m: m.group(0) if m.group(0).upper() in KEEP else m.group(0).lower(), p))

INTER = lambda n, w=800: ImageFont.truetype(f'{FD}/inter/package/files/inter-latin-{w}-normal.woff', n)

def title_over(im, lines, y=1150):
    """burned-in zauey title: white Inter 800 lowercase, 2 lines, soft shadow, inside the margins, no animation"""
    size = 78; f = INTER(size)
    while max(f.getlength(l) for l in lines) > W - 2 * M: size -= 2; f = INTER(size)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, l in enumerate(lines): d.text(((W - f.getlength(l)) / 2 + 2, y + i * size * 1.12 + 5), l, font=f, fill=(0, 0, 0, 170))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(7))); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines): d.text(((W - f.getlength(l)) / 2, y + i * size * 1.12), l, font=f, fill=(255, 255, 255, 255))

def chip(im, t, t0, label, value, x=M, y=250, col=RED):
    """small ticker chip on the wall above her head"""
    k = ease(t, t0)
    if k <= 0: return
    f1, f2 = MONO(30), SANS(52, 600); w = max(f1.getlength(label), f2.getlength(value)) + 56
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); a = int(255 * k); yy = y + 16 * (1 - k)
    d.rounded_rectangle([x, yy, x + w, yy + 132], 16, fill=(250, 248, 243, int(240 * k))); d.text((x + 28, yy + 18), label, font=f1, fill=MID + (a,)); d.text((x + 28, yy + 56), value, font=f2, fill=col + (a,))
    sh = lay.filter(ImageFilter.GaussianBlur(10)); sh.putalpha(sh.getchannel('A').point(lambda v: v // 3)); im.alpha_composite(sh, (0, 8)); im.alpha_composite(lay)

def card(im, t, t0, path, box, cx, cy, w, rot=0.0):
    """screenshot card (cropped to box), drops in with a soft shadow"""
    k = ease(t, t0, 0.16)
    if k <= 0: return
    sc = Image.open(path).convert('RGBA').crop(box); h = int(sc.height * w / sc.width); sc = sc.resize((w, h), Image.LANCZOS)
    m = Image.new('L', sc.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=255); sc.putalpha(m)
    if rot: sc = sc.rotate(rot, resample=Image.BICUBIC, expand=True)
    sh = Image.new('RGBA', (sc.width + 80, sc.height + 80), (0, 0, 0, 0)); sh.paste(Image.new('RGBA', sc.size, (0, 0, 0, 110)), (40, 54), sc.getchannel('A')); sh = sh.filter(ImageFilter.GaussianBlur(18))
    dy = int(30 * (1 - k)); im.alpha_composite(sh, (int(cx - sc.width / 2 - 40), int(cy - sc.height / 2 - 40 + dy))); im.alpha_composite(sc, (int(cx - sc.width / 2), int(cy - sc.height / 2 + dy)))
    return (cx - sc.width / 2, cy - sc.height / 2 + dy, w, h)

def highlight(im, t, t0, rect, col=RED):
    """marker underline sweep under a region of a card"""
    k = ease(t, t0, 0.35)
    if k <= 0: return
    x0, y0, x1, y1 = rect; lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rectangle([x0, y1 - 10, x0 + (x1 - x0) * k, y1], fill=col + (230,)); im.alpha_composite(lay)

