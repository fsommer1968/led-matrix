"""Eine Maus fällt vom Baum mitten in das große Spinnennetz, federt hoch und jauchzt, und sofort springen auch die anderen. Dann hüpft der dicke Bär hinein, das Netz dehnt sich bis zum Boden und schießt ihn so hoch, dass er auf der Mondsichel sitzt."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _gestalten import BAER, BF, maus, wurf
from _stell import zu

NAME = "netztrampolin"
TITEL = "Das Netztrampolin"
MODELL = "Opus 5.6"

HIMMEL = (24, 34, 118)
STAMM, FADEN, FADEN_D, MOND = (190, 116, 58), (235, 242, 255), (140, 156, 214), (255, 232, 130)
SCHAL = [(255, 60, 70), (255, 215, 60), (80, 230, 120)]
SPINNE = ["l..l.l..l", ".l.vvv.l.", "..vwvwv..", "llvvvvvll", "..vrrrv..", ".l.vvv.l.", "l..l.l..l"]
NETZ, L, RE = 9, 6, 36                                  # Zeile des Netzes, linke und rechte Kante
MITTE = 21
MX = 54                                                 # Mitte der Mondsichel
PETZ = ["b...b", "bbbbb", "bkbkb", "bbnbb", ".bbb.", "bbbbb"]
TAKT = 24
FAELLT, FEDERT, SPINGEN, RUNTER, BAERDA, TRIFFT, SCHIESST, OBEN, ENDE = 6, 16, (38, 48), 106, 128, 142, 160, 176, 222


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        b.rechteck(L - 3, 3, 3, 11, STAMM)
        b.rechteck(RE + 1, 3, 3, 11, STAMM)
        b.rechteck(L - 4, 2, 5, 1, (240, 246, 255))
        b.rechteck(RE, 2, 5, 1, (240, 246, 255))
        for x in range(MX - 6, MX + 7):                         # die Mondsichel liegt wie eine Schale
            for y in range(0, 9):
                if math.hypot(x - MX, y - 2.6) <= 5.7 and math.hypot(x - MX, y + 0.4) > 5.2:
                    b.setze(x, y, MOND)


def springer(f):
    """Mäuse im Netz: (Nummer, x, Fußzeile, Druck aufs Netz)."""
    liste = []
    for n, (t, x0) in enumerate(((FEDERT, MITTE), (SPINGEN[0], 12), (SPINGEN[1], 30))):
        if f < t or f >= RUNTER:
            continue
        u = (f - t) % TAKT
        h = math.sin(math.pi * u / TAKT)
        hoch = 4.4 * h if n == 0 else 3.6 * h
        druck = 3 * max(0, 1 - 4 * min(u, TAKT - u) / TAKT)
        liste.append((n, x0, NETZ - 1 - hoch + druck, druck))
    return liste


def netztiefe(f, x):
    """Wie weit das Netz bei x durchhängt."""
    tief = 0.8 * math.sin(math.pi * (x - L) / (RE - L))
    for _, x0, _, d in springer(f):
        tief += d * max(0, 1 - abs(x - x0) / 8)
    if TRIFFT <= f < SCHIESST:                          # unter dem Bären bis zum Boden
        p = weich(f, TRIFFT, TRIFFT + 8)
        zittert = 0.4 * ((f // 2) % 2) if f > SCHIESST - 8 else 0
        tief += (4 * p - zittert) * max(0, 1 - max(0, abs(x - MITTE) - 5) / 10)
    elif SCHIESST <= f < SCHIESST + 26:                 # es schwingt nach
        u = f - SCHIESST
        tief += 3 * math.cos(u * 0.9) * (1 - u / 26) * max(0, 1 - abs(x - MITTE) / 18) * (-1 if u < 1 else 1) * (0 if u < 1 else 1)
    return tief


def netz(bild, f):
    for x in range(L, RE + 1):
        y = round(NETZ + netztiefe(f, x))
        y = min(13, y)
        bild.setze(x, y, FADEN)
        if y < 12:
            bild.setze(x, y + 2, FADEN_D)
            if (x - L) % 5 == 0:
                bild.rechteck(x, y + 1, 1, 1, FADEN_D)


def spinne(bild, f):
    """Die Besitzerin sitzt am rechten Stamm und staunt."""
    x, y = 38, 7 - (1 if springer(f) and (f // 8) % 2 or f >= OBEN and (f // 8) % 2 else 0)
    z = SPINNE if not zu(f, 44) else [r.replace("w", "v") for r in SPINNE]
    bild.figur(x - 4, y - 4, z, {"v": (186, 84, 240), "l": (228, 160, 255), "w": (255, 255, 255), "r": (255, 130, 170)})


def maeuse(bild, f):
    if FAELLT <= f < FEDERT:                            # platsch, von oben
        p = (f - FAELLT) / (FEDERT - FAELLT)
        maus(bild, MITTE, -1 + (NETZ + 1) * p * p, f, schal=SCHAL[0])
    for n, t, s in ((1, SPINGEN[0], -1), (2, SPINGEN[1], 1)):
        if t - 16 <= f < t:                             # die anderen klettern vom Stamm hinein
            p = (f - t + 16) / 16
            x, y = wurf(p, 2 if s < 0 else 46, 13, 12 if s < 0 else 30, NETZ - 1, 3)
            maus(bild, x, max(4, y), f, links=s > 0, schal=SCHAL[n])
    for n, x, y, _ in springer(f):
        maus(bild, x, y, f, links=n == 2, schal=SCHAL[n], versatz=9 * n)
    if f >= RUNTER:                                     # Platz für den Bären: hinunter in den Schnee
        for n, (x0, zx) in enumerate(((MITTE, 54), (12, 47), (30, 60))):
            p = min(1, max(0, (f - RUNTER - (0, 6, 0)[n]) / 18))
            x, y = wurf(p, x0, NETZ - 1, zx, 13, 1.6)
            hoch = round(1.1 * abs(math.sin(f * 0.25 + n))) if f >= OBEN + 6 and n else 0
            maus(bild, x, y - hoch, f, links=p >= 1 and f < OBEN, schal=SCHAL[n], versatz=9 * n)


def baer(bild, f):
    if BAERDA <= f < TRIFFT:                            # mit Anlauf von links oben
        p = (f - BAERDA) / (TRIFFT - BAERDA)
        x, y = MITTE, -2 + (NETZ + 1) * p ** 1.6
        z = BAER
    elif TRIFFT <= f < SCHIESST:
        x, y, z = MITTE, NETZ - 1 + netztiefe(f, MITTE), BAER
    elif SCHIESST <= f < SCHIESST + 9:                  # und ab die Post
        x, y, z = MITTE, NETZ + 3 - 2.6 * (f - SCHIESST), BAER
    else:
        if f >= OBEN:                                   # ganz klein sitzt er weit oben auf dem Mond
            z = [r.replace("k", "n") for r in PETZ] if zu(f, 40) else PETZ
            bild.figur(MX - 2, 0, z, BF)
            if (f // 8) % 2:                            # er winkt herunter
                bild.rechteck(MX - 4, 1, 2, 1, BF["b"])
            else:
                bild.rechteck(MX - 4, 3, 2, 1, BF["b"])
        return
    z = list(z)
    if f >= TRIFFT:
        z[6] = "..bbbkkkbbb.."
    y = min(13, round(y))
    bild.figur(round(x) - 6, y - 11, z, BF)


def extra(bild, f, leer):
    netz(bild, f)
    spinne(bild, f)
    baer(bild, f)
    maeuse(bild, f)


bilder = szene("kammer", [], [eff("ausruf", SCHIESST - 10, 12, 32, 0), eff("herz", OBEN + 10, 28, 45, 5)], ende=ENDE, hinten=hinten, extra=extra)
