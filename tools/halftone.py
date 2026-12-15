# Clean Warcraft backdrops: subtle stone/parchment grain and a soft faction glow.
# No oversized symbols: terminal text stays the focus.
import os, random
from PIL import Image, ImageDraw, ImageFilter

W, H = 2400, 1400
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backgrounds", "warcraft")
THEMES = {
    "dark": dict(paper="#1b0d0b", grain="#2a1410", glow="#8f1e14", rim="#c24522"),
    "light": dict(paper="#eef2f6", grain="#d7e2ee", glow="#8fb0d8", rim="#d0b45a"),
}


def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def mix(a,b,t): return tuple(round(a[i]+(b[i]-a[i])*t) for i in range(3))


def draw(name, t):
    paper, grain, glow = rgb(t["paper"]), rgb(t["grain"]), rgb(t["glow"])
    rnd = random.Random(4242 if name == "dark" else 2424)
    img = Image.new("RGB", (W, H), paper)
    d = ImageDraw.Draw(img)
    # Fine stone/parchment grain: low-contrast short strokes, not a repeating motif.
    for _ in range(5200):
        x, y = rnd.randrange(W), rnd.randrange(H)
        length = rnd.randint(2, 9)
        shade = mix(paper, grain, rnd.uniform(0.08, 0.30))
        d.line((x, y, min(W-1, x+length), y), fill=shade, width=1)
    # Visible faction glow in the bottom-right corner: concentric gradients.
    cx, cy = int(W*0.92), int(H*0.86)
    for i in range(19, -1, -1):
        r = 110 + i * 105
        a = (1 - i/20) ** 1.5 * 0.85
        col = mix(paper, glow, a)
        d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=col)
    edge = mix(paper, rgb(t["rim"]), 0.18)
    d.rectangle((18, 18, W-19, H-19), outline=edge, width=3)
    return img


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, t in THEMES.items():
        draw(name, t).save(os.path.join(OUT, f"{name}.png"))
        print("wrote", name)
