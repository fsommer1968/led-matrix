"""So kalt ist es, dass die Henne statt eines Eis einen Eiswürfel legt, verdutzt schaut sie ihn an, legt noch einen und noch einen. Da stapeln die Küken die Würfel zu einem Iglu, und drinnen sitzen bald alle im Warmen."""
from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "eiswuerfelhenne"
TITEL = "Die Eiswürfelhenne"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCH_D = (26, 48, 128), (228, 236, 255), (140, 160, 220)
EIS, EIS_H, EIS_D = (120, 210, 255), (225, 248, 255), (66, 150, 226)
HENNE = [".r......", "rww.....", "wkw...ww", "owwwwwww", "rwwwwwww", ".wwwwww.", "..wwww..", "...o.o.."]
KUEKEN = [".yy.", "ykyo", "yyyy", ".oo."]
HF = {"r": (240, 40, 60), "w": (250, 248, 255), "k": (24, 14, 34), "o": (255, 165, 40), "y": (255, 225, 80)}
HX = 13                                                 # hier sitzt die Henne, sie schaut nach links
IX = 44                                                 # Mitte des Iglus
# Plätze der Würfel im Iglu: linke Spalte, unterste Zeile (von unten nach oben gebaut)
PLATZ = ((IX - 12, 13), (IX + 8, 13), (IX - 8, 13), (IX + 4, 13), (IX - 10, 9), (IX + 6, 9), (IX - 6, 9), (IX + 2, 9), (IX - 2, 9), (IX - 6, 5), (IX + 2, 5), (IX - 2, 5))
ERSTER, ZWEITER, KUEKEN_T, BAU, TAKT = 28, 58, 62, 76, 8
FERTIG = BAU + 12 * TAKT + 8
REIN, WARM, ENDE = FERTIG + 2, FERTIG + 22, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, SCHNEE, SCH_D)
    for k in range(5):                                  # dicke Flocken
        y = (f // 3 + 7 * k) % 18 - 2
        if y < 14:
            bild.setze((k * 13 + 6 + (f // 12 + k) % 2) % 64, y, (170, 190, 240))


def wuerfel(bild, x, y, farbe=EIS):
    x, y = round(x), round(y)
    bild.rechteck(x, y - 3, 4, 4, farbe)
    bild.rechteck(x, y, 4, 1, EIS_D)
    bild.rechteck(x, y - 3, 1, 3, EIS_H)
    bild.setze(x + 1, y - 3, EIS_H)


def henne(bild, x, y, f, links=True, friert=False, presst=False):
    z = list(HENNE)
    if zu(f, 44, 12) or presst:
        z[2] = "www...ww"
    if friert and (f // 2) % 2:
        x += 1
    if presst:
        z = z[:7]
    mal(bild, x, y, z, HF, links=not links)


def extra(bild, f, leer):
    warm = weich(f, WARM - 12, WARM)
    # die Würfel im Iglu
    for n, (x, y) in enumerate(PLATZ):
        t = BAU + TAKT * n
        if f >= t + 10:
            wuerfel(bild, x, y, EIS)
        elif f >= t:                                    # die Küken werfen ihn an seinen Platz
            bx, by = bogen((f - t) / 10, HX + 6, 13, x, y, 4)
            wuerfel(bild, bx, max(3, by))
    if f >= FERTIG:                                     # die Tür, drinnen wird es hell
        bild.rechteck(IX - 4, 8, 8, 6, (255, 170, 60) if warm > 0.5 else (24, 40, 110))
        bild.rechteck(IX - 4, 8, 8, 1, EIS_D)
    # die Henne
    if f < REIN:
        legt = any(t - 12 <= f < t for t in (ERSTER, ZWEITER)) or f >= BAU and (f - BAU) % TAKT < 4 and f < BAU + 12 * TAKT
        schaut = ERSTER + 4 <= f < ERSTER + 24
        friert = f < FERTIG and not schaut
        henne(bild, HX, 13, f, links=not schaut, friert=friert and (f // 14) % 2 == 0, presst=legt)
        if friert and (f // 6) % 3 == 0 and f < BAU:    # weißer Atem
            bild.rechteck(HX - 7, 7, 2, 1, (190, 210, 255))
    else:                                               # sie läuft ins Iglu
        p = weich(f, REIN, WARM - 4)
        x = HX + (IX - 1 - HX) * p
        if p < 1:
            henne(bild, x, 13 - (f // 4) % 2, f, links=False)
        else:
            z = [r[:6] for r in HENNE[:6]]
            if (f // 12) % 3 == 0:
                z[2] = "www..."
            mal(bild, IX - 1, 13, z, HF, links=True)
    if ERSTER <= f < BAU + 6:                           # der erste Würfel liegt hinter ihr
        fall = min(1, (f - ERSTER) / 5)
        wuerfel(bild, HX + 5, 11 + 2 * fall)
        if f < ERSTER + 6:
            ausruf(bild, HX + 1, 0)
    if ZWEITER <= f < BAU + 14:
        wuerfel(bild, HX + 10, 13)
    if ERSTER + 8 <= f < ERSTER + 24:
        frage(bild, HX + 7, 1)
    # drei Küken helfen
    if f >= KUEKEN_T:
        for n in range(3):
            x = 74 - (74 - (25 + 5 * n)) * weich(f, KUEKEN_T + 3 * n, KUEKEN_T + 18 + 3 * n)
            y = 13
            links = True
            if f < KUEKEN_T + 18 + 3 * n:
                y -= (f // 3 + n) % 2
            elif f < FERTIG:
                y -= huepft(f + 4 * n, 3, 9)
            else:                                       # hinterher ins Warme
                p = weich(f, REIN + 8 + 5 * n, WARM + 4 + 5 * n)
                if p == 1:
                    continue
                x, links = x + (IX - x) * p, False
                y -= (f // 3 + n) % 2 if p > 0 else 0
            z = list(KUEKEN)
            if zu(f, 40, 6 + 9 * n):
                z[1] = "yyyo"
            mal(bild, x, y, z, HF, links=links)
    for n, (x, y) in enumerate((PLATZ[4], PLATZ[5], PLATZ[11])):        # jedes Küken bekommt sein Fenster
        if f >= WARM + 12 + 7 * n:
            bild.rechteck(x, y - 3, 4, 4, (255, 120, 40))
            z = list(KUEKEN)
            if (f // 11 + n) % 4 == 0:
                z[1] = "yyyo"
            mal(bild, x + 2, y, z[:3] + ["yyyy"], HF, links=n == 0)
    if f >= WARM + 6:
        herz(bild, 24, 3 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
