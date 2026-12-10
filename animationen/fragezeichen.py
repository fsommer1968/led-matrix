"""Viele bunte Fragezeichen, die in einer Welle auf und ab hüpfen: „Das habe ich nicht verstanden.“

Keine Animation für den Wechselplan: pi/matrix_wunsch.py zeigt sie eine Minute lang, wenn es einen
Wunsch vom Anrufbeantworter nicht erkennt. Nur 48 Bilder, damit sie schnell hochgeladen ist.

Erzeugen:  .venv/bin/python animationen/fragezeichen.py     → gifs/fragezeichen_64x16.gif
"""
import math
import os

from basis import Bild, regenbogen

NAME = "fragezeichen"
TITEL = "Fragezeichen (Wunsch nicht erkannt)"
BILDER = 48
ZEICHEN = [".#####.", "##...##", "##...##", ".....##", "....##.", "...##..", "...##..", ".......", "...##..", "...##.."]


def bilder():
    liste = []
    for f in range(BILDER):
        bild = Bild()
        for i in range(6):
            y = 3 + round(2.9 * math.sin(2 * math.pi * (f / BILDER * 2 - i / 6)))
            bild.figur(3 + i * 10, y, ZEICHEN, {"#": regenbogen(i * 60 + f * 360 / BILDER)})
        liste.append(bild)
    return liste


if __name__ == "__main__":
    ziel = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gifs", NAME + "_64x16.gif")
    erst, *rest = [b.image() for b in bilder()]
    erst.save(ziel, save_all=True, append_images=rest, duration=60, loop=0)
