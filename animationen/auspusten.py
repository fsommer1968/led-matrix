"""Die Maus holt ganz tief Luft und pustet am Heiligen Abend ihre Kerze aus, doch der Wind saust weiter und löscht auch die Fenster im Haus, die Laterne, die Sterne und zuletzt den Mond. Stockdunkel ist es, nur zwei Augen schauen erschrocken heraus, da saugt sie alles wieder ein, und eins nach dem anderen geht wieder an."""
import math

from basis import mischen
from szene import szene
from _beiwerk import herz
from _buehne import huepft, scheibe, weich
from _raffen import gerafft
from _stell import zu

NAME = "auspusten"
TITEL = "Einmal zu kräftig gepustet"
MODELL = "Opus 5.6"

HIMMEL, DUNKEL = (36, 62, 150), (4, 5, 16)
SCHNEE, SCHATTEN = (214, 224, 250), (116, 134, 196)
KERZE, HAUS1, HAUS2, LAMPE, MOND = 17, 27, 35, 46, 57
STERNE = ((22, 3), (40, 2), (49, 4))
HOLT, PUSTET, WEHT, DUNKEL_AB, SCHAUT, SAUGT, HELL, STUELPT, ENDE = 14, 44, 50, 104, 112, 136, 192, 206, 254
# so weit nach rechts ist der Wind gekommen (Spalte) – beim Einsaugen läuft alles rückwärts
REIHE = ((KERZE, "kerze"), (HAUS1, "f1"), (HAUS2, "f2"), (40, "sterne"), (LAMPE, "lampe"), (MOND, "mond"))


def an(f, was):
    n = [w for _, w in REIHE].index(was)
    aus = WEHT + 9 * n
    ein = SAUGT + 6 + 9 * (len(REIHE) - 1 - n)
    return f < aus or f >= ein


def helligkeit(f):
    return sum(an(f, w) for _, w in REIHE) / len(REIHE)


def ton(f, farbe):
    h = helligkeit(f)
    return mischen(DUNKEL, farbe, h) if h < 1 else farbe


def hinten(bild, f, leer):
    for b, g in ((bild, f), (leer, 0)):
        b.rechteck(0, 0, 64, 14, ton(g, HIMMEL))
        b.rechteck(0, 14, 64, 1, ton(g, SCHNEE))
        b.rechteck(0, 15, 64, 1, ton(g, SCHATTEN))


def extra(bild, f, leer):
    # Sterne und Mond
    if an(f, "sterne"):
        for k, (x, y) in enumerate(STERNE):
            bild.setze(x, y, (255, 250, 200) if (f // 11 + k) % 4 else (190, 200, 240))
    if an(f, "mond"):
        scheibe(bild, MOND, 4, 3, (255, 226, 110))
        for dx in (-1, 1):
            bild.setze(MOND + dx, 3, (150, 90, 30))
        bild.rechteck(MOND - 1, 6, 3, 1, (150, 90, 30))
        for dx in (-2, 2):
            bild.setze(MOND + dx, 5, (150, 90, 30))
    # das Haus
    wand, dach = ton(f, (176, 72, 70)), ton(f, (240, 245, 255))
    bild.rechteck(24, 7, 17, 7, wand)
    for k in range(3):
        bild.rechteck(23 + 2 * k, 6 - k, 19 - 4 * k, 1, dach)
    for x, w in ((HAUS1, "f1"), (HAUS2, "f2")):
        bild.rechteck(x - 1, 8, 4, 4, (255, 214, 90) if an(f, w) else ton(f, (70, 40, 80)))
        bild.rechteck(x + 1, 8, 1, 4, ton(f, (120, 60, 60)))
    # die Laterne
    bild.rechteck(LAMPE, 7, 1, 7, ton(f, (130, 136, 180)))
    bild.rechteck(LAMPE - 1, 4, 3, 3, (255, 226, 120) if an(f, "lampe") else ton(f, (70, 80, 110)))
    bild.rechteck(LAMPE - 1, 3, 3, 1, ton(f, (150, 156, 200)))
    # die Kerze auf dem Hocker
    bild.rechteck(KERZE - 2, 12, 6, 1, ton(f, (200, 130, 80)))
    bild.setze(KERZE - 2, 13, ton(f, (200, 130, 80)))
    bild.setze(KERZE + 3, 13, ton(f, (200, 130, 80)))
    bild.rechteck(KERZE, 9, 2, 3, ton(f, (240, 60, 70)))
    if an(f, "kerze") and f < STUELPT + 8:
        weg = 1 if PUSTET - 2 < f < WEHT else 0
        bild.setze(KERZE + weg, 8, (255, 150, 40))
        bild.setze(KERZE + 1 + weg, 8, (255, 150, 40))
        bild.setze(KERZE + (f // 5) % 2 + weg, 7, (255, 230, 110))
        bild.setze(KERZE + (f // 5) % 2 + weg * 2, 6, (255, 230, 110))
    # die Maus: holt Luft, pustet, erschrickt, saugt
    tief = weich(f, HOLT, PUSTET - 4) if f < PUSTET else 1 - weich(f, PUSTET, WEHT + 40) if f < SCHAUT else 0.15 + 0.85 * weich(f, SAUGT, HELL) if f < HELL + 4 else 1 - weich(f, HELL + 4, HELL + 14)
    r = 2.2 + 1.7 * tief
    mx, my = 6, 13 - r
    fell = ton(f, (196, 200, 226))
    rosa = ton(f, (255, 120, 160))
    if DUNKEL_AB <= f < SAUGT + 6:                      # nur noch die Augen
        gross = 2 if f > SCHAUT else 1
        if not zu(f, 30, 4):
            for x in (5, 9):
                bild.rechteck(x, 8, 2, gross, (255, 255, 255))
                bild.setze(x + (1 if (f // 8) % 2 else 0), 8 + gross - 1, (20, 20, 60))
        return
    froh = f > HELL + 14
    h = huepft(f, 2, 9) if f > STUELPT + 14 else 0
    my -= h
    scheibe(bild, mx, my, r, fell)
    kopf = round(my - r)                                # Ohren, Auge, Schnauze
    for x in (mx - 2, mx + 1):
        bild.rechteck(round(x), kopf - 1, 2, 2, rosa)
    bild.rechteck(mx - 5, 13 - h, 2, 1, rosa)
    auge = round(my - 0.5)
    if not (zu(f, 44, 6) or PUSTET <= f < WEHT + 20 or froh and (f // 9) % 2):
        bild.setze(mx + 2, auge, (18, 12, 34))
        bild.setze(mx, auge, (18, 12, 34))
    pustet = PUSTET <= f < WEHT + 44
    saugt = SAUGT <= f < HELL + 2
    sx = round(mx + r) + (1 if pustet or saugt else 0)
    bild.setze(sx, auge + 1, (255, 90, 130))
    # der Wind
    if pustet or saugt:
        for k in range(5):
            weit = 58
            u = ((f * 2.1 + 13 * k) % weit) if pustet else weit - ((f * 2.1 + 13 * k) % weit)
            x = sx + 2 + u
            grenze = (f - PUSTET) * 2.4 if pustet else 99
            if u < grenze:
                y = 7 + 4 * math.sin(k * 2.3) - (3 if u > 34 else 0)
                for q in range(4):
                    bild.setze(x + q, y + (1 if q in (1, 2) else 0), (200, 225, 255) if q < 3 else (130, 160, 220))
    # zuletzt nimmt sie lieber das Löschhütchen
    if f >= STUELPT:
        p = weich(f, STUELPT, STUELPT + 10)
        y = 1 + 7 * p
        for k in range(3):
            bild.rechteck(KERZE - (k > 0), round(y) - 2 + k, 2 + 2 * (k > 0), 1, (255, 215, 80))
        for k in range(6):
            bild.setze(KERZE - 1 - k, round(y) - 1 + round(k * 0.4), (225, 170, 60))
        if f > STUELPT + 14:
            herz(bild, 11, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
