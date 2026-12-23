"""Die Kinder schlagen Purzelbäume im Schnee, und die kleine Tanne schaut ihnen sehnsüchtig zu, da nimmt sie all ihren Mut zusammen, hopst los und überschlägt sich, dass der Schnee von den Zweigen fliegt. Beim dritten Mal landet sie kopfüber und steckt mit der Spitze im Schnee, die Kinder drehen sie wieder um, und nun ist sie ein echter Purzelbaum."""
import math

from szene import szene
from _buehne import draussen, huepft, weich
from _figurinen import KIND, KINDF, kind
from _manege import herzen
from _raffen import gerafft
from _stell import zu
from _werkbank import gedreht

NAME = "purzelbaum"
TITEL = "Der Purzelbaum"
MODELL = "Opus 5.6"

HIMMEL = (110, 172, 246)
TANNE = ["....g....", "...sgs...", "...ggg...", "..sgggs..", "..wkgwk..", ".sgggggs.", ".ggrrrgg.", "sgggggggs", "....b....", "....b...."]
TF = {"g": (0, 140, 62), "s": (255, 255, 255), "w": (255, 255, 255), "k": (10, 20, 40), "r": (240, 80, 110), "b": (120, 66, 44)}
BUNT2 = {"r": (255, 200, 40), "b": (230, 70, 140)}
R1, R2, STAUNT, MUT, S1, W1, S2, W2, S3, KOPF, HILFE, DREH, STEHT, ALLE, ENDE = 8, 24, 52, 74, 88, 106, 116, 134, 144, 164, 174, 190, 202, 218, 254
A, B1, C, D = 54, 46, 38, 30                            # hier steht die Tanne nacheinander


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def rolle(b, f, t, dauer, x0, x1, farben, links=False, versatz=0):
    """Kind schlägt einen Purzelbaum von x0 nach x1."""
    p = min(1, max(0, (f - t) / dauer))
    if p <= 0 or p >= 1:
        kind(b, x0 if p <= 0 else x1, 13, f, versatz=versatz, farben=farben, links=links)
        return
    w = 2 * math.pi * p * (1 if x1 >= x0 else -1)
    gedreht(b, x0 + (x1 - x0) * p, 10 - 1.5 * math.sin(math.pi * p), KIND, {**KINDF, **(farben or {})}, w)


def tanne(b, x, y, f, winkel=0.0, kahl=False, laune="auf"):
    z = list(TANNE)
    if kahl:
        z = [r.replace("s", "g") for r in z]
    if laune == "zu" or zu(f, 46, 14):
        z[4] = "..kkgkk.."
    elif laune == "froh":
        z[4] = "..kkgkk.." if (f // 10) % 2 else z[4]
    elif laune == "schwindel":
        z[4] = "..kwgkw.." if (f // 4) % 2 else "..wkgwk.."
    if laune in ("auf", "schwindel"):
        z[6] = ".gggrggg."
    if abs(winkel) < 0.01:
        b.figur(round(x) - 4, round(y) - 9, z, TF)
    else:
        gedreht(b, x, y - 4.5, z, TF, winkel)


def flocken(b, f, t, x):
    """Der Schnee fliegt von den Zweigen."""
    u = f - t
    if 0 <= u < 18:
        for k in range(8):
            w = k * math.pi / 4 + 0.4
            b.rechteck(round(x + (4 + u * 0.7) * math.cos(w)), round(7 + (3 + u * 0.4) * math.sin(w) + 0.02 * u * u), 1 + k % 2, 1, (255, 255, 255))


def extra(bild, f, leer):
    # die beiden Kinder
    if f < STAUNT:
        rolle(bild, f, R1, 16, 14, 24, None)
        rolle(bild, f, R2, 16, 5, 14, BUNT2, versatz=9)
    elif f < HILFE:
        froh = f < MUT or f >= S1
        kind(bild, 23 - 3 * weich(f, S2, W2), 13 - (huepft(f, 1, 8) if S1 <= f < KOPF else 0), f, froh=froh)
        kind(bild, 13 - 3 * weich(f, S2, W2), 13 - (huepft(f + 4, 1, 8) if S1 <= f < KOPF else 0), f, froh=froh, versatz=9, farben=BUNT2)
    elif f < ALLE:                                      # einer hinter dem anderen ziehen sie
        zieht = DREH - 8 <= f < STEHT
        x1 = 20 + 3 * weich(f, HILFE, DREH - 8) - 3 * weich(f, DREH, STEHT)
        x2 = 10 + 6 * weich(f, HILFE, DREH - 8) - 4 * weich(f, DREH, STEHT)
        ruck = (f // 3) % 2 if DREH - 8 <= f < DREH else 0
        kind(bild, x1 - ruck, 13 - (huepft(f, 2, 8) if f >= STEHT else 0), f, geht=f < DREH - 8, froh=f >= STEHT)
        kind(bild, x2 - ruck, 13 - (huepft(f + 4, 2, 8) if f >= STEHT else 0), f, geht=f < DREH - 8, froh=f >= STEHT, versatz=9, farben=BUNT2)
        if zieht:                                       # vier Hände packen an
            bild.rechteck(round(x1) + 3 - ruck, 10, 3, 1, KINDF["h"])
            bild.rechteck(round(x2) + 3 - ruck, 10, 2, 1, KINDF["h"])
    else:                                               # alle drei zugleich
        t = ALLE + 6
        rolle(bild, f, t, 18, 20, 28, None)
        rolle(bild, f, t, 18, 12, 18, BUNT2, versatz=9)
    # die Tanne
    if f < S1:
        h = huepft(f, 1, 7) if MUT <= f < S1 else 0
        tanne(bild, A, 13 - h, f, laune="auf")
    elif f < S2:
        p = min(1, (f - S1) / (W1 - S1))
        w = -2 * math.pi * p if p < 1 else (0.16 if (f // 4) % 2 else -0.16)
        tanne(bild, A - (A - B1) * p, 13 - 2.4 * math.sin(math.pi * p), f, w, kahl=True, laune="schwindel" if p == 1 else "auf")
    elif f < S3:
        p = min(1, (f - S2) / (W2 - S2))
        w = -2 * math.pi * p if p < 1 else (0.2 if (f // 3) % 2 else -0.2)
        tanne(bild, B1 - (B1 - C) * p, 13 - 2.4 * math.sin(math.pi * p), f, w, kahl=True, laune="schwindel" if p == 1 else "froh")
    elif f < DREH:                                      # kopfüber gelandet
        p = min(1, (f - S3) / (KOPF - S3))
        zappelt = 0.12 if p == 1 and (f // 4) % 2 else 0
        tanne(bild, C - (C - D) * p, 13 + 1.4 * p - 2.4 * math.sin(math.pi * p), f, -math.pi * 3 * p + zappelt if p < 1 else math.pi + zappelt, kahl=True, laune="schwindel" if f > KOPF else "auf")
        bild.rechteck(0, 14, 64, 1, (225, 232, 250))
        bild.rechteck(0, 15, 64, 1, (120, 136, 192))
        if p == 1:
            bild.rechteck(D - 3, 13, 7, 1, (225, 232, 250))
    elif f < STEHT:
        p = (f - DREH) / (STEHT - DREH)
        tanne(bild, D, 13 - 1.5 * math.sin(math.pi * p), f, math.pi * (1 - p), kahl=True, laune="auf")
    elif f < ALLE:
        tanne(bild, D + 4 * weich(f, STEHT, ALLE), 13 - huepft(f, 2, 9), f, kahl=True, laune="froh")
    else:
        t = ALLE + 6
        p = min(1, max(0, (f - t) / 18))
        w = 2 * math.pi * p if 0 < p < 1 else 0
        hoch = 2.4 * math.sin(math.pi * p) if 0 < p < 1 else 0
        tanne(bild, D + 4 + 10 * p, 13 - hoch, f, w, kahl=True, laune="froh")
        if p == 1:
            herzen(bild, f, t + 18, ((23, 4), (36, 5)), farbe=(240, 50, 110))
    flocken(bild, f, S1 + 4, A - 3)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
