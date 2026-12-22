"""Maus und Bär sitzen Rücken an Rücken im Schnee, und jeder baut heimlich etwas, die winzige Maus türmt auf der Leiter einen riesigen Schneebären auf, der große Bär formt mit spitzen Pfoten eine winzige Schneemaus. Dann drehen sich beide um und sehen, dass jeder den anderen gebaut hat, und fallen sich in die Arme."""
from szene import szene
from _beiwerk import BAER, BAERF, ausruf, herz
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import MAUS, maus
from _raffen import gerafft
from _stell import zu

NAME = "schneeportraet"
TITEL = "Zwei Künstler im Schnee"
MODELL = "Opus 5.6"

HIMMEL = (56, 104, 194)
WEISS_, GRAUBLAU, STEIN = (244, 248, 255), (176, 194, 236), (40, 40, 84)
SCHNEEBAER = {"b": WEISS_, "o": GRAUBLAU, "n": GRAUBLAU, "k": STEIN}
SCHNEEMAUS = {"a": GRAUBLAU, "b": WEISS_, "k": STEIN}
# der Bär von der Seite, schaut nach rechts und formt etwas Kleines
SEITE = ["..bb....", ".bbbbbb.", ".bbbkbb.", ".bbbbbnk", "..bbbnn.", ".bbbbb..", "bbbbbbbb", "bbbbbbbb", "bbbbbb..", "bbbbbbb.", "bbbbbbbb"]
SBX, SMX = 12, 56                                       # Schneebär und Schneemaus
MXP, BXP = 23, 43                                       # hier arbeiten Maus und Bär
BAUT, FERTIG, DREHT, STAUNT, GEHT, TREFFEN, ENDE = 12, 128, 142, 152, 176, 200, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((29, 2), (50, 4), (61, 1)):        # ein paar Flocken in der Luft
            b.setze(x, y, (190, 210, 250))


def leiter(b, x):
    for y in range(3, 14):
        b.setze(x, y, (240, 180, 100))
        b.setze(x + 2, y, (240, 180, 100))
        if y % 2 == 0:
            b.setze(x + 1, y, (240, 180, 100))


def klumpen(b, x, y):
    b.rechteck(round(x) - 1, round(y) - 1, 2, 2, WEISS_)


def extra(bild, f, leer):
    # links wächst der riesige Schneebär
    teil = 11 * min(1, max(0, (f - BAUT) / (FERTIG - BAUT)))
    n = int(teil)
    lebt = f > TREFFEN + 16                             # am Ende zwinkern auch die beiden aus Schnee
    if n:
        z = list(BAER)
        if f < FERTIG - 6:
            z[2] = z[2].replace("k", "b")
            z[4] = z[4].replace("k", "n")
        if lebt and (f // 9) % 2:
            z[2] = "bbobbbbobb"
        mal(bild, SBX, 13, z[-n:], SCHNEEBAER)
    # rechts die winzige Schneemaus: der Bär formt sie ganz vorsichtig
    m = int(5 * min(1, max(0, (f - BAUT - 10) / (FERTIG - BAUT - 16))))
    if m:
        z = list(MAUS)
        if f < FERTIG - 8 or lebt and (f // 9) % 2:
            z[2] = z[2].replace("k", "b")
        mal(bild, SMX, 13, z[-m:], SCHNEEMAUS)
    # die Maus schleppt Schnee die Leiter hinauf
    if f < DREHT:
        leiter(bild, 19)
    if f < FERTIG:
        takt = 20
        u = (f - BAUT) % takt if f > BAUT else 0
        hoch = 0 if f < BAUT else min(9, max(0, teil - 2))
        p = weich(u, 0, 8) if u < 10 else 1 - weich(u, 12, takt)
        y = 13 - hoch * p
        maus(bild, 21.5 if p > 0.05 and hoch > 0.5 else MXP - 1.5, y, f, links=True)
        if f > BAUT and u < 9:
            klumpen(bild, 18 if hoch > 0.5 else 19, y - 4)
        elif f > BAUT and u < 12:                       # und hinüber damit
            klumpen(bild, 16, max(1, y - 4))
    elif f < DREHT:
        maus(bild, MXP, 13 - huepft(f, 2, 7), f, links=True)
    # der Bär
    if f < DREHT:
        z = list(SEITE)
        if zu(f, 50, 14):
            z[2] = ".bbbbbb."
        tupft = BAUT < f < FERTIG and (f // 6) % 2
        if tupft:
            z[6] = "bbbbbbb."
        mal(bild, BXP, 13, z, BAERF)
        if f < FERTIG:                                  # mit der Pfote spitz tupfen
            v = 1 if tupft else 0
            bild.rechteck(BXP + 2, 8 + v, 5, 2, (226, 150, 90))
            bild.rechteck(BXP + 7, 9 + v, 3 + v, 1, (240, 180, 120))
            if m < 5 and f > BAUT:
                klumpen(bild, BXP + 11 + v, 9 + v)

    # sie drehen sich um
    if f >= DREHT:
        froh = f > STAUNT + 14
        if f < GEHT:
            mx, bx = MXP, BXP
            hm = huepft(f, 2, 7) if froh else 0
        else:
            mx = MXP + 5 * weich(f, GEHT, TREFFEN)
            bx = BXP - 5 * weich(f, GEHT, TREFFEN)
            hm = huepft(f, 2, 7)
        umarmt = f >= TREFFEN
        z = [r[::-1] for r in SEITE]
        if froh and (f // 9) % 2 or zu(f, 50, 14):
            z[2] = z[2].replace("k", "b")
        if umarmt:                                      # die Tatze liegt um die Maus
            hm = 0
        by = 13 - (huepft(f, 1, 9) if f >= GEHT and not umarmt else 0)
        mal(bild, bx, by, z, BAERF)
        maus(bild, mx, 13 - hm, f, links=False)
        if umarmt:
            bild.rechteck(round(bx) - 8, 11, 5, 1, BAERF["b"])
            bild.setze(round(bx) - 9, 10, BAERF["b"])
        if STAUNT <= f < STAUNT + 14:
            ausruf(bild, 27, 4)
            ausruf(bild, 38, 1)
        if umarmt:
            herz(bild, 32, 1 + (f // 10) % 2, gross=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
