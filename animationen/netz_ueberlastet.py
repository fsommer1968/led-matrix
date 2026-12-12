"""Kurz vor Mitternacht fliegen ein paar Neujahrsgrüße durch die Leitung. Um Punkt null Uhr schicken alle gleichzeitig – die Briefe stauen sich, die Leitung hängt durch, und dann platzt alles auf einmal heraus."""
from basis import BUNT, klein_text
from szene import eff, szene, zwischen

NAME = "netz_ueberlastet"
TITEL = "Netz überlastet"
MODELL = "Opus 5.5"

NULL, PLATZ = 90, 170
BRIEF = (240, 240, 245)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (4, 6, 30))
        b.rechteck(0, 13, 64, 3, (215, 225, 250))
        b.rechteck(1, 6, 9, 7, (130, 100, 90))
        b.rechteck(54, 6, 9, 7, (100, 110, 140))
        b.rechteck(3, 8, 3, 2, (255, 200, 90))
        b.rechteck(57, 8, 3, 2, (255, 200, 90))
        b.rechteck(24, 0, 17, 6, (40, 40, 50))          # die Uhr


def extra(bild, f, leer):
    klein_text(bild, 25, 1, "2359" if f < NULL else "0000", (255, 80, 80) if f >= NULL and f % 10 < 5 else (255, 200, 0))
    stau = f >= NULL and f < PLATZ
    durch = round(zwischen(f, NULL, PLATZ - 10, 0, 4)) if stau else 0
    for x in range(10, 54):                             # die Leitung
        y = 7 + round(durch * (1 - ((x - 32) / 22) ** 2))
        bild.setze(x, y, (90, 90, 100))
    if f < NULL:                                        # ein paar Briefe
        for k in range(3):
            x = 10 + (f * 2 + k * 15) % 44
            bild.rechteck(x, 6, 2, 1, BRIEF)
    elif stau:                                          # der Stau
        n = min(18, (f - NULL) // 4)
        for k in range(n):
            x = 30 + (k % 6) - 2
            y = 7 + durch - 1 - k // 6
            bild.rechteck(x, y, 2, 1, BUNT[k % len(BUNT)] if k % 3 == 0 else BRIEF)
    elif f < PLATZ + 30:                                # alles kommt an
        u = f - PLATZ
        for k in range(18):
            x = round(zwischen(u, 0, 20, 30 + k % 6, 56))
            bild.rechteck(x, 7 - (k // 6) * 2 + (k % 3) - 1, 2, 1, BUNT[k % len(BUNT)])


bilder = szene("kammer", [], [eff("ausruf", NULL + 30, 14, 32, 8), eff("frage", NULL + 50, 30, 4, 0), eff("konfetti", PLATZ + 16, 40, 58, 0), eff("herz", PLATZ + 30, 30, 58, 0), eff("herz", PLATZ + 40, 30, 5, 0)],
               ende=244, hinten=hinten, extra=extra)
