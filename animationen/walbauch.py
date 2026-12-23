"""Die Maus rudert mit einem winzigen Christbaum übers Meer, da schluckt sie der Wal mitsamt dem Boot, und drinnen im Bauch ist es stockdunkel, nur ein paar Augen schauen sie an. Da macht sie die Lichter am Bäumchen an, und da sitzen Pinguin, Krebs und Fisch und feiern mit, und draußen leuchtet dem Wal der ganze Bauch."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _figurinen import pinguin
from _form import mal, oval
from _gestalten import maus
from _manege import herzen, note
from _raffen import gerafft
from _stell import zu

NAME = "walbauch"
TITEL = "Weihnachten im Wal"
MODELL = "Opus 5.6"

HIMMEL, MEER, MEER_H, MEER_D = (110, 176, 246), (24, 84, 196), (120, 190, 250), (16, 56, 150)
WAL, WAL_H, WAL_B = (62, 76, 150), (100, 118, 196), (226, 234, 255)
BAUCH, RIPPE, BAUCH_L, RIPPE_L, BODEN = (52, 14, 46), (74, 24, 60), (150, 50, 84), (196, 84, 110), (110, 30, 70)
AUF, ZU, INNEN, LICHT, AUSSEN, ENDE = 44, 66, 80, 118, 194, 254
KREBS = ["r.r...r.r", "rr.k.k.rr", ".rrrrrrr.", "..rrrrr..", ".r.r.r.r."]
FISCH = ["...yy...", ".yyyyy.y", "ykyyyyyy", "yyyyyy.y", "..yy...."]


def hinten(bild, f, leer):
    for b, g in ((bild, f), (leer, 0)):
        if INNEN <= g < AUSSEN:
            hell = weich(g, LICHT, LICHT + 6) if g >= LICHT else 0
            grund, rippe = (BAUCH_L, RIPPE_L) if hell > 0.5 else (BAUCH, RIPPE)
            b.rechteck(0, 0, 64, 16, grund)
            for x in range(4, 64, 14):                  # die Rippen
                for y in range(0, 13):
                    b.setze(x + round(2.5 * math.sin(y * math.pi / 13)), y, rippe)
            b.rechteck(0, 14, 64, 2, BODEN if hell > 0.5 else RIPPE)
        else:
            b.rechteck(0, 0, 64, 10, HIMMEL)
            b.rechteck(0, 10, 64, 6, MEER)
            for x in range(0, 64, 8):
                b.rechteck((x + g // 5) % 64, 10, 3, 1, MEER_H)
                b.rechteck((x + 5 - g // 8) % 64, 13, 2, 1, MEER_D)


def boot(b, x, y, f, an, rudert=False):
    """Kleines Boot mit Christbäumchen und Maus; y = Zeile des Kiels."""
    x, y = round(x), round(y)
    b.rechteck(x - 7, y - 2, 15, 1, (214, 132, 72))
    b.rechteck(x - 6, y - 1, 13, 1, (170, 92, 50))
    b.rechteck(x - 4, y, 9, 1, (130, 66, 40))
    maus(b, x - 3, y - 3, f)
    for k in range(5):                                  # das Bäumchen
        b.rechteck(x + 4 - k // 2, y - 7 + k, 1 + 2 * (k // 2), 1, (0, 140, 60))
    b.setze(x + 4, y - 8, (255, 225, 90) if an else (120, 110, 70))
    for n, (dx, dy) in enumerate(((4, -5), (3, -3), (5, -3))):
        b.setze(x + dx, y + dy, ((255, 70, 90), (255, 220, 70), (110, 200, 255))[(n + f // 8) % 3] if an else (30, 90, 60))
    if rudert:
        s = (f // 6) % 3
        b.linie(x - 6, y - 3, x - 9 + s, y + 1, (250, 200, 120))


def wal(b, x, f, maul=0, leuchtet=False, froh=False):
    """Der Wal schaut nach links, Mitte des Leibs bei x."""
    x = round(x)
    oval(b, x, 9, 17, 6, WAL)
    oval(b, x - 2, 12, 13, 3, WAL_B)
    if leuchtet:
        oval(b, x + 1, 9, 9, 3.6, (255, 190, 70))
        oval(b, x + 1, 9, 6, 2.2, (255, 236, 150))
        for k in range(5):
            if (f // 8 + k) % 3:
                b.setze(x - 5 + 3 * k, 8 + (k % 2) * 2, ((255, 80, 100), (110, 220, 120), (100, 190, 255))[k % 3])
    # Schwanzflosse
    w = (f // 9) % 2
    b.linie(x + 15, 8, x + 20, 5 - w, WAL)
    b.linie(x + 15, 9, x + 20, 6 - w, WAL)
    b.linie(x + 15, 10, x + 20, 7 - w, WAL)
    for d in range(4):
        b.rechteck(x + 19 + d, 4 - w - d // 2, 1, 3, WAL)
        b.rechteck(x + 19 + d, 6 - w + d // 2, 1, 2, WAL)
    b.rechteck(x - 8, 4, 8, 1, WAL_H)
    if maul:                                            # weit aufgesperrt
        for k in range(12):
            h = round(maul * (1 - k / 12))
            b.rechteck(x - 17 + k, 9 - h // 2, 1, h, (130, 24, 64))
    else:
        b.linie(x - 16, 10, x - 9, 11, (30, 36, 90))
        if froh:
            b.setze(x - 8, 10, (30, 36, 90))
    if froh and (f // 10) % 2 or zu(f, 50, 9):
        b.rechteck(x - 9, 7, 3, 1, (16, 18, 50))
    else:
        b.rechteck(x - 9, 6, 2, 2, (255, 255, 255))
        b.setze(x - 9, 7, (16, 18, 50))


def hut(b, x, y, farbe):
    b.rechteck(round(x) - 1, round(y), 3, 1, farbe)
    b.setze(round(x), round(y) - 1, farbe)


def extra(bild, f, leer):
    if f < INNEN:                                       # draußen auf dem Meer
        x = 2 + 24 * weich(f, 0, AUF + 6) + 10 * weich(f, ZU - 14, ZU)
        wx = 86 - 34 * weich(f, 20, AUF + 6) - 6 * weich(f, ZU - 14, ZU)
        if f < ZU:
            boot(bild, x, 11 + (f // 10) % 2, f, False, rudert=f < AUF)
        maul = round(9 * weich(f, AUF - 10, AUF + 4)) if f < ZU else 0
        wal(bild, wx, f, maul)
        if AUF - 4 <= f < ZU - 8:
            ausruf(bild, 12, 1)
        for q in range(0, 64, 3):                       # Wellen vor dem Leib
            bild.setze((q + f // 4) % 64, 14, MEER_H)
        bild.rechteck(0, 15, 64, 1, MEER)
        return
    if f < AUSSEN:                                      # drinnen
        an = f >= LICHT
        if not an:
            for k, (x, y) in enumerate(((9, 9), (47, 11), (57, 7))):
                if f > INNEN + 8 + 5 * k and not zu(f, 34, 4 + 9 * k):
                    for s in (0, 3):
                        bild.rechteck(x + s, y, 2, 2, (255, 255, 255))
                        bild.setze(x + s + (1 if x < 30 else 0), y + 1, (24, 14, 40))
        else:
            pinguin(bild, 11, 13 - huepft(f, 2, 9), f, froh=True)
            hut(bild, 12, 5 - huepft(f, 2, 9), (255, 90, 140))
            mal(bild, 47, 13 - huepft(f + 4, 1, 8), KREBS, {"r": (255, 80, 60), "k": (24, 14, 40)})
            hut(bild, 46, 8 - huepft(f + 4, 1, 8), (110, 220, 255))
            fy = 6 + round(1.2 * math.sin(f * 0.18))
            mal(bild, 57, fy, FISCH, {"y": (255, 215, 70), "k": (24, 14, 40)})
            hut(bild, 56, fy - 5, (130, 240, 130))
            if f > LICHT + 10:
                k = f // 16
                note(bild, (20, 40)[k % 2], 2 + (f // 5) % 2, ((255, 235, 120), (150, 230, 255))[k % 2])
        boot(bild, 29, 13, f, an)
        if INNEN + 14 <= f < LICHT - 6:
            ausruf(bild, 27, 0)
        return
    # und von draußen leuchtet ihm der Bauch
    x = 36 - 5 * (f - AUSSEN) / (ENDE - AUSSEN)
    wal(bild, x, f, leuchtet=True, froh=True)
    for q in range(0, 64, 3):
        bild.setze((q + f // 4) % 64, 14, MEER_H)
    bild.rechteck(0, 15, 64, 1, MEER)
    herzen(bild, f, AUSSEN + 6, ((round(x) - 12, 3), (12, 7)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
