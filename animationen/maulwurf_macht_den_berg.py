"""Die Maus schiebt ihren Schlitten an und springt auf, doch die Wiese ist ganz flach, und er bleibt gleich wieder stehen. Da wackelt der Boden, und unter ihr wächst ein Hügel in die Höhe, und sie saust jubelnd hinunter. Oben schaut der Maulwurf mit seinem Helm heraus und winkt, denn er hat ihr den Berg gemacht."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import anteil, mal
from _gestalten import maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import rodel
from _setzkasten import herzchen
from _stell import zu

NAME = "maulwurf_macht_den_berg"
TITEL = "Der Maulwurf macht einen Berg"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (84, 154, 236), (242, 246, 255), (172, 192, 244)
BX = 24                                                 # hier wächst der Berg
ERSTER, ZWEITER, WACKELT, HOCH, LOS, UNTEN, KOMMT, DA, ENDE = 10, 66, 126, 170, 180, 214, 216, 232, 304


def berg(x, h):
    """Wie viele Zeilen der Schnee an der Spalte x über der Wiese liegt."""
    d = abs(x - BX)
    if d <= 5:
        return h
    return h * 0.5 * (1 + math.cos(math.pi * min(1, (d - 5) / 17)))


#       Maulwurf mit Helm und Lampe, 11 breit und 9 hoch: rosa Nase, Schaufelpfoten
MOLL = ["...yyyyy...", "..yyyWyyy..", ".yyyyyyyyy.", "..mmmmmmm..", ".mmkmmmkmm.", ".mmmpppmmm.", "pmmmpppmmmp", "ppmmmmmmmpp", "ppmmmmmmmpp"]
MOF = {"m": (104, 96, 140), "y": (255, 206, 50), "W": (255, 255, 236), "k": (16, 10, 36), "p": (255, 150, 176)}


def extra(bild, f, leer):
    h = 5 * wegpunkt(f, ((WACKELT + 8, 0), (HOCH, 1)))
    zittert = WACKELT <= f < HOCH and (f // 2) % 2
    for b, hh in ((bild, h), (leer, 0)):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        if b is bild and f >= KOMMT:                    # der Maulwurf steckt oben im Berg
            steigt = 9 * anteil(f, KOMMT, DA)
            z = list(MOLL)
            if zu(f, 48, 12):
                z[4] = ".mmmmmmmmm."
            winkt = f >= DA + 8 and (f // 7) % 2
            if winkt:                                   # eine Schaufelpfote geht hoch
                z[5], z[6], z[7] = z[5][:-1] + "p", z[6][:-1] + "p", z[7][:-2] + "m."
            mal(bild, BX + 0.5, round(14 - h + 8 - steigt), z, MOF)
            if winkt:
                bild.rechteck(BX + 5, round(14 - h + 8 - steigt) - 5, 2, 2, MOF["p"])
        for x in range(64):
            y = 14 - round(berg(x, hh))
            b.rechteck(x, y, 1, 16 - y, SCHNEE)
            if y + 3 < 16:
                b.rechteck(x, y + 3, 1, 13 - y, SCHNEE_D)
            else:
                b.setze(x, 15, SCHNEE_D)
    if f >= DA - 6:                                     # Erdkrümel liegen um das Loch
        oben = 14 - round(berg(BX, h))
        for dx, c in ((-7, 1), (-6, 0), (6, 0), (7, 1)):
            bild.setze(BX + dx, oben + (abs(dx) > 6), (150, 92, 64) if c else (186, 120, 80))
    # erst schiebt sie den Schlitten an und springt auf, doch er bleibt sofort stehen; so geht es zweimal
    sx, x, y, hop, geht = BX, None, 13, 0, False
    for t, von, bis in ((ERSTER, 10, 17), (ZWEITER, 17, BX)):
        if f >= t:
            p = anteil(f, t, t + 16)
            sx = von + (bis - von) * p
            if p < 1:
                x, geht, hop = sx - 8, True, 0
            else:
                geht = False
                q = anteil(f, t + 16, t + 26)
                x, hop = sx - 8 + 8 * q, round(3 * q + 2 * math.sin(math.pi * q))
    if f < ERSTER:
        sx, x = 10, 10 - 8
    sitzt = f >= ZWEITER + 26 or ERSTER + 26 <= f < ZWEITER - 10
    if ZWEITER - 10 <= f < ZWEITER:                     # sie springt wieder ab
        q = anteil(f, ZWEITER - 10, ZWEITER)
        sx, x, hop = 17, 17 - 8 * q, round(3 * (1 - q) + 2 * math.sin(math.pi * q))
    dx = 0
    if sitzt and (ERSTER + 26 <= f < ERSTER + 40 or ZWEITER + 28 <= f < ZWEITER + 44):
        dx = round(1.4 * math.sin(f * math.pi / 5))     # sie ruckelt, doch nichts passiert
    if f >= WACKELT:
        sx = BX + (zittert if f < HOCH else 0)
    if f >= LOS:
        p = min(1, (f - LOS) / (UNTEN - LOS))
        sx = BX + 30 * p ** 1.5
    y = 13 - round(berg(sx, h) if f >= LOS else h)
    if LOS <= f < UNTEN:                                # auf dem Hang liegt er auf dem höheren Ende auf
        y = 13 - max(round(berg(sx - 3, h)), round(berg(sx, h)))
    rodel(bild, sx + dx, y, 9)
    traurig = ZWEITER + 46 <= f < WACKELT or ERSTER + 40 <= f < ZWEITER - 10
    if sitzt:
        maus(bild, sx + dx, y - 3, f, schal=(255, 214, 60), zu_=traurig or f >= UNTEN + 14 and (f // 10) % 3 == 2)
    else:
        maus(bild, x, 13 - hop - (1 if geht and (f // 3) % 2 else 0), f, schal=(255, 214, 60))
    if geht:                                            # der Schnee stiebt unter ihren Pfoten
        for k in range(3):
            bild.setze(x - 4 - k - f % 2, 13 - (f + k) % 3, (255, 255, 255))
    if LOS + 6 <= f < UNTEN + 6:
        for k in range(4):
            bild.rechteck(round(sx) - 7 - 3 * k, y - 1 - (k * 2 + f) % 4, 2, 1, (255, 255, 255))
    if WACKELT <= f < WACKELT + 28:
        ausruf(bild, BX + 9, 3)
    if f >= DA + 18:
        herzchen(bild, 41, 4 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)
