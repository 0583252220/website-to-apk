from PIL import Image
import glob

src = glob.glob('*.webp')[0]
img = Image.open(src).convert('RGBA')
w, h = img.size
side = min(w, h)
left = (w - side) // 2
top = (h - side) // 2
img = img.crop((left, top, left + side, top + side))
img.resize((512, 512), Image.LANCZOS).save('icon.png')
print('icon.png written from', src, img.size)
