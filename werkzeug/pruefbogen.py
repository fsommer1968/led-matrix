#!/usr/bin/env python3
"""Prüfbogen einer fertigen Animation: 12 gleichmäßig verteilte Bilder, 5-fach vergrößert, 2 Spalten.

  python3 werkzeug/pruefbogen.py NAME [ZIELORDNER]     → ZIELORDNER/NAME_pruef.png (Standard: /tmp)

Zum Ansehen vor dem Eintragen (Read-Tool). Liest gifs/THEMA/NAME_64x16.gif.
"""
import os
import sys

from PIL import Image, ImageSequence

LED = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
name = sys.argv[1]
ziel = sys.argv[2] if len(sys.argv) > 2 else "/tmp"
sys.path.insert(0, os.path.join(LED, "animationen"))
import ablage  # noqa: E402
g = Image.open(ablage.gif(name))
fr = [f.convert("RGB") for f in ImageSequence.Iterator(g)]
wahl = [fr[i * len(fr) // 12] for i in range(12)]
s = 5
w, h = 64 * s, 16 * s
bogen = Image.new("RGB", (2 * w + 8, 6 * h + 5 * 4), (60, 60, 60))
for i, b in enumerate(wahl):
    bogen.paste(b.resize((w, h), Image.NEAREST), ((i % 2) * (w + 8), (i // 2) * (h + 4)))
pfad = os.path.join(ziel, f"{name}_pruef.png")
bogen.save(pfad)
print(pfad)
