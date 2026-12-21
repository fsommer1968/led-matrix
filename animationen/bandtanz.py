"""Der Wichtel bekommt das große Paket nicht zugebunden, das rote Band rutscht immer wieder herunter. Da spielt er auf der Flöte, das Band richtet sich auf wie eine Schlange, tanzt im Takt und bindet sich selbst zu einer großen Schleife."""
import math

from szene import eff, szene
from _pfad import pfad
from basis import mischen

NAME = "bandtanz"
TITEL = "Das tanzende Band"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE = (10, 26, 70), (120, 60, 14), (70, 32, 6)
PAPIER, PAPIER_D, BAND, BAND_H = (0, 150, 70), (0, 95, 45), (255, 20, 40), (255, 120, 130)
FLOETE, NOTE = (255, 200, 60), (0, 255, 170)
WF = {"r": (255, 60, 0), "w": (245, 247, 255), "h": (225, 180, 150), "k": (15, 10, 25), "g": (150, 60, 230), "b": (255, 200, 0), "n": (240, 110, 90)}
# der Wichtel, 9 breit und 12 hoch, Blick nach rechts
WICHTEL = [".rr......", "wrrr.....", "..rrrr...", ".rrrrrr..", ".wwwwww..", "..hhkhh..", "..hhhhnn.", "..wwwww..", ".ggwwwg..", ".ggggggh.", ".gggggg..", ".bb..bb.."]
PX, PB, PO = 40, 18, 5                              # Paket: linke Kante, Breite, Oberkante
MITTE = PX + PB // 2
VERSUCH, FLOETET, STEHT_AUF, TANZT, BINDET, FERTIG = (22, 52), 102, 112, 130, 168, 200
ZIEHT = VERSUCH[1] + 30                             # er zieht das Band enttäuscht zurück


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, DIELE)
        b.rechteck(PX, PO, PB, 8, PAPIER)
        b.rechteck(PX - 1, PO, PB + 2, 2, PAPIER)
        b.rechteck(PX, PO + 2, PB, 1, PAPIER_D)


def strich(bild, punkte):
    """Das Band: zwei Punkte breit, mit heller Kante."""
    for (x0, y0), (x1, y1) in zip(punkte, punkte[1:]):
        n = max(1, round(max(abs(x1 - x0), abs(y1 - y0)) * 2))
        for i in range(n + 1):
            x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
            bild.setze(x, y, BAND)
            bild.setze(x + 1, y, BAND)


def am_boden(bild, x=22, breit=14):
    """Das Band liegt schlaff in Wellen am Boden."""
    bild.rechteck(x, 12, breit, 1, BAND)
    for k in range(0, breit - 3, 5):
        bild.rechteck(x + 1 + k, 11, 3, 1, BAND)
        bild.setze(x + 2 + k, 11, BAND_H)


def schlange(bild, f, hoch):
    """Das Band steht wie eine Schlange und wiegt sich, hoch Zeilen über dem Boden."""
    fuss = 28
    bild.rechteck(fuss - 5, 12, 13, 1, BAND)        # unten liegt es im Ring
    bild.rechteck(fuss - 3, 11, 9, 1, BAND)
    bild.setze(fuss - 2, 11, BAND_H)
    punkte = []
    for k in range(int(hoch) + 1):
        weit = 3.4 * (k / 11)
        punkte.append((fuss + weit * math.sin(f * 0.19 - k * 0.55), 11 - k))
    strich(bild, punkte)
    x, y = punkte[-1]                               # das Bandende als Köpfchen
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 1, 4, 2, BAND)
    bild.setze(x + 3, y - 2, BAND_H)
    bild.setze(x - 1, y - 2, BAND_H)


SCHLEIFEN = ((["xox", ".o."], 3), ([".x...x.", "xxxoxxx", ".xxoxx."], 2),
             ([".xxx...xxx.", "xxdxx.xxdxx", "xxddxoxddxx", ".xxxxoxxxx.", "...xxoxx..."], 0))


def schleife(bild, stufe, wippt=0):
    """Die Schleife oben auf dem Paket: Knoten, kleine, große Schleife."""
    zeilen, oben = SCHLEIFEN[stufe]
    links = MITTE - len(zeilen[0]) // 2
    for k, z in enumerate(zeilen):
        bild.figur(links, oben + k + (wippt if k < 2 and stufe == 2 else 0), [z], {"x": BAND, "d": (130, 0, 20), "o": BAND_H})


def extra(bild, f, leer):
    floetet = FLOETET <= f < FERTIG
    froh = f >= FERTIG + 4
    if f < VERSUCH[0]:
        am_boden(bild)
    # der Wichtel
    y = 1
    versuch = next((t for t in VERSUCH if t <= f < t + 30), None)
    weg = [(0, 5, 0), (10, 5, 0), (VERSUCH[0], 28, 0), (ZIEHT, 28, 0), (FLOETET - 4, 5, 0), (240, 5, 0)]
    x = pfad(f, weg)[0]
    laeuft = pfad(f + 1, weg)[0] != x
    links = pfad(f + 1, weg)[0] < x
    x = round(x)
    if laeuft:
        y -= (f // 3) % 2
    if froh:
        y -= round(1.4 * abs(math.sin(f * 0.25)))
    if floetet and (f // 8) % 2:                    # er wiegt sich beim Spielen
        x += 1
    zeilen = list(WICHTEL)
    bild.figur(x, y, zeilen, WF, spiegeln=links)
    if floetet:
        bild.linie(x + 8, y + 7, x + 14, y + 9, FLOETE)
        bild.setze(x + 10 + (f // 5) % 3, y + 7, WF["h"])
        bild.rechteck(x + 7, y + 9, 3, 1, WF["g"])
        bild.setze(x + 10, y + 9, WF["h"])
    if froh:
        for ax, s in ((x + 1, -1), (x + 6, 1)):
            bild.linie(ax, y + 8, ax + 2 * s, y + 5, WF["g"])
            bild.setze(ax + 2 * s, y + 4, WF["h"])
    # das Band
    if f < VERSUCH[0]:
        pass                                        # liegt noch am Boden
    elif versuch is not None:
        u = f - versuch
        if u < 18:                                  # er zieht es über das Paket
            p = min(1, u / 10)
            breit = round(18 * p)
            bild.linie(x + 7, y + 9, PX - 1, PO - 1, BAND)
            bild.setze(x + 7, y + 9, WF["h"])
            bild.rechteck(PX - 1, PO - 1, breit + 1, 1, BAND)
            if p == 1:
                bild.rechteck(PX + PB, PO - 1, 2, 4, BAND)
        else:                                       # und es rutscht wieder herunter
            p = (u - 18) / 12
            bild.rechteck(round(PX + 2 - 2 * p), round(PO - 1 + (12 - PO + 1) * p * p), 14, 1, BAND)
    elif f < FLOETET - 4:                           # er schleift es hinter sich her
        bild.linie(x + 7, y + 9, x + 12, 12, BAND)
        bild.rechteck(x + 12, 12, 11, 1, BAND)
    elif f < STEHT_AUF:
        am_boden(bild)
    elif f < BINDET:
        schlange(bild, f, pfad(f, [(STEHT_AUF, 0, 0), (TANZT, 9.5, 0), (BINDET, 9.5, 0)])[0])
    else:                                           # es schwingt sich hinüber und bindet sich um das Paket
        p = min(1, (f - BINDET) / (FERTIG - BINDET))
        if p < 0.45:
            q = p / 0.45
            n = 16
            anfang, ende = max(0, q * 1.5 - 0.5), min(1, q * 1.4)
            punkte = []
            for k in range(n + 1):
                w = anfang + (ende - anfang) * k / n
                punkte.append((27 + (MITTE - 28) * w, 11 - (8 * w + 14 * w * (1 - w)) + 0.7 * math.sin(k + f * 0.4)))
            strich(bild, punkte)
        senk = min(8, max(0, round((p - 0.3) / 0.25 * 8)))
        bild.rechteck(MITTE - 1, PO, 2, senk, BAND)
        quer = min(PB // 2, max(0, round((p - 0.5) / 0.2 * PB / 2)))
        if quer:
            bild.rechteck(MITTE - quer, PO + 4, 2 * quer, 2, BAND)
        if p > 0.7:
            schleife(bild, 0 if p < 0.8 else 1 if p < 0.92 else 2, (f // 6) % 2 if froh else 0)
        if FERTIG <= f < FERTIG + 16:
            for k in range(8):
                w = k * math.pi / 4
                r = 6 + (f - FERTIG) / 2.5
                bild.setze(MITTE + r * 1.5 * math.cos(w), 5 + r * 0.7 * math.sin(w), (255, 230, 120))
    # die Töne schweben zum Band
    if floetet:
        for k in range(3):
            u = (f - FLOETET - k * 14) % 42
            if f - FLOETET >= k * 14 and u < 34:
                nx, ny = 20 + u * 0.55, 5 - u * 0.1 + math.sin(u * 0.4)
                hell = mischen(WAND, NOTE if k % 2 else (255, 220, 90), 1 if u < 24 else 0.6)
                bild.rechteck(round(nx), round(ny) + 1, 2, 1, hell)
                bild.rechteck(round(nx) + 1, round(ny) - 1, 1, 2, hell)
                bild.setze(round(nx) + 2, round(ny) - 1, hell)


bilder = szene("kammer", [],
    [eff("frage", VERSUCH[1] + 20, 14, 42, 0), eff("herz", FERTIG + 12, 30, 27, 4)],
    ende=240, hinten=hinten, extra=extra)
