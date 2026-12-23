"""Der kleine Eisberg sieht ein Schiff kommen, holt tief Luft und taucht unter, das Schiff fährt über ihn hinweg, doch dahinter kommt gleich ein zweites, und das ist lang und länger und hört gar nicht mehr auf. Unter Wasser werden seine Backen immer dicker und röter, endlich schießt er prustend hoch, und auf seinem Kopf sitzt ein Pinguin im Gummiboot."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import PINGU, PINGUF
from _form import mal, oval
from _manege import herzen
from _raffen import gerafft
from _stell import mischen, zu

NAME = "eisberg_taucht"
TITEL = "Der Eisberg taucht unter"
MODELL = "Opus 5.6"

HIMMEL, KANTE, WASSER, TIEF = (116, 186, 250), (190, 240, 255), (22, 84, 200), (14, 58, 150)
SPIEGEL = 7                                             # Zeile der Wasserlinie
BERG = ["......ww.......", "....wwwww..ww..", "...wwwwwwwwwww.", "..wwwwwwwwwwwww", ".wwwwwwwwwwwwww", ".wwwwwwwwwwwwww", "wwwwwwwwwwwwwww", ".wwwwwwwwwwwww."]
BF, BS = (255, 255, 255), (206, 226, 250)
SIEHT, TAUCHT, UNTEN, AUF1, AB1, PRUST, DA, ENDE = 14, 30, 40, 80, 94, 176, 184, 254
CX = 32


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, SPIEGEL, HIMMEL)
        b.rechteck(0, SPIEGEL, 64, 1, KANTE)
        b.rechteck(0, SPIEGEL + 1, 64, 5, WASSER)
        b.rechteck(0, 13, 64, 3, TIEF)


def dampfer(b, x, f):
    """Kleiner roter Dampfer, 17 breit, Bug rechts."""
    x = round(x)
    b.rechteck(x - 8, 5, 17, 2, (240, 60, 70))
    b.rechteck(x - 7, 7, 15, 1, (180, 30, 60))
    b.rechteck(x + 9, 5, 1, 1, (240, 60, 70))
    b.rechteck(x - 5, 3, 9, 2, (255, 255, 255))
    for k in range(3):
        b.setze(x - 4 + 3 * k, 4, (40, 80, 170))
    b.rechteck(x - 2, 1, 2, 2, (255, 200, 50))
    for k in range(2):
        u = (f + 8 * k) % 16
        b.rechteck(round(x - 3 - u * 0.6), 0, 2, 1, (240, 244, 255))


def riese(b, bug):
    """Sehr langes Schiff, 96 breit; bug = Spalte der Spitze."""
    heck = round(bug) - 96
    bug = round(bug)
    b.rechteck(heck, 5, 96, 2, (60, 60, 170))
    b.rechteck(bug, 5, 2, 1, (60, 60, 170))
    b.rechteck(heck + 2, 7, 92, 1, (220, 50, 80))
    b.rechteck(heck + 5, 3, 82, 2, (255, 255, 255))
    b.rechteck(heck + 10, 2, 70, 1, (255, 255, 255))
    for k in range(20):
        b.setze(heck + 7 + 4 * k, 4, (255, 170, 40))
    for k in range(4):
        b.rechteck(heck + 16 + 18 * k, 0, 4, 2, (255, 90, 70))
    return heck


def boot(b, x, y, f, winkt=False):
    """Gelbes Gummiboot mit Pinguin; unterste Zeile y."""
    z = list(PINGU[:5])
    if zu(f, 50, 10) or winkt and (f // 9) % 2:
        z[2] = ".kwwwoo"
    mal(b, x + 0.5, y - 2, z, PINGUF)
    if winkt:                                           # der Flügel hängt am Körper
        o = (f // 5) % 2
        b.rechteck(round(x) - 4, y - 4 - o, 1, 2, PINGUF["k"])
        b.rechteck(round(x) - 5, y - 3 - 2 * o, 1, 2, PINGUF["k"])
    b.rechteck(round(x) - 5, y - 1, 11, 2, (255, 215, 50))
    b.rechteck(round(x) - 4, y, 9, 1, (255, 150, 40))


def berg(b, x, y, f, augen, mund, voll=0.0):
    """Eisberg, unterste Zeile y; voll = wie dick und rot die Backen sind."""
    oben = round(y) - 7
    x = round(x)
    for dy, z in enumerate(BERG):
        for dx, c in enumerate(z):
            if c == "w":
                yy = oben + dy
                c = BS if dx > 10 else BF
                if voll > 0:
                    c = mischen(c, (255, 150, 170), 0.5 * round(voll * 3) / 3)
                b.setze(x - 7 + dx, yy, mischen(c, WASSER, 0.35) if yy > SPIEGEL else c)
    g = round(voll * 3)
    if g:
        for s in (-1, 1):
            oval(b, x + s * (4 + g), oben + 5, 1 + 0.7 * g, 1 + 0.3 * g, mischen((255, 120, 140), (230, 20, 70), voll))
    k = (20, 30, 80)
    for s in (-3, 2):
        if augen == "zu" or zu(f, 54, 20) and augen != "weit":
            b.rechteck(x + s, oben + 4, 2, 1, k)
        elif augen == "fest":                           # zusammengekniffen
            b.setze(x + s + (0 if s < 0 else 1), oben + 3, k)
            b.setze(x + s + (1 if s < 0 else 0), oben + 4, k)
        else:
            b.rechteck(x + s, oben + 3, 2, 2, (255, 255, 255) if augen == "weit" else k)
            dx = {"links": 0, "weit": 0}.get(augen, None)
            if augen == "weit":
                b.setze(x + s, oben + 4, k)
            elif dx is None:
                b.setze(x + s + 1, oben + 3, (255, 255, 255))
            else:
                b.setze(x + s + 1, oben + 3, (255, 255, 255))
    if mund == "froh":
        b.setze(x - 2, oben + 5, k)
        b.setze(x + 1, oben + 5, k)
        b.rechteck(x - 1, oben + 6, 2, 1, k)
    elif mund == "auf":
        b.rechteck(x - 2, oben + 5, 4, 2, (170, 30, 80))
    elif mund == "o":
        b.rechteck(x - 1, oben + 5, 2, 2, (170, 30, 80))
    else:
        b.rechteck(x - 1, oben + 5, 2, 1, k)


def extra(bild, f, leer):
    wippt = 1 if math.sin(f * math.pi / 20) > 0.5 else 0
    # wie tief liegt er: 10 = schaut heraus, 15 = ganz unter Wasser
    y = 10 + 5 * weich(f, TAUCHT, UNTEN) - 3 * weich(f, AUF1, AUF1 + 8) + 3 * weich(f, AB1 - 4, AB1 + 4)
    voll = weich(f, UNTEN - 14, UNTEN) * 0.35 + 0.65 * weich(f, AB1 + 10, PRUST)
    if AUF1 + 2 <= f < AB1 - 6:
        voll = 0
    if f >= PRUST:
        y = 15 - 2 * min(1, (f - PRUST) / 4)
        voll = 0
    if f < SIEHT:
        a, m = "auf", "froh"
    elif f < TAUCHT:
        a, m = "weit", "o"
    elif f < AUF1 + 2:
        a, m = "fest", "zu"
    elif f < AB1 - 6:
        a, m = "weit", "o"
    elif f < PRUST:
        a, m = "fest", "zu"
    elif f < PRUST + 26:
        a, m = "weit", "auf"
    else:
        a, m = "zu" if (f // 16) % 3 == 0 else "auf", "froh"
    zittert = (f // 2) % 2 if AB1 + 44 <= f < PRUST else 0
    ruhig = f < TAUCHT or f >= PRUST + 20
    berg(bild, CX + zittert, y + (wippt if ruhig else 0), f, a, m, voll)
    # Blasen, die er nicht mehr halten kann
    if UNTEN <= f < AUF1 or AB1 + 6 <= f < PRUST:
        for k in range(3):
            u = (f + 9 * k) % 27
            if u < 14:
                bild.setze(CX + (-12, 12, 9)[k] + (u // 4) % 2, 14 - u * 0.45, KANTE)
    # die Schiffe
    x1 = -14 + 1.25 * (f - SIEHT)
    if SIEHT <= f and x1 < 76:
        dampfer(bild, x1, f)
    bug = -4 + 1.55 * (f - AUF1)
    if f >= AUF1 and bug < 164:
        heck = riese(bild, bug)
        if heck - 14 < CX and f < PRUST:                # das Gummiboot hängt hinten dran
            for k in range(1, 9):
                bild.setze(heck - k, 5, (120, 80, 60))
            boot(bild, heck - 14, SPIEGEL, f)
    if SIEHT + 2 <= f < TAUCHT:
        ausruf(bild, 42, 1)
    elif AUF1 + 4 <= f < AB1 - 4:
        ausruf(bild, 42, 0)
    # er schießt hoch, das Boot sitzt auf seinem Kopf
    if f >= PRUST:
        by = round(y + (wippt if f >= PRUST + 20 else 0)) - 7
        boot(bild, CX, by, f, winkt=f >= DA + 10)
        u = f - PRUST
        if u < 16:                                      # es spritzt
            for k in range(8):
                w = math.pi * (0.1 + 0.8 * k / 7)
                r = 6 + u * 0.9
                bild.setze(CX + 1.3 * r * math.cos(w), SPIEGEL - r * math.sin(w) * 0.8 + 0.05 * u * u, (240, 250, 255))
        if u < 24:                                      # und er prustet Wasser
            for s in (-1, 1):
                for k in range(4):
                    v = (f + 3 * k) % 12
                    bild.setze(CX + s * (8 + v), by + 5 + v * v * 0.04 - v * 0.2, KANTE)
        if u >= 34:
            herzen(bild, f, PRUST + 34, ((47, 4), (15, 4)), farbe=(240, 50, 100))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
