"""Am großen Kalender geht ein winziges Türchen auf, und ein langes graues Ding kommt heraus und nimmt der Maus den Keks weg. Aus dem nächsten schaut ein Auge heraus, und aus dem dritten hängt ein Schwänzchen. Da schwingt der ganze Kalender auf wie eine einzige große Tür, und dahinter steht der Elefant und gibt ihr den Keks zurück."""
from szene import szene
from _beiwerk import ausruf, frage
from _form import oval, strich
from _fundus import ebene
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import stube
from _setzkasten import herzchen
from _stell import zu
from basis import KLEIN

NAME = "wer_wohnt_im_kalender"
TITEL = "Wer wohnt im Kalender?"
MODELL = "Opus 5.6"

WAND = (70, 64, 132)
TAFEL, RAHMEN, GOLD = (24, 124, 92), (255, 190, 80), (255, 214, 60)
TUER, TUER_H, KAMMER = (214, 44, 66), (255, 120, 120), (34, 24, 74)
GRAU, GRAU_D, ROSA, DUNKEL = (164, 182, 230), (112, 130, 190), (240, 166, 200), (20, 14, 44)
L, R = 18, 62                                           # so breit ist der Kalender
TUEREN = {"1": (20, 7), "2": (28, 1), "3": (54, 5), "4": (38, 7), "5": (45, 1)}   # linke Spalte, oberste Zeile; 7 breit, 7 hoch
AUF1, GREIFT, HAT, REIN, AUF2, AUF3, ALLES, OFFEN, GIBT, DA, ENDE = 26, 34, 50, 66, 84, 112, 146, 172, 186, 200, 276


def keks(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 2, 2, 4, (255, 190, 100))
    b.rechteck(x - 2, y - 1, 4, 2, (255, 190, 100))
    b.setze(x - 1, y - 1, (150, 74, 40))
    b.setze(x, y, (150, 74, 40))


def elefant(b, f, froh):
    """Großer Elefant, schaut nach links; ohne Rüssel."""
    for x in (36, 41, 49, 54):
        b.rechteck(x, 9, 4, 5, GRAU_D if x in (41, 49) else GRAU)
    oval(b, 47, 6.5, 11, 4.8, GRAU)
    strich(b, [(57, 5), (59, 7), (59, 10)], GRAU_D)      # das Schwänzchen mit Quaste
    b.rechteck(58, 10, 3, 2, (90, 70, 140))
    oval(b, 32, 5, 5.2, 4.6, GRAU)
    oval(b, 40, 6, 3.6, 4.6, GRAU_D)
    oval(b, 40, 6, 2.4, 3.4, ROSA)
    if froh and (f // 9) % 2 or zu(f, 54, 20):
        b.rechteck(30, 4, 3, 1, DUNKEL)
    else:
        b.rechteck(30, 3, 3, 3, (255, 255, 255))
        b.rechteck(30, 3, 2, 3, DUNKEL)
        b.setze(30, 3, (255, 255, 255))
    b.rechteck(27, 9, 3, 1, (255, 250, 235))             # Stoßzahn
    b.rechteck(31, 9, 3, 1, (230, 80, 110))


def ruessel(b, spitze, traegt):
    """Rüssel vom Kopf bis zur Spalte spitze."""
    sx = round(spitze)
    strich(b, [(27, 6), (25, 9), (min(23, sx + 2), 10)], GRAU, 2)
    if sx < 22:
        b.rechteck(sx, 10, 24 - sx, 2, GRAU)
        for x in range(sx + 2, 23, 3):
            b.setze(x, 11, GRAU_D)
    b.rechteck(sx, 9, 1, 1, GRAU)
    if traegt:
        keks(b, sx - 1, 9)


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    spitze = wegpunkt(f, ((GREIFT, 24), (HAT, 13), (HAT + 4, 13), (REIN, 26), (GIBT, 26), (DA, 13), (DA + 4, 13), (DA + 16, 22)))
    traegt = HAT <= f < DA + 2
    froh = f >= OFFEN
    # hinter dem Kalender: der Schrank mit dem Elefanten
    schrank = ebene()
    schrank.rechteck(L, 0, R - L + 1, 14, KAMMER)
    elefant(schrank, f, froh)
    if not GREIFT < f < REIN and f < GIBT:
        ruessel(schrank, 25, traegt)
    # der Kalender davor, mit Löchern, wo ein Türchen offen steht
    auf = {"1": f >= AUF1, "2": f >= AUF2, "3": f >= AUF3}
    tafel = ebene()
    tafel.rechteck(L, 0, R - L + 1, 14, RAHMEN)
    tafel.rechteck(L + 1, 1, R - L - 1, 12, TAFEL)
    for x, y in ((37, 3), (54, 2), (24, 3), (48, 10), (34, 11)):
        tafel.setze(x, y, GOLD)
    for z, (x, y) in TUEREN.items():
        if auf.get(z):
            tafel.rechteck(x - 1, y - 0, 1, 7, TUER_H)   # die Klappe steht zur Seite ab
            for py in range(y, y + 7):
                for px in range(x, x + 7):
                    tafel.px[py][px] = None
        else:
            tafel.rechteck(x, y, 7, 7, TUER)
            for dy, r in enumerate(KLEIN[z]):
                for dx, c in enumerate(r):
                    if c == "1":
                        tafel.setze(x + 2 + dx, y + 1 + dy, (255, 240, 200))
    weit = 1 - wegpunkt(f, ((ALLES, 0), (OFFEN, 1)))     # die große Tür schwingt nach rechts auf
    for y in range(14):
        for x in range(L, R + 1):
            bild.px[y][x] = schrank.px[y][x]
    breit = R - L + 1
    neu = max(2, round(breit * weit))
    for k in range(neu):
        q = min(breit - 1, int((k + 0.5) * breit / neu))
        for y in range(14):
            c = tafel.px[y][L + q]
            if c is not None and neu > 2:
                bild.px[y][R + 1 - neu + k] = c
            elif neu == 2:
                bild.px[y][R + 1 - neu + k] = RAHMEN
    if GREIFT < f < REIN or f >= GIBT:                   # der Rüssel kommt aus dem Türchen heraus
        vor = ebene()
        ruessel(vor, spitze, traegt)
        for y in range(14):
            for x in range(64 if f >= GIBT else 27):
                if vor.px[y][x] is not None:
                    bild.px[y][x] = vor.px[y][x]
    # die Maus
    hop = 0
    if HAT <= f < HAT + 12 or DA + 6 <= f:
        hop = huepft(f, 2, 9)
    maus(bild, 7, 13 - hop, f, schal=(255, 214, 60))
    if f < HAT or f >= DA + 2:
        keks(bild, 12, 9 - (hop if f >= DA + 2 else 0))
    if HAT <= f < REIN:
        ausruf(bild, 7, 1)
    elif REIN + 4 <= f < ALLES:
        frage(bild, 6, 1)
    if f >= DA + 18:
        herzchen(bild, 9, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)
