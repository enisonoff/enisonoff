"""Smart-glasses reel: light pass over her captioned edit. Paper cutaways (encryption-video look), Anton + Dosis,
evidence cards from her screenshots, words around her head. Her own inserts (5.3-6.9, 21.4-22.9, 33.2-34.3,
47.3-49.9, 91.8-95.4) stay untouched."""
import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '_head.py')).read())
# Dec 1 notes: Dosis 800 read as inky -> clean Inter Tight for small lines, Instrument Serif italic for the red emphasis line
# (the louismorgner combo), Anton only for big words and numbers, no stroke on anything
_DOSIS = lambda n: ImageFont.truetype(f'{FD}/inter-tight/package/files/inter-tight-latin-600-normal.woff', int(n * 0.92))
MONO = lambda n: ImageFont.truetype(f'{FD}/inter-tight/package/files/inter-tight-latin-700-normal.woff', int(n * 1.4))
ITAL = lambda n: ImageFont.truetype(f'{FD}/inter-tight/package/files/inter-tight-latin-700-normal.woff', n)   # serif italic felt too fancy
def put(im, t, t0, s_, font, col, x, y, track=0):
    if 'anton' in (getattr(font, 'path', '') or ''):
        import re as _re
        s_ = _re.sub(r"[A-Za-z][A-Za-z\-]*", lambda m: m.group(0) if m.group(0).upper() in KEEP else m.group(0).lower(), s_)
    while font.getlength(s_) > W - M - x and font.size > 20: font = font.font_variant(size=font.size - 2)   # never past the right margin
    return _put0(im, t, t0, s_, font, col, x, y, track)
KEEP |= {'DEF', 'CON', 'NYT', 'LED', 'NY', '3D'}
GREY = (150, 146, 140)
# bullet-journal dot grid on every background (her favourite from the Jensen Venn video: 36 px pitch, 4 px dots)
def _dots(base, col):
    d = ImageDraw.Draw(base)
    for y in range(20, H, 36):
        for x in range(20, W, 36): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=col)
    return base
_PAPER_D = None; _DARK_D = None
def paper():
    global _PAPER_D
    if _PAPER_D is None: _PAPER_D = _dots(_L.paper(), (214, 211, 204, 255))
    return _PAPER_D.copy()
def darkbg():
    global _DARK_D
    if _DARK_D is None: _DARK_D = _dots(Image.new('RGBA', (W, H), (18, 18, 20, 255)), (44, 44, 48, 255))
    return _DARK_D.copy()
INS = V + '/ins/'

def placeholder(im, t, t0, x, y, w, h, label):
    k = ease(t, t0, 0.16)
    if k <= 0: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); dy = int(30 * (1 - k))
    d.rounded_rectangle([x, y + dy, x + w, y + h + dy], 30, fill=(40, 40, 44, 255))
    cx, cy = x + w / 2, y + h / 2 + dy; d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=(250, 247, 240, 230))
    d.polygon([(cx - 22, cy - 36), (cx - 22, cy + 36), (cx + 40, cy)], fill=(40, 40, 44, 255))
    f = _DOSIS(50)
    for i, l in enumerate(label.split('\n')): d.text((cx - f.getlength(l) / 2, cy + 110 + i * 50), l, font=f, fill=(250, 247, 240, 255))
    im.alpha_composite(lay)

def stamp(im, t, t0, text, cx, cy, rot=-8, size=64):
    k = ease(t, t0, 0.12)
    if k <= 0: return
    f = _ANTON(size); w = int(f.getlength(text) + 50); st = Image.new('RGBA', (w, size + 50), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([4, 4, w - 4, size + 46], 10, outline=RED + (255,), width=7); sd.text((25, 12), text, font=f, fill=RED + (255,))
    st = st.rotate(rot, resample=Image.BICUBIC, expand=True); s_ = 1.4 - 0.4 * k; st = st.resize((int(st.width * s_), int(st.height * s_)))
    im.alpha_composite(st, (int(cx - st.width / 2), int(cy - st.height / 2)))

# ---------------- scenes (seconds in her edit) ----------------
def s_wired(t, g):
    im = paper(); put(im, t, 3.75, 'WIRED · NOV 29', MONO(32), RED, M, 300)
    card(im, t, 3.80, INS + 'wired_guide.jpg', (0, 0, 1206, 661), W / 2, 720, 940, -0.8)
    return im

DARK = (18, 18, 20)
def s_defcon(t, g):
    """just the reddit screenshot on a dark background so it blends (her note)"""
    im = darkbg()
    placeholder(im, t, 7.0, 90, 330, 900, 1000, "reddit DEF CON screenshot\n(placeholder)")
    return im

def s_timeline(t, g):
    """travelling timeline: 2013 -> 2026, the camera slides along the line"""
    im = paper(); d = ImageDraw.Draw(im); y = 760
    pan = -760 * min(max((t - 28.9) / 0.45, 0), 1) ** 0.6 * (1 if t < 29.35 else 1)
    pan = -760 * (1 - (1 - min(max((t - 28.9) / 0.45, 0), 1)) ** 3)
    x13, x26 = 260 + pan, 1020 + pan
    d.line([(0, y), (W, y)], fill=INK + (255,), width=4)
    for x, yr, col in ((x13, '2013', INK), (x26, '2026', RED)):
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=col + (255,))
        _put0(im, t, 23.0, yr, _ANTON(170), col, int(x - 120), y - 300)   # slides in from off screen: no fit
    if t < 29.1: put(im, t, 23.0, 'google glass', _DOSIS(80), INK, int(x13 - 120), y + 50)
    if t < 29.1: put(im, t, 28.2, 'a camera on your face', ITAL(60), RED, int(x13 - 120), y + 140)
    PILE = [(29.6, 'kylie jenner', 330, 640, -7), (31.4, 'jennie', 730, 720, 6), (32.6, 'kendall jenner', 530, 1040, -3)]
    if t >= 29.4:      # show, don't tell: celebrity photos in the glasses pile up
        for t0, who, cx, cy, rot in PILE:
            k = ease(t, t0, 0.14)
            if k <= 0: continue
            c = Image.new('RGBA', (400, 500), (255, 255, 255, 255)); cd = ImageDraw.Draw(c); cd.rectangle([18, 18, 382, 410], fill=(70, 70, 76, 255))
            f = _DOSIS(44); cd.text((200 - f.getlength(who) / 2, 425), who, font=f, fill=INK + (255,)); f2 = _DOSIS(34); cd.text((200 - f2.getlength('photo') / 2, 190), 'photo', font=f2, fill=(200, 200, 200, 255))
            c = c.rotate(rot, resample=Image.BICUBIC, expand=True); s_ = 1.25 - 0.25 * k; c = c.resize((int(c.width * s_), int(c.height * s_)))
            sh = Image.new('RGBA', (c.width + 60, c.height + 60), (0, 0, 0, 0)); sh.paste(Image.new('RGBA', c.size, (0, 0, 0, 90)), (30, 42), c.getchannel('A')); sh = sh.filter(ImageFilter.GaussianBlur(14))
            im.alpha_composite(sh, (int(cx - c.width / 2 - 30), int(cy - c.height / 2 - 30))); im.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
    return im

def glasses_art(d, cx, cy, s, led_r, k_circle, t, im):
    """line-art frames: two lenses, bridge, temples; camera on the left hinge, LED on the right"""
    lw = int(9 * s); a = 255
    for sx in (-1, 1):
        x0 = cx + sx * 40 * s; x1 = cx + sx * 330 * s
        d.rounded_rectangle([min(x0, x1), cy - 120 * s, max(x0, x1), cy + 120 * s], int(70 * s), outline=INK + (a,), width=lw)
    d.arc([cx - 50 * s, cy - 70 * s, cx + 50 * s, cy + 10 * s], 200, 340, fill=INK + (a,), width=lw)
    for sx in (-1, 1): d.line([(cx + sx * 330 * s, cy - 90 * s), (cx + sx * 410 * s, cy - 110 * s)], fill=INK + (a,), width=lw)
    camx, ledx, hy = cx - 300 * s, cx + 300 * s, cy - 80 * s
    d.ellipse([camx - 28 * s, hy - 28 * s, camx + 28 * s, hy + 28 * s], fill=INK + (a,)); d.ellipse([camx - 11 * s, hy - 11 * s, camx + 11 * s, hy + 11 * s], fill=(90, 110, 130, a))
    if led_r > 0.5: d.ellipse([ledx - led_r, hy - led_r, ledx + led_r, hy + led_r], fill=(255, 250, 235, 255), outline=(240, 200, 90, 255), width=2)
    if k_circle > 0: d.arc([ledx - 75, hy - 75, ledx + 75, hy + 75], -90, -90 + 360 * k_circle, fill=RED + (255,), width=7)
    return camx, ledx, hy

def s_light(t, g):
    im = darkbg()
    placeholder(im, t, 43.75, 90, 330, 900, 900, "Meta ad clip\n(placeholder)")
    k = ease(t, 46.1, 0.35) if t < 50 else 1
    if k > 0: ImageDraw.Draw(im).arc([760, 520, 920, 680], -90, -90 + 360 * k, fill=RED + (255,), width=9)
    if 46.1 <= t < 50: put(im, t, 46.1, 'the only warning', ITAL(80), RED, M, 1260)
    if t >= 59.2: put(im, t, 60.3, 'not enough warning.', _ANTON(120), RED, M, 1260)
    return im
def s_light_old(t, g):
    im = paper(); d = ImageDraw.Draw(im)
    shrink = 1.0 if t < 59.2 else max(0.12, 1 - (t - 59.2) / 1.4)
    camx, ledx, hy = glasses_art(d, W / 2, 760, 1.15, 13 * shrink, ease(t, 46.1, 0.35) if t < 50 else 1, t, im)
    note(im, t, 44.0, 'camera', camx, hy, M, 520)
    if t >= 46.1: put(im, t, 46.1, 'the only warning', ITAL(64), RED, int(ledx - 420), 520)
    if t >= 59.2: put(im, t, 60.3, 'not enough warning.', _ANTON(110), RED, M, 1020)
    return im

def s_courts(t, g):
    im = paper(); put(im, t, 66.55, 'NEW YORK STATE COURTS', MONO(32), RED, M, 300)
    card(im, t, 66.6, INS + 'ny_courts.jpg', (0, 40, 1206, 470), W / 2, 600, 920, -0.6)
    if t >= 71.9: put(im, t, 71.9, 'hand them over at the door', _DOSIS(77), INK, M, 900)
    if t >= 73.3: put(im, t, 73.6, 'like 3D glasses.', ITAL(80), RED, M, 990)
    return im

ROWS = [(79.8, 'courts', 'new york', None), (80.2, 'pools', 'brisbane · 21 of them', None),
        (86.4, 'schools', '', None), (90.0, 'exams', 'south korea', None)]
def s_list(t, g):
    im = paper(); put(im, t, 79.7, 'banned in', _ANTON(150), INK, M, 260)
    for i, (t0, what, where, flag) in enumerate(ROWS):
        y = 520 + i * 190
        put(im, t, t0, what, _ANTON(110), INK, M, y); put(im, t, t0 + 0.1, where, _DOSIS(57), MID, M + 10, y + 128)
        if flag and t >= t0: put(im, t, t0, flag, MONO(30), GREY, W - M - 170, y + 20)
        else: stamp(im, t, t0 + 0.25, 'banned', W - M - 150, y + 70, -8, 54)
    return im

def s_nyt(t, g):
    im = paper(); put(im, t, 99.25, 'THE NEW YORK TIMES', MONO(32), RED, M, 300)
    card(im, t, 99.3, INS + 'nyt_facial.jpg', (0, 0, 1206, 666), W / 2, 700, 940, -0.6)
    if t >= 103.6:
        put(im, t, 103.6, 'meta says:', _DOSIS(65), INK, M, 1060); put(im, t, 103.7, '"nothing like that has launched"', ITAL(76), RED, M, 1140)
    return im

def s_lawsuit(t, g):
    im = paper(); put(im, t, 110.2, '2021', _ANTON(150), INK, M, 300)
    put(im, t, 110.4, 'facebook shuts off face recognition', _DOSIS(67), INK, M, 500)
    if t >= 114.0:
        k = 1 - (1 - min(max((t - 114.1) / 0.9, 0), 1)) ** 3; v = int(round(650 * k))
        put(im, t, 114.1, f'${v}M', _ANTON(300), RED, M, 640)
    if t >= 116.7: put(im, t, 116.7, 'for scanning faces without permission', ITAL(60), INK, M, 1020)
    return im

def camera_icon(d, cx, cy, s):
    if s <= 0.02: return
    w, h = 300 * s, 200 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(30 * s) + 1, fill=INK + (255,))
    d.rectangle([cx - w * 0.2, cy - h / 2 - 34 * s, cx + w * 0.12, cy - h / 2], fill=INK + (255,))
    d.ellipse([cx - 64 * s, cy - 64 * s, cx + 64 * s, cy + 64 * s], fill=PAPER + (255,)); d.ellipse([cx - 40 * s, cy - 40 * s, cx + 40 * s, cy + 40 * s], fill=INK + (255,))

def s_shrink(t, g):
    im = paper(); d = ImageDraw.Draw(im)
    s_ = max(0.0, 1 - max(t - 145.8, 0) / 2.2) ** 1.4
    camera_icon(d, W / 2, 700, 1.6 * s_)
    if s_ <= 0.02: d.ellipse([W / 2 - 5, 695, W / 2 + 5, 705], fill=INK + (255,))
    if t >= 146.9: put(im, t, 147.5, "you won't see them", ITAL(70), INK, M, 960)
    if t >= 149.9: put(im, t, 149.9, "who's recording?", _ANTON(130), RED, M, 1060)
    return im

SC = [(3.70, 5.33, s_wired), (6.90, 11.63, s_defcon), (23.00, 33.20, s_timeline), (43.70, 47.30, s_light), (55.50, 61.40, s_light),
      (66.50, 74.90, s_courts), (79.60, 91.80, s_list), (98.20, 106.10, s_nyt), (108.70, 117.80, s_lawsuit), (145.20, 151.40, s_shrink)]
HEADS = [  # (start, end, t_small, small, t_big, big, red_big)
    (1.40, 3.70, 3.20, 'meta smart glasses', 1.65, 'banned', True),
    (37.00, 40.00, 37.10, 'teamed up with kylie jenner', 39.45, 'millions', False),
    (61.40, 64.00, 61.50, 'how do you know if I\'m a', 62.05, 'creep', True),
    (120.90, 123.40, 120.95, 'they also help people with', 122.25, 'vision loss', False),
]
BELOW = {61.40: (62.85, 'or just farsighted?')}
CAP_BAND = (120, 1240, 960, 1330)
PUSH = [(61.40, 64.00, 1.15)]

def head_items(a, b, ts, small, tb, big, red):
    ht = r.head_top(a, b); top = 330; bottom = ht + 70; f = _ANTON(320)
    while (f.getlength(big) > 900 or (f.getbbox(big)[3] - f.getbbox(big)[1]) > bottom - top) and f.size > 100: f = _ANTON(f.size - 4)
    bb = f.getbbox(big); y = bottom - bb[3]; x = (W - f.getlength(big)) / 2; sf = _DOSIS(67)
    back = [r.Item(tb, big, f, RED if red else (250, 247, 240), y)]
    def fitx(txt, x0):
        ff = sf
        while ff.getlength(txt) > W - 2 * M: ff = ff.font_variant(size=ff.size - 2)
        return ff, min(max(x0, M), W - M - ff.getlength(txt))
    f1, x1 = fitx(small, x + 6); front = [r.Item(ts, small, f1, (250, 247, 240), y + bb[1] - f1.size - 6, x1, shadow=True)]
    if a in BELOW:
        f2, x2 = fitx(BELOW[a][1], x + f.getlength(big) - sf.getlength(BELOW[a][1])); front.append(r.Item(BELOW[a][0], BELOW[a][1], f2, (250, 247, 240), y + bb[3] + 10, x2, shadow=True))
    return back, front
HEAD_IT = None

def pushed(img, t):
    for a, b, z in PUSH:
        if a <= t < b:
            w, h = W / z, H / z; x0 = (W - w) / 2; y0 = (H - h) * 0.40
            cx0, cy0, cx1, cy1 = CAP_BAND
            y0 = min(max(y0, cy1 + 30 - h), cy0 - 20); x0 = min(max(x0, cx1 + 20 - w), cx0 - 20)
            y0 = min(max(y0, 0), H - h); x0 = min(max(x0, 0), W - w)
            return img.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BICUBIC), (x0, y0, z)
    return img, None

def compose(frame_, fi, t):
    g, pz = pushed(frame_.convert('RGBA'), t)
    for a, b, fn in SC:
        if a <= t < b:
            im = fn(t, g); low = paper(); low.alpha_composite(im.crop((0, 0, W, H - 110)), (0, 110)); im = low
            if fn in (s_defcon, s_light): low = darkbg(); low.alpha_composite(fn(t, g).crop((0, 0, W, H - 110)), (0, 110)); im = low; _L.INK = (250, 247, 240)
            ink_caption(im, t, 1560); _L.INK = INK; return whip(im, t, a, b)
    global HEAD_IT
    if HEAD_IT is None: HEAD_IT = [(h[0], h[1]) + head_items(*h) for h in HEADS]
    for a, b, back, front in HEAD_IT:
        if a <= t < b:
            m = r.cutout(r.load_mask(fi)); her = frame_.convert('RGBA'); her.putalpha(m)
            base = frame_.convert('RGBA')
            for it in back: it.draw(base, t)
            base.alpha_composite(her)
            for it in front: it.draw(base, t)
            return pushed(base, t)[0]
    return g

def src(t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', V + '/raw.mp4', '-frames:v', '1', '-vf', 'scale=1080:1920:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return Image.frombuffer('RGB', (W, H), raw)

if __name__ == '__main__' and sys.argv[1:2] == ['sb']:
    T_ = [(3.4, '0:01 banned'), (4.9, '0:04 WIRED flash'), (10.9, '0:07 DEF CON (placeholder)'), (27.9, '0:23 2013'), (33.0, '0:29 2026'),
          (39.8, '0:37 millions'), (46.9, '0:44 the light'), (60.9, '0:56 not enough'), (63.4, '1:01 creep'), (74.5, '1:06 NY courts'),
          (91.3, '1:20 banned in'), (104.6, '1:39 NYT'), (117.4, '1:50 $650M'), (123.0, '2:01 vision loss'), (147.2, '2:25 shrinking'), (151.0, '2:30 who\'s recording')]
    if sys.argv[2:3]: T_ = [x for x in T_ if x[1].split(' ', 1)[1] in sys.argv[2].split(',')]
    tiles = [(compose(src(t), round(t * 30), t), n) for t, n in T_]
    cols, tw, th, pad, lab = 8, 220, 391, 6, 24
    sh = Image.new('RGB', (cols * (tw + pad) + pad, 2 * (th + lab + pad) + pad), (24, 24, 24)); d = ImageDraw.Draw(sh)
    for i, (im, n) in enumerate(tiles):
        x = pad + (i % cols) * (tw + pad); y = pad + (i // cols) * (th + lab + pad)
        sh.paste(im.convert('RGB').resize((tw, th), Image.LANCZOS), (x, y)); d.text((x, y + th + 4), n, font=r.SUB(14), fill=(255, 232, 0))
    sh.save(V + '/sb6.png')
    for t, n in T_: pass
    print('ok')
