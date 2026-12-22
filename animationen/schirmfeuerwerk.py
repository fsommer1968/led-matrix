"""An Silvester regnet es in Strömen, und keine Rakete will fliegen. Da spannt ein Kind seinen bunten Schirm auf, dann noch eines, und von oben gesehen gehen im Regen lauter Schirme auf wie ein großes Feuerwerk."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import weich
from _stell import stell

NAME = "schirmfeuerwerk"
TITEL = "Das Schirmfeuerwerk"
MODELL = "Opus 5.6"

HIMMEL, STRASSE, STRASSE_H, REGEN, PLATZ = (34, 40, 76), (90, 96, 130), (130, 138, 176), (110, 140, 200), (22, 26, 58)
FARBEN = [((255, 60, 80), (255, 190, 200)), ((255, 205, 50), (255, 120, 40)), ((70, 220, 120), (225, 255, 210)), ((80, 170, 255), (235, 245, 255)), ((255, 100, 220), (150, 70, 255)), ((255, 140, 40), (255, 235, 120))]
KINDER = [("kind_rot", 14, 1), ("kind_gelb", 32, 0), ("kind_pink", 55, 4)]
PFFT, AUF, OBEN, UNTEN, ENDE = 18, 50, 82, 160, 196     # Rakete zischt nicht, Schirme, Blick von oben, wieder unten
# von oben: (Bild, x, y, Halbmesser, Farbe)
SCHIRME = [(3, 14, 5, 4, 1), (9, 32, 8, 5, 0), (15, 50, 5, 4, 4), (23, 23, 12, 3, 3), (28, 42, 12, 3, 2), (33, 5, 11, 4, 5), (38, 59, 11, 4, 3), (43, 23, 3, 3, 2), (47, 41, 2, 3, 5)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        if b is bild and OBEN <= f < UNTEN:
            b.rechteck(0, 0, 64, 16, PLATZ)
            continue
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, STRASSE_H)
        b.rechteck(0, 15, 64, 1, STRASSE)


def regen(bild, f, n=7):
    for k in range(n):
        x = (k * 23 + 5) % 64
        y = (k * 7 + f * 1.1) % 20 - 3
        if bild.hole(x, y) == HIMMEL:
            bild.rechteck(x, round(y), 1, 2, REGEN)
            if y > 11:
                bild.rechteck(x - 1, 13, 3, 1, REGEN)


def schirm_seite(bild, x, unten, q, c):
    """Ein aufgespannter Schirm von der Seite; q = 0 zu bis 1 offen, unten = Zeile der Hand."""
    a, b = FARBEN[c]
    if q <= 0:
        bild.rechteck(x, unten - 4, 1, 5, a)
        bild.setze(x, unten + 1, (220, 200, 160))
        return
    bild.rechteck(x, unten - 4, 1, 5, (220, 200, 160))
    halb = round(6 * q)
    oben = unten - 7
    for k, h in enumerate((0.35, 0.75, 1, 1)):
        w = round(halb * h)
        bild.rechteck(x - w, oben + k, 2 * w + 1, 1, a)
        for dx in range(-w, w + 1):
            if abs(dx) in (3, 4) and k:
                bild.setze(x + dx, oben + k, b)
    bild.setze(x, oben - 1, b)


def unten(bild, f):
    froh = f >= UNTEN
    for n, (name, x, c) in enumerate(KINDER):
        auf = AUF + 9 * n
        offen = 1 if froh else weich(f, auf, auf + 4)
        h = "steht"
        y = 13
        if froh:
            y -= (f // 6 + n) % 2
        elif f < AUF and n != 1 and f >= PFFT + 14:
            y = 13
        stell(bild, name, x, y, h, 0, n == 2)
        hx = x + (3 if n != 2 else -4)
        schirm_seite(bild, hx, y - 3 if offen > 0 else y - 1, offen, c)
        if 0 <= f - auf < 8:                            # plopp
            for k in range(5):
                w = math.pi + k * math.pi / 4
                r = 7 + (f - auf) * 0.7
                bild.setze(hx + r * math.cos(w), 5 + r * 0.7 * math.sin(w), (255, 255, 255))
    if f < AUF + 20:                                    # die nasse Rakete macht nur pft
        kippt = weich(f, PFFT + 12, PFFT + 18)
        if kippt < 0.5:
            bild.rechteck(23, 8, 2, 1, (255, 70, 80))
            bild.rechteck(23, 9, 2, 3, (240, 240, 250))
            bild.rechteck(24, 12, 1, 2, (190, 130, 70))
        else:
            bild.rechteck(21, 13, 4, 1, (240, 240, 250))
            bild.rechteck(25, 13, 2, 1, (255, 70, 80))
            bild.rechteck(19, 13, 2, 1, (190, 130, 70))
        if PFFT <= f < PFFT + 26:                       # ein müdes Wölkchen
            u = f - PFFT
            for k in range(3):
                bild.rechteck(24 + (k * 2 + u // 4) % 5 - 2, 12 - u // 3 - k, 2, 1, (170, 175, 200)) if 12 - u // 3 - k > 0 else None


def oben(bild, f):
    """Von hoch oben: runde Schirme gehen auf und drehen sich."""
    u0 = f - OBEN
    for k in range(6):                                  # Regentropfen machen Ringe in den Pfützen
        t = (f + k * 7) % 42
        x, y = (k * 19 + 7) % 64, (k * 7 + 3) % 16
        if t < 8:
            c = (70, 86, 140)
            if t < 3:
                bild.setze(x, y, c)
            else:
                for dx, dy in ((2, 0), (-2, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, c)
    for t, cx, cy, r, c in SCHIRME:
        u = u0 - t
        if u < 0:
            bild.rechteck(cx, cy, 2, 1, (60, 70, 120)) if u0 >= 0 else None
            continue
        a, b = FARBEN[c]
        q = weich(u, 0, 7)
        rad = r * q + (0.8 if 5 <= u < 9 else 0)
        dreh = (u // 9) * 0.39
        for y in range(int(cy - rad - 1), int(cy + rad + 2)):
            for x in range(int(cx - rad - 1), int(cx + rad + 2)):
                d = math.hypot(x - cx, y - cy)
                if d <= rad + 0.3:
                    w = (math.atan2(y - cy, x - cx) + dreh) / (math.pi / 4)
                    bild.setze(x, y, a if math.floor(w) % 2 else b)
        bild.setze(cx, cy, (255, 255, 255))
        if 3 <= u < 12:                                 # wie eine Rakete, die aufblüht
            for k in range(8):
                w = k * math.pi / 4 + 0.4
                bild.setze(cx + (rad + 1 + (u - 3) * 0.4) * math.cos(w), cy + (rad + 1 + (u - 3) * 0.4) * math.sin(w), mischen(PLATZ, a, 1 if u < 8 else 0.5))


def extra(bild, f, leer):
    if OBEN <= f < UNTEN:
        oben(bild, f)
    else:
        unten(bild, f)
        regen(bild, f)


bilder = szene("kammer", [], [eff("herz", UNTEN + 5, 24, 42, 10)], ende=ENDE, hinten=hinten, extra=extra)
