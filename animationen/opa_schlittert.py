"""Die Kinder schlittern nacheinander über die gefrorene Pfütze, und Opa schaut kopfschüttelnd zu. Als alle weg sind, sieht er sich kurz um und schlittert selbst jubelnd hinüber, und auf der anderen Seite jubeln die Kinder ihm zu."""
from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "opa_schlittert"
TITEL = "Opa schlittert mit"
MODELL = "Opus 5.6"

HIMMEL, KANTE, SCHNEE, EIS, GLANZ = (110, 160, 220), (250, 252, 255), (190, 205, 235), (0, 165, 235), (215, 245, 255)
OF = dict(gestalt("opa")[1], h=(245, 248, 255), w=(245, 248, 255), b=(60, 62, 90), j=(200, 0, 30))
OPA = [gestalt("opa", "geht", k)[0] for k in range(2)]
JUCHZT = ["s.hhh.s", "j.hsa.j", ".jsswj.", "..jjj..", "..jjj..", "..jjj..", "..bbb..", "..b.b..", ".b...b.", "bb...bb"]
KINDER = ("kind_rot", "kind_gelb", "kind_pink")
START = (21, 15, 9)                                 # Mitte der wartenden Kinder
LOS = (14, 48, 82)                                  # wann jedes losrennt
P0, P1 = 26, 51                                     # die Pfütze
SCHAUT, LAEUFT, RUTSCHT, DRUEBEN = 118, 146, 160, 188


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(0, 14, 64, 2, SCHNEE)
        b.rechteck(P0, 13, P1 - P0, 1, EIS)
        b.rechteck(P0 + 2, 14, P1 - P0 - 4, 1, EIS)
        for x in (30, 38, 45):
            b.rechteck(x, 13, 3, 1, GLANZ)


def eisstaub(bild, f, x):
    """Kleine Eiskrümel hinter den Schuhen."""
    for k in range(2):
        if (f + k * 2) % 4 < 2:
            bild.setze(x - 1 - k * 2, 12 - (f // 2 + k) % 2, KANTE)


def kind(bild, name, x, form, k=0, links=False, hoch=0):
    zeilen, farben = gestalt(name, form, k)
    bild.figur(round(x) - 3, 5 - hoch, zeilen, farben, spiegeln=links)


def extra(bild, f, leer):
    # die Kinder: warten, Anlauf, rutschen, hinaus
    for i, name in enumerate(KINDER):
        u = f - LOS[i]
        if u < 0:                                   # aufrücken, wenn vorn einer weg ist
            weg = sum(f >= t + 10 for t in LOS[:i])
            ziel = START[i] + 6 * weg
            t = LOS[weg - 1] + 10 if weg else -99
            x = min(ziel, ziel - 6 + (f - t))
            hopst = (f // 5 + i) % 6 == 0
            kind(bild, name, x, "geht" if x < ziel else "steht", (f // 3) % 2 if x < ziel else 0, hoch=1 if hopst else 0)
        elif u < 38:
            x = pfad(u, [(0, 21, 0), (7, 28, 0), (28, 53, 0), (38, 68, 0)])[0]
            if 6 <= u < 28:
                eisstaub(bild, f, round(x) - 1)
                kind(bild, name, x, "jubelt")
            else:
                kind(bild, name, x, "geht", (f // 3) % 2)
    # am Ende schauen zwei wieder herein und jubeln
    if f >= RUTSCHT + 14:
        for i, (name, x) in enumerate((("kind_rot", 53), ("kind_gelb", 60))):
            kx = max(x, x + 12 - (f - RUTSCHT - 14))
            da = kx == x
            kind(bild, name, kx, "jubelt" if da else "geht", 0 if da else (f // 3) % 2, links=True, hoch=(f // 4 + i) % 2 if da else 0)
    # Opa
    if f < SCHAUT:
        zeilen = OPA[0]
        dreht = 8 <= f and any(t + 6 <= f < t + 30 for t in LOS) and (f // 4) % 2      # schüttelt den Kopf
        bild.figur(2, 6, zeilen[3:], OF)
        bild.figur(2, 3, zeilen[:3], OF, spiegeln=dreht)
    elif f < RUTSCHT:
        x = pfad(f, [(SCHAUT, 2, 0), (SCHAUT + 10, 10, 0), (LAEUFT, 10, 0), (RUTSCHT, 26, 0)])[0]
        geht = f < SCHAUT + 10 or f >= LAEUFT
        links = SCHAUT + 13 <= f < SCHAUT + 20      # sieht sich um: nach links, nach rechts
        zeilen = OPA[(f // 3) % 2 if geht else 0]
        bild.figur(round(x), 6, zeilen[3:], OF)
        bild.figur(round(x), 3, zeilen[:3], OF, spiegeln=links)
    elif f < DRUEBEN:
        p = (f - RUTSCHT) / (DRUEBEN - RUTSCHT)
        x = 24 + 18 * (1 - (1 - p) ** 1.5)
        eisstaub(bild, f, round(x))
        bild.figur(round(x), 3, JUCHZT, OF)
    else:
        hopst = (f // 5) % 2
        bild.figur(42, 3 - hopst, JUCHZT[:8] + [".b...b.", ".b...b."] if hopst else JUCHZT, OF)


bilder = szene("kammer", [],
    [eff("note", RUTSCHT + 2, 22, 21, 4), eff("herz", DRUEBEN + 6, 34, 35, 4)],
    ende=240, hinten=hinten, extra=extra)
