"""In einem Eisblock steckt eine große Zuckerstange fest, der starke Bär zieht vergeblich daran, und der Weihnachtsmann plumpst dabei auf den Po. Da zieht die kleine Maus sie mit einer Pfote heraus, eine goldene Krone fällt ihr auf den Kopf, und die beiden Großen verneigen sich."""
from szene import szene
from _beiwerk import BAER, BAERF, ausruf, frage, tropfen
from _buehne import draussen, weich
from _form import mal
from _gestalten import maus
from _manege import funkeln, herzen
from _raffen import gerafft
from _requisiten import SANTA, SANTAF
from _schelme import krone, verneigt, zuckerstange
from _stell import zu
from _strahlen import strahlen

NAME = "zuckerschwert"
TITEL = "Wer zieht die Zuckerstange heraus?"
MODELL = "Opus 5.6"

HIMMEL = (40, 70, 176)
EIS, EIS_H, EIS_D = (120, 196, 246), (214, 242, 255), (84, 150, 222)
SX = 31                                                 # Spalte der Zuckerstange
ZIEHT, LAESST, SANTA_DA, RUTSCHT, SITZT, MAUS_, AUF, GREIFT, RAUS, KRONE_, KNICKS, ENDE = 20, 62, 86, 112, 122, 128, 140, 150, 164, 176, 190, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    if f >= RAUS:                                       # goldenes Licht, als sie herauskommt
        strahlen(bild, f, RAUS, SX + 2, 4, ((255, 250, 210), (255, 215, 90)), 9, HIMMEL, 26)


def block(b, f, oben, ganz):
    if f < RAUS:
        zuckerstange(b, SX, oben, 8)
    for y in range(8, 14):
        for x in range(26, 39):
            c = EIS_H if y == 8 or x == 26 else EIS_D if y == 13 or x == 38 else EIS
            if ganz and y > 8 and y < 10 and x in (SX, SX + 1):
                c = (236, 150, 176)                     # das Ende schimmert durchs Eis
            b.setze(x, y, c)
    if not ganz:
        b.rechteck(SX, 8, 2, 2, (50, 96, 176))          # hier steckte sie
    for k in range(3):
        b.setze(28 + k, 12 - k, EIS_H)


def baer(b, x, f, knicks=0, augen=None, rot=False, maul=False):
    z = list(BAER)
    if augen == "zu" or zu(f, 50, 16):
        z[2] = "bbnbbbbnbb"
    if rot:
        z[3], z[4] = "brrbnnbrrb", ".rrnkknrr."
    if maul:
        z[5] = ".bbbkkbbb."
    if knicks:
        z = verneigt(z, (7, 8))
    mal(b, x, 13, z, {**BAERF, "r": (255, 90, 90)})


def santa(b, x, f, geht=False, knicks=False, zu_=False, rot=False, sitzt=False):
    z = list(SANTA)
    if zu_ or zu(f, 50, 20):
        z[4] = z[4].replace("k", "h")
    if geht and (f // 4) % 2:
        z[-1] = "..kkkk.."
    if knicks:
        z = verneigt(z, (7, 10))
    if sitzt:                                           # auf dem Po, die Beine nach vorn
        z = [r + "..." for r in z[:8]] + ["rrrwwrrh...", "rryyyrrrrkk", ".rrrrrrrrkk"]
    fb = dict(SANTAF)
    if rot:
        fb["h"] = (255, 140, 110)
    mal(b, x, 13, z, fb, True)


def extra(bild, f, leer):
    oben = 2
    ruck = (f // 2) % 2
    if f >= GREIFT:
        oben = 2 - 2 * weich(f, GREIFT + 4, RAUS)
    block(bild, f, oben, f < RAUS - 4)
    # der Bär zieht
    if f < ZIEHT:
        baer(bild, 5 + 15 * f / ZIEHT, f)
    elif f < LAESST:
        p = f > ZIEHT + 4
        baer(bild, 19 - (ruck if p else 0), f, augen="zu" if p else None, rot=f > ZIEHT + 20, maul=p)
        bild.linie(24 - (ruck if p else 0), 7, 30, 5, BAERF["b"])
        bild.linie(24 - (ruck if p else 0), 8, 30, 6, BAERF["b"])
        if p:
            tropfen(bild, f, 13, 4, weit=-1)
            tropfen(bild, f + 5, 22, 1)
    else:
        baer(bild, 19 - 11 * weich(f, LAESST, LAESST + 12), f, knicks=f >= KNICKS and (f - KNICKS) % 34 < 20)
        if LAESST + 8 <= f < SANTA_DA + 6:
            frage(bild, 14, 1)
    # der Weihnachtsmann zieht und rutscht aus
    if LAESST <= f < SANTA_DA:
        santa(bild, 69 - 25 * (f - LAESST) / (SANTA_DA - LAESST), f, geht=True)
    elif SANTA_DA <= f < RUTSCHT:
        d = ruck if f > SANTA_DA + 4 else 0
        santa(bild, 44 + d, f, zu_=f > SANTA_DA + 4, rot=f > SANTA_DA + 12)
        bild.linie(40 + d, 7, 33, 5, SANTAF["r"])
        bild.linie(40 + d, 8, 33, 6, SANTAF["r"])
        bild.rechteck(33, 5, 1, 2, SANTAF["h"])
        if f > SANTA_DA + 4:
            tropfen(bild, f, 50, 4)
    elif RUTSCHT <= f < SITZT + 34:                     # plumps auf den Po
        p = min(1, (f - RUTSCHT) / 8)
        santa(bild, 44 + 9 * p, f, sitzt=True, zu_=p < 1 or f < SITZT + 6)
        if f < SITZT + 6:
            for k in range(4):
                bild.setze(47 + 4 * k, 12 - (f + 3 * k) % 5, (240, 246, 255))
    elif f >= SITZT + 34:
        santa(bild, 54, f, knicks=f >= KNICKS and (f - KNICKS) % 34 < 20)
    # die Maus
    if MAUS_ <= f < AUF:                                # schaut aus dem Schnee
        h = round(5 * weich(f, MAUS_, MAUS_ + 7))
        maus(bild, 20, 18 - h, f)
        bild.rechteck(16, 14, 9, 1, (225, 232, 250))
        bild.rechteck(16, 15, 9, 1, (120, 136, 192))
    elif AUF <= f < GREIFT:
        p = (f - AUF) / (GREIFT - AUF)
        maus(bild, 20 + 7 * p, 13 - 6 * p - 12 * p * (1 - p), f)
    elif f >= GREIFT:
        maus(bild, 27, 7, f, zu_=RAUS - 10 < f < RAUS)
        if f < RAUS:
            bild.rechteck(29, 6, 3, 1, (185, 188, 210))
        if f >= RAUS:                                   # sie schwenkt die Stange stolz
            zuckerstange(bild, SX + 2, 1 - (f // 9) % 2, 7)
            funkeln(bild, f, SX + 5, 3, (255, 240, 150), 6)
            bild.rechteck(29, 6 - (f // 9) % 2, 4, 1, (185, 188, 210))
        if f >= KRONE_:
            ky = -2 + 4 * weich(f, KRONE_, KRONE_ + 10)
            krone(bild, 27, round(ky))
    if RAUS <= f < RAUS + 22:
        ausruf(bild, 12, 0)
        ausruf(bild, 47, 0)
    if f >= KNICKS + 6:
        herzen(bild, f, KNICKS + 6, ((17, 4), (44, 4)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
