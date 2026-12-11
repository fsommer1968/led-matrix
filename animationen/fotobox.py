"""Vier Blitze in der Fotobox. Heraus kommen vier Bilder, eines alberner als das andere."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, szene, sternchen

NAME = "fotobox"
TITEL = "Die Fotobox"
MODELL = "Opus 5.5"

BLITZ = [56, 96, 136, 176]
H, B, P_, S = (235, 170, 125), (90, 45, 15), (255, 0, 160), (20, 20, 30)
FARBEN = {"h": H, "b": B, "s": S, "r": (255, 0, 0), "w": WEISS, "y": GELB, "p": (255, 90, 120), "g": (0, 210, 80), "l": (80, 190, 255), "k": (255, 0, 160)}
GESICHT = [
    ["..kkkkk..", ".kkkkkkk.", ".hhhhhhh.", ".hwshwsh.", ".hhhhhhh.", ".hrrrrrh.", "..hpph...", "...pp...."],   # Zunge
    ["...yy....", "..yrry...", ".yryyry..", ".kkkkkkk.", ".sssssss.", ".swshsws.", ".hhhhhhh.", "..hrrrh.."],   # Hütchen, Brille
    ["..kkkkk..", ".kkkkkkk.", ".hhhhhhh.", ".hshhhsh.", "hhhhhhhhh", ".sssssss.", "ss.hhh.ss", "..hrrrh.."],   # Schnurrbart
    ["w.w...w.w", "w.kkkkk.w", "wkkkkkkkw", ".hwshswh.", ".hhhrhhh.", ".hhwwwhh.", ".hhwwwhh.", "..hhhhh.."]]   # Hasenohren, Zähne


def hinten(bild, f, leer):
    an = any(0 <= f - t < 5 for t in BLITZ)
    for b in (bild, leer):                      # die Box
        b.rechteck(1, 0, 18, 14, (0, 80, 130))
        b.rechteck(1, 0, 18, 1, (0, 170, 230))
        b.rechteck(5, 3, 10, 11, (15, 15, 35))
    if an:
        bild.rechteck(5, 3, 10, 11, WEISS)


def vorhang(bild, f):
    an = any(0 <= f - t < 5 for t in BLITZ)
    for x in range(5, 15):
        c = (255, 90, 90) if x % 3 == 0 else (190, 0, 30)
        if an:
            c = (255, 200, 200) if x % 3 == 0 else (255, 140, 140)
        bild.rechteck(x, 3, 1, 8, c)
    bild.rechteck(4, 2, 12, 1, (200, 205, 225))
    for k in range(3):
        bild.setze(3, 4 + 3 * k, GELB if (f // 5 + k) % 3 else (110, 80, 0))
        bild.setze(16, 4 + 3 * k, GELB if (f // 5 + k) % 3 else (110, 80, 0))


def extra(bild, f, leer):
    for n, t in enumerate(BLITZ):               # die Bilder
        u = f - t - 6
        if u < 0:
            continue
        x = 20 + 11 * n
        y = round(max(2, 16 - u * 0.9)) if u < 20 else 2
        hopp = f // 8 % 2 if f > 214 and (f // 8 + n) % 2 else 0
        bild.rechteck(x, y - hopp, 11, 12, (40, 40, 60))
        bild.rechteck(x, y - hopp, 10, 11, WEISS)
        if u < 14:
            bild.rechteck(x + 1, y + 1, 8, 8, (70, 75, 100))
            continue
        bild.rechteck(x + 1, y + 1 - hopp, 8, 8, ((0, 70, 120), (80, 0, 110), (0, 90, 60), (120, 70, 0))[n])
        z = [r[:9] for r in GESICHT[n]]
        for dy, r in enumerate(z):
            for dx, c in enumerate(r):
                if c in FARBEN and 0 <= dx < 9:
                    xx = x + dx
                    if x + 1 <= xx <= x + 8:
                        bild.setze(xx, y + 1 + dy - hopp, FARBEN[c])
    if 34 < f < 206:
        vorhang(bild, f)
    else:
        for x in (5, 14):
            bild.rechteck(x, 3, 1, 9, (190, 0, 30))
        bild.rechteck(4, 2, 12, 1, (200, 205, 225))


bilder = szene("kammer", [
    fig("kind_pink", P(4, 70, **L), P(36, 10, **L), P(BLITZ[0], 10, bewegung="wackeln"), P(204, 10, bewegung="wackeln"), P(206, 10, haltung="jubelt", bewegung="huepfen"), P(250, 10))],
    [eff("herz", 214, 24, 14, 1)], ende=250, hinten=hinten, extra=extra)
