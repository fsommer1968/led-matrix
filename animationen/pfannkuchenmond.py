"""Der Bär wirft seinen Pfannkuchen immer höher in die Luft, beim dritten Mal bleibt er am Himmel hängen, und dafür liegt der verdutzte Mond in der Pfanne. Da wirft der Bär ihn schnell zurück, und der Pfannkuchen plumpst wieder herunter."""
import math

from szene import eff, sternchen, szene
from _buehne import draussen, huepft, scheibe, weich
from _form import oval
from _gestalten import baer
from _raffen import gerafft

NAME = "pfannkuchenmond"
TITEL = "Der Pfannkuchenmond"
MODELL = "Opus 5.6"

NACHT = (14, 22, 88)
MOND, AUGE, MUND = (255, 236, 120), (24, 18, 44), (200, 60, 60)
TEIG, KRUSTE, BUTTER = (232, 150, 60), (176, 92, 34), (255, 246, 190)
PFANNE, PFANNE_H, STIEL = (120, 132, 176), (190, 200, 235), (240, 70, 80)
BX, PX = 9, 27                                          # Bär und Mitte der Pfanne
PLATZ = (51, 5)                                         # dort steht der Mond
WURF1, WURF2, WURF3, TAUSCH, IM, RUECK, HEIM, ENDE = 26, 60, 98, 116, 134, 178, 196, 252


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=NACHT)
    for b in (bild, leer):
        for x, y in ((21, 2), (38, 11), (62, 11)):
            b.setze(x, y, (150, 162, 230))


def pfannkuchen(bild, x, y, dreh, gross=False):
    """Pfannkuchen als Scheibe, die sich im Flug überschlägt (dreh = Winkel); gross: rund von vorn."""
    if gross:
        scheibe(bild, x, y, 4.3, KRUSTE)
        scheibe(bild, x, y, 3.3, TEIG)
        for dx, dy in ((-2, -1), (1, 2), (2, -2), (-1, 2)):
            bild.setze(x + dx, y + dy, KRUSTE)
        bild.rechteck(round(x) - 1, round(y) - 1, 2, 2, BUTTER)
        return
    h = abs(math.sin(dreh)) * 2.6
    oval(bild, x, y, 5, max(0.4, h), KRUSTE)
    if h > 1:
        oval(bild, x, y, 4, h - 0.8, TEIG)
    else:
        bild.rechteck(round(x) - 4, round(y), 9, 1, TEIG)


def mond(bild, f, x, y, art, unten=16):
    """Vollmond mit Gesicht; art: ruhig, weit, froh. Zeilen ab unten bleiben frei (Pfannenrand)."""
    x, y = round(x), round(y)
    for dy in range(-4, 5):
        if y + dy < unten:
            halb = (2, 3, 4, 4, 4, 4, 4, 3, 2)[dy + 4]
            bild.rechteck(x - halb, y + dy, 2 * halb + 1, 1, MOND)
    for s in (-1, 1):
        if art == "froh" and (f // 14) % 3 or art == "ruhig" and f % 50 < 4:
            bild.rechteck(x + (1 if s > 0 else -2), y - 1, 2, 1, AUGE)
        elif art == "weit":
            bild.rechteck(x + 2 * s - (1 if s < 0 else 0), y - 2, 2, 2, (255, 255, 255))
            bild.setze(x + 2 * s, y - 1, AUGE)
        else:
            bild.rechteck(x + 2 * s, y - 2, 1, 2, AUGE)
    if art == "weit":
        bild.rechteck(x, y + 1, 1, 2 if y + 2 < unten else 1, MUND)
    else:
        bild.rechteck(x - 1, y + 1, 3, 1, MUND)
        if art == "froh":
            bild.setze(x, y + 2, MUND)


def pfanne(bild, tief):
    y = 10 + tief
    bild.rechteck(BX + 5, y, PX - 6 - BX - 5, 1, STIEL)
    bild.rechteck(PX - 6, y, 13, 1, PFANNE_H)
    bild.rechteck(PX - 5, y + 1, 11, 1, PFANNE)
    return y


def extra(bild, f, leer):
    # die Pfanne holt vor jedem Wurf nach unten aus
    tief = 0
    for t in (WURF1, WURF2, WURF3, RUECK):
        if t - 6 <= f < t:
            tief = 2
        elif t <= f < t + 4:
            tief = -2
    for t in (WURF1 + 20, WURF2 + 26, IM, HEIM + 22):
        if t <= f < t + 4:
            tief = 1
    if IM <= f < RUECK - 6:                             # der Mond ist schwer
        tief = 1 + (f // 3) % 2 if f > IM + 20 else 1
    froh = f >= HEIM + 26
    schreck = IM + 4 <= f < RUECK
    baer(bild, BX, 13 - (huepft(f, 1, 8) if froh else 0), f, froh=froh or f < WURF3 and (f // 40) % 2 == 1, schreck=schreck)
    y0 = pfanne(bild, tief)
    # der Mond
    if f < TAUSCH:
        mond(bild, f, *PLATZ, "ruhig" if f < WURF3 + 6 else "weit")
    elif f < RUECK:
        if f < IM:
            p = (f - TAUSCH) / (IM - TAUSCH)
            x = PLATZ[0] + (PX - PLATZ[0]) * p
            mond(bild, f, x, min(6, PLATZ[1] + 1 - 3.5 * math.sin(math.pi * p) + p), "weit")
        else:
            mond(bild, f, PX, y0 - 4, "weit", y0)
    else:
        p = min(1, (f - RUECK) / (HEIM - RUECK))
        x = PX + (PLATZ[0] - PX) * p
        mond(bild, f, x, 6 + (PLATZ[1] - 6) * p - 2 * math.sin(math.pi * p), "weit" if p < 1 else "froh")
    # der Pfannkuchen
    if f < WURF1:
        pfannkuchen(bild, PX, y0 - 1, 0)
    elif f < WURF3:
        t, dauer, hoch = (WURF1, 20, 6) if f < WURF2 else (WURF2, 26, 8.6)
        p = (f - t) / dauer
        if p < 1:
            pfannkuchen(bild, PX, 9 - 4 * hoch * p * (1 - p), p * math.pi * (2 if t == WURF1 else 3))
        else:
            pfannkuchen(bild, PX, y0 - 1, 0)
    elif f < TAUSCH:
        p = (f - WURF3) / (TAUSCH - WURF3)
        pfannkuchen(bild, PX + (PLATZ[0] - PX) * p, 9 + (PLATZ[1] - 9) * p - 5 * math.sin(math.pi * p * 0.9), p * math.pi * 2.5)
    elif f < HEIM:
        pfannkuchen(bild, *PLATZ, 0, True)
    elif f < HEIM + 22:
        p = (f - HEIM) / 22
        pfannkuchen(bild, PLATZ[0] + (PX - PLATZ[0]) * p, PLATZ[1] + (9 - PLATZ[1]) * p - 3 * math.sin(math.pi * p), math.pi * (0.5 + 2.5 * p))
    else:
        pfannkuchen(bild, PX, y0 - 1, 0)
        bild.rechteck(PX - 1, y0 - 2, 2, 1, BUTTER)
    for t in (TAUSCH, HEIM):                            # Zusammenstoß am Himmel
        if t <= f < t + 10:
            for k in range(6):
                w = k * math.pi / 3 + 0.3
                r = 5 + (f - t) * 0.5
                sternchen(bild, round(PLATZ[0] + r * math.cos(w)), round(PLATZ[1] + r * 0.8 * math.sin(w)), False, (255, 250, 200))


bilder = gerafft(szene("kammer", [], [eff("ausruf", IM + 4, 14, 18, 0), eff("frage", IM + 14, 18, 60, 9), eff("herz", HEIM + 30, 24, 40, 5)], ende=ENDE, hinten=hinten, extra=extra), 253)
