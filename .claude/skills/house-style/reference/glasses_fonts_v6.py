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
def _load_clip(path):
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.split(','))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True).stdout; n = w * h * 4
    return [Image.frombuffer('RGBA', (w, h), raw[i:i + n]) for i in range(0, len(raw) - n + 1, n)]
ULX = (592, 1017, 18, 263); ULY = (972, 1001)   # 'no exception for recording glasses' / 'with prescription lenses' in clip pixels
REDDIT = _load_clip(V + '/reddit/clip.mp4')
def s_defcon(t, g):
    """just the reddit screenshot on a dark background so it blends (her note)"""
    im = darkbg()
    k = ease(t, 6.95, 0.16)
    if k > 0:   # r/Defcon post, last play-through only (no replay/end screen): source 4.0-8.8 s of her recording
        fr = REDDIT[min(int((t - 6.90) * 30), len(REDDIT) - 1)]
        m = Image.new('L', fr.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, fr.width - 1, fr.height - 1], 28, fill=255); fr = fr.copy(); fr.putalpha(m)
        im.alpha_composite(fr, ((W - fr.width) // 2, 300 + int(30 * (1 - k))))
        ku = ease(t, 8.8, 0.45)      # underline the post's own words on "even for people who need to see"
        if ku > 0:
            x0, y0 = (W - fr.width) // 2, 300 + int(30 * (1 - k)); dd = ImageDraw.Draw(im)
            for (a_, b_, yy, kk) in ((ULX[0], ULX[1], ULY[0], min(ku * 1.6, 1)), (ULX[2], ULX[3], ULY[1], max(0, ku * 1.6 - 0.6))):
                if kk > 0: dd.rectangle([x0 + a_, y0 + yy, x0 + a_ + (b_ - a_) * kk, y0 + yy + 6], fill=RED + (255,))
    return im

_GGI = None
def _GG():
    global _GGI
    if _GGI is None:
        g = Image.open(INS + 'google_glass.png').convert('RGB'); w = 760; _GGI = g.resize((w, int(g.height * w / g.width)), Image.LANCZOS)
    return _GGI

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
    kg = ease(t, 23.65, 0.16)
    if t < 29.1 and kg > 0:     # her product shot of Google Glass, right under the label, multiplied into the paper
        gg = _GG(); px, py = int(x13 - 120), y + 150 + int(24 * (1 - kg))
        a_ = np.asarray(gg).astype(np.float32) / 255; base = np.asarray(im.crop((px, py, px + gg.width, py + gg.height)).convert('RGB')).astype(np.float32) / 255
        im.alpha_composite(Image.fromarray((np.clip(base * a_, 0, 1) * 255).astype(np.uint8)).convert('RGBA'), (px, py))
    PILE = [(29.6, 'pile/3.webp', 330, 650, -7), (31.4, 'pile/1.jpg', 740, 700, 6), (32.6, 'pile/2.jpg', 520, 1060, -3)]
    if t >= 29.4:      # show, don't tell: celebrity photos in the glasses pile up (no name labels, her note)
        for t0, fn, cx, cy, rot in PILE:
            k = ease(t, t0, 0.14)
            if k <= 0: continue
            c = polaroid(INS + fn)
            c = c.rotate(rot, resample=Image.BICUBIC, expand=True); s_ = 1.25 - 0.25 * k; c = c.resize((int(c.width * s_), int(c.height * s_)))
            sh = Image.new('RGBA', (c.width + 60, c.height + 60), (0, 0, 0, 0)); sh.paste(Image.new('RGBA', c.size, (0, 0, 0, 90)), (30, 42), c.getchannel('A')); sh = sh.filter(ImageFilter.GaussianBlur(14))
            im.alpha_composite(sh, (int(cx - c.width / 2 - 30), int(cy - c.height / 2 - 30))); im.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
    return im

_POL = {}
def polaroid(path, w=420, h=520):
    """white-bordered print, photo cropped to fill (faces sit in the upper third)"""
    if path not in _POL:
        ph = Image.open(path).convert('RGB'); iw, ih = w - 36, h - 36; sc = max(iw / ph.width, ih / ph.height)
        ph = ph.resize((int(ph.width * sc) + 1, int(ph.height * sc) + 1), Image.LANCZOS); x0 = (ph.width - iw) // 2; y0 = int((ph.height - ih) * 0.25)
        c = Image.new('RGBA', (w, h), (255, 255, 255, 255)); c.paste(ph.crop((x0, y0, x0 + iw, y0 + ih)), (18, 18)); _POL[path] = c
    return _POL[path]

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

_LED = None
def s_light(t, g):
    """her photo of the glasses: the white LED by the left hinge (459x668 source, LED at 163,213)"""
    global _LED
    im = darkbg()
    if _LED is None: _LED = Image.open(INS + 'pile/1.jpg').convert('RGBA')
    ez = lambda t0, d: 1 - (1 - min(max((t - t0) / d, 0), 1)) ** 3
    if t < 52: z = 1.0 + 1.6 * ez(47.95, 0.7)        # 'this small light, right near the lens': zoom onto the LED (replaces her cropped insert)
    else: z = 1.0 + 0.9 * ez(59.2, 1.6)              # push toward the light on 'not enough warning'
    sc = 900 / _LED.width * z; ph = _LED.resize((int(_LED.width * sc), int(_LED.height * sc)), Image.LANCZOS)
    lx, ly = 163 * sc, 213 * sc; bx, by = 90 + 163 * 900 / 459, 330 + 213 * 900 / 459   # LED stays put on screen
    px, py = bx - lx, by - ly; box = Image.new('RGBA', (900, 940), (0, 0, 0, 0)); box.paste(ph, (int(px - 90), int(py - 330)))
    m = Image.new('L', box.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 899, 939], 28, fill=255); box.putalpha(Image.fromarray(np.minimum(np.asarray(box.getchannel('A')), np.asarray(m))))
    kin = ease(t, 43.75, 0.16) if t < 50 else 1
    if kin > 0: im.alpha_composite(box, (90, 330 + int(30 * (1 - kin))))
    k = ease(t, 46.1, 0.35) if t < 50 else 1
    if k > 0: ImageDraw.Draw(im).arc([bx - 70, by - 70, bx + 70, by + 70], -90, -90 + 360 * k, fill=RED + (255,), width=9)
    if 46.1 <= t < 50: put(im, t, 46.1, 'the only warning', ITAL(80), RED, M, 1300)
    if t >= 59.2: put(im, t, 60.3, 'not enough warning.', _ANTON(120), RED, M, 1290)
    return im
def s_light_old(t, g):
    im = paper(); d = ImageDraw.Draw(im)
    shrink = 1.0 if t < 59.2 else max(0.12, 1 - (t - 59.2) / 1.4)
    camx, ledx, hy = glasses_art(d, W / 2, 760, 1.15, 13 * shrink, ease(t, 46.1, 0.35) if t < 50 else 1, t, im)
    note(im, t, 44.0, 'camera', camx, hy, M, 520)
    if t >= 46.1: put(im, t, 46.1, 'the only warning', ITAL(64), RED, int(ledx - 420), 520)
    if t >= 59.2: put(im, t, 60.3, 'not enough warning.', _ANTON(110), RED, M, 1020)
    return im

_G3 = None
def glasses3d():
    """cardboard red/cyan 3D glasses, drawn at 2x: tinted see-through lenses, gloss, fold creases, arms, shadow"""
    global _G3
    if _G3 is not None: return _G3
    S = 2; w, h = 600 * S, 300 * S; g = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for sx in (-1, 1):   # arms, folded back behind the frame
        x0 = w / 2 + sx * 270 * S; d.polygon([(x0, 95 * S), (x0 + sx * 40 * S, 40 * S), (x0 + sx * 52 * S, 52 * S), (x0 + sx * 8 * S, 128 * S)], fill=(228, 226, 220, 255))
        d.line([(x0 + sx * 4 * S, 110 * S), (x0 + sx * 46 * S, 46 * S)], fill=(190, 186, 178, 255), width=2 * S)
    fr = Image.new('L', (w, h), 0); fd = ImageDraw.Draw(fr); fd.rounded_rectangle([30 * S, 70 * S, w - 30 * S, 240 * S], 40 * S, fill=255)
    fd.polygon([(w / 2 - 40 * S, 240 * S), (w / 2, 175 * S), (w / 2 + 40 * S, 240 * S)], fill=0); fd.ellipse([w / 2 - 22 * S, 165 * S, w / 2 + 22 * S, 205 * S], fill=0)
    holes = [(70 * S, 100 * S, 280 * S, 215 * S), (w - 280 * S, 100 * S, w - 70 * S, 215 * S)]
    for hb in holes: fd.rounded_rectangle(hb, 26 * S, fill=0)
    card_ = Image.new('RGBA', (w, h), (0, 0, 0, 0)); grad = np.linspace(255, 236, h)[:, None].repeat(w, 1)
    card_ = Image.fromarray(np.dstack([grad, grad, grad - 4, np.asarray(fr)]).astype(np.uint8), 'RGBA')
    sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); sh.putalpha(fr.point(lambda v: v * 70 // 255)); sh = sh.filter(ImageFilter.GaussianBlur(14 * S))
    g.alpha_composite(sh, (0, 16 * S))
    lens = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ld = ImageDraw.Draw(lens)
    ld.rounded_rectangle(holes[0], 26 * S, fill=(214, 36, 48, 150)); ld.rounded_rectangle(holes[1], 26 * S, fill=(28, 168, 226, 150))
    gl = Image.new('L', (w, h), 0); ImageDraw.Draw(gl).polygon([(110 * S, 215 * S), (190 * S, 100 * S), (230 * S, 100 * S), (150 * S, 215 * S)], fill=60)
    gl2 = gl.transform(gl.size, Image.AFFINE, (1, 0, -(w - 350 * S), 0, 1, 0)); gl = Image.fromarray(np.maximum(np.asarray(gl), np.asarray(gl2)))
    hm = Image.new('L', (w, h), 0); [ImageDraw.Draw(hm).rounded_rectangle(hb, 26 * S, fill=255) for hb in holes]
    gloss = Image.new('RGBA', (w, h), (255, 255, 255, 0)); gloss.putalpha(Image.fromarray(np.minimum(np.asarray(gl), np.asarray(hm))))
    g.alpha_composite(lens); g.alpha_composite(gloss); g.alpha_composite(card_)
    ed = ImageDraw.Draw(g); ed.rounded_rectangle([30 * S, 70 * S, w - 30 * S, 240 * S], 40 * S, outline=(176, 172, 164, 255), width=2 * S)
    for hb in holes: ed.rounded_rectangle(hb, 26 * S, outline=(150, 146, 138, 255), width=3 * S)
    for x in (40 * S, w - 40 * S): ed.line([(x, 92 * S), (x, 220 * S)], fill=(214, 210, 202, 255), width=2 * S)   # fold creases at the hinges
    _G3 = g.resize((w // S, h // S), Image.LANCZOS); return _G3

KY = None
def s_kylie(t, g):
    """Meta's 'Introducing Kylie Jenner x Meta Glasses' video (her screen recording): robe shot, then the 'by Kylie' billboard"""
    global KY
    if KY is None: KY = _load_clip(V + '/kylie/clip.mp4')
    im = darkbg(); put(im, t, 37.05, 'META GLASSES × KYLIE JENNER', MONO(32), RED, M, 520)
    k = ease(t, 37.1, 0.16)
    if k > 0:
        fr = KY[min(int((t - 37.0) * 30), len(KY) - 1)].copy()
        m = Image.new('L', fr.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, fr.width - 1, fr.height - 1], 28, fill=255); fr.putalpha(m)
        im.alpha_composite(fr, (20, 600 + int(30 * (1 - k))))
    if t >= 39.4: put(im, t, 39.45, 'sold millions', _ANTON(130), (250, 247, 240), M, 1210)
    return im

def glasses_wipe(page, g, t, t0=73.50, dur=0.85):
    """the 3D glasses sweep across on '3D glasses', wiping the page away and revealing her behind them"""
    u = min(max((t - t0) / dur, 0), 1); e = u * u * (3 - 2 * u)
    gl = glasses3d(); sc = 1.9; gl = gl.resize((int(gl.width * sc), int(gl.height * sc)), Image.LANCZOS)
    gl = gl.rotate(14 - 22 * e, resample=Image.BICUBIC, expand=True)
    gx = -gl.width / 2 + (W + gl.width) * e; gy = 900 + 120 * math.sin(math.pi * e)
    seam = int(gx)                                     # left of the glasses' centre: her footage; right: the page
    out = g.copy().convert('RGBA')
    if seam < W: out.alpha_composite(page.crop((max(seam, 0), 0, W, H)), (max(seam, 0), 0))
    sh = Image.new('RGBA', (gl.width + 80, gl.height + 80), (0, 0, 0, 0)); sh.paste(Image.new('RGBA', gl.size, (0, 0, 0, 110)), (40, 70), gl.getchannel('A')); sh = sh.filter(ImageFilter.GaussianBlur(20))
    out.alpha_composite(sh, (int(gx - gl.width / 2 - 40), int(gy - gl.height / 2 - 40)), ) if gx - gl.width / 2 - 40 >= 0 else out.paste(sh, (int(gx - gl.width / 2 - 40), int(gy - gl.height / 2 - 40)), sh)
    out.paste(gl, (int(gx - gl.width / 2), int(gy - gl.height / 2)), gl)
    return out

_SIGN = None
def no_glasses_sign(d=300):
    """drawn no-glasses sign: white disc, black square-framed glasses, red ring and slash (drawn at 3x)"""
    global _SIGN
    if _SIGN is not None: return _SIGN
    S = 3; D = d * S; im = Image.new('RGBA', (D, D), (0, 0, 0, 0)); g = ImageDraw.Draw(im); c = D / 2
    g.ellipse([0, 0, D - 1, D - 1], fill=(250, 250, 248, 255))
    lw = int(D * 0.055); ly0, ly1 = c - D * 0.15, c + D * 0.09
    for sx in (-1, 1):   # lenses
        x0 = c + sx * D * 0.035; x1 = c + sx * D * 0.30
        g.rounded_rectangle([min(x0, x1), ly0, max(x0, x1), ly1], int(D * 0.05), outline=(20, 20, 22, 255), width=lw)
    g.line([(c - D * 0.035, ly0 + D * 0.04), (c + D * 0.035, ly0 + D * 0.04)], fill=(20, 20, 22, 255), width=lw)
    g.line([(c - D * 0.30, ly0 + D * 0.02), (c - D * 0.40, ly0 - D * 0.02)], fill=(20, 20, 22, 255), width=lw)
    g.line([(c + D * 0.30, ly0 + D * 0.02), (c + D * 0.40, ly0 - D * 0.02)], fill=(20, 20, 22, 255), width=lw)
    ring = int(D * 0.09); g.ellipse([ring / 2, ring / 2, D - ring / 2, D - ring / 2], outline=(226, 30, 36, 255), width=ring)
    import math as _m; a = _m.radians(45); r_ = D / 2 - ring / 2
    g.line([(c - r_ * _m.cos(a), c - r_ * _m.sin(a)), (c + r_ * _m.cos(a), c + r_ * _m.sin(a))], fill=(226, 30, 36, 255), width=ring)
    _SIGN = im.resize((d, d), Image.LANCZOS); return _SIGN

def hook_sign(base, her, t, t0=1.62):
    """sign slams on beside her head on 'banned', tucked behind her hair; holds to the end of the hook"""
    u = t - t0 + 0.05
    if u < 0: return
    k = min(u / 0.12, 1); sc = 1.35 - 0.35 * k + (0.06 * math.sin(math.pi * min((u - 0.12) / 0.12, 1)) if 0.12 < u < 0.24 else 0)
    sg = no_glasses_sign(); sz = int(sg.width * sc); sg = sg.resize((sz, sz), Image.LANCZOS); cx, cy = 800, 500
    sh = Image.new('RGBA', (sz + 60, sz + 60), (0, 0, 0, 0)); sh.paste(Image.new('RGBA', sg.size, (0, 0, 0, 120)), (30, 44), sg.getchannel('A')); sh = sh.filter(ImageFilter.GaussianBlur(12))
    base.paste(sh, (int(cx - sz / 2 - 30), int(cy - sz / 2 - 30)), sh); base.paste(sg, (int(cx - sz / 2), int(cy - sz / 2)), sg)

AD = None
def s_ad(t, g):
    global AD
    if AD is None: AD = _load_clip(V + '/ad/clip.mp4')
    im = darkbg(); put(im, t, 117.85, "META'S OWN AD", MONO(32), RED, M, 520)
    k = ease(t, 117.9, 0.16)
    if k > 0:
        fr = AD[min(int((t - 117.8) * 30), len(AD) - 1)].copy()
        m = Image.new('L', fr.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, fr.width - 1, fr.height - 1], 28, fill=255); fr.putalpha(m)
        im.alpha_composite(fr, (20, 600 + int(30 * (1 - k))))
    return im

def s_courts(t, g):
    im = paper(); put(im, t, 66.55, 'NEW YORK STATE COURTS', MONO(32), RED, M, 300)
    card(im, t, 66.6, INS + 'ny_courts.jpg', (0, 40, 1206, 470), W / 2, 600, 920, -0.6)
    if t >= 71.9: put(im, t, 71.9, 'hand them over at the door', _DOSIS(77), INK, M, 900)
    return im

ROWS = [(79.8, 'courts', 'new york', None), (80.2, 'pools', 'brisbane · 21 of them', None),
        (86.4, 'schools', 'victoria · 2027', None), (90.0, 'exams', 'south korea', None)]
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

WIRED_TXT = ("NameTag would revive a type of technology Meta said it had sunsetted in 2021, when the company announced it would "
             "delete more than a billion faceprints belonging to Facebook users following years of controversy over its photo-tagging "
             "system. Meta ultimately paid $650 million to settle a class-action lawsuit brought by Illinois users and, in 2024, agreed "
             "to a separate $1.4 billion settlement with Texas over allegations it had unlawfully collected biometric data from users.")
UNDER = [(112.4, 'sunsetted in 2021'), (113.6, 'delete more than a billion faceprints'), (114.1, '$650 million'), (116.3, 'unlawfully collected biometric data')]
_WL = None
def wired_layout(f, maxw):
    """word positions for the WIRED paragraph: [(word, x, line)]"""
    out = []; x = 0; ln = 0; sp = f.getlength(' ')
    for w in WIRED_TXT.split(' '):
        wl = f.getlength(w)
        if x and x + wl > maxw: x = 0; ln += 1
        out.append((w, x, ln)); x += wl + sp
    return out
def s_lawsuit(t, g):
    """WIRED's paragraph typed out in dark mode (her pick over Gemini and the explainer), red underlines on her words"""
    global _WL
    im = darkbg(); f = _DOSIS(50); lh = 64; cx0, cw = M, W - 2 * M; pad = 44
    if _WL is None: _WL = wired_layout(f, cw - 2 * pad)
    nl = _WL[-1][2] + 1; ch = nl * lh + 2 * pad
    k = ease(t, 110.25, 0.16)
    if k <= 0: return im
    y0 = 330 + int(30 * (1 - k)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([cx0, y0, cx0 + cw, y0 + ch], 26, fill=(32, 32, 36, 255))
    for w, x, ln in _WL: d.text((cx0 + pad + x, y0 + pad + ln * lh), w, font=f, fill=(236, 233, 226, 255))
    words = [w for w, _, _ in _WL]
    for t0, phrase in UNDER:
        u = ease(t, t0, 0.35)
        if u <= 0: continue
        pw = phrase.split(' ')
        for i in range(len(words) - len(pw) + 1):
            if [x.strip(',.') for x in words[i:i + len(pw)]] == [x.strip(',.') for x in pw]:
                segs = {}
                for w, x, ln in _WL[i:i + len(pw)]:
                    a_, b_ = segs.get(ln, (x, x)); segs[ln] = (min(a_, x), max(b_, x + f.getlength(w.rstrip(',.'))))
                tot = sum(b_ - a_ for a_, b_ in segs.values()); done = tot * u
                for ln in sorted(segs):
                    a_, b_ = segs[ln]; seg = min(b_ - a_, done); done -= seg
                    if seg > 0: d.rectangle([cx0 + pad + a_, y0 + pad + ln * lh + 56, cx0 + pad + a_ + seg, y0 + pad + ln * lh + 62], fill=RED + (255,))
                break
    put(im, t, 110.3, 'SOURCE: WIRED', MONO(22), (150, 146, 140), cx0, y0 + ch + 24)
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

SC = [(3.70, 5.33, s_wired), (6.90, 11.63, s_defcon), (23.00, 33.20, s_timeline), (43.70, 50.00, s_light), (55.50, 61.40, s_light), (37.00, 40.00, s_kylie), (117.80, 123.40, s_ad),
      (66.50, 74.90, s_courts), (79.60, 91.80, s_list), (98.20, 106.10, s_nyt), (110.15, 117.80, s_lawsuit), (145.20, 151.40, s_shrink)]
HEADS = [  # (start, end, t_small, small, t_big, big, red_big)
    (61.40, 64.00, 61.50, '', 62.05, 'creep', True),
]
BELOW = {61.40: (62.85, 'or farsighted?')}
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
    f1, x1 = fitx(small or ' ', x + 6); front = [r.Item(ts, small, f1, (250, 247, 240), y + bb[1] - f1.size - 6, x1, shadow=True)] if small else []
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
            if fn in (s_defcon, s_light, s_ad, s_kylie, s_lawsuit): low = darkbg(); low.alpha_composite(fn(t, g).crop((0, 0, W, H - 110)), (0, 110)); im = low; _L.INK = (250, 247, 240)
            ink_caption(im, t, 1560); _L.INK = INK
            return whip(im, t, a, b)
    if 1.40 <= t < 3.70:       # hook: drawn no-glasses sign beside her head (replaces the word 'banned')
        her = frame_.convert('RGBA'); her.putalpha(r.cutout(r.load_mask(fi))); base = frame_.convert('RGBA')
        hook_sign(base, her, t); base.alpha_composite(her); return base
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
    T_ = [(3.4, '0:01 banned'), (4.9, '0:04 WIRED flash'), (10.0, '0:07 DEF CON reddit'), (27.9, '0:23 2013'), (33.0, '0:29 2026'),
          (38.2, '0:37 Kylie video'), (39.8, '0:39 sold millions'), (46.9, '0:44 the light'), (60.9, '0:56 not enough'), (63.4, '1:01 creep'), (72.5, '1:06 NY courts'), (73.75, '1:13 3D glasses wipe'), (74.1, '1:14 wipe → you'),
          (91.3, '1:20 banned in'), (104.6, '1:39 NYT'), (117.4, '1:50 the lawsuit'), (122.9, '1:58 Meta ad: future is for everyone'), (147.2, '2:25 shrinking'), (151.0, '2:30 who\'s recording')]
    if sys.argv[2:3]: T_ = [x for x in T_ if x[1].split(' ', 1)[1] in sys.argv[2].split(',')]
    tiles = [(compose(src(t), round(t * 30), t), n) for t, n in T_]
    cols, tw, th, pad, lab = 8, 220, 391, 6, 24
    sh = Image.new('RGB', (cols * (tw + pad) + pad, -(-len(tiles) // cols) * (th + lab + pad) + pad), (24, 24, 24)); d = ImageDraw.Draw(sh)
    for i, (im, n) in enumerate(tiles):
        x = pad + (i % cols) * (tw + pad); y = pad + (i // cols) * (th + lab + pad)
        sh.paste(im.convert('RGB').resize((tw, th), Image.LANCZOS), (x, y)); d.text((x, y + th + 4), n, font=r.SUB(14), fill=(255, 232, 0))
    sh.save(V + '/sb13.png')
    for t, n in T_: pass
    print('ok')


def clean_edges():
    """graphic edges snap to her cuts (no 1-frame flashes), tiny gaps between graphics closed"""
    global SC
    cuts = sorted(float(x) for x in open(V + '/jc.txt').read().split())
    out = []
    for a, b, fn in sorted(SC, key=lambda x: x[0]):
        nb = [c for c in cuts if 0 <= c - b < 0.30]; na = [c for c in cuts if 0 < a - c < 0.25]
        if nb: b = nb[0] + 0.001
        if na and (not out or na[-1] > out[-1][1]): a = na[-1] - 0.001
        out.append((a, b, fn))
    for i in range(len(out) - 1):
        if 0 < out[i + 1][0] - out[i][1] < 0.6: out[i] = (out[i][0], out[i + 1][0], out[i][2])
    SC = out

def render(out):
    clean_edges(); fs = W * H * 3
    src_ = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', V + '/raw.mp4', '-vf', 'fps=30,scale=1080:1920:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', V + '/raw.mp4', '-map', '0:v', '-map', '1:a',
                            '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k',
                            '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    fi = 0
    while True:
        b = src_.stdout.read(fs)
        if len(b) < fs: break
        enc.stdin.write(compose(Image.frombuffer('RGB', (W, H), b), fi, fi / 30).convert('RGB').tobytes()); fi += 1
        if fi % 900 == 0: print('frame', fi, flush=True)
    enc.stdin.close(); enc.wait(); print('wrote', out)

if __name__ == '__main__' and sys.argv[1:2] == ['render']: render(sys.argv[2])
