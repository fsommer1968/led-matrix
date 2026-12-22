"""Der Rabe sitzt mit einem großen Käse im Schnabel auf dem Ast, unten verbeugt sich der Fuchs und klatscht, bis der geschmeichelte Rabe den Schnabel aufmacht und singt. Der Käse fällt, der Fuchs sperrt schon das Maul auf, da saust die Maus auf dem Schlitten vorbei, und der Käse landet genau vor ihr."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _manege import FUCHSF, herzen, note
from _raffen import gerafft
from _requisiten import KAESE, KAESEF
from _stell import zu

NAME = "rabenkaese"
TITEL = "Der Rabe, der Fuchs und die Schnellste"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE = (96, 160, 236), (238, 244, 255)
STAMM, STAMM_H, WEISS_ = (140, 90, 70), (176, 120, 90), (255, 255, 255)
RABE = ["..rrrr....", ".rrrwrg...", ".rrrrrrggg", "rrrrrr....", "rrrrrrr...", "rrrrrrr...", "dd.rrr....", "...g.g...."]
SINGT = ["..rrrr..gg", ".rrrrrgg..", ".rrrrrr...", "rrrrrrgg..", "rrrrrrr.gg", "rrrrrrr...", "dd.rrr....", "...g.g...."]
RF = {"r": (40, 36, 74), "w": (255, 255, 255), "g": (255, 180, 50), "d": (80, 74, 124)}
FUCHS = ["..f..f....", "..ffff....", ".fffkf....", "nfffff....", "..wwff....", "...wwff..t", "...wfff.tt", "...fffffft", "..ff.ffww."]
VERNEIGT = ["..........", "..........", "..........", "..f..f....", "..ffff....", ".fffkff...", "nffffffft.", "..wwfffftt", "..ff.ffwwt"]
MAUL = ["..ff......", ".fffff....", "nfffkf....", "rrrfff....", "zzrfff....", ".fffff...t", "...wfff.tt", "...fffffft", "..ff.ffww."]
FF = {**FUCHSF, "z": (255, 120, 150)}
RX, KX, FX = 15, 23, 40                                 # Rabe, Käse, Fuchs
LOBT, STOLZ, SINGT_, FAELLT, FAENGT, WEG, ISST, ENDE = 22, 76, 98, 118, 134, 156, 176, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, schnee=SCHNEE, schatten=(170, 190, 236))
    for b in (bild, leer):
        b.rechteck(0, 0, 5, 14, STAMM)
        b.rechteck(3, 0, 1, 14, STAMM_H)
        b.rechteck(5, 8, 17, 2, STAMM)
        b.rechteck(5, 8, 17, 1, WEISS_)


def schlitten(b, x, y):
    b.rechteck(round(x) - 6, y, 14, 1, (240, 60, 70))
    b.rechteck(round(x) - 5, y - 1, 2, 1, (240, 60, 70))
    b.setze(round(x) + 8, y - 1, (240, 60, 70))


def extra(bild, f, leer):
    # der Rabe
    offen = SINGT_ <= f < FAELLT + 10
    z = list(SINGT if offen else RABE)
    if zu(f, 48, 12) or STOLZ <= f < SINGT_:            # geschmeichelt schließt er die Augen
        z[1] = z[1].replace("w", "d")
    stolz = 1 if STOLZ <= f < SINGT_ and (f // 7) % 2 else 0
    mal(bild, RX + stolz, 7, z, RF)
    if offen:
        for k in range(2):
            u = (f - SINGT_ + 9 * k) % 18
            note(bild, 25 + u // 2, 1 + (u // 5) % 2, (255, 80, 110) if k else (120, 60, 160))
    # der Käse
    kx = KX
    if f < FAELLT:
        kx += stolz
        ky = 5 + (1 if offen else 0)
        mal(bild, kx, ky, KAESE, KAESEF)
    elif f < FAENGT:
        p = (f - FAELLT) / (FAENGT - FAELLT)
        mal(bild, kx, 6 + 6 * p * p, KAESE, KAESEF)
    # der Fuchs
    if f < FAELLT - 4:
        lobt = LOBT <= f < SINGT_
        unten = lobt and (f - LOBT) % 26 < 13
        z = list(VERNEIGT if unten else FUCHS)
        if zu(f, 52, 20):
            z = [r.replace("k", "f") for r in z]
        mal(bild, FX, 13, z, FF)
        if lobt and not unten:                          # er klatscht
            s = (f // 3) % 2
            bild.rechteck(FX - 6 + s, 9, 2, 1, FF["f"])
            bild.rechteck(FX - 6 - s, 10 + s, 2, 1, FF["f"])
            if s:
                bild.setze(FX - 8, 7, (255, 240, 120))
                bild.setze(FX - 9, 10, (255, 240, 120))
            herzen(bild, f, LOBT + 13, ((31, 5),))
    elif f < FAENGT + 12:
        mal(bild, FX, 13, MAUL, FF)
    elif f < WEG + 6:
        z = list(FUCHS)
        mal(bild, FX, 13, z, FF)
        frage(bild, FX - 3, 0, (200, 30, 90))
    else:                                               # er schaut ihr verdutzt nach
        z = list(FUCHS)
        if f > ISST + 34 and (f // 9) % 2 or zu(f, 40, 10):
            z = [r.replace("k", "f") for r in z]
        mal(bild, FX - 1, 13, z, FF, True)
    if FAENGT + 4 <= f < WEG + 20:
        ausruf(bild, 27, 1, (200, 30, 90))
    # die Maus auf dem Schlitten: hin, den Käse gefangen und weiter
    if f >= FAENGT - 18:
        if f < FAENGT:
            mx = -10 + (KX - 5 + 10) * (f - FAENGT + 18) / 18
        else:
            mx = KX - 5 + 36 * weich(f, FAENGT, WEG)
        da = f >= WEG
        satt = f >= ISST
        schlitten(bild, mx, 13)
        maus(bild, mx - 2, 12 - (huepft(f, 1, 7) if satt else 0), f)
        if f >= FAENGT:
            n = 0 if not satt else min(3, (f - ISST) // 16)
            zk = [r[n:] for r in KAESE[: 5]] if n else KAESE
            mal(bild, mx + 4.5 + n / 2, 12, zk, KAESEF)
        if not da:
            for k in range(3):                          # der Schnee stiebt
                bild.setze(mx - 9 - 2 * k, 12 - (f + k) % 3, WEISS_)
        if satt:
            herzen(bild, f, ISST, ((52, 5),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
