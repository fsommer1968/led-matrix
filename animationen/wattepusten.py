"""Bär und Maus pusten auf dem Tisch einen Wattebausch hin und her, mal ist er fast beim Bären, mal fast bei der Maus. Da holt der Bär ganz besonders tief Luft, zu tief, der Wattebausch bleibt ihm am Kinn hängen, und die rote Mütze vom Haken fliegt ihm auch noch auf den Kopf, nun sieht er aus wie der Weihnachtsmann, und die Maus hüpft vor Lachen."""
from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _gestalten import huepft, maus
from _kabinett import baerseit
from _raffen import gerafft
from _stell import zimmer

NAME = "wattepusten"
TITEL = "Zu tief Luft geholt"
MODELL = "Opus 5.6"

WAND = (54, 44, 108)
TISCH, TISCH_D = (232, 146, 74), (150, 80, 36)
WATTE = [".www.", "wwwww", "wwdww", ".www."]
BART = ["wwwwww", "wwwwww", "wwwwwd", ".wwwd.", "..ww.."]
MUETZE = ["w.rr..", "wrrrr.", ".rrrrr", "wwwwww"]
WF = {"w": (255, 255, 255), "d": (190, 204, 240), "r": (235, 40, 60)}
BX, MX = 9, 54
# (Bild, ab dem gepustet wird; wer; wohin die Watte rollt)
ZUEGE = ((18, "b", 45), (46, "m", 20), (74, "b", 44), (102, "m", 31))
HOLT, FLIEGT, SITZT, LACHT, ENDE = 128, 146, 162, 172, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        b.rechteck(17, 9, 31, 1, TISCH)
        b.rechteck(17, 10, 31, 1, TISCH_D)
        for x in (19, 45):
            b.rechteck(x, 11, 1, 3, TISCH_D)
        b.rechteck(51, 10, 7, 1, TISCH)                 # der Hocker der Maus
        for x in (52, 56):
            b.rechteck(x, 11, 1, 3, TISCH_D)
        b.rechteck(60, 0, 3, 1, (255, 214, 120))        # der Haken


def watte(f):
    x = 31.0
    for t, _, ziel in ZUEGE:
        x += (ziel - x) * weich(f, t + 4, t + 24)
    return x


def extra(bild, f, leer):
    # Pusten: Striche vom Mund weg, beim Luftholen zum Mund hin
    for t, wer, _ in ZUEGE:
        if t <= f < t + 14:
            for k in range(3):
                u = (f - t) + 3 * k
                x = 16 + u if wer == "b" else 48 - u
                bild.rechteck(round(x), 5 + k, 3, 1, (150, 180, 240))
    luft = HOLT <= f < SITZT
    if luft:
        for k in range(6):
            u = ((f - HOLT) * 1.3 + 7 * k) % 30
            bild.rechteck(round(46 - u), (2, 4, 6, 8, 5, 7)[k], 3, 1, (150, 180, 240))
    # der Bär
    froh = f >= LACHT
    pustet = any(w == "b" and t <= f < t + 12 for t, w, _ in ZUEGE)
    zurueck = 2 * weich(f, HOLT, HOLT + 14) * (1 - weich(f, SITZT, SITZT + 4))
    by = 13
    bx = BX - round(zurueck) + (1 if pustet or froh and (f // 9) % 2 else 0)       # am Ende wiegt er sich
    dick = luft and f > HOLT + 6
    baerseit(bild, bx, by, f, zu_=dick or pustet, froh=froh)
    if pustet or dick:                                  # runder Mund
        bild.rechteck(bx + 3, by - 6, 2, 2, (120, 30, 50))
    if dick:                                            # der Bauch wölbt sich
        bild.rechteck(bx + 5, by - 4, 1, 3, (190, 114, 54))
    # die Watte und die Mütze am Haken
    if f < FLIEGT:
        x = watte(f)
        mal(bild, x + 0.5, 8 - (1 if f >= HOLT + 8 and (f // 2) % 2 else 0), WATTE, WF)
    elif f < SITZT:
        x, y = bogen((f - FLIEGT) / (SITZT - FLIEGT), 31, 8, 13, 9, 1.0)
        mal(bild, x + 0.5, y, WATTE, WF)
    else:
        mal(bild, bx + 4, by - 2, BART, WF)
    wackelt = (f // 2) % 2 if HOLT + 8 <= f < FLIEGT + 4 else 0
    if f < FLIEGT + 4:
        mal(bild, 61 - wackelt, 4, MUETZE, WF)
    elif f < SITZT + 4:
        x, y = bogen((f - FLIEGT - 4) / (SITZT - FLIEGT), 61, 4, 11, 3, 0.4)
        mal(bild, x, y, MUETZE, WF)
    else:
        mal(bild, bx + 2, by - 10, MUETZE, WF)
    # die Maus auf dem Hocker
    mausfroh = f >= LACHT
    if not mausfroh:
        ruck = 1 if any(w == "m" and t <= f < t + 12 for t, w, _ in ZUEGE) else 0
        maus(bild, MX - ruck, 9, f, links=True)
    else:                                               # sie hüpft vor Lachen
        maus(bild, MX, 9 - huepft(f, 2, 5), f, links=(f // 20) % 3 != 2, zu_=True)
        for k in range(2):
            u = (f + 6 * k) % 12
            bild.setze(MX + (5 + u // 4) * (1 if k else -1), 4 - u // 4, (150, 220, 255))      # Lachtränen
    if SITZT + 1 <= f < LACHT:
        ausruf(bild, 53, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
