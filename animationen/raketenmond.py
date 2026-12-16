"""Das Kind zündet in der Silvesternacht eine Rakete, und sie steigt höher und höher, bis sie dem Mond mitten an der Nase kitzelt. Der Mond holt Luft, niest gewaltig, und über dem jubelnden Kind regnet es lauter funkelnde Sterne in den Schnee."""
import math

from szene import blume, eff, gestalt, sternchen, szene
from _winterbild import winterhimmel

NAME = "raketenmond"
TITEL = "Der Mond niest"
MODELL = "Opus 5.5"

MX, MY = 48, 2                                      # linke obere Ecke des Mondes (Öffnung nach links)
MOND, AUGE = (230, 200, 90), (40, 30, 10)
FLASCHE, RAKETE, STAB, SPRUEH = (0, 120, 60), (255, 0, 40), (150, 150, 160), (255, 150, 0)
ZUENDET, START, KITZELT, HA, HATSCHI = 22, 34, 70, 82, 104
KIND, JUBEL = gestalt("kind_rot"), gestalt("kind_rot", "jubelt")
# fallende Sterne: (Startbild, Ziel-x, groß?)
STERNE = [(HATSCHI + 2, 46, True), (HATSCHI + 4, 38, False), (HATSCHI + 6, 30, True), (HATSCHI + 9, 52, False),
          (HATSCHI + 12, 22, True), (HATSCHI + 15, 42, False), (HATSCHI + 18, 14, False), (HATSCHI + 22, 34, True),
          (HATSCHI + 26, 58, False), (HATSCHI + 30, 26, False), (HATSCHI + 34, 8, True), (HATSCHI + 40, 48, False)]


def flug(f):
    """Ort der Raketenspitze: Bogen von der Flasche zur Nase des Mondes."""
    p = min(1, (f - START) / (KITZELT - START))
    x = 16 + (MX + 3 - 16) * p
    y = 8 + (MY + 5 - 8) * p - 5 * math.sin(math.pi * p)
    return x, y, p


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(15, 10, 2, 3, FLASCHE)


def extra(bild, f, leer):
    # Mond mit Gesicht; holt Luft (hebt sich), dann niest er (ruckt nach vorn)
    my, mx = MY, MX
    if HA <= f < HATSCHI:
        my -= 1 if (f - HA) < 12 else 0
        if f >= HATSCHI - 6:
            my -= 1
    elif HATSCHI <= f < HATSCHI + 6:
        mx, my = MX - 1, MY + 1
    zeilen = [z[::-1] for z in gestalt("mond")[0]]
    bild.figur(mx, my, zeilen, {"m": MOND})
    bild.setze(mx + 7, my + 3, AUGE)
    bild.setze(mx + 5, my + 5, MOND)                # Nase
    if HA <= f < HATSCHI:                           # kneift das Auge zu, Nase bläht sich, Mund geht auf
        bild.setze(mx + 4, my + 5, MOND)
        bild.setze(mx + 6, my + 3, AUGE)
        bild.setze(mx + 5, my + 7, AUGE)
    blume(bild, f, HATSCHI, MX + 2, MY + 5, (255, 255, 200), 4)
    # Rakete
    if f < START:
        bild.rechteck(15, 6, 1, 3, RAKETE)
        bild.setze(15, 5, (255, 255, 255))
        bild.rechteck(16, 7, 1, 3, STAB)
        if f >= ZUENDET and f % 4 < 2:
            bild.setze(16, 10, SPRUEH)
    elif f < KITZELT + 10:
        x, y, p = flug(min(f, KITZELT))
        if f < KITZELT:
            for k in range(1, 5):                   # Funkenschweif
                if (f + k) % 3:
                    tx, ty, _ = flug(f - k * 2)
                    bild.setze(tx, ty + 1, SPRUEH if k < 3 else (120, 60, 0))
            bild.setze(x, y, RAKETE)
            bild.setze(x - 1, y + 1, RAKETE)
        else:                                       # kitzelt an der Nase und verglimmt
            for dx, dy in ((0, 0), (-1, -1), (-1, 1), (1, -1), (1, 1)):
                if (f + dx) % 3:
                    bild.setze(MX + 3 + dx, MY + 5 + dy, (255, 255, 200))
    # Sterne regnen herab und bleiben funkelnd im Schnee liegen
    for t, zx, gross in STERNE:
        u = f - t
        if u < 0:
            continue
        p = min(1, u / 50)
        x = MX + 2 + (zx - MX - 2) * min(1, u / 18)
        y = MY + 5 + (12 - MY - 5) * p * p
        if p >= 1:
            if (f + zx) % 24 < 3:
                continue
            gross = False
        farbe = (255, 210, 0) if zx % 3 else (255, 255, 220)
        sternchen(bild, round(x), round(y), gross, farbe)
    # Kind
    kx = 4
    zeilen, farben = JUBEL if f >= HATSCHI + 20 and (f // 8) % 2 else KIND
    bild.figur(kx, 6, zeilen, farben)


bilder = szene("kammer", [],
    [eff("herz", HATSCHI + 60, 36, 9, 0)],
    ende=240, hinten=hinten, extra=extra)
