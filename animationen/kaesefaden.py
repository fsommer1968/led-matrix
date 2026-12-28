"""Die Maus wirft ein großes Stück Löcherkäse in den Topf, und als sie ihr Brot hineintunkt und wieder herauszieht, reißt der goldene Käsefaden einfach nicht ab. Sie läuft damit einmal und noch einmal um den kahlen Christbaum, bis er eine goldene Girlande hat, und die findet der Kater so lecker, dass er sie gleich wieder abschleckt."""
import math

from szene import szene
from _form import mal, strich, zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import KATERF, WEISS, kater, maus
from _raffen import gerafft
from _rappelkiste import stube
from _setzkasten import herzchen

NAME = "kaesefaden"
TITEL = "Der Käsefaden"
MODELL = "Opus 5.6"

WAND = (74, 100, 190)
KAESE, KAESE_D, KAESE_H, TOPF, TOPF_D = (255, 210, 50), (226, 150, 30), (255, 240, 150), (226, 44, 60), (160, 20, 50)
BROT, KRUSTE = (255, 236, 196), (206, 130, 60)
GRUEN, GRUEN_H, STAMM = (0, 146, 70), (60, 206, 110), (180, 110, 70)
WIRFT, DRIN, TUNKT, ZIEHT, BAUM_, RUNDE2, RUNDE3, FERTIG, KATER_, LECKT, SATT, ENDE = 22, 36, 52, 66, 102, 122, 142, 160, 166, 180, 206, 236
TX, BX = 9, 45
HALB = (0, 1, 2, 1, 3, 4, 3, 5, 6, 5, 7)                # halbe Breite der Zweige je Zeile ab der Spitze
GIRLANDE = ((4, 3), (7, 5), (10, 7))                    # (Zeile über der Spitze, halbe Breite)


def kaesestueck(b, x, y):
    """Dreieckiges Stück Käse mit Löchern, 9 breit und 6 hoch."""
    mal(b, x, y, [".......kk", ".....kkkk", "...kkkkkk", ".kkkkkkkk", "kkdkkkdkk", "kkkkdkkkk"], {"k": KAESE, "d": KAESE_D})


def topf(b, f, voll):
    """Roter Topf auf dem Ständer mit blauer Flamme, oben blubbert der Käse."""
    b.rechteck(TX - 7, 6, 15, 1, KAESE if voll else TOPF_D)
    b.rechteck(TX - 7, 7, 15, 3, TOPF)
    b.rechteck(TX - 6, 10, 13, 1, TOPF)
    b.rechteck(TX - 5, 11, 11, 1, TOPF_D)
    b.rechteck(TX - 8, 7, 1, 1, TOPF_D)
    b.rechteck(TX + 8, 7, 1, 1, TOPF_D)
    for s in (-5, 5):
        b.rechteck(TX + s, 12, 1, 2, (170, 176, 210))
    b.rechteck(TX - 1, 12 + (f // 4) % 2, 2, 2 - (f // 4) % 2, (90, 190, 255))
    if voll:
        for k, x in enumerate((-5, 0, 4)):              # Blasen und zwei Tropfen am Rand
            if (f // 6 + k) % 3 == 0:
                b.rechteck(TX + x, 5, 2, 1, KAESE_H)
        b.rechteck(TX - 5, 7, 1, 2, KAESE)
        b.rechteck(TX + 3, 7, 1, 1, KAESE)


def brot(b, x, y):
    """Würfel Brot mit Käse an der langen Gabel."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 1, 3, 3, BROT)
    b.rechteck(x - 1, y + 1, 3, 1, KAESE)
    b.setze(x - 1, y, KAESE)


def baum(b, girlanden, f):
    for k, h in enumerate(HALB):
        b.rechteck(BX - h, 2 + k, 2 * h + 1, 1, GRUEN)
        if k in (2, 5, 8, 10):
            b.setze(BX - h, 2 + k, GRUEN_H)
            b.setze(BX + h, 2 + k, GRUEN_H)
    b.rechteck(BX - 1, 13, 3, 1, STAMM)
    for k in girlanden:                                 # die Girlande hängt in Bögen und tropft
        r, h = GIRLANDE[k]
        for dx in range(-h, h + 1):
            b.setze(BX + dx, 2 + r + (0 if abs(dx) > h // 2 else 1), KAESE if (dx + f // 8) % 5 else KAESE_H)


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    voll = f >= DRIN + 2
    # die Maus: Käse werfen, Brot tunken, laufen, zweimal um den Baum
    weg = ((ZIEHT, 22), (BAUM_, 57), (RUNDE2 - 10, 57), (RUNDE2, 33), (RUNDE3 - 10, 57), (RUNDE3, 33), (FERTIG, 26))
    x = 22 if f < ZIEHT else wegpunkt(f, weg)
    links = f < ZIEHT or BAUM_ <= f < RUNDE2 or RUNDE2 + 10 <= f < RUNDE3 or f >= RUNDE3 + 4
    hinten = BAUM_ + 2 <= f < RUNDE2 or RUNDE2 + 12 <= f < RUNDE3     # auf dem Rückweg läuft sie hinter dem Baum
    girlanden = [2] * (f >= BAUM_ - 8) + [1] * (f >= RUNDE2 + 6) + [0] * (f >= RUNDE3 - 4)
    if f >= LECKT:
        weggeleckt = (f - LECKT) // 9
        girlanden = girlanden[weggeleckt:]
    geht = ZIEHT <= f < FERTIG
    my = 13

    def zeichne_maus():
        froh = f >= SATT
        maus(bild, x, my - (huepft(f, 1, 8) if froh else 0), f, links=links, geht=geht, froh=froh, schal=(240, 60, 110))

    def faden():
        if ZIEHT - 4 <= f < FERTIG:                     # dick und golden vom Topf bis zum Brot
            bx = x + (7 if not links else -7)
            if f < BAUM_:
                strich(bild, [(TX + 4, 5), ((TX + 4 + bx) / 2, 9), (bx, 9)], KAESE, 2 if f < BAUM_ - 14 else 1)
            else:
                strich(bild, [(TX + 4, 5), (24, 10), (BX - 7, 12)], KAESE)
            brot(bild, bx, 8)

    if hinten:
        zeichne_maus()
        faden()
        baum(bild, girlanden, f)
    else:
        baum(bild, girlanden, f)
        faden()
        zeichne_maus()
    topf(bild, f, voll)
    if f < WIRFT:
        kaesestueck(bild, 19.5, 5 + (f // 8) % 2 - 1 + 1)
    elif f < DRIN:                                      # plumps, der Käse fliegt in den Topf
        p = (f - WIRFT) / (DRIN - WIRFT)
        if p < 0.8:
            kaesestueck(bild, 19.5 - 11 * p, 5 - 1.5 * math.sin(math.pi * p))
        else:
            kaesestueck(bild, 9.5, 6)
            topf(bild, f, True)
    elif f < ZIEHT - 4:                                 # das Brot an der Gabel taucht ein
        tief = wegpunkt(f, ((TUNKT - 8, 0), (TUNKT, 3), (TUNKT + 6, 3), (ZIEHT - 4, 0)))
        strich(bild, [(19, 9), (15, 3 + tief)], (190, 196, 226))
        if tief < 2.5:
            brot(bild, 14, 2 + tief)
    zeichen(bild, f, "ausruf", ZIEHT + 14, 22, 30, 0, (255, 236, 90))
    if f >= FERTIG and f < LECKT:
        for k in range(3):                              # die Girlande glänzt
            if (f // 4 + k) % 3 == 0:
                bild.rechteck(BX - 8 + 8 * k, 1 + 2 * (k % 2), 1, 1, WEISS)
        herzchen(bild, 33, 0)
    # der Kater kommt und schleckt sie wieder ab
    if f >= KATER_:
        kx = wegpunkt(f, ((KATER_, 72), (LECKT - 2, 58)))
        leckt = LECKT <= f < SATT
        kater(bild, kx, 13 - (f // 5) % 2 * leckt, f, augen="froh" if f >= LECKT else "auf", blick=-1)
        if leckt and (f // 3) % 2:
            bild.rechteck(round(kx) - 7, 9, 5, 2, (255, 110, 150))
        if f >= LECKT + 6:                              # Käse an der Schnauze
            bild.rechteck(round(kx) - 4, 10, 2, 1, KAESE)
        if f >= SATT:
            herzchen(bild, 53, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
