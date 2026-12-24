"""Drei große Bauklötze zeigen zusammen einen Dackel, doch sie stehen durcheinander, der Kopf ist ganz hinten und der Schwanz in der Mitte. Die Maus stemmt und schiebt, bis Schwanz, Bauch und Kopf an der richtigen Stelle sind, da wedelt der Dackel, springt aus dem Bild heraus und schleckt sie ab."""
from szene import szene
from _beiwerk import ausruf, frage, tropfen
from _buehne import weich
from _gestalten import huepft, maus
from _kramladen import kreuz
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zimmer

NAME = "dackelkloetze"
TITEL = "Der verkehrte Dackel"
MODELL = "Opus 5.6"

WAND, BLATT = (52, 78, 170), (226, 240, 255)
RAHMEN = ((240, 60, 80), (255, 190, 40), (60, 190, 110))
FB = {"d": (226, 130, 62), "b": (150, 72, 44), "k": (20, 12, 30), "n": (60, 34, 50), "h": (255, 200, 140), "z": (255, 90, 130), "r": (90, 190, 255)}
SCHWANZ = ["...........", "...........", ".d.........", ".d.........", ".dd........", "..ddddddddd", "...dddddddd", "..ddddddddd", "..ddddddddd", "..ddddhhhhh", "...dd.dd...", "...dd.dd..."]
SCHWANZ2 = ["...........", "...........", "...d.......", "..dd.......", "..dd......."] + SCHWANZ[5:]
BAUCH = ["..........."] * 5 + ["ddddddddddd"] * 4 + ["hhhhhhhhhhh"] + ["..........."] * 2
KOPF = ["...ddd.....", "..bbdddd...", ".bbbdkdd...", ".bbbddddddn", ".bbbdddddd.", "dbbdddd....", "ddrrrr.....", "ddddd......", "ddddd......", "hhddd......", "..dd.dd....", "..dd.dd...."]
B = 13                                                  # Breite eines Klotzes mit Rahmen
PLATZ = (3, 17, 31)
LOS, AN, RUECK, JUBEL, RAUS, FREI, LECKT, ENDE = 58, 118, 126, 136, 152, 168, 180, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))


def muster(b, x, y, zeilen):
    b.figur(round(x), round(y), [z.ljust(11, ".") for z in zeilen], FB)


def klotz(b, x, y, zeilen, rahmen, leer_=False):
    """Bauklotz 13 breit und 13 hoch, y = oberste Zeile."""
    x, y = round(x), round(y)
    b.rechteck(x, y, B, 13, rahmen)
    b.rechteck(x + 1, y + 1, 11, 11, BLATT)
    if not leer_:
        muster(b, x + 1, y + 1, zeilen[1:] if len(zeilen) > 11 else zeilen)


def extra(bild, f, leer):
    schwanz = SCHWANZ2 if f >= JUBEL and (f // 4) % 2 else SCHWANZ
    p = weich(f, LOS, AN)
    if f < RAUS:
        # Schwanz und Bauch rücken nach links, sobald der Kopf vorbeigeschoben ist
        x1 = PLATZ[1] - 14 * weich(f, LOS + 16, LOS + 42)
        x2 = PLATZ[2] - 14 * weich(f, LOS + 32, AN + 2)
        klotz(bild, x1, 1, schwanz, RAHMEN[1])
        klotz(bild, x2, 1, BAUCH, RAHMEN[2])
        vorn = 1 if LOS - 6 <= f < AN + 4 else 0        # der Kopf fährt eine Spur weiter vorn
        z = list(KOPF)
        if f % 50 in (20, 21, 22):
            z[2] = z[2].replace("k", "b")
        klotz(bild, PLATZ[0] + 28 * p, 1 + vorn, z, RAHMEN[0])
    else:                                               # der Dackel springt heraus, die Klötze bleiben leer zurück
        q = weich(f, RAUS, RAUS + 14)
        if q < 1:
            for k, r in enumerate((1, 2, 0)):
                klotz(bild, PLATZ[k], 1 + 15 * q, BAUCH, RAHMEN[r], True)
        hops = huepft(f, 1, 7) if RAUS <= f < FREI or f >= LECKT + 24 and (f // 14) % 2 else 0
        x = 4 + 12 * weich(f, RAUS, LECKT)
        z = list(KOPF)
        zunge = f >= LECKT and (f // 5) % 2
        if zunge:
            z[4] = ".bbbddddddz"
        if f >= LECKT + 20 and (f // 10) % 2 or f % 50 in (20, 21, 22):
            z[2] = z[2].replace("k", "b")
        muster(bild, x, 2 - hops, SCHWANZ2 if (f // 4) % 2 else SCHWANZ)
        muster(bild, x + 11, 2 - hops, BAUCH)
        muster(bild, x + 22, 2 - hops, z)
        if zunge:                                       # die lange Zunge schleckt über das Ohr der Maus
            bild.rechteck(round(x) + 31, 6 - hops, 2, 1, FB["z"])
            bild.rechteck(round(x) + 32, 7 - hops, 1, 2, FB["z"])
    # die Maus kommt von links hinter den Kopf und schiebt ihn ganz nach vorn
    if f < LOS:
        mx, links = 54, True
        if f >= LOS - 20:
            mx = 54 + 14 * weich(f, LOS - 20, LOS - 10)
            links = False
        if mx < 67:
            maus(bild, mx, 13, f, links=links, schal=(255, 225, 90))
        if 14 <= f < 32:
            frage(bild, 53, 2)
        if 32 <= f < LOS - 16:
            kreuz(bild, 53, 4)
    elif f < AN + 4:
        mx = PLATZ[0] + 28 * p - 3
        if f >= LOS:
            maus(bild, mx + (f // 4) % 2, 14, f, schal=(255, 225, 90), zu_=(f // 6) % 2 == 0)
            tropfen(bild, f, mx - 3, 8, weit=-1)
    else:                                               # sie läuft vor den Klötzen nach rechts und bestaunt das Werk
        mx = PLATZ[2] - 3 + 26 * weich(f, AN + 4, JUBEL + 6)
        froh = f >= LECKT
        maus(bild, mx - (3 if froh else 0), 14 - (weich(f, JUBEL, JUBEL + 6) > 0.5) - (huepft(f, 1, 9) if JUBEL + 6 < f < LECKT else 0), f, links=f >= JUBEL + 4, schal=(255, 225, 90), zu_=froh and (f // 9) % 3 > 0)
    if JUBEL + 6 <= f < RAUS:
        ausruf(bild, 55, 1)
    if f >= LECKT + 10:
        herzchen(bild, 57, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
