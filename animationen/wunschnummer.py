"""Rufnummer für „Animation auf Anruf“ (pi/WUNSCH.md): Text läuft durch, dann steht die Nummer.

Die Matrix ist nach 47 Spalten um 90° gebogen. Links auf der langen Seite läuft einmal der Text durch, rechts
auf der kurzen klingelt dazu ein Telefon. Dann steht die Nummer groß in einer Zeile über beide Seiten, die
Vorwahl gelb; keine Ziffer liegt auf dem Knick. Zwei Laufschriften (je Seite eine) sahen schlechter aus:
Rechts passen nur zwei Zeichen hin (10.12.2026).

Keine Animation für den Wechselplan: Der Wächter zeigt sie mit MATRIX_HINWEIS=wunschnummer regelmäßig für
kurze Zeit. Die Rufnummer ist privat und steht nicht im Repo: lokal/wunschnummer.txt enthält eine Zeile
„Lauftext|Vorwahl Nummer“, das GIF landet in lokal/gifs/.

Erzeugen:  .venv/bin/python animationen/wunschnummer.py     → lokal/gifs/wunschnummer_64x16.gif (+ Vorschau)
"""
import os

from basis import B, GELB, MAX_BILDER, ROT, TUERKIS, Bild, speichern

NAME = "wunschnummer"
TITEL = "Rufnummer für Wünsche"
BEISPIEL = "WÜNSCHE FÜR DIE ANIMATION:|0123 456789"
LOKAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lokal")
KNICK = 47                                      # Spalten der langen Seite
LAUF = 150                                      # so viele Bilder läuft der Text, danach steht die Nummer
LUECKE = 2                                      # Spalten zwischen den Zeichen

TELEFON = ["...########...",
           ".############.",
           "####......####",
           "####.####.####",
           ".##.######.##.",
           "...###..###...",
           "..###....###..",
           "..###.##.###..",
           "..###....###..",
           "..####..####..",
           ".############.",
           ".############."]

# Ziffern der Nummer: 4×7, jede Zeile wird doppelt so hoch gezeichnet (14 Pixel); so passen zwölf nebeneinander
ZIFFERN = {z: g.split() for z, g in {
    "0": "0110 1001 1001 1001 1001 1001 0110",
    "1": "0010 0110 0010 0010 0010 0010 0111",
    "2": "0110 1001 0001 0010 0100 1000 1111",
    "3": "1110 0001 0001 0110 0001 0001 1110",
    "4": "1001 1001 1001 1111 0001 0001 0001",
    "5": "1111 1000 1110 0001 0001 1001 0110",
    "6": "0110 1000 1000 1110 1001 1001 0110",
    "7": "1111 0001 0001 0010 0010 0100 0100",
    "8": "0110 1001 1001 0110 1001 1001 0110",
    "9": "0110 1001 1001 0111 0001 0001 0110",
}.items()}

# Schrift des Lauftexts: senkrechte Striche 2 breit, jede Zeile wird doppelt so hoch gezeichnet (14 Pixel)
FETT = {z: g.split() for z, g in {
    "A": "011110 110011 110011 111111 110011 110011 110011",
    "B": "111110 110011 110011 111110 110011 110011 111110",
    "C": "011110 110011 110000 110000 110000 110011 011110",
    "D": "111100 110110 110011 110011 110011 110110 111100",
    "E": "111111 110000 110000 111110 110000 110000 111111",
    "F": "111111 110000 110000 111110 110000 110000 110000",
    "H": "110011 110011 110011 111111 110011 110011 110011",
    "I": "11 11 11 11 11 11 11",
    "L": "110000 110000 110000 110000 110000 110000 111111",
    "M": "11000011 11100111 11111111 11011011 11011011 11000011 11000011",
    "N": "1100011 1110011 1111011 1111111 1101111 1100111 1100011",
    "O": "011110 110011 110011 110011 110011 110011 011110",
    "R": "111110 110011 110011 111110 111100 110110 110011",
    "S": "011110 110011 110000 011110 000011 110011 011110",
    "T": "111111 001100 001100 001100 001100 001100 001100",
    "U": "110011 110011 110011 110011 110011 110011 011110",
    "W": "11000011 11000011 11000011 11011011 11111111 11100111 11000011",
    "Ü": "110011 000000 110011 110011 110011 110011 011110",
    ":": "00 11 00 00 00 11 00",
    " ": "000 000 000 000 000 000 000",
}.items()}


def text_lesen():
    try:
        with open(os.path.join(LOKAL, NAME + ".txt"), encoding="utf-8") as f:
            return f.read().strip().upper()
    except OSError:
        return BEISPIEL


def spalten(text):
    """Der Lauftext als Liste von Spalten (je sieben Zeichen 0/1 von oben nach unten)."""
    liste = []
    for z in text:
        liste += ["".join(s) for s in zip(*FETT[z])] + ["0000000"] * LUECKE
    return liste


def lauftext(bild, s, x0):
    for i, spalte in enumerate(s):
        if 0 <= x0 + i < KNICK:
            for y, c in enumerate(spalte):
                if c == "1":
                    bild.rechteck(x0 + i, 1 + 2 * y, 1, 2, GELB)


def nummer(bild, vorwahl, rest):
    """Die Nummer in einer Zeile über die ganze Breite; was auf den Knick fiele, rutscht dahinter."""
    x = 1
    for teil, farbe in ((vorwahl, GELB), (rest, TUERKIS)):
        for z in teil:
            if x < KNICK < x + 4:
                x = KNICK
            if x == KNICK:
                x += 1
            assert x + 4 <= B, "die Nummer ist zu lang für eine Zeile"
            for gy, zeile in enumerate(ZIFFERN[z]):
                for gx, c in enumerate(zeile):
                    if c == "1":
                        bild.rechteck(x + gx, 1 + 2 * gy, 1, 2, farbe)
            x += 5
        x += 2


def bilder(text=None):
    lauf, rufnummer = (text or text_lesen()).split("|")
    vorwahl, rest = rufnummer.split()
    s = spalten(lauf.strip())
    liste = []
    for f in range(MAX_BILDER):
        bild = Bild()
        if f < LAUF:                            # von rechts herein bis links ganz hinaus
            lauftext(bild, s, KNICK - f * (KNICK + len(s)) // LAUF)
            klingelt = f % 24 < 14 and f // 3 % 2   # zittert, Pause, zittert …
            bild.figur(KNICK + 1 + klingelt, 2, TELEFON, {"#": ROT})
        else:
            nummer(bild, vorwahl, rest)
        liste.append(bild)
    return liste


if __name__ == "__main__":
    ordner = os.path.join(LOKAL, "gifs")
    os.makedirs(ordner, exist_ok=True)
    fertig = [b.image() for b in bilder()]
    speichern(fertig, os.path.join(ordner, NAME + "_64x16.gif"))
    speichern(fertig, os.path.join(ordner, NAME + "_64x16_vorschau.gif"), faktor=8)
    print(f"{len(fertig)} Bilder")
