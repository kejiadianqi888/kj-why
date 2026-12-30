# -*- coding: utf-8 -*-
"""把抠图 PNG 压缩为站内 WebP（卡片 760px / 大图 1200px），保持透明底。"""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "assets", "png")
OUT = os.path.join(ROOT, "assets", "webp")
os.makedirs(OUT, exist_ok=True)

for name in sorted(os.listdir(SRC)):
    if not name.endswith(".png"):
        continue
    stem = name[:-4]
    im = Image.open(os.path.join(SRC, name)).convert("RGBA")
    for suffix, w in (("-760", 760), ("-1200", 1200)):
        h = round(im.height * w / im.width)
        im2 = im.resize((w, h), Image.LANCZOS)
        im2.save(os.path.join(OUT, stem + suffix + ".webp"), "WEBP", quality=86, method=6)
        print(stem + suffix, w, h)
