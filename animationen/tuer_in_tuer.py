"""Die Maus macht das Türchen auf, und dahinter ist noch ein Türchen, etwas kleiner, und dahinter noch eines und noch eines. Hinter dem allerkleinsten ist es dunkel, da geht dort ein großes grünes Auge auf und schaut heraus. Schnell schlägt die Maus ein Türchen nach dem anderen wieder zu, doch der Kater schaut schon neben ihr um die Ecke und lacht."""
from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _raritaeten import katzengesicht
from _setzkasten import herzchen, nacht

NAME = "tuer_in_tuer"
TITEL = "Hinter dem Türchen ist ein Türchen"
MODELL = "Opus 5.6"

STERNE = ((3, 3), (7, 0), (20, 4), (60, 3), (56, 9))
MX = 38                                                 # Mitte aller Türchen
# halbe Breite, oberste Zeile, Farbe des Blatts: jedes steckt im vorigen
TUER = ((16, 0, (206, 36, 62)), (12, 2, (30, 150, 90)), (8, 4, (60, 100, 240)), (5, 6, (170, 70, 210)))
AUF = (24, 58, 90, 120)                                 # dann geht das jeweilige Türchen auf
AUGE, KNALL, KATER, FROH, ENDE = 140, 178, 212, 224, 256
ZU = (KNALL + 21, KNALL + 14, KNALL + 7, KNALL)         # und hier schlägt sie es wieder zu, das kleinste zuerst
RAHMEN, DUNKEL = (255, 190, 80), (14, 10, 34)


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def tuer(b, n):
    """Rahmen von Türchen n, dahinter ist es dunkel."""
    halb, oben, _ = TUER[n]
    b.rechteck(MX - halb, oben, 2 * halb + 1, 14 - oben, RAHMEN)
    b.rechteck(MX - halb + 1, oben + 1, 2 * halb - 1, 13 - oben, DUNKEL)


def blatt(b, n, p):
    """Das Blatt von Türchen n, um den Anteil p geöffnet (0 zu, 1 ganz offen): es klappt nach links weg."""
    halb, oben, farbe = TUER[n]
    x0, breit = MX - halb + 1, 2 * halb - 1
    w = round(breit * (1 - p))
    if p < 1 and w > 0:
        b.rechteck(x0, oben + 1, w, 13 - oben, farbe)
        if w > 3:
            b.rechteck(x0 + w - 2, 9, 1, 2, (255, 224, 90))
        if p > 0:                                       # die Kante des Blatts
            b.rechteck(x0 + w - 1, oben + 1, 1, 13 - oben, tuple(c // 2 for c in farbe))


def auge(b, f):
    """Ein einziges Auge füllt das kleinste Türchen."""
    u = f - AUGE
    if u < 0:
        return
    if u < 4 or 18 <= u < 22:                           # noch zu, später ein Blinzeln
        b.rechteck(MX - 3, 11, 7, 1, (90, 200, 100))
        return
    z = [".ggggg.", "ggggggg", ".ggggg."] if u < 8 else ["..ggg..", ".ggggg.", "ggggggg", "ggggggg", ".ggggg.", "..ggg.."]
    b.figur(MX - 3, 10 if u < 8 else 8, z, {"g": (130, 255, 130)})
    blick = -2 if u > 25 else 1 if u > 12 else 0        # er schaut sich um und findet die Maus
    b.rechteck(MX + blick, 10 if u < 8 else 9, 1, 3 if u < 8 else 4, (20, 12, 40))
    if u >= 8:
        b.rechteck(MX + 1 + blick, 9, 1, 4, (20, 12, 40))
        b.setze(MX + 1 + blick, 9, (255, 255, 255))


def extra(bild, f, leer):
    if f >= KATER:                                      # der Kater schaut hinter dem Türchen hervor
        katzengesicht(bild, 52 + 7 * weich(f, KATER, KATER + 8), 13, augen="zu" if f > FROH and (f // 9) % 2 else "auf")
    offen = [weich(f, t, t + 16) - min(1, max(0, (f - z) / 6)) for t, z in zip(AUF, ZU)]
    for n in range(4):
        tuer(bild, n)
        if offen[n] <= 0:
            blatt(bild, n, 0)
            break
        if n == 3 and f < KNALL + 6:
            auge(bild, f)
    for n in range(4):                                  # die aufgehenden Blätter liegen vor allem anderen
        if 0 < offen[n] < 1:
            blatt(bild, n, offen[n])
    # die Maus klopft jedes Mal an
    x = wegpunkt(f, ((4, 5), (18, 17), (AUGE + 25, 17), (AUGE + 31, 12), (KNALL - 6, 12), (KNALL, 17)))
    y = 13
    for t in AUF:
        if t - 8 <= f < t:
            y = 13 - (2 if (f - t) % 4 < 2 else 0)
    if KNALL <= f < KNALL + 28:
        y = 13 - (1 if (f - KNALL) % 7 < 3 else 0)
    if f >= FROH + 4:
        y = 13 - huepft(f, 2, 8)
    maus(bild, x, y, f, schal=(90, 200, 255), zu_=f >= FROH + 4 and (f // 9) % 2 == 0)
    if AUGE + 25 <= f < KNALL - 4 or KATER + 4 <= f < FROH + 2:
        ausruf(bild, 12, 2)
    if f >= FROH + 4:
        herzchen(bild, 59, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
