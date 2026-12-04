"""'Is it so over?' encryption/NSA reel: house style (grade, phrase captions, push-ins, words behind her head) with
dark dotted cutaways in the approved fonts (Anton big, Inter Tight small) and BLUE as the one accent."""
import os, sys, math, subprocess
import numpy as np
V = os.path.dirname(os.path.abspath(__file__)); SC = os.path.dirname(V); FD = SC + '/fonts'
os.environ.update(REEL_DIR=V, REEL_SRC=V + '/raw.mp4', REEL_WORDS=V + '/w.json', REEL_BEATS=V + '/nobeats.py', REEL_FONTS=FD)
sys.path.insert(0, '/home/user/enisonoff/.claude/skills/house-style/scripts'); import reel_style as r
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920; M = 90
BLUE = (232, 40, 44);  # accent: back to her red (Dec 4); name kept so every call site switches
BLUE_OLD = (64, 140, 255); WHITE = (246, 244, 240); GREY = (150, 150, 158); DARK = (16, 17, 21); CARD = (30, 32, 38)
ANTON = lambda n: ImageFont.truetype(f'{FD}/anton/package/files/anton-latin-400-normal.woff', n)
SANS = lambda n, w=600: ImageFont.truetype(f'{FD}/inter-tight/package/files/inter-tight-latin-{w}-normal.woff', n)
IMGS = '/tmp/claude-0/-home-user-enisonoff/672c1244-cc8a-569f-a9ee-237151e2864a/images'; V20 = SC + '/v20/ins'
INS = V + '/ins/'

def ease(t, t0, d=0.12):
    u = min(max((t - t0 + 0.05) / d, 0), 1); return 1 - (1 - u) ** 3
_BG = None
def bg():
    global _BG
    if _BG is None:
        _BG = Image.new('RGBA', (W, H), DARK + (255,)); d = ImageDraw.Draw(_BG)
        for y in range(20, H, 36):
            for x in range(20, W, 36): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(42, 44, 50, 255))
    return _BG.copy()
def put(im, t, t0, s, font, col, x, y, center=False):
    """snaps on with the word (starts 1.5 frames early): 4-frame rise + tiny overshoot; fitted inside the margins"""
    u = t - t0 + 0.05
    if u < 0: return
    while font.getlength(s) > W - 2 * M and font.size > 20: font = font.font_variant(size=font.size - 2)
    if center: x = (W - font.getlength(s)) / 2
    k = min(u / 0.13, 1); dy = 24 * (1 - k) ** 2 - (5 * math.sin(math.pi * min((u - 0.13) / 0.1, 1)) if 0.13 < u < 0.23 else 0)
    ImageDraw.Draw(im).text((x, y + dy), s, font=font, fill=col + (int(255 * min(u / 0.06, 1)),))
def card(im, t, t0, img, cx, cy, w, rot=0.0, radius=24):
    k = ease(t, t0, 0.16)
    if k <= 0: return None
    if isinstance(img, str): img = Image.open(img)
    img = img.convert('RGBA'); h = int(img.height * w / img.width); img = img.resize((w, h), Image.LANCZOS)
    m = Image.new('L', img.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius, fill=255); img.putalpha(m)
    if rot: img = img.rotate(rot, resample=Image.BICUBIC, expand=True)
    sh = Image.new('RGBA', (img.width + 80, img.height + 80), (0, 0, 0, 0)); sh.paste(Image.new('RGBA', img.size, (0, 0, 0, 150)), (40, 56), img.getchannel('A')); sh = sh.filter(ImageFilter.GaussianBlur(18))
    dy = int(30 * (1 - k)); x, y = int(cx - img.width / 2), int(cy - img.height / 2 + dy)
    im.paste(sh, (x - 40, y - 40), sh); im.paste(img, (x, y), img); return (x, y, img.width, img.height)
def placeholder(im, t, t0, x, y, w, h, label):
    k = ease(t, t0, 0.16)
    if k <= 0: return
    d = ImageDraw.Draw(im); dy = int(30 * (1 - k)); d.rounded_rectangle([x, y + dy, x + w, y + h + dy], 26, fill=(44, 46, 54, 255), outline=BLUE + (255,), width=3)
    f = SANS(38, 600)
    for i, l in enumerate(label.split('\n')): d.text((x + (w - f.getlength(l)) / 2, y + dy + h / 2 - 30 + i * 50), l, font=f, fill=WHITE + (255,))
def underline(im, t, t0, x0, y, x1, col=BLUE, w=8):
    k = ease(t, t0, 0.35)
    if k > 0: ImageDraw.Draw(im).rectangle([x0, y, x0 + (x1 - x0) * k, y + w], fill=col + (255,))

# ---------------- scenes (seconds of her raw take) ----------------
def s_btc(t, g):
    im = bg(); put(im, t, 6.8, 'BITCOIN', SANS(44, 700), BLUE, M, 340)
    card(im, t, 6.85, Image.open(INS + 'btc_coinbase.png').crop((0, 525, 1206, 2058)), 540, 870, 700)
    put(im, t, 8.0, 'new two-year low', ANTON(120), WHITE, M, 1340); return im
DATA = [(16.5, 'bank login', 'k9#Qz!2v'), (17.6, 'card number', '7X@p0&Lm'), (18.5, 'messages', 'zR4%tW8e'), (19.4, 'software updates', 'Hq!3^bN7')]
def s_101(t, g):
    im = bg(); put(im, t, 14.5, 'ENCRYPTION 101', SANS(44, 700), BLUE, M, 340); scr = t >= 21.1
    for i, (t0, plain, ciph) in enumerate(DATA):
        y = 440 + i * 150
        if t >= t0 - 0.05:
            ImageDraw.Draw(im).rounded_rectangle([M, y, W - M, y + 120], 22, fill=CARD + (255,))
        put(im, t, t0, ciph if scr else plain, ANTON(80) if not scr else SANS(68, 700), BLUE if scr else WHITE, M + 40, y + 14)
    if t >= 22.2: put(im, t, 22.2, 'nobody can read them. or fake them.', SANS(52, 600), WHITE, M, 1060)
    return im
def s_math(t, g):
    im = bg(); d = ImageDraw.Draw(im)
    put(im, t, 25.3, 'TWO KINDS OF MATH', SANS(44, 700), BLUE, M, 340)
    put(im, t, 26.5, 'RSA', ANTON(160), WHITE, M, 400)
    k = ease(t, 26.9, 1.0)
    if k > 0:   # elliptic curve y^2 = x^3 - x + 1 drawing itself
        cx, cy, s = 700, 560, 95; pts = []
        for x in np.linspace(-1.32, 2.0, 200):
            v = x ** 3 - x + 1
            if v >= 0: pts.append((x, math.sqrt(v)))
        top = [(cx + x * s, cy - y * s) for x, y in pts]; bot = [(cx + x * s, cy + y * s) for x, y in pts]; path = top[::-1] + bot
        n = max(2, int(len(path) * k)); d.line(path[:n], fill=BLUE + (255,), width=8, joint='curve')
        put(im, t, 26.9, 'elliptic curves', SANS(48, 700), WHITE, 520, 760)
    if t >= 28.3:
        yrs = int(1_000_000 * (1 - (1 - min((t - 29.2) / 0.8, 1)) ** 3)) if t >= 29.2 else 0
        put(im, t, 28.4, "today's computers", SANS(52, 600), GREY, M, 930); put(im, t, 29.2, f'{yrs:,} years' if yrs < 1_000_000 else 'millions of years', ANTON(110), WHITE, M, 1000)
    return im
_BBG = None
def s_btc2(t, g):
    global _BBG
    if _BBG is None:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', INS + 'bbg_clip.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; n = 1000 * 556 * 3
        _BBG = [Image.frombuffer('RGB', (1000, 556), raw[i:i + n]) for i in range(0, len(raw) - n + 1, n)]
    im = bg(); put(im, t, 31.15, 'BLOOMBERG TV', SANS(44, 700), BLUE, M, 340)
    card(im, t, 31.2, _BBG[min(int((t - 31.2) * 30), len(_BBG) - 1)], 540, 700, 960)
    put(im, t, 31.9, '$1 trillion', ANTON(140), WHITE, M, 1000); put(im, t, 33.4, 'on elliptic curves too', SANS(54, 700), BLUE, M, 1170); return im
THREATS = [(38.0, 'fake your bank', 'a lookalike site with a padlock'), (38.8, 'fake an update', 'pushed to your phone'), (40.5, 'sign as you', 'a bitcoin transaction')]
def s_threat(t, g):
    im = bg(); put(im, t, 35.0, 'IF SOMEONE GOT THROUGH', SANS(44, 700), BLUE, M, 340)
    for i, (t0, a, b) in enumerate(THREATS):
        y = 430 + i * 220
        if t >= t0 - 0.05: ImageDraw.Draw(im).rounded_rectangle([M, y, W - M, y + 190], 24, fill=CARD + (255,))
        put(im, t, t0, a, ANTON(90), WHITE, M + 40, y + 20); put(im, t, t0 + 0.1, b, SANS(42, 600), GREY, M + 44, y + 128)
    return im
def house(d, cx, base, s, col):
    d.rectangle([cx - 190 * s, base - 260 * s, cx + 190 * s, base], fill=col + (255,)); d.polygon([(cx - 240 * s, base - 250 * s), (cx, base - 470 * s), (cx + 240 * s, base - 250 * s)], fill=col + (255,))
    d.rectangle([cx - 50 * s, base - 140 * s, cx + 50 * s, base], fill=DARK + (255,))
    for sx in (-1, 1): d.rectangle([cx + sx * 120 * s - 40 * s, base - 210 * s, cx + sx * 120 * s + 40 * s, base - 130 * s], fill=DARK + (255,))
def wolf(d, x, y, s, col):
    """original drawn wolf silhouette: head with ears and snout, puffing cheeks"""
    d.ellipse([x - 90 * s, y - 80 * s, x + 90 * s, y + 90 * s], fill=col + (255,))
    d.polygon([(x - 70 * s, y - 40 * s), (x - 50 * s, y - 150 * s), (x - 10 * s, y - 60 * s)], fill=col + (255,)); d.polygon([(x + 10 * s, y - 60 * s), (x + 50 * s, y - 150 * s), (x + 70 * s, y - 40 * s)], fill=col + (255,))
    d.polygon([(x + 60 * s, y - 10 * s), (x + 200 * s, y + 30 * s), (x + 60 * s, y + 60 * s)], fill=col + (255,)); d.ellipse([x + 185 * s, y + 18 * s, x + 215 * s, y + 44 * s], fill=DARK + (255,))
    d.ellipse([x + 5 * s, y - 30 * s, x + 30 * s, y - 5 * s], fill=DARK + (255,))
def s_house(t, g):
    im = bg(); d = ImageDraw.Draw(im)
    if t >= 52.45:
        card(im, t, 52.5, INS + 'quantum_ibm.jpg', 540, 760, 940); put(im, t, 52.5, 'a quantum computer', ANTON(96), WHITE, M, 1110); return im
    k = ease(t, 45.4, 0.25)
    if k > 0: house(d, 540, 1000, 1.05 * (0.9 + 0.1 * k), WHITE)
    put(im, t, 47.0, 'post-quantum encryption', SANS(56, 700), BLUE, M, 1060, center=True)
    if t >= 50.7:
        wolf(d, 210, 520, 0.9, GREY)
        if t >= 52.4: card(im, t, 52.5, INS + 'quantum_ibm.jpg', 540, 760, 940); put(im, t, 52.5, 'a quantum computer', ANTON(96), WHITE, M, 1110)
        for i in range(3):   # puffs of breath toward the house
            a = ease(t, 53.1 + i * 0.12, 0.2)
            if a > 0: d.arc([380 + i * 60, 470 + i * 10, 470 + i * 60, 560 + i * 10], 300, 60, fill=BLUE + (255,), width=8)
    return im
def s_nsa1(t, g):
    im = bg(); put(im, t, 59.75, 'NSA · 4 DAYS AGO', SANS(44, 700), BLUE, M, 340)
    card(im, t, 59.8, Image.open(INS + 'nsa_release.png').crop((0, 393, 1206, 1640)), 540, 870, 860)
    put(im, t, 61.0, 'get the house ready now.', ANTON(96), WHITE, M, 1350); return im
def s_rumor(t, g):
    im = bg(); put(im, t, 62.9, 'OVER THE WEEKEND', SANS(44, 700), BLUE, M, 340)
    card(im, t, 64.0, V20 + '/franz_musk.jpg', 540, 640, 900, -1.2)
    return im
def s_paper(t, g):
    im = bg(); put(im, t, 67.0, "ANTHROPIC'S PAPER", SANS(44, 700), BLUE, M, 340)
    card(im, t, 67.5, V20 + '/github_lattices.png', 540, 620, 900, 0.8)
    if t >= 76.2:
        k = ease(t, 76.2, 0.12); f = ANTON(110); w = int(f.getlength('theoretical') + 60); st = Image.new('RGBA', (w, 170), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([5, 5, w - 5, 165], 14, outline=BLUE + (255,), width=10); sd.text((30, 14), 'theoretical', font=f, fill=BLUE + (255,))
        st = st.rotate(-8, resample=Image.BICUBIC, expand=True); s_ = 1.3 - 0.3 * k; st = st.resize((int(st.width * s_), int(st.height * s_))); im.paste(st, (int(540 - st.width / 2), int(1000 - st.height / 2)), st)
    return im
def s_nsa2(t, g):
    im = bg(); put(im, t, 81.2, 'WEDNESDAY', SANS(44, 700), BLUE, M, 340)
    card(im, t, 82.5, INS + 'nsa_hq.webp', 540, 760, 960)
    put(im, t, 83.4, "america's code-breaking", SANS(56, 700), WHITE, M, 1090); put(im, t, 84.4, 'spy agency', ANTON(120), WHITE, M, 1160); return im
def s_quote(t, g):
    im = bg(); put(im, t, 89.6, 'THE NSA, IN WRITING', SANS(44, 700), BLUE, M, 340)
    f = SANS(64, 700); lines = ['"…impact the security', 'of some cryptography', 'currently in use."']
    for i, l in enumerate(lines): put(im, t, 92.0 + 0.15 * i, l, f, WHITE, M, 430 + i * 82)
    underline(im, t, 93.4, M, 430 + 2 * 82 + 74, M + f.getlength('currently in use."'))
    if t >= 96.0: put(im, t, 96.0, 'speed up the switch.', ANTON(110), BLUE, M, 740)
    if t >= 98.6: put(im, t, 98.6, 'starting now.', ANTON(110), WHITE, M, 880)
    return im
LOGOF = {'Apple': 'Apple_logo_black.png', 'Google': 'Google_2015_logo.png', 'Microsoft': 'Microsoft_logo_2012.png', 'OpenAI': 'OpenAI_Logo.png', 'Anthropic': 'Anthropic_logo.png', 'Cloudflare': 'Cloudflare_Logo.png'}
LOGOS = [(104.4, 'Apple'), (104.9, 'Google'), (105.5, 'Microsoft'), (106.0, 'OpenAI'), (106.5, 'Anthropic'), (107.3, 'Cloudflare')]
def s_logos(t, g):
    im = bg(); put(im, t, 104.0, 'THAT NIGHT', SANS(44, 700), BLUE, M, 340)
    for i, (t0, n) in enumerate(LOGOS):
        x = M + (i % 2) * 460; y = 430 + (i // 2) * 200
        k = ease(t, t0, 0.12)
        if k > 0:
            ImageDraw.Draw(im).rounded_rectangle([x, y + int(20 * (1 - k)), x + 440, y + 170 + int(20 * (1 - k))], 26, fill=(250, 250, 250, 255))
            lg = Image.open(INS + 'logos/' + LOGOF[n]).convert('RGBA'); sc = min(360 / lg.width, 110 / lg.height); lg = lg.resize((int(lg.width * sc), int(lg.height * sc)), Image.LANCZOS)
            im.paste(lg, (int(x + 220 - lg.width / 2), int(y + 85 - lg.height / 2 + 20 * (1 - k))), lg)
    if t >= 109.8: put(im, t, 109.8, 'upgrade as soon as possible.', SANS(56, 700), WHITE, M, 1060)
    return im
def s_prince(t, g):
    im = bg(); put(im, t, 112.7, 'CLOUDFLARE CEO MATTHEW PRINCE', SANS(40, 700), BLUE, M, 340)
    r_ = card(im, t, 112.8, Image.open(INS + 'prince_x.png').crop((0, 320, 1206, 1000)), 540, 680, 960)
    if r_:   # underline his own words as she says them (screenshot px -> card px)
        x, y, w, h = r_; f = w / 1206
        for t0, (a_, b_, yy) in ((118.2, (905, 1130, 694)), (118.45, (25, 226, 769)), (119.4, (25, 440, 619)), (120.3, (452, 1055, 619))):
            k = ease(t, t0, 0.35)
            if k > 0: ImageDraw.Draw(im).rectangle([x + a_ * f, y + (yy - 320) * f, x + (a_ + (b_ - a_) * k) * f, y + (yy - 320) * f + 7], fill=BLUE + (255,))
    return im
def s_assume(t, g):
    im = bg(); put(im, t, 122.6, 'HIS ADVICE', SANS(44, 700), BLUE, M, 340)
    put(im, t, 123.0, 'assume anything', ANTON(120), WHITE, M, 420); put(im, t, 123.7, 'using', ANTON(120), WHITE, M, 560)
    put(im, t, 124.9, 'RSA or elliptic curves', ANTON(110), BLUE, M, 700); put(im, t, 125.8, 'could be affected.', ANTON(110), WHITE, M, 840); return im
TICK = [(127.1, 'Strategy', '−15%', False), (131.6, 'Coinbase', '−10%', False), (133.8, 'Palo Alto Networks', '+14%', True), (135.5, 'Cloudflare', '+10%', True)]
def s_stocks(t, g):
    im = bg(); put(im, t, 127.0, 'THURSDAY', SANS(44, 700), BLUE, M, 340)
    for i, (t0, n, v, up) in enumerate(TICK):
        y = 430 + i * 170
        if t >= t0 - 0.05: ImageDraw.Draw(im).rounded_rectangle([M, y, W - M, y + 140], 22, fill=CARD + (255,))
        put(im, t, t0, n, SANS(56, 700), WHITE, M + 36, y + 38); f = ANTON(96); put(im, t, t0 + 0.15, v, f, BLUE if up else GREY, W - M - 36 - f.getlength(v), y + 14)
    if t >= 137.5: put(im, t, 137.5, 'investors picked the guards.', SANS(54, 700), WHITE, M, 1140)
    return im
def s_both(t, g):
    im = bg(); put(im, t, 140.8, 'SAME WEEK, SAME GOVERNMENT', SANS(40, 700), BLUE, M, 340)
    for i, (t0, a) in enumerate([(141.5, '"significant threat"'), (142.5, '"no immediate or\nwidespread threat"')]):
        y = 430 + i * 300
        if t >= t0 - 0.05: ImageDraw.Draw(im).rounded_rectangle([M, y, W - M, y + 260], 24, fill=CARD + (255,))
        for j, l in enumerate(a.split('\n')): put(im, t, t0, l, SANS(64, 700), WHITE, M + 40, y + 50 + j * 80)
    if t >= 145.1: put(im, t, 145.1, 'how are both true?', ANTON(110), BLUE, M, 1060)
    return im
_CLIPS = {}
def clipframes(name, w, h):
    if name not in _CLIPS:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', INS + 'clips/' + name, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; n = w * h * 3
        _CLIPS[name] = [Image.frombuffer('RGB', (w, h), raw[i:i + n]) for i in range(0, len(raw) - n + 1, n)]
    return _CLIPS[name]
def s_room(t, g):
    im = bg(); d = ImageDraw.Draw(im); k = ease(t, 147.7, 0.2)
    if k > 0:
        d.rounded_rectangle([300, 430, 780, 1060], 18, fill=(58, 60, 68, 255)); d.rectangle([340, 470, 740, 1060], fill=(44, 46, 52, 255)); d.ellipse([690, 760, 720, 790], fill=WHITE + (255,))
        d.rounded_rectangle([370, 520, 710, 620], 10, fill=WHITE + (255,)); f = SANS(34, 800)
        for j, l in enumerate(['BRIEFING ROOM', 'AUTHORIZED ONLY']): d.text((540 - f.getlength(l) / 2, 530 + j * 42), l, font=f, fill=DARK + (255,))
    put(im, t, 147.7, 'a few rooms know.', ANTON(110), WHITE, M, 1110)
    if t >= 152.2: put(im, t, 152.2, "they're freaking out.", SANS(60, 700), BLUE, M, 1250)
    return im

SC_ = [(6.8, 8.63, s_btc), (14.5, 22.9, s_101), (24.3, 30.77, s_math), (31.2, 34.33, s_btc2), (34.4, 42.37, s_threat), (43.3, 53.8, s_house),
       (58.5, 62.43, s_nsa1), (62.9, 66.6, s_rumor), (66.6, 77.3, s_paper), (80.0, 89.6, s_nsa2), (89.6, 99.9, s_quote), (104.0, 112.53, s_logos),
       (112.53, 122.6, s_prince), (122.6, 126.37, s_assume), (126.37, 140.63, s_stocks), (140.63, 146.53, s_both), (146.53, 153.53, s_room)]
CHEST = (0.8, 3.0, 1.5, 'the nsa says ai just found', 2.2, 'cracks', 2.75)
HEADS = [(100.5, 103.2, 100.7, "the nsa doesn't say that without", 102.1, 'reason to worry')]
PUSH = [(9.43, 10.6, 1.18), (100.5, 102.77, 1.12), (146.1, 146.53, 1.15), (153.53, 157.9, 1.10)]
CAPY = 1540

def pushed(img, t):
    for a, b, z in PUSH:
        if a <= t < b:
            w, h = W / z, H / z; x0 = (W - w) / 2; y0 = (H - h) * 0.3
            return img.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BICUBIC)
    return img
_HI = {}
def head_items(a, b, ts, small, tb, big):
    ht = r.head_top(a, b); top = 330; bottom = ht + 60; f = ANTON(320)
    while (f.getlength(big) > 900 or (f.getbbox(big)[3] - f.getbbox(big)[1]) > bottom - top) and f.size > 100: f = ANTON(f.size - 4)
    bb = f.getbbox(big); y = bottom - bb[3]; sf = SANS(54, 600)
    while sf.getlength(small) > W - 2 * M: sf = sf.font_variant(size=sf.size - 2)
    x = min(max((W - f.getlength(big)) / 2 + 6, M), W - M - sf.getlength(small))
    return [r.Item(tb, big, f, BLUE, y)], [r.Item(ts, small, sf, WHITE, y + bb[1] - sf.size - 6, x, shadow=True)]
def compose(frame, fi, t):
    for a, b, fn in SC_:
        if a <= t < b:
            im = fn(t, None)
            if fn in LIGHT: ink_caption(im, t)
            else: r.subtitle(im, t, CAPY)
            return im
    sm = r.load_mask(fi); g = r.grade(frame, sm, fi)
    a, b, ts, small, tb, big, tbrk = CHEST
    if a <= t < b:
        if 'chest' not in _HI:
            f = ANTON(300); sf = SANS(56, 600)
            _HI['chest'] = [r.Item(ts, small, sf, WHITE, 1010, None, shadow=True), r.Item(tb, big, f, BLUE, 1070, None, brk=tbrk)]
        for it in _HI['chest']: it.draw(g, t)
    for a, b, ts, small, tb, big in HEADS:
        if a <= t < b:
            if a not in _HI: _HI[a] = head_items(a, b, ts, small, tb, big)
            back, front = _HI[a]
            for it in back: it.draw(g, t)
            her = r.grade(frame, sm, fi); her.putalpha(r.cutout(sm)); g.alpha_composite(her)
            for it in front: it.draw(g, t)
    g = pushed(g, t); r.subtitle(g, t, CAPY); return g
def src(t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', V + '/raw.mp4', '-frames:v', '1', '-vf', 'scale=1080:1920:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return Image.frombuffer('RGB', (W, H), raw)


# ================= v6 redesigns (her notes, Dec 4) =================
PAPER = (242, 239, 233); INK = (22, 22, 26)
_LBG = None
def lightbg():
    global _LBG
    if _LBG is None:
        _LBG = Image.new('RGBA', (W, H), PAPER + (255,)); d = ImageDraw.Draw(_LBG)
        for y in range(20, H, 36):
            for x in range(20, W, 36): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(214, 211, 204, 255))
    return _LBG.copy()
CAPF = SANS(66, 700)
def ink_caption(im, t, y=CAPY):
    """dark captions for light scenes (same phrasing/timing as her white captions)"""
    for i, c in enumerate(r.PH):
        s0 = r.WORDS[c[0]]['s'] - 0.05; s1 = min(r.WORDS[c[-1]]['e'] + 0.3, r.WORDS[r.PH[i + 1][0]]['s'] - 0.05) if i + 1 < len(r.PH) else r.WORDS[c[-1]]['e'] + 0.6
        if s0 <= t < s1:
            d = ImageDraw.Draw(im)
            for k, l in enumerate(r.lines_of(r.clean(c))): d.text(((W - CAPF.getlength(l)) / 2, y + k * 80), l, font=CAPF, fill=INK + (255,))
            return
GLY = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghjkmnpqrstuvwxyz0123456789#$%&@!?*^'
def scramble(txt, t, seed):
    rng = np.random.default_rng(seed + int(t * 15)); return ''.join(c if c == ' ' else GLY[rng.integers(len(GLY))] for c in txt)

def s_101(t, g):
    """a phone: four things she names appear on it, then everything scrambles on 'nobody else can read them'"""
    im = bg(); d = ImageDraw.Draw(im); put(im, t, 14.48, 'ENCRYPTION 101', SANS(44, 700), BLUE, M, 340)
    px0, py0, px1, py1 = 230, 420, 850, 1420
    k = ease(t, 15.5, 0.2)
    if k <= 0: return im
    dy = int(40 * (1 - k)); d.rounded_rectangle([px0, py0 + dy, px1, py1 + dy], 70, fill=(8, 8, 10, 255), outline=(70, 72, 80, 255), width=6)
    d.rounded_rectangle([px0 + 22, py0 + 22 + dy, px1 - 22, py1 - 22 + dy], 52, fill=(26, 27, 32, 255)); d.rounded_rectangle([480, py0 + 44 + dy, 600, py0 + 78 + dy], 17, fill=(8, 8, 10, 255))
    scr = t >= 20.9; f = SANS(40, 700); fs = SANS(30, 600); x = px0 + 60
    def txt(t0, s_, fo, col, xx, yy, seed):
        if t >= t0 - 0.05: put(im, t, t0, scramble(s_, t, seed) if scr else s_, fo, BLUE if scr else col, xx, yy)
    # bank login
    if t >= 16.6:
        d.rounded_rectangle([x, 560, px1 - 60, 700], 22, fill=(40, 42, 50, 255)); txt(16.64, 'Bank login', fs, GREY, x + 26, 572, 1); txt(16.64, 'password  ••••••••', f, WHITE, x + 26, 620, 2)
    # card
    if t >= 17.65:
        d.rounded_rectangle([x, 730, px1 - 60, 940], 26, fill=(36, 70, 140, 255)); d.rounded_rectangle([x + 30, 770, x + 100, 820], 8, fill=(220, 190, 110, 255))
        txt(17.7, '4829  1937  5521  0846', SANS(42, 700), WHITE, x + 30, 860, 3)
    # message
    if t >= 18.6:
        d.rounded_rectangle([x + 140, 970, px1 - 60, 1060], 40, fill=BLUE + (255,)); txt(18.64, 'meet at 8? 🙂'[:-2], f, WHITE, x + 180, 990, 4)
    # update
    if t >= 19.55:
        d.rounded_rectangle([x, 1090, px1 - 60, 1230], 22, fill=(40, 42, 50, 255)); txt(19.62, 'Software Update', f, WHITE, x + 26, 1105, 5); txt(19.62, 'Install now', fs, BLUE, x + 26, 1165, 6)
    if scr:   # lock lands on the phone
        kl = ease(t, 21.48, 0.14); s_ = 1.4 - 0.4 * kl; cx, cy = 540, 1290
        if kl > 0:
            d.rounded_rectangle([cx - 60 * s_, cy - 40 * s_, cx + 60 * s_, cy + 50 * s_], 14, fill=WHITE + (255,)); d.arc([cx - 40 * s_, cy - 100 * s_, cx + 40 * s_, cy - 10 * s_], 180, 360, fill=WHITE + (255,), width=int(14 * s_))
    return im

def s_threat(t, g):
    """three fakes, each a recognisable screen, all stamped FAKE on 'as if they were you'"""
    im = bg(); d = ImageDraw.Draw(im); put(im, t, 34.36, 'IF SOMEONE GOT THROUGH', SANS(44, 700), BLUE, M, 340)
    k = ease(t, 37.0, 0.16)   # 1. browser: bank site with the padlock
    if k > 0:
        y = 420 + int(30 * (1 - k)); d.rounded_rectangle([M, y, W - M, y + 300], 26, fill=(245, 245, 247, 255)); d.rounded_rectangle([M + 30, y + 26, W - M - 30, y + 86], 30, fill=(226, 226, 232, 255))
        d.rounded_rectangle([M + 56, y + 42, M + 80, y + 70], 5, fill=INK + (255,)); d.arc([M + 58, y + 30, M + 78, y + 52], 180, 360, fill=INK + (255,), width=4)
        d.text((M + 100, y + 36), 'yourbank.com/login', font=SANS(36, 600), fill=INK + (255,)); d.text((M + 40, y + 120), 'Welcome back', font=SANS(54, 800), fill=INK + (255,))
        d.rounded_rectangle([M + 40, y + 200, M + 420, y + 266], 14, fill=(36, 70, 140, 255)); d.text((M + 70, y + 210), 'Sign in', font=SANS(38, 700), fill=WHITE + (255,))
    k = ease(t, 38.8, 0.16)   # 2. update sheet
    if k > 0:
        y = 760 + int(30 * (1 - k)); d.rounded_rectangle([M, y, W - M, y + 250], 26, fill=(40, 42, 50, 255))
        d.ellipse([M + 30, y + 40, M + 130, y + 140], fill=(120, 124, 134, 255)); d.ellipse([M + 62, y + 72, M + 98, y + 108], fill=(40, 42, 50, 255))
        d.text((M + 160, y + 40), 'Software Update', font=SANS(48, 800), fill=WHITE + (255,)); d.text((M + 160, y + 102), 'Important security fix', font=SANS(34, 600), fill=GREY + (255,))
        d.rounded_rectangle([M + 160, y + 160, M + 440, y + 220], 30, fill=BLUE + (255,)); d.text((M + 200, y + 168), 'Install now', font=SANS(36, 700), fill=WHITE + (255,))
    k = ease(t, 40.26, 0.16)  # 3. bitcoin transaction, signed as you
    if k > 0:
        y = 1050 + int(30 * (1 - k)); d.rounded_rectangle([M, y, W - M, y + 230], 26, fill=(40, 42, 50, 255))
        d.ellipse([M + 30, y + 40, M + 120, y + 130], fill=(247, 147, 26, 255)); d.text((M + 58, y + 50), '₿', font=SANS(60, 800), fill=WHITE + (255,))
        d.text((M + 150, y + 40), 'Send 3.2 BTC', font=SANS(50, 800), fill=WHITE + (255,)); d.text((M + 150, y + 108), 'Signed by: you  ✓'.replace('✓', ''), font=SANS(36, 600), fill=GREY + (255,))
    for i, (t0, cy) in enumerate(((41.56, 570), (41.68, 885), (41.94, 1165))):
        ks = ease(t, t0, 0.1)
        if ks <= 0: continue
        f = ANTON(110); w_ = int(f.getlength('FAKE') + 60); st = Image.new('RGBA', (w_, 160), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([5, 5, w_ - 5, 155], 14, outline=BLUE + (255,), width=10); sd.text((30, 10), 'FAKE', font=f, fill=BLUE + (255,))
        st = st.rotate(-10 + 6 * i, resample=Image.BICUBIC, expand=True); s_ = 1.5 - 0.5 * ks; st = st.resize((int(st.width * s_), int(st.height * s_))); im.paste(st, (int(W - M - 120 - st.width / 2), int(cy - st.height / 2)), st)
    return im

_IQM = None
def s_house(t, g):
    """house + wolf; on 'quantum computer' a full-screen photo of one that keeps pushing in"""
    global _IQM
    if t >= 51.85:
        if _IQM is None:
            q = Image.open(INS + 'quantum_iqm.jpg').convert('RGB'); sc = max(W / q.width, H / q.height); _IQM = q.resize((int(q.width * sc) + 1, int(q.height * sc) + 1), Image.LANCZOS)
        z = 1.0 + 0.14 * max(0, min((t - 51.9) / 1.9, 1)) ** 0.8; w_, h_ = int(W / z), int(H / z); x0 = (_IQM.width - w_) // 2; y0 = int((_IQM.height - h_) * 0.35)
        im = _IQM.crop((x0, y0, x0 + w_, y0 + h_)).resize((W, H), Image.BILINEAR).convert('RGBA')
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([0, 1000, W, 1400], fill=(0, 0, 0, 120)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(60)))
        put(im, t, 51.9, 'a quantum computer', ANTON(110), WHITE, M, 1160); return im
    im = bg(); d = ImageDraw.Draw(im)
    k = ease(t, 45.4, 0.25)
    if k > 0: house(d, 540, 1000, 1.05 * (0.9 + 0.1 * k), WHITE)
    put(im, t, 47.0, 'post-quantum encryption', SANS(56, 700), BLUE, M, 1060, center=True)
    if t >= 50.04: wolf(d, 210, 520, 0.9, GREY)
    return im

def s_logos(t, g):
    """official logos straight on light paper, one per name"""
    im = lightbg(); put(im, t, 103.96, 'THAT NIGHT', SANS(44, 700), BLUE, M, 340)
    for i, (t0, n) in enumerate([(104.44, 'Apple'), (104.92, 'Google'), (105.4, 'Microsoft'), (106.06, 'OpenAI'), (106.48, 'Anthropic'), (107.5, 'Cloudflare')]):
        k = ease(t, t0, 0.12)
        if k <= 0: continue
        cx = 300 if i % 2 == 0 else 780; cy = 520 + (i // 2) * 230
        lg = Image.open(INS + 'logos/' + LOGOF[n]).convert('RGBA'); sc = min(400 / lg.width, 130 / lg.height) * (1.15 - 0.15 * k); lg = lg.resize((int(lg.width * sc), int(lg.height * sc)), Image.LANCZOS)
        im.paste(lg, (int(cx - lg.width / 2), int(cy - lg.height / 2 + 20 * (1 - k))), lg)
    if t >= 110.1: put(im, t, 110.1, 'upgrade as soon as possible.', ANTON(90), INK, M, 1230)
    return im

def s_assume(t, g):
    """his own post, zooming in on 'assume anything using RSA or elliptic curves is affected'"""
    im = bg(); put(im, t, 122.28, 'MATTHEW PRINCE ON X', SANS(44, 700), BLUE, M, 340)
    if os.path.exists(INS + 'prince_assume.png'):
        sc_ = Image.open(INS + 'prince_assume.png').convert('RGB')
        ImageDraw.Draw(sc_).rectangle([13, 133, 13 + 800 * ease(t, 124.14, 1.2), 139], fill=BLUE)   # underline his sentence on 'RSA or elliptic curves'
        ez = ease(t, 123.0, 2.6); z = 1.0 + 0.14 * ez; w_, h_ = int(sc_.width / z), int(sc_.height / (1 + 0.9 * ez))
        x0 = 0; y0 = int(min(max(118 - h_ * 0.62, 0), sc_.height - h_))
        card(im, t, 122.3, sc_.crop((x0, y0, x0 + w_, y0 + h_)), 540, 760, int(820 + 180 * ez))
    else:
        placeholder(im, t, 122.3, M, 420, W - 2 * M, 760, "Prince's post: 'assume anything\nusing RSA or Elliptic Curve\nis affected' (screenshot you send)\n→ zooms in on those words")
    return im

def walk(seed, n, start, end, vol):
    rng = np.random.default_rng(seed); ys = np.linspace(start, end, n) + np.cumsum(rng.normal(0, vol, n)) * 0.6
    ys[-1] = end; return ys
STK = [(126.56, 130.14, 'Strategy', '−15%', False, 11, 900, 1310, (560, 1150)), (131.26, 131.9, 'Coinbase', '−10%', False, 12, 820, 1180, (M, 1150)),
       (132.86, 133.82, 'Palo Alto Networks', '+14%', True, 13, 880, 460, (M, 420)), (134.88, 135.52, 'Cloudflare', '+10%', True, 14, 800, 560, (560, 420))]
def s_stocks(t, g):
    """chaos board: faint ticker noise behind; each name's line crashes or rockets on her word, the screen shakes on impact"""
    im = bg(); d = ImageDraw.Draw(im)
    for j in range(18):   # background noise lines, scrolling
        ys = walk(100 + j, 60, 700 + 40 * np.sin(j), 700 + 300 * np.cos(j * 1.7), 18); off = (t * 120 + j * 37) % 60
        d.line([(i * 20 - off, ys[i]) for i in range(60)], fill=(48, 50, 58, 255), width=3)
    put(im, t, 126.4, 'THURSDAY', SANS(44, 700), BLUE, M, 340)
    shake = 0
    for (t0, t1, name, pct, up, seed, y_mid, y_end, (lx, ly)) in STK:
        if t < t0 - 0.05: continue
        n = 50
        ys = walk(seed, n, y_mid, y_mid - 40 if up else y_mid + 20, 10)
        kx = min(max((t - t0) / max(t1 - t0, 0.3), 0), 1)
        drop = ease(t, t1, 0.25)
        pts = [(M + (W - 2 * M - 80) * i / (n - 1) * kx, ys[i] + (y_end - ys[i]) * drop * (i / (n - 1)) ** 3) for i in range(n)]
        d.line(pts, fill=(BLUE if up else WHITE) + (255,), width=9, joint='curve')
        ex, ey = pts[-1]; d.ellipse([ex - 12, ey - 12, ex + 12, ey + 12], fill=(BLUE if up else WHITE) + (255,))
        put(im, t, t0, name, SANS(46, 700), GREY, lx, ly)
        if t >= t1: put(im, t, t1, pct, ANTON(110), BLUE if up else WHITE, lx, ly + 50)
        if 0 <= t - t1 < 0.3: shake = max(shake, 14 * (1 - (t - t1) / 0.3))
    if t >= 139.84: put(im, t, 139.84, 'the security guards.', ANTON(100), BLUE, M, 1360)
    if shake: im = im.transform(im.size, Image.AFFINE, (1, 0, math.sin(t * 90) * shake, 0, 1, math.cos(t * 70) * shake), fillcolor=DARK + (255,))
    return im

def stamp(im, t, t0, text, cx, cy, rot, col, size=96):
    k = ease(t, t0, 0.1)
    if k <= 0: return
    f = ANTON(size); w_ = int(f.getlength(text) + 60); st = Image.new('RGBA', (w_, size + 60), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([5, 5, w_ - 5, size + 55], 14, outline=col + (255,), width=9); sd.text((30, 14), text, font=f, fill=col + (255,))
    st = st.rotate(rot, resample=Image.BICUBIC, expand=True); s_ = 1.5 - 0.5 * k; st = st.resize((int(st.width * s_), int(st.height * s_))); im.paste(st, (int(cx - st.width / 2), int(cy - st.height / 2)), st)
def s_both(t, g):
    """two stamps fight, then a confused-face clip lands on 'nobody has explained'"""
    im = bg(); put(im, t, 140.76, 'SAME WEEK, SAME GOVERNMENT', SANS(40, 700), BLUE, M, 340)
    put(im, t, 141.16, 'threat', SANS(110, 800), BLUE, M, 410)          # plain bold sans (her note: simpler than the stamps)
    put(im, t, 142.66, 'no threat', SANS(110, 800), WHITE, M + 330, 560)
    if t >= 144.3:
        fr = clipframes('george_cut.mp4', 1000, 658); card(im, t, 144.3, fr[min(int((t - 144.3) * 30), len(fr) - 1)], 540, 1010, 820)
    if t >= 145.46: put(im, t, 145.46, 'both true?', ANTON(130), BLUE, M, 1300, center=True)
    return im
_CLIPS = {}
def clipframes(name, w, h):
    if name not in _CLIPS:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', INS + 'clips/' + name, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; n = w * h * 3
        _CLIPS[name] = [Image.frombuffer('RGB', (w, h), raw[i:i + n]) for i in range(0, len(raw) - n + 1, n)]
    return _CLIPS[name]
def s_room(t, g):
    im = bg(); fr = clipframes('monsters_cut.mp4', 1000, 564); card(im, t, 146.62, fr[min(int((t - 146.53) * 30), len(fr) - 1)], 540, 820, 980)
    put(im, t, 147.42, 'a few briefing rooms know.', ANTON(90), WHITE, M, 1200); return im

LIGHT = {s_logos}
SC_ = [(6.8, 8.63, s_btc), (14.48, 22.9, s_101), (24.3, 30.77, s_math), (31.2, 34.33, s_btc2), (34.36, 42.37, s_threat), (43.3, 53.8, s_house),
       (58.5, 62.43, s_nsa1), (62.9, 66.6, s_rumor), (66.6, 77.3, s_paper), (80.0, 89.6, s_nsa2), (89.6, 99.9, s_quote), (103.96, 112.53, s_logos),
       (112.53, 122.28, s_prince), (122.28, 126.37, s_assume), (126.37, 140.63, s_stocks), (140.63, 146.53, s_both), (146.53, 153.53, s_room)]

if __name__ == '__main__' and sys.argv[1:2] == ['sb']:
    T_ = [(2.6, '0:01 cracks'), (8.4, '0:07 BTC low'), (9.6, '0:09 so over? push'), (20.3, '0:14 phone fills up'), (21.9, '0:21 scrambled + lock'), (30.0, '0:25 RSA + curves'),
          (33.8, '0:31 Bloomberg clip'), (39.6, '0:37 the fakes'), (42.2, '0:41 FAKE stamps'), (51.0, '0:45 house + wolf'), (53.5, '0:51 quantum push-in'), (61.5, '0:58 NSA advisory'), (65.5, '1:02 rumors'), (76.8, '1:07 paper: theoretical'),
          (85.5, '1:20 NSA'), (99.2, '1:29 NSA quote'), (102.5, '1:40 reason to worry'), (111.0, '1:44 logos'), (120.6, '1:52 Prince'), (124.2, '2:02 his post'), (125.9, '2:04 zoomed in'),
          (131.4, '2:10 crash'), (140.2, '2:16 chaos board'), (143.5, '2:20 threat / no threat'), (145.6, '2:24 george'), (149.0, '2:27 monsters, inc.'), (156.5, '2:33 end on you')]
    tiles = [(compose(src(t), round(t * 30), t), n) for t, n in T_]
    cols, tw, th, pad, lab = 8, 220, 391, 6, 24
    sh = Image.new('RGB', (cols * (tw + pad) + pad, -(-len(tiles) // cols) * (th + lab + pad) + pad), (24, 24, 24)); d = ImageDraw.Draw(sh)
    for i, (im, n) in enumerate(tiles):
        x = pad + (i % cols) * (tw + pad); y = pad + (i // cols) * (th + lab + pad)
        sh.paste(im.convert('RGB').resize((tw, th), Image.LANCZOS), (x, y)); d.text((x, y + th + 4), n, font=r.SUB(14), fill=(255, 232, 0))
    sh.save(V + '/sb10.png'); print('ok')


def clean_edges():
    """graphic edges snap to her cuts (no 1-frame flashes); tiny gaps between graphics closed"""
    global SC_
    cuts = sorted(float(x) for x in open(V + '/jc.txt').read().split())
    out = []
    for a, b, fn in sorted(SC_, key=lambda x: x[0]):
        nb = [c for c in cuts if 0 <= c - b < 0.30]; na = [c for c in cuts if 0 < a - c < 0.25]
        if nb: b = nb[0] + 0.001
        if na and (not out or na[-1] > out[-1][1]): a = na[-1] - 0.001
        out.append((a, b, fn))
    for i in range(len(out) - 1):
        if 0 < out[i + 1][0] - out[i][1] < 0.6: out[i] = (out[i][0], out[i + 1][0], out[i][2])
    SC_ = out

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
