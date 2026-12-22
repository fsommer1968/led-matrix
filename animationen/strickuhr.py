"""Die große Standuhr langweilt sich und strickt mit ihren beiden Zeigern einen bunten Schal, Streifen um Streifen wächst er zu Boden und quer durch die Stube, wickelt die Maus ein und dann den schlafenden Kater. Und als es Mitternacht schlägt, ist er fertig, und auch die Uhr hat es warm."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import scheibe, weich
from _raffen import gerafft
from _stell import zimmer, zu
from _strahlen import strahlen
from _truhe import Ausschnitt, mausvorn
from _zutaten import schlafkater, zett

NAME = "strickuhr"
TITEL = "Die Uhr strickt einen Schal"
MODELL = "Opus 5.6"

WAND = (40, 34, 104)
HOLZ, HOLZ_D, BLATT, ZIFFER, NADEL = (190, 112, 62), (124, 68, 44), (255, 246, 214), (150, 100, 80), (90, 60, 200)
BUNT = ((255, 70, 90), (255, 205, 60), (80, 210, 120), (80, 160, 255), (225, 100, 240))
UX, MX, KX = 8, 29, 49                                  # Uhr, Maus, Kater
FENSTER = (21, 1, 17, 7)
GAEHNT, STRICKT, FERTIG, SCHLAG, UMGELEGT, ENDE = 6, 26, 168, 176, 192, 254
# Weg des Schals: am Kasten hinunter und über den Boden
LANG = 58


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    x, y, b_, h = FENSTER
    for b in (bild, leer):
        b.rechteck(x - 1, y - 1, b_ + 2, h + 2, (206, 134, 74))
        b.rechteck(x, y, b_, h, (10, 16, 64))
    glas = Ausschnitt(bild, x, y, x + b_ - 1, y + h - 1)
    for sx, sy in ((23, 2), (35, 5), (30, 3)):
        glas.setze(sx, sy, (180, 190, 240))
    for n, t in enumerate((SCHLAG, SCHLAG + 14, SCHLAG + 28, SCHLAG + 42, SCHLAG + 56)):
        strahlen(glas, f, t, (26, 33, 28, 34, 25)[n], (4, 3, 5, 4, 4)[n], ((255, 250, 210), BUNT[n]), 4, (10, 16, 64), 24)
    for b in (bild, leer):
        b.rechteck(x + b_ // 2, y, 1, h, (206, 134, 74))


def uhr(b, f):
    x = UX
    b.rechteck(x - 5, 9, 11, 5, HOLZ)
    b.rechteck(x - 4, 8, 9, 1, HOLZ)
    b.rechteck(x - 6, 13, 13, 1, HOLZ_D)
    b.rechteck(x - 5, 10, 1, 3, HOLZ_D)
    b.rechteck(x + 5, 10, 1, 3, HOLZ_D)
    scheibe(b, x, 4.4, 5, HOLZ)
    scheibe(b, x, 4.4, 4, BLATT)
    for dx, dy in ((0, -4), (4, 0), (-4, 0)):
        b.setze(x + dx, 4.4 + dy, ZIFFER)
    # das Gesicht
    schlag = SCHLAG <= f < SCHLAG + 30
    if f < STRICKT - 4 and f > GAEHNT:                  # sie gähnt
        b.rechteck(x - 2, 3, 1, 1, (60, 40, 80))
        b.rechteck(x + 2, 3, 1, 1, (60, 40, 80))
        g = 1 if (f // 9) % 2 else 2
        b.rechteck(x - 1, 5, 3, g + 1, (170, 60, 80))
    else:
        if zu(f, 46, 12) or f >= UMGELEGT and (f // 10) % 2:
            b.rechteck(x - 3, 3, 2, 1, (60, 40, 80))
            b.rechteck(x + 2, 3, 2, 1, (60, 40, 80))
        else:
            b.rechteck(x - 2, 2, 1, 2, (60, 40, 80))
            b.rechteck(x + 2, 2, 1, 2, (60, 40, 80))
        if f >= FERTIG:
            b.rechteck(x - 1, 6, 3, 1, (220, 70, 90))
    # die Zeiger sind die Stricknadeln
    if f < STRICKT - 6 or f >= FERTIG:                  # sie hängen herab oder stehen auf zwölf
        if schlag or f >= FERTIG:
            b.rechteck(x, 0, 1, 5, NADEL)
        else:
            b.rechteck(x, 4, 1, 1, NADEL)
            b.linie(x, 4, x - 3, 6, NADEL)
            b.linie(x, 4, x + 3, 6, NADEL)
    else:
        k = (f // 4) % 2
        b.linie(x - 4, 4 + k, x + 2, 8, NADEL)
        b.linie(x + 4, 5 - k, x - 2, 8, NADEL)
        b.setze(x - 4, 4 + k, (255, 90, 120))
        b.setze(x + 4, 5 - k, (255, 90, 120))


def laenge(f):
    return LANG * min(1, max(0, (f - STRICKT) / (FERTIG - STRICKT)))


def farbe(q):
    return BUNT[(int(q) // 5) % 5]


def schal(b, n, rutscht):
    """n Spalten lang; die zuerst gestrickten Streifen sind am weitesten gewandert. rutscht = um so viele Spalten schon von der Uhr weg."""
    n = round(n)
    for k in range(n):                                  # k = Abstand vom losen Ende
        s = n - 1 - k + rutscht                         # Weg vom Zifferblatt aus
        c = farbe(k)
        if s < 4:                                       # vor dem Kasten herunter
            b.rechteck(UX - 2, 8 + s, 5, 1, c)
        else:
            x = UX - 2 + (s - 4)
            b.rechteck(x, 11, 1, 3, c)
    if n > 1:                                           # Fransen
        x = UX - 1 + (n - 1 - 4 + rutscht)
        if n + rutscht > 5:
            for y in (11, 13):
                b.setze(x, y, (255, 250, 230))


def extra(bild, f, leer):
    uhr(bild, f)
    n = laenge(f)
    ende = UX - 2 + n - 4                               # so weit reicht der Schal am Boden
    # Maus und Kater sitzen hinter dem Schal
    warm = ende > MX + 3
    kommt = MX - 8 < ende < MX + 6
    hoch = 2 if warm else 0
    mausvorn(bild, MX, 13 - hoch - ((f // 3) % 2 if kommt else (f // 10) % 2 if f > UMGELEGT else 0), f, froh=f > UMGELEGT, schreck=kommt)
    if not warm and (f // 2) % 2 and f < STRICKT + 60:  # noch friert sie ein wenig
        bild.setze(MX - 4, 10, (150, 190, 255))
        bild.setze(MX + 4, 10, (150, 190, 255))
    schlafkater(bild, KX, 12 if ende > KX - 4 else 13, f, links=False)
    if f < SCHLAG or f > SCHLAG + 26:
        zett(bild, f, 55, 3)
    schal(bild, n, 0)
    if kommt:
        ausruf(bild, 41, 2)
    # zuletzt ist auch der Uhr warm: der Schal liegt ihr um den Hals
    if f >= UMGELEGT - 8:
        p = weich(f, UMGELEGT - 8, UMGELEGT)
        h = round(5 * p)
        bild.rechteck(UX - h, 8, 2 * h + 1, 2, BUNT[0])
        bild.rechteck(UX - h, 9, 2 * h + 1, 1, tuple(v * 2 // 3 for v in BUNT[0]))
    if SCHLAG <= f < SCHLAG + 30:                       # es schlägt
        for s in (-1, 1):
            for k in range(2):
                if (f // 4 + k) % 2:
                    bild.rechteck(UX + s * (7 + 2 * k), 3 - k, 1, 3 + 2 * k, (255, 225, 110))
    if f > UMGELEGT + 4:
        herz(bild, 44, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
