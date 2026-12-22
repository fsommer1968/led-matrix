"""Im Schnee stecken lauter rosa Zuckerstangen, und die Maus schleckt eine nach der anderen weg. Die letzte reißt ein Auge auf, denn sie ist der Hals eines Flamingos, der empört aufsteht und der Maus dann lachend eine echte Zuckerstange reicht."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import anteil, strich
from _stell import platzer, stell, zu

NAME = "flamingostange"
TITEL = "Die falsche Zuckerstange"
MODELL = "Opus 5.6"

HIMMEL = (20, 40, 104)
ROSA, ROSA_D, WEISS, SCHWARZ = (255, 90, 160), (215, 50, 120), (255, 255, 255), (20, 10, 25)
STANGEN = (14, 25, 36)                                  # linke Kante der Schäfte
FX = 47                                                 # hier steckt der Hals des Flamingos
SCHLECKT = (26, 54, 82, 112)
ZUCKT, AUF, STEHT, SCHIMPFT, REICHT, GIBT, FREUT, ENDE = 118, 128, 154, 158, 176, 210, 216, 252


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def stange(bild, x, y=13, kopf=5):
    """Zuckerstange: Schaft zwei Pixel breit, Haken nach links; oben auf Zeile kopf."""
    ort = [(x, k) for k in range(kopf + 1, y + 1)] + [(x - 1, kopf), (x - 2, kopf), (x - 3, kopf + 1), (x - 3, kopf + 2)]
    for n, (px, py) in enumerate(ort):
        farbe = ROSA if (n // 2) % 2 else WEISS
        bild.rechteck(px, py, 2 if n < y - kopf else 1, 1 if n < y - kopf else 2, farbe)


def flamingo(bild, f):
    if f < ZUCKT + 4:                                   # sieht aus wie die anderen
        w = 0
        stange(bild, FX, 13, 5)
        return
    p = weich(f, AUF, STEHT)
    if f < AUF:                                         # er schüttelt sich, das Auge geht auf
        w = (f // 2) % 2
        stange(bild, FX + w, 13, 5)
        bild.rechteck(FX - 3 + w, 5, 3, 3, ROSA)
        bild.rechteck(FX - 3 + w, 5, 2, 2, WEISS)
        bild.setze(FX - 3 + w, 6, SCHWARZ)
        return
    # der Leib steigt aus dem Schnee
    tief = round(6 * (1 - p))
    zeter = SCHIMPFT <= f < REICHT
    leib = 7 + tief
    for bx in (FX + 4, FX + 7):
        bild.rechteck(bx, leib + 3, 1, max(0, 14 - leib - 3), (255, 150, 60))
    bild.rechteck(FX + 1, leib, 10, 2, ROSA)
    bild.rechteck(FX + 2, leib + 2, 8, 2, ROSA)
    bild.rechteck(FX + 4, leib + 1, 6, 1, ROSA_D)
    bild.rechteck(FX + 11, leib + 1, 1, 2, ROSA_D)
    if zeter and (f // 4) % 2:                          # er schlägt mit den Flügeln
        bild.rechteck(FX + 5, leib - 4, 2, 5, ROSA_D)
        bild.rechteck(FX + 7, leib - 5, 2, 5, ROSA)
    bild.rechteck(FX, 14, 13, 1, (225, 232, 250))
    # Hals und Kopf; beim Reichen beugt er sich hinüber
    beugt = weich(f, REICHT, REICHT + 10) * (1 - weich(f, GIBT + 6, GIBT + 16))
    taucht = 5 * beugt * (1 - weich(f, REICHT + 11, REICHT + 20))
    nick = (f // 6) % 2 if zeter or f >= FREUT else 0
    kx, ky = round(FX - 3 - 4 * beugt), round(1 + 3 * beugt + taucht) + nick + max(0, tief - 2)
    strich(bild, [(FX + 1, leib + 1), (FX, leib - 1), (FX + 1 - round(beugt), min(leib - 1, ky + 3)), (kx + 3, ky + 1)], ROSA, 2)
    bild.rechteck(kx, ky, 4, 3, ROSA)
    froh = f >= FREUT
    if zu(f, 40) or froh and (f // 12) % 3 == 0:
        bild.setze(kx + 1, ky + 1, ROSA_D)
    else:
        bild.rechteck(kx, ky, 2, 2, WEISS)
        bild.setze(kx, ky + 1, SCHWARZ)
    offen = zeter and (f // 4) % 2
    bild.rechteck(kx - 2, ky + 1, 2, 2, WEISS)          # der gebogene Schnabel
    bild.rechteck(kx - 2, ky + 3, 2, 1, SCHWARZ)
    if offen:
        bild.rechteck(kx, ky + 3, 2, 1, (255, 210, 60))
    if REICHT + 11 <= f < GIBT:                         # er zieht eine echte Zuckerstange aus dem Schnee
        hoch = weich(f, REICHT + 11, REICHT + 20)
        q = weich(f, REICHT + 20, GIBT)
        stange(bild, round(FX - 7 - 12 * q), 13 - round(3 * math.sin(math.pi * q)), round(12 - 7 * hoch - 3 * math.sin(math.pi * q)))


def maus(bild, f):
    x, y, h, links = -6, 13, "steht", False
    ziele = [sx - 6 for sx in STANGEN] + [FX - 6]
    halt = SCHLECKT
    if f < halt[0]:
        x = -6 + (ziele[0] + 6) * weich(f, 4, halt[0] - 4)
        h = "geht" if f < halt[0] - 4 else "steht"
    elif f < ZUCKT:
        n = max(k for k in range(4) if f >= halt[k])
        x = ziele[n]
        if n < 3 and f >= halt[n] + 16:                 # im Bogen über den Haken zur nächsten
            p = (f - halt[n] - 16) / (halt[n + 1] - halt[n] - 16)
            x, y = ziele[n] + (ziele[n + 1] - ziele[n]) * p, 13 - 32 * p * (1 - p)
        elif (f // 4) % 2:                              # schleck, schleck
            bild.rechteck(x + 4, 9, 2, 1, (255, 60, 80))
            x -= 0.4
    elif f < REICHT:                                    # huch!
        p = weich(f, ZUCKT + 4, ZUCKT + 16)
        x, y, h = ziele[3] - 20 * p, 13 - 28 * p * (1 - p), "schreck"
    else:
        x = 21
        if f >= GIBT:
            if f >= FREUT and (f // 6) % 2:
                y -= 1
            elif (f // 4) % 2:
                bild.rechteck(x + 4, 9, 2, 1, (255, 60, 80))
    stell(bild, "maeuschen", x, y, h, f // 4, links)


def extra(bild, f, leer):
    for n, x in enumerate(STANGEN):                     # beim Schlecken wird die Stange immer kürzer
        rest = 8 * (1 - anteil(f, SCHLECKT[n] + 3, SCHLECKT[n] + 17))
        if rest >= 1:
            stange(bild, x, 13, round(13 - rest))
    if f >= GIBT:
        stange(bild, FX - 19)
    flamingo(bild, f)
    platzer(bild, f, AUF, FX + 4, 12, WEISS, 9, 12)
    maus(bild, f)


bilder = szene("kammer", [], [eff("herz", SCHLECKT[0] + 2, 14, 5, 5), eff("herz", SCHLECKT[1] + 2, 14, 17, 4), eff("herz", SCHLECKT[2] + 2, 14, 28, 4), eff("ausruf", ZUCKT + 4, 20, 32, 1),
                              eff("herz", FREUT, 32, 35, 4)], ende=ENDE, hinten=hinten, extra=extra)
