#!/usr/bin/env python3
"""Prüfbogen für mehrere Animationen nebeneinander: je 22 Bilder, 4-fach vergrößert, 2 Spalten.

  python3 werkzeug/sichtbogen.py ZIEL.png NAME [NAME …]     (bis drei Namen bleiben gut lesbar)

Liest gifs/THEMA/NAME_64x16.gif. Zum Ansehen vor dem Ablegen (Read-Tool auf ZIEL.png).
"""
import os
import sys

from PIL import Image, ImageDraw, ImageSequence

LED = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(LED, "animationen"))
import ablage  # noqa: E402

s, spalten = 4, []
for n in sys.argv[2:]:
    fr = [f.convert("RGB") for f in ImageSequence.Iterator(Image.open(os.path.join(LED, ablage.gif(n))))]
    im = Image.new("RGB", (2 * (64 * s + 4), 11 * (16 * s + 4) + 14), (70, 70, 70))
    ImageDraw.Draw(im).text((4, 1), n, fill=(255, 255, 255))
    for i in range(22):
        bild = fr[min(len(fr) - 1, round((6 + i * 246 / 22) * len(fr) / 255))]
        im.paste(bild.resize((64 * s, 16 * s), 0), ((i % 2) * (64 * s + 4), 14 + (i // 2) * (16 * s + 4)))
    spalten.append(im)
g = Image.new("RGB", (sum(i.width + 10 for i in spalten), spalten[0].height))
x = 0
for i in spalten:
    g.paste(i, (x, 0))
    x += i.width + 10
g.save(sys.argv[1])
