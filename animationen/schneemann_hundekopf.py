"""Das Kind setzt dem Schneemann gerade den Kopf auf, da springt der Hund hoch, schnappt sich die Kugel und schubst sie mit der Nase davon, bis sie zerfällt. Ratlos schaut er auf die Krümel, dann springt er selbst oben auf den Schneemann und ist der Kopf."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "schneemann_hundekopf"
TITEL = "Der Hundekopf"
MODELL = "Opus 5.5"

WEISS, SCHATTEN, KNOPF = (240, 245, 255), (170, 180, 215), (40, 40, 60)
KUGEL = [".www.", "wwwww", ".sss."]
KF = {"w": WEISS, "s": SCHATTEN}
SX = 35                                             # linke Kante des Mittelteils
KF_KIND = gestalt("kind_rot")[1]
AUF, DA, SPRUNG, WEG, SCHUBST, ZERFAELLT, HOCH, OBEN = 64, 84, 100, 112, 120, 160, 186, 198
KIND = [(8, -12, 0), (44, 20, 0), (50, 20, 0), (AUF - 4, 24, 0), (AUF + 6, 24, 0), (AUF + 18, 18, 0), (240, 18, 0)]
HUND = [(DA - 22, 66, 0), (DA + 10, 46, 0), (SCHUBST, 46, 0), (ZERFAELLT, 50, 0), (172, 50, 0), (HOCH, 44, 0)]


def rumpf(b):
    """Schneemann ohne Kopf: dicke untere Kugel, Mittelteil mit Knöpfen."""
    b.rechteck(SX - 1, 10, 7, 4, WEISS)
    b.rechteck(SX, 9, 5, 1, WEISS)
    b.rechteck(SX - 1, 13, 7, 1, SCHATTEN)
    b.rechteck(SX, 7, 5, 3, WEISS)
    b.setze(SX + 2, 8, KNOPF)
    b.setze(SX + 2, 11, KNOPF)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        rumpf(b)


def kugel(bild, x, y):
    bild.figur(x, y, KUGEL, KF)


def husky(bild, f, x, unten, haltung, links):
    k = (f // 3) % 2 if haltung == "geht" else (f // 6) % 2 if haltung == "sitzt" else 0
    zeilen, farben = gestalt("husky", haltung, k)
    bild.figur(x, unten - len(zeilen) + 1, zeilen, farben, spiegeln=links)


def extra(bild, f, leer):
    # Das Kind trägt die Kugel heran und hebt sie hoch
    kx = round(pfad(f, KIND)[0])
    if 50 <= f < AUF + 6:
        bild.figur(kx, 6, *gestalt("kind_rot", "jubelt"))
    elif f >= 216 and (f // 8) % 2:
        bild.figur(kx, 6, *gestalt("kind_rot", "jubelt"))
    else:
        haltung = "geht" if (8 <= f < 44 or AUF + 6 <= f < AUF + 18) else "steht"
        bild.figur(kx, 6, *gestalt("kind_rot", haltung, (f // 4) % 2 if haltung == "geht" else 0))
    if f < 50:
        kugel(bild, kx + 6, 8)
    elif f < AUF:                                       # hoch hinauf auf den Rumpf
        p = (f - 50) / (AUF - 50)
        kugel(bild, round(27 + (SX - 27) * p), round(8 - 4 * p - 2 * math.sin(math.pi * p)))
    elif f < SPRUNG + 4:
        kugel(bild, SX, 4)
    # Der Hund
    if f < DA - 22:
        return
    if f < SPRUNG:
        x = round(pfad(f, HUND)[0])
        husky(bild, f, x, 13, "geht" if f < DA + 10 else "steht", True)
    elif f < WEG:                                       # Satz hinauf, schnappt die Kugel, landet wieder
        p = (f - SPRUNG) / (WEG - SPRUNG)
        x, unten = round(46 - 4 * math.sin(math.pi * p)), round(13 - 7 * math.sin(math.pi * p))
        husky(bild, f, x, unten, "geht", True)
        if f >= SPRUNG + 4:
            kugel(bild, x - 4, unten - 5)
    elif f < ZERFAELLT:                                 # schubst die Kugel mit der Nase vor sich her
        x = round(pfad(f, HUND)[0])
        husky(bild, f, x, 13, "geht" if f >= SCHUBST else "steht", f < SCHUBST)
        if f < SCHUBST:
            kugel(bild, 41, 11)
        else:
            kugel(bild, x + 8, 11 - ((f // 4) % 2))
    elif f < HOCH:
        x = round(pfad(f, HUND)[0])
        husky(bild, f, x, 13, "geht" if f >= 172 else "steht", f >= 172)
    elif f < OBEN:                                      # hinauf auf den Schneemann
        p = (f - HOCH) / (OBEN - HOCH)
        husky(bild, f, round(44 - 10 * p), round(13 - 7 * p - 5 * math.sin(math.pi * p)), "geht", True)
    else:
        husky(bild, f, SX - 1, 6, "sitzt", True)
    if f >= ZERFAELLT:                                  # die Kugel zerfällt zu Krümeln
        u = min(8, f - ZERFAELLT)
        for k, (dx, dy) in enumerate(((-3, -1), (-1, -2), (1, -2), (3, -1), (4, 0), (-4, 0))):
            bild.setze(60 + dx * u // 8, 13 + dy * (8 - u) // 8, WEISS if k % 2 else SCHATTEN)
        bild.rechteck(59, 13, 3, 1, SCHATTEN)


bilder = szene("kammer", [],
    [eff("herz", AUF + 20, 18, 21, 2), eff("ausruf", SPRUNG + 2, 12, 22, 1), eff("frage", ZERFAELLT + 6, 20, 52, 1),
     eff("frage", WEG + 4, 24, 21, 1), eff("herz", 214, 26, 26, 2), eff("stern", OBEN + 2, 10, 32, 2)],
    ende=240, hinten=hinten, extra=extra)
