"""Das Kind saust auf dem Schlitten den Hang hinunter, als ein Reh in hohem Bogen über es hinwegspringt. Das Kind dreht sich staunend nach ihm um, übersieht dabei den Schneehaufen und landet kopfüber darin, krabbelt heraus und winkt dem Reh oben am Hang zu."""

from szene import eff, gestalt, szene
from basis import GELB

NAME = "rehsprung_rodel"
TITEL = "Der Rehsprung"
MODELL = "Opus 5.5"

HIMMEL, HANG, KANTE = (4, 6, 30), (60, 75, 130), (200, 215, 240)
HAUFEN, WEISS = (190, 205, 235), (255, 255, 255)
SCHLITTEN = gestalt("schlitten")
KIND, WINKT = gestalt("kind_rot"), gestalt("kind_rot", "winkt")
WINKT2 = gestalt("kind_rot", "winkt", 1)
REH, REH_LAEUFT, SPRUNG = gestalt("reh"), gestalt("reh", "geht", 1), gestalt("reh", "springt")
LOS, UM, PLUMPS, RAUS, STEHT, WINKEN = 26, 96, 120, 166, 172, 196
AB, LANDET, OBEN = 80, 102, 116                     # Reh: Absprung vom Haufen, Landung am Hang, oben
HAUFEN_OBEN = [13, 12, 11, 10, 9] + [8] * 10        # Oberkante des Haufens ab Spalte 49


def hoehe(x):
    """Oberkante des Hangs: oben links, ab Spalte 26 flach."""
    return round(7 + 6 * x / 26) if x < 26 else 13


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for sx, sy in ((24, 1), (40, 3), (58, 1)):
            b.setze(sx, sy, (150, 150, 190))
        for x in range(64):
            y = hoehe(x)
            b.rechteck(x, y, 1, 16 - y, HANG)
            b.setze(x, y, KANTE)
        haufen(b)


def haufen(bild):
    for i, y in enumerate(HAUFEN_OBEN):
        bild.rechteck(49 + i, y, 1, 16 - y, HAUFEN)
        bild.setze(49 + i, y, WEISS)


def schief(bild, x, unten, zeilen, farben, spiegeln=False):
    """Zeichnet spaltenweise, jede Spalte steht auf dem Hang (Unterkante = Hanghöhe der Spalte)."""
    breit = max(map(len, zeilen))
    for dx in range(breit):
        sp = [z[breit - 1 - dx if spiegeln else dx] if (breit - 1 - dx if spiegeln else dx) < len(z) else "."
              for z in zeilen]
        for dy, c in enumerate(sp):
            if c != ".":
                bild.setze(x + dx, unten(x + dx) - len(zeilen) + 1 + dy, farben[c])


def fahrt(f):
    """Linke Kante des Schlittens: wartet oben, saust dann immer schneller hinunter."""
    if f < LOS:
        return 1 + ((f // 6) % 2 if 12 <= f < LOS else 0)   # ruckelt zum Anschwung
    p = min(1, (f - LOS) / (PLUMPS - LOS))
    return round(1 + 43 * p ** 1.2)


def rodler(bild, f):
    x = fahrt(f)
    schief(bild, x, hoehe, SCHLITTEN[0], SCHLITTEN[1])
    um = f >= UM
    zeilen, farben = (WINKT if um else KIND)
    yk = hoehe(x + 4) - 7
    bild.figur(x + 1, yk, zeilen[:5], farben, spiegeln=um)   # schaut sich nach dem Reh um
    if 70 <= f < 82 or UM <= f < UM + 12:              # erschrickt, staunt
        bild.rechteck(x + 4, yk - 6, 1, 3, GELB)
        bild.setze(x + 4, yk - 2, GELB)


def reh(bild, f):
    if f < 60:
        return
    if f < AB:                                          # läuft über den Haufen heran
        x = round(72 - 16 * (f - 60) / (AB - 60))
        zeilen, farben = REH_LAEUFT if (f // 3) % 2 else REH
        bild.figur(x - 6, 8 - 8, zeilen, farben, spiegeln=True)
    elif f < LANDET:                                    # hoher Bogen über den Schlitten
        p = (f - AB) / (LANDET - AB)
        x = 56 - 44 * p
        unten = 8 + 2 * p - 16 * p * (1 - p)
        bild.figur(round(x - 7), round(unten) - 5, SPRUNG[0], SPRUNG[1], spiegeln=True)
    elif f < OBEN:                                      # den Hang hinauf
        x = round(12 - 6 * (f - LANDET) / (OBEN - LANDET))
        zeilen, farben = REH_LAEUFT if (f // 3) % 2 else REH
        bild.figur(x - 6, hoehe(x + 2) - 8, zeilen, farben, spiegeln=True)
    else:                                               # oben stehen bleiben und zurückschauen
        bild.figur(0, hoehe(8) - 8, REH[0], REH[1])


def extra(bild, f, leer):
    if f < PLUMPS:
        rodler(bild, f)
    elif RAUS <= f:                                     # taucht aus dem Haufen auf und steht oben drauf
        y = max(1, 9 - (f - RAUS) * 2)
        zeilen, farben = KIND
        if f >= WINKEN:
            zeilen, farben = WINKT if (f // 6) % 2 else WINKT2
        if f < STEHT + 18:                              # Mütze voller Schnee
            farben = dict(farben, m=WEISS)
        dx = (f // 2) % 2 if STEHT + 14 <= f < STEHT + 22 else 0   # schüttelt sich
        bild.figur(53 + dx, y, zeilen, farben, spiegeln=f >= WINKEN - 8)
    haufen(bild)                                        # verdeckt, was im Haufen steckt
    if PLUMPS <= f < PLUMPS + 14:                       # Schnee stiebt auf
        u = f - PLUMPS
        for k in range(7):
            bild.setze(50 + 2 * k, 7 - u // 2 - k % 2 + (u * u) // 30, WEISS)
    if PLUMPS + 6 <= f < RAUS:                          # kopfüber im Haufen, die Beine strampeln
        farben = KIND[1]
        beine = ["k.k", "b.b", "b.b", "jjj"]           # Schuhe oben, Hose, Jacke
        strampel = (f // 4) % 2
        for dy, z in enumerate(beine):
            for dx, c in enumerate(z):
                if c != ".":
                    bild.setze(55 + dx, 4 + dy - (strampel if (dx == 0 and dy < 2) else 0), farben[c])
        bild.setze(60, 7, SCHLITTEN[1]["k"])           # Kufe schaut heraus
        bild.setze(61, 6, SCHLITTEN[1]["k"])
    if STEHT + 14 <= f < STEHT + 26:                   # Schnee rieselt von der Mütze
        u = f - STEHT - 14
        for k in (0, 2):
            bild.setze(55 + k + (u % 2), 1 + u // 2 + k % 3, WEISS)
    reh(bild, f)


bilder = szene("kammer", [],
    [eff("frage", STEHT + 2, 12, 60, 0), eff("herz", WINKEN + 10, 30, 15, 3)],
    ende=240, hinten=hinten, extra=extra)
