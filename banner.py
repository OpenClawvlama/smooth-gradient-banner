#!/usr/bin/env python3
from PIL import Image

W, H = 1280, 400
img = Image.new("RGB", (W, H))

for x in range(W):
    r = int(30 + 200 * x / W)
    g = int(20 + 180 * (1 - x / W))
    b = int(120 + 120 * x / W)
    for y in range(H):
        img.putpixel((x, y), (r, g, b))

img.save("banner.png")
print("saved banner.png")
