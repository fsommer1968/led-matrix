"""Die Maus lässt ein Sternchen ein Haus in den Nachthimmel zeichnen, in einem einzigen Zug, acht Striche, und bei jedem hüpft sie. Kaum sitzt der letzte, geht im Haus das Licht an, die Tür geht auf, und heraus kommt der Nikolaus und schenkt ihr ein Päckchen, denn es war das Haus vom Nikolaus."""
from szene import szene
from _beiwerk import herz
from _buehne import NACHT, draussen, weich
from _figurinen import paket, stern
from _form import strich
from _gestalten import huepft, maus
from _raffen import gerafft
from _spielkiste import niko, vieleck
from _stell import mischen
from _truhe import Ausschnitt

NAME = "haus_vom_nikolaus"
TITEL = "Das ist das Haus vom Nikolaus"
MODELL = "Opus 5.6"

BL, BR, TL, TR, SPITZE = (27, 13), (45, 13), (27, 5), (45, 5), (36, 0)
ZUG = (BL, TL, SPITZE, TR, TL, BR, BL, TR, BR)          # acht Striche in einem Zug
START, TAKT, MX = 14, 12, 8
FERTIG = START + 8 * TAKT                               # 110
LICHT, TUER, KOMMT, DA, GIBT, HAT, ENDE = 116, 130, 146, 170, 176, 182, 254
STRICH, WAND = (255, 236, 150), (206, 100, 40)


def hinten(bild, f, leer):
    draussen(bild, leer)
    for b in (bild, leer):
        for x, y in ((17, 3), (52, 1), (60, 10)):
            b.setze(x, y, (150, 160, 210))


def extra(bild, f, leer):
    # das Haus: erst nur Striche, dann geht das Licht an
    an = weich(f, LICHT, LICHT + 8)
    if an > 0:
        vieleck(bild, [(27, 5), (36, 0), (46, 5), (46, 14), (27, 14)], mischen(NACHT, WAND, round(an * 4) / 4))
    n, u = divmod(max(0, f - START), TAKT)
    stift = BL
    for k in range(8):
        a, e = ZUG[k], ZUG[k + 1]
        if k < n:
            if k not in (4, 6) or f < LICHT + 6:        # im Licht verschwindet das Kreuz
                strich(bild, [a, e], STRICH)
            stift = e
        elif k == n and f >= START:
            p = min(1, u / (TAKT - 3))
            stift = a[0] + (e[0] - a[0]) * p, a[1] + (e[1] - a[1]) * p
            strich(bild, [a, stift], STRICH)
    if f >= FERTIG:                                     # der Stern fliegt an den Himmel
        q = weich(f, FERTIG, LICHT + 6)
        stift = BR[0] + (56 - BR[0]) * q, BR[1] + (4 - BR[1]) * q
    if f >= 6:
        stern(bild, stift[0], max(1, min(12, stift[1])), gross=False, farbe=(255, 200, 60) if f < FERTIG else (255, 225, 90))
    # die Tür geht auf, und der Nikolaus tritt heraus
    if f >= TUER - 4:
        halb = round(4 * weich(f, TUER, TUER + 10))
        bild.rechteck(32, 6, 9, 8, (170, 40, 60))
        bild.setze(39, 10, (255, 220, 90))
        for x in (29, 42):                              # Fensterchen neben der Tür
            bild.rechteck(x, 8, 2, 3, (255, 236, 150))
        if halb:
            bild.rechteck(36 - halb, 6, 2 * halb + 1, 8, (110, 50, 30))
        nx = 36 - 16 * weich(f, KOMMT, DA)
        ziel = Ausschnitt(bild, 36 - halb, 6, 36 + halb, 13) if f < KOMMT else bild
        if halb:
            niko(ziel, nx, 13, f, links=True, geht=KOMMT < f < DA, froh=f >= HAT, stab=False)
        if f >= KOMMT + 8:
            bild.rechteck(round(nx) + 3, 7, 1, 7, (255, 210, 60))
            bild.rechteck(round(nx) + 3, 6, 2, 1, (255, 210, 60))
        if KOMMT + 2 <= f < GIBT:                       # er trägt das Päckchen und stellt es ab
            paket(bild, nx - 5, 12, 4, 3, (70, 130, 255), (255, 225, 90))
        elif f >= GIBT:
            paket(bild, 15, 12 + round(weich(f, GIBT, GIBT + 4)), 4, 3, (70, 130, 255), (255, 225, 90))
    # die Maus hüpft bei jedem Strich
    hoch = 0
    if START <= f < FERTIG:
        hoch = huepft(u, 2, TAKT)
    elif f >= HAT + 4:
        hoch = huepft(f, 2, 9)
    maus(bild, MX, 13 - hoch, f, zu_=f >= HAT + 4 and (f // 9) % 2)
    if f >= HAT + 8:
        herz(bild, 8, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
