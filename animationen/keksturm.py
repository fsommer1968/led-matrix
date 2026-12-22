"""Die Maus sitzt auf einem Turm aus Keksen und reicht doch nicht ganz an den Stern, vor Kummer knabbert sie einen Keks nach dem anderen, sinkt immer tiefer und wird kugelrund. Doch nun kann sie hüpfen wie ein Ball und springt bis zum Stern hinauf."""
from szene import eff, szene
from _figurinen import stern
from _form import oval
from _stell import zimmer, zu

NAME = "keksturm"
TITEL = "Der Keksturm"
MODELL = "Opus 5.6"

WAND = (44, 26, 96)
KEKSE = (((214, 134, 64), (255, 240, 220)), ((226, 150, 76), (255, 90, 130)), ((206, 124, 56), (255, 240, 220)), ((226, 150, 76), (110, 210, 255)))
FELL, FELL_D, ROSA, AUGE = (190, 194, 216), (150, 154, 184), (255, 130, 165), (15, 12, 30)
TX, SX, SY = 17, 45, 3                                  # Turm und Stern
REICHT, KUMMER, FRISST, TAKT = 14, 48, 60, 22
HUEPFT = FRISST + 4 * TAKT + 12                         # 160
SPRUENGE = ((0, 12, 2.5, TX, 24), (12, 26, 4, 24, 33), (26, 42, 5, 33, 42))
HAT, ENDE = HUEPFT + 34, 250


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def maus(bild, x, unten, r, f, kaut=False, froh=False, quetsch=0):
    """Maus von der Seite als kleiner Ball mit Halbmesser r; unten = unterste Zeile."""
    rx, ry = r + 0.3 + 0.4 * quetsch, r - 0.4 * quetsch
    cy = unten - ry
    oval(bild, x, cy, rx, ry, FELL)
    if r > 2.6:                                         # heller Bauch
        oval(bild, x + 0.5, unten - 1.2, rx * 0.5, 0.9, (228, 231, 244))
    oben, vorn = round(cy - ry), int(x + rx + 0.2)
    bild.rechteck(round(x) - 2, oben - 1, 2, 2, ROSA)   # Ohren
    bild.rechteck(round(x) + 1, oben - 1, 2, 2, ROSA)
    auge = oben + (1 if r < 2.6 else 2)
    nase = vorn + 1
    while nase > x and bild.hole(nase - 1, auge + 1) not in (FELL, (228, 231, 244)):
        nase -= 1
    bild.setze(nase, auge + 1, ROSA)
    if froh or zu(f, 46):
        bild.rechteck(vorn - 2, auge, 2, 1, FELL_D)
    else:
        bild.setze(vorn - 1, auge, AUGE)
    if kaut:
        bild.setze(vorn - 1, auge + 2, (150, 50, 80))
    hinten_ = round(x - rx)
    for k in range(3):                                  # Schwanz
        bild.setze(hinten_ - 1 - k, round(unten) - (k + f // 10) % 2, ROSA)


def keks(bild, x, y, n, breit=9):
    farbe, guss = KEKSE[n]
    bild.rechteck(x - breit // 2, y - 1, breit, 2, farbe)
    if breit > 4:
        bild.rechteck(x - breit // 2 + 1, y - 1, breit - 2, 1, guss)


def extra(bild, f, leer):
    # wie viele Kekse sind schon weg?
    u = f - FRISST
    weg = min(4, max(0, u // TAKT)) if u >= 0 else 0
    p = (u % TAKT) / TAKT if u >= 0 and weg < 4 else 0
    rest = 4 - weg
    for k in range(rest):                               # der oberste wird zuerst gegessen
        breit = max(1, 9 - 2 * int(p * 5)) if k == rest - 1 and p else 9
        keks(bild, TX, 13 - 2 * k, k, breit)
    if f < HAT:                                         # der Stern an seinem Faden
        bild.rechteck(SX, 0, 1, 1, (200, 200, 230))
        stern(bild, SX, SY, kern=(255, 255, 255) if (f // 10) % 3 == 0 else (255, 250, 200))
    r = 1.8 + 0.45 * (weg + p)
    unten = 13 - 2 * rest + (2 if p > 0.8 else 0)
    kaut = 0 < p < 0.8 and (f // 3) % 2 == 0
    if REICHT <= f < KUMMER - 6:                        # streckt sich nach dem Stern
        hoch = 1 if ((f - REICHT) // 5) % 2 else 0
        maus(bild, TX + 2, unten - hoch, r, f)
        bild.rechteck(TX + 5, unten - hoch - 2, 2, 1, FELL)
    elif f < HUEPFT:
        maus(bild, TX, unten, r, f, kaut=kaut)
        if 0 < p < 0.8:                                 # Krümel
            for k in range(3):
                g = ((f + 4 * k) % 12) / 12
                bild.setze(TX + 5 + 3 * g, unten + 1 - 2 * g + 5 * g * g + k % 2, KEKSE[0][0])
    else:
        v = f - HUEPFT
        x, hoch, q = SPRUENGE[-1][4], 0, 0
        for t0, t1, h, x0, x1 in SPRUENGE:
            if t0 <= v < t1:
                s = (v - t0) / (t1 - t0)
                x, hoch = x0 + (x1 - x0) * s, 4 * h * s * (1 - s)
                q = 1 if s < 0.12 or s > 0.9 else 0
        if v >= SPRUENGE[-1][1]:                        # hüpft vor Freude weiter
            w = (v - SPRUENGE[-1][1]) % 14 / 14
            hoch = 9 * w * (1 - w)
            q = 1 if hoch < 0.6 else 0
        maus(bild, x, 13 - round(hoch), r, f, froh=f >= HAT, quetsch=q)
        if f >= HAT:                                    # den Stern hält sie vor sich
            z = min(1, (f - HAT) / 8)
            stern(bild, x + 8, SY + (13 - round(hoch) - 4 - SY) * z)


bilder = szene("kammer", [], [eff("frage", KUMMER - 6, 16, 25, 1), eff("ausruf", HUEPFT - 11, 12, 24, 5), eff("herz", HAT + 14, 24, 34, 4), eff("stern", HAT + 2, 14, 58, 3)], ende=ENDE, hinten=hinten, extra=extra)
