import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
import sprites as pixels
from PIL import Image

SCALE = 8
OUT = os.path.join(pixels.HOME, "fellowship", "banners")
CAST = pixels.CAST + [pixels.DARK_LORD]

def png(rows, palette, path):
    img = Image.new("RGBA", (pixels.SIZE, pixels.SIZE), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            if c != ".":
                img.putpixel((x, y), Image.new("RGB", (1, 1), palette[c]).getpixel((0, 0)) + (255,))
    img.resize((pixels.SIZE * SCALE, pixels.SIZE * SCALE), Image.NEAREST).save(path)

pos = pixels.build_poses()
def badged(name, badge):
    mark, colors = pixels.BADGES[badge]
    rows, palette = pos[name]
    return pixels.stamp(rows, 0, 0, mark), {**palette, **colors}

os.makedirs(OUT, exist_ok=True)
for name in CAST + pixels.RARE_CAST:
    for pose in ("blocked", "done"):
        png(*badged(name, pose), os.path.join(OUT, f"{name}-{pose}.png"))
print(len(os.listdir(OUT)), "banners")
