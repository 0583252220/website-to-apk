from PIL import Image, ImageDraw
import math

S = 1024
img = Image.new('RGB', (S, S), (10, 60, 66))
d = ImageDraw.Draw(img)
for y in range(S):
    t = y / S
    d.line([(0, y), (S, y)], fill=(int(8 + 10 * t), int(58 + 30 * t), int(66 + 26 * t)))
d.ellipse([36, 36, S - 36, S - 36], outline=(212, 164, 74), width=10)
d.ellipse([62, 62, S - 62, S - 62], outline=(212, 164, 74), width=3)

oud = Image.new('RGBA', (S, S), (0, 0, 0, 0))
o = ImageDraw.Draw(oud)
cx = 512
right = []
for i in range(101):
    v = i / 100
    y = 385 + v * 465
    half = 252 * math.sin(math.pi * (v ** 1.25)) * (0.38 + 0.62 * v)
    right.append((cx + half, y))
body = right + [(2 * cx - x, y) for x, y in reversed(right)]
o.polygon(body, fill=(178, 104, 44, 255), outline=(74, 38, 16, 255), width=12)
inner = [(cx + (x - cx) * 0.90, 618 + (y - 618) * 0.93) for x, y in body]
o.polygon(inner, fill=(233, 184, 112, 255))
for k in range(-4, 5):
    o.line([(cx + k * 14, 405), (cx + k * 42, 835)], fill=(198, 132, 64, 160), width=5)
o.polygon([(468, 410), (556, 410), (540, 175), (484, 175)], fill=(92, 50, 24, 255), outline=(54, 28, 12, 255), width=8)
o.polygon([(492, 405), (532, 405), (526, 185), (498, 185)], fill=(58, 32, 18, 255))
o.polygon([(484, 185), (540, 175), (606, 82), (560, 52)], fill=(92, 50, 24, 255), outline=(54, 28, 12, 255), width=8)
for px, py in [(520, 150), (548, 118), (574, 90)]:
    o.ellipse([px - 17, py - 17, px + 17, py + 17], fill=(212, 164, 74, 255), outline=(74, 38, 16, 255), width=5)
o.ellipse([cx - 66, 548, cx + 66, 680], fill=(62, 32, 14, 255), outline=(212, 164, 74, 255), width=10)
for a in range(0, 360, 30):
    px = cx + 48 * math.cos(math.radians(a))
    py = 614 + 48 * math.sin(math.radians(a))
    o.ellipse([px - 9, py - 9, px + 9, py + 9], fill=(212, 164, 74, 255))
for hx in (cx - 104, cx + 104):
    o.ellipse([hx - 20, 500, hx + 20, 540], fill=(62, 32, 14, 255), outline=(212, 164, 74, 255), width=6)
o.rectangle([cx - 78, 788, cx + 78, 814], fill=(62, 32, 14, 255))
for k in range(-2, 3):
    o.line([(cx + k * 20, 798), (cx + k * 11, 180)], fill=(250, 240, 210, 255), width=4)
oud = oud.rotate(-30, resample=Image.BICUBIC, center=(512, 512))
img.paste(oud, (0, 0), oud)
img.resize((512, 512), Image.LANCZOS).save('icon.png')
print('icon.png written')
