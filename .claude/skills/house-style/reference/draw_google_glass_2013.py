"""2013 Google Glass Explorer Edition, drawn: thin titanium band with nose pads, charcoal housing on the right temple,
clear prism in front of the right eye, camera at the front of the housing. 3/4 view, drawn at 3x then downsampled."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
S = 3; W0, H0 = 820, 360
im = Image.new('RGBA', (W0 * S, H0 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
P = lambda pts: [(x * S, y * S) for x, y in pts]
def curve(p0, p1, p2, n=40):
    return [((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]) for u in np.linspace(0, 1, n)]
# far-side temple (left), thin titanium, behind
d.line(P(curve((70, 120), (150, 150), (250, 205))), fill=(150, 152, 156, 255), width=7 * S, joint='curve')
# front band across the brow
band = curve((250, 205), (380, 250), (520, 196))
d.line(P(band), fill=(120, 123, 128, 255), width=10 * S, joint='curve'); d.line(P([(x, y - 3) for x, y in band]), fill=(196, 198, 202, 255), width=3 * S, joint='curve')
# nose pads on little arms
for cx, cy in ((352, 262), (400, 266)):
    by = min(band, key=lambda q: abs(q[0] - cx))[1]
    d.line(P([(cx, by), (cx - 4, by + 14), (cx, cy - 6)]), fill=(150, 152, 156, 255), width=3 * S, joint='curve')
    d.ellipse(P([(cx - 10, cy - 8), (cx + 10, cy + 16)]), fill=(226, 230, 234, 200), outline=(170, 176, 182, 255), width=2 * S)
# right temple housing (near side): long rounded block running back, battery bulb at the end
hous = [(500, 172), (700, 112), (735, 108), (752, 128), (735, 148), (540, 214), (510, 214)]
d.polygon(P(hous), fill=(44, 46, 50, 255))
d.line(P([(512, 179), (705, 120)]), fill=(98, 102, 108, 255), width=3 * S)           # top highlight
d.rounded_rectangle(P([(700, 96), (770, 160)]), 26 * S, fill=(52, 54, 58, 255)); d.arc(P([(706, 100), (764, 156)]), 200, 300, fill=(110, 114, 120, 255), width=3 * S)
# camera on the front face of the housing
d.ellipse(P([(502, 186), (526, 210)]), fill=(18, 18, 20, 255)); d.ellipse(P([(509, 193), (517, 201)]), fill=(70, 110, 140, 255))
# prism: clear glass block in front of the right eye, hanging off the housing
pr = Image.new('RGBA', im.size, (0, 0, 0, 0)); pd = ImageDraw.Draw(pr)
pd.polygon(P([(418, 186), (500, 166), (506, 216), (424, 240)]), fill=(200, 228, 240, 130), outline=(150, 190, 210, 230))
pd.line(P([(428, 196), (494, 178)]), fill=(255, 255, 255, 210), width=3 * S)
pd.polygon(P([(500, 166), (512, 163), (518, 212), (506, 216)]), fill=(120, 160, 180, 150))
im.alpha_composite(pr)
out = im.resize((W0, H0), Image.LANCZOS)
sh = Image.new('RGBA', out.size, (0, 0, 0, 0)); sh.putalpha(out.getchannel('A').point(lambda v: v * 60 // 255)); sh = sh.filter(ImageFilter.GaussianBlur(10))
fin = Image.new('RGBA', (W0, H0 + 30), (0, 0, 0, 0)); fin.alpha_composite(sh, (0, 22)); fin.alpha_composite(out, (0, 0))
fin.save('ins/google_glass_2013.png'); print('ok')
