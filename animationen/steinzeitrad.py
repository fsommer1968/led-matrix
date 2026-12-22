"""In der Steinzeit bringt der Weihnachtsmann auf dem Mammut ein großes rundes Geschenk, der Höhlenmann hat so etwas noch nie gesehen, er setzt es als Hut auf, und er legt es als Tisch hin. Da rollt es ihm davon, der kleine Hund springt hinein und rennt, und beide haben das Rad entdeckt."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, scheibe, weich
from _form import mal
from _raffen import gerafft
from _requisiten import SANTAF
from _stell import zu

NAME = "steinzeitrad"
TITEL = "Das Geschenk aus der Steinzeit"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (70, 120, 200), (238, 243, 255), (172, 190, 236)
FELS, FELS_H, HOEHLE = (112, 108, 150), (150, 146, 188), (40, 26, 60)
STEIN, STEIN_D = (206, 210, 232), (140, 146, 184)
MANN = ["bbbbbb.", "bhhhhb.", "bhkhkb.", "bhhhhb.", "bbrrbb.", ".oodo..", "hdoooh.", ".oodo..", ".h..h.."]
MF = {"b": (120, 62, 40), "h": (245, 196, 150), "k": (24, 14, 34), "o": (255, 170, 50), "d": (150, 70, 30), "r": (210, 60, 70)}
MAMMUT = ["........bbbb...", "...bbbbbbbbbb..", "..bbbbbbbbkbb..", ".bbbbbbbbbbbbb.", ".bbbbbbbbbbbbw.", "bbbbbbbbbb.bww.", ".bbbbbbbbb.b...", ".bbb..bbb..bb..", ".bbb..bbb......"]
WF = {"b": (178, 104, 66), "k": (24, 14, 34), "w": (255, 250, 235)}
REITER = ["..rrw.", ".rrrr.", ".wwww.", ".hkhk.", ".wwww.", "rrwwrr"]
WELPE = ["h.....b.", ".h...hhh", ".hhhhhkh", ".hhhhhhn", ".hhhhh..", ".h...h.."]
HF = {"h": (255, 232, 190), "b": (190, 100, 50), "k": (24, 14, 34), "n": (60, 40, 60)}
MX = 24                                                 # hier steht der Höhlenmann
KOMMT, DA, WIRFT, FORT, PACKT, HUT0, HUT1, TISCH0, ROLLT, SPRINGT, ENDE = 4, 34, 40, 70, 62, 76, 106, 112, 142, 158, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHNEE_D)
        for k, h in enumerate((8, 11, 13, 14, 15, 15, 16, 16, 17, 17, 17, 18, 18)):    # die Höhle
            b.rechteck(0, 1 + k, h, 1, FELS)
            b.rechteck(h - 1, 1 + k, 1, 1, FELS_H)
        b.rechteck(0, 1, 8, 1, SCHNEE)
        b.rechteck(8, 2, 3, 1, SCHNEE)
        scheibe(b, 6, 10, 5, HOEHLE)
        b.rechteck(1, 12, 11, 2, HOEHLE)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHNEE_D)
    for k in range(3):                                  # Feuer in der Höhle
        h = 2 + (f // 4 + k) % 2
        bild.rechteck(4 + 2 * k, 14 - h, 2, h, (255, 110, 30))
    bild.rechteck(6, 12 - (f // 5) % 2, 2, 2, (255, 220, 70))


def rad(b, cx, cy, w, verpackt=False):
    """Steinrad mit Loch, Halbmesser 6; w = Drehwinkel."""
    r = 6
    for y in range(-7, 8):
        for x in range(-7, 8):
            d = math.hypot(x, y)
            if verpackt and d <= 5.4:
                b.setze(cx + x, cy + y, (240, 60, 90) if x and y else (255, 225, 90))
            elif not verpackt and 4.4 < d <= r + 0.3:
                q = (math.atan2(y, x) - w) / (math.pi / 3) % 1
                b.setze(cx + x, cy + y, STEIN_D if q < 0.25 else STEIN)
    if verpackt:
        b.rechteck(round(cx) - 2, round(cy) - 7, 2, 2, (255, 225, 90))
        b.rechteck(round(cx) + 1, round(cy) - 7, 2, 2, (255, 225, 90))


def mann(b, x, y, f, links=False, geht=False, froh=False, staunt=False):
    z = list(MANN)
    if zu(f, 46, 12) or froh and (f // 9) % 2:
        z[2] = "bhhhhb."
    if froh:
        z[5], z[6] = "hoodoh.", ".dooo.."
    if geht and (f // 4) % 2:
        z[-1] = "..hh..."
    mal(b, x + 0.5, y, z, MF, links)


def extra(bild, f, leer):
    # der Weihnachtsmann auf dem Mammut kommt von rechts und reitet wieder davon
    if KOMMT <= f < FORT + 34:
        x = 76 - 24 * weich(f, KOMMT, DA)
        zurueck = f >= FORT - 14
        if zurueck:
            x = 52 + 26 * weich(f, FORT - 14, FORT + 26)
        geht = f < DA or zurueck
        h = (f // 5) % 2 if geht else 0
        z = list(MAMMUT)
        if geht and (f // 5) % 2:
            z[-1] = "..bbb.bbb......"
        mal(bild, x, 13, z, WF, links=not zurueck)
        s = 1 if zurueck else -1
        zz = list(REITER)
        if WIRFT - 6 <= f < WIRFT + 8:
            zz[5] = "rrwwrh"
        mal(bild, x - 2 * s, 6 - h, zz, SANTAF, links=not zurueck)
    # der Höhlenmann
    x, y, links, geht, froh = MX, 13, False, False, False
    if f < 20:
        x, geht = 14 + (MX - 14) * weich(f, 4, 20), f > 4
    if f >= ROLLT:
        x = MX + 9 * weich(f, SPRINGT, SPRINGT + 20)
        froh = f >= SPRINGT + 12
        y = 13 - (huepft(f, 2, 8) if froh else 0)
    if TISCH0 <= f < ROLLT:
        x = MX
    mann(bild, x, y, f, links, geht, froh)
    # das Geschenk
    if WIRFT <= f < PACKT:
        p = min(1, (f - WIRFT) / 14)
        gx, gy = 46 - 8 * p, 8 - 6 * p * (1 - p)
        rad(bild, round(gx), round(gy), 0, verpackt=True)
    elif PACKT <= f < HUT0:
        u = f - PACKT
        rad(bild, 38, 8, 0)
        for k in range(6):                              # das Papier fliegt davon
            a = k * math.pi / 3
            if u < 12:
                bild.rechteck(round(38 + (6 + u * 0.7) * math.cos(a)), round(8 + (6 + u * 0.5) * math.sin(a)), 2, 1, (240, 60, 90) if k % 2 else (255, 225, 90))
    elif HUT0 <= f < TISCH0:                            # als Hut
        p = weich(f, HUT0, HUT0 + 10)
        if p < 0.6:
            rad(bild, round(38 - 14 * p / 0.6), round(8 - 4 * p / 0.6), 0)
        else:
            w = round(math.sin(f * 0.3))
            bild.rechteck(MX - 7, 5 + (1 if w > 0 else 0), 6, 2, STEIN)
            bild.rechteck(MX + 2, 5 + (1 if w < 0 else 0), 6, 2, STEIN)
            bild.rechteck(MX - 6, 5 + (1 if w > 0 else 0), 2, 1, STEIN_D)
            bild.rechteck(MX + 5, 5 + (1 if w < 0 else 0), 2, 1, STEIN_D)
    elif TISCH0 <= f < ROLLT:                           # als Tisch
        p = weich(f, TISCH0, TISCH0 + 10)
        tx, ty = 24 + 13 * p, round(5 + 5 * p)
        if p >= 1:
            bild.rechteck(35, 11, 5, 3, FELS)
        bild.rechteck(round(tx) - 6, ty, 13, 2, STEIN)
        bild.rechteck(round(tx) - 4, ty + 1, 3, 1, STEIN_D)
        bild.rechteck(round(tx) + 2, ty + 1, 3, 1, STEIN_D)
        if p >= 1:                                      # darauf ein Knochen
            bild.rechteck(35, 8, 5, 1, (255, 250, 230))
            for kx in (34, 40):
                bild.rechteck(kx, 7, 1, 1, (255, 250, 230))
                bild.rechteck(kx, 9, 1, 1, (255, 250, 230))
    elif f >= ROLLT:                                    # es rollt davon, der Hund rennt darin
        u = f - ROLLT
        if u < 16:
            rx = 37 + 13 * weich(f, ROLLT, SPRINGT)
        else:
            rx = 50 + 2.5 * math.sin((f - SPRINGT) * 0.09)
        if u < 16:
            bild.rechteck(35, 11, 5, 3, FELS)
        rad(bild, round(rx), 7, (rx - 37) / 6 + (max(0, f - SPRINGT - 8) * 0.22))
    # der kleine Hund
    if f >= ROLLT - 60:
        if f < SPRINGT:
            hx = 72 - 13 * weich(f, ROLLT - 60, ROLLT - 40)
            hy = 13
            if f >= SPRINGT - 8:
                p = (f - SPRINGT + 8) / 8
                hx, hy = 59 - 9 * p, 13 - 5 * math.sin(p * math.pi) - 2 * p
            links_ = True
        else:
            hx, hy, links_ = round(50 + 2.5 * math.sin((f - SPRINGT) * 0.09)), 10, False
        z = list(WELPE)
        if (f // 3) % 2 and (f >= SPRINGT or f < ROLLT - 40):
            z[-1] = "..h.h..."
        if zu(f, 40, 20):
            z[2] = z[2].replace("k", "h")
        mal(bild, hx, hy, z, HF, links=links_)
    if PACKT + 6 <= f < HUT0:
        frage(bild, 28, 0)
    if HUT1 - 16 <= f < HUT1 + 4:
        frage(bild, 30, 0)
    if ROLLT + 6 <= f < SPRINGT + 12:
        ausruf(bild, 27, 0)
    if f >= SPRINGT + 24:
        herz(bild, 40, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
