"""Die Maus öffnet am Adventskalender ein Türchen nach dem anderen, und hinter jedem steckt nur ein rätselhaftes Stück: ein Auge, eine rote Nase, noch ein Auge. Als alle offen sind, schaut der Weihnachtsmann in voller Größe heraus und zwinkert."""
from basis import klein_text
from szene import bk, eff, gestalt, szene
from _buehne import scheibe, weich

NAME = "kalendergesicht"
TITEL = "Das Gesicht im Adventskalender"
MODELL = "Opus 5.6"

RAHMEN, SCHNEE = (0, 74, 44), (240, 245, 255)
TUEREN = [(190, 30, 45), (225, 150, 20), (40, 90, 200), (225, 150, 20), (190, 30, 45)]
HINTER, HAUT, WANGE, NASE, NASE_H = (30, 30, 100), (250, 205, 170), (255, 140, 130), (230, 50, 60), (255, 150, 150)
MUETZE, BART, BART_D, AUGE, MUND, ZUNGE, BRAUE = (215, 15, 35), (245, 248, 255), (190, 200, 230), (30, 40, 110), (120, 10, 30), (255, 110, 120), (225, 230, 245)
X0, BREIT = 2, 12                                       # erste Tür, Abstand der Türen
REIHE = [1, 2, 3, 0, 4]                                 # in dieser Reihenfolge gehen sie auf
AUF = {1: 28, 2: 66, 3: 104, 0: 134, 4: 139}
GANZ, LACHT, ZWINKER, ZURUECK, ENDE = 148, 156, 172, 204, 226


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, RAHMEN)
        b.rechteck(0, 0, 64, 1, SCHNEE)
        for n in range(5):
            tuer(b, n, 0)


def tuer(b, n, offen):
    x = X0 + BREIT * n
    b.rechteck(x, 2, BREIT - 1, 13, TUEREN[n])
    klein_text(b, x + 2 if n else x + 3, 4, str(20 + n), SCHNEE)


def gesicht(b, f):
    """Der Weihnachtsmann über die ganze Breite."""
    b.rechteck(0, 0, 64, 16, HINTER)
    lacht = f >= LACHT and (f // 5) % 2
    dy = 1 if lacht else 0
    b.rechteck(13, 0, 38, 3, MUETZE)
    b.rechteck(50, 1, 5, 2, MUETZE)                     # der Zipfel hängt nach rechts
    scheibe(b, 56, 5, 2.6, BART)
    b.rechteck(11, 2, 42, 2, BART)
    b.rechteck(13, 4, 38, 6, HAUT)
    b.rechteck(10, 6, 3, 10, BART)
    b.rechteck(51, 6, 3, 10, BART)
    b.rechteck(11, 10, 42, 6, BART)
    b.rechteck(14, 9, 7, 2, WANGE)
    b.rechteck(43, 9, 7, 2, WANGE)
    zu = f % 64 in (10, 11, 12)
    for k, ax in enumerate((16, 41)):
        if f >= ZWINKER and k == 1 and f < ZWINKER + 24 or zu:
            b.rechteck(ax, 7, 7, 1, AUGE)
            b.setze(ax - 1, 6, AUGE)
            b.setze(ax + 7, 6, AUGE)
            continue
        b.rechteck(ax, 5, 7, 4, (255, 255, 255))
        blick = schaut(f)
        b.rechteck(ax + 2 + blick, 5, 3, 4, (50, 120, 220))
        b.rechteck(ax + 3 + blick, 6, 1, 2, (10, 14, 50))
    # die Nase wackelt ein wenig, sobald ihre Tür offen ist
    nx = 32 + (1 if AUF[2] + 14 <= f < AUF[2] + 30 and (f // 4) % 2 else 0)
    scheibe(b, nx, 8, 3, NASE)
    b.rechteck(nx - 2, 6, 2, 1, NASE_H)
    b.rechteck(22, 11, 8, 1, BART_D)
    b.rechteck(35, 11, 8, 1, BART_D)
    if f >= LACHT - 6:
        b.rechteck(27, 13 - (1 if lacht else 0), 11, 2 + dy, MUND)
        b.rechteck(30, 14, 5, 1, ZUNGE)
    else:
        b.rechteck(29, 13, 7, 1, MUND)


def schaut(f):
    """Die Augen folgen der Maus."""
    m = mausx(f)
    return -1 if m < 24 else 1 if m > 42 else 0


HALT = [(0, -4), (20, 9), (48, 9), (58, 20), (86, 20), (96, 32), (124, 32), (138, 50), (ZURUECK, 50), (ENDE - 8, 68), (999, 68)]


def mausx(f):
    for (t0, a), (t1, b) in zip(HALT, HALT[1:]):
        if t0 <= f < t1:
            return a + (b - a) * (f - t0) / (t1 - t0)
    return 68


def maus(bild, f):
    x = round(mausx(f))
    laeuft = mausx(f) != mausx(f + 1)
    z, c = gestalt("maeuschen", "geht" if laeuft else "steht", (f // 4) % len(bk.FIGUREN["maeuschen"]["haltungen"]["geht"]) if laeuft else 0)
    y = 15 - len(z) + 1
    if any(0 <= f - (t + 8) < 10 for n, t in AUF.items() if n in (1, 2, 3)) or f >= GANZ and (f // 6) % 2:
        y -= 2                                          # sie hüpft vor Schreck oder Freude
    bild.figur(x, y, z, c, spiegeln=f >= GANZ)


def extra(bild, f, leer):
    kalender = [list(z) for z in bild.px]
    gesicht(bild, f)
    if f < GANZ + 10 or f >= ZURUECK:
        # was vom Kalender davor steht: Er klappt am Ende nach unten weg und kommt zur nächsten Runde wieder hoch
        fall = round(max(0, f - GANZ) ** 1.5 * 0.55) if f < ZURUECK else round(16 * (1 - weich(f, ZURUECK, ENDE - 9)))
        for y in range(16 - fall):
            for x in range(64):
                n = (x - X0) // BREIT
                if 0 <= n < 5 and f < ZURUECK and x < X0 + BREIT * n + BREIT - 1 and 2 <= y < 15:
                    if x - X0 - BREIT * n >= (BREIT - 1) * (1 - weich(f, AUF[n], AUF[n] + 10)):
                        continue                        # diese Tür steht offen
                bild.px[y + fall][x] = kalender[y][x]
    maus(bild, f)


bilder = szene("kammer", [], [eff("frage", AUF[1] + 14, 16, 26, 5), eff("frage", AUF[2] + 14, 16, 48, 5), eff("ausruf", AUF[3] + 12, 14, 30, 5)], ende=ENDE, hinten=hinten, extra=extra)
