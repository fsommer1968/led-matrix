"""Die Maus findet im Wald einen großen Schneemann und steckt ihm vergnügt eine Möhre ins Gesicht. Da blinzelt er, und sie erschrickt. Er schüttelt sich, dass der Schnee nur so fliegt, und darunter kommen eine rote Mütze und ein roter Mantel hervor, denn es ist der Weihnachtsmann, der im Stehen eingeschlafen und eingeschneit ist."""
from szene import szene
from _form import mal, zeichen
from _gestalten import huepft, maus, wurf
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _requisiten import SANTA, SANTAF
from _setzkasten import herzchen, moehre_steil, tanne

NAME = "weihnachtsmann_eingeschneit"
TITEL = "Der eingeschneite Weihnachtsmann"
MODELL = "Opus 5.6"

HIMMEL = (16, 30, 100)
MX = 32                                                 # Mitte des Schneemanns
KOMMT, STAUNT, WIRFT, SITZT, BLINZELT, SCHRECK, SCHUETTELT, FREI, GIBT, ENDE = 14, 44, 62, 76, 100, 116, 134, 176, 214, 300
SCHNEEMANN = ["....wwwwww....", "...wwwwwwww...", "..wwwwwwwwww..", "..wwwwwwwwww..", "..wwwwwwwwww..", "...wwwwwwwws..", "..wwwwwwwwww..", ".wwwwwwwwwwww.", "wwwwwwwwwwwwww", "wwwwwwwwwwwwws", "wwwwwwwwwwwwss", "wwwwwwwwwwwwss", ".wwwwwwwwwsss."]
SF = {"w": (250, 252, 255), "s": (188, 204, 246)}


def nase(b, x, y):
    """Die Möhre im Gesicht: kurz und spitz nach links."""
    b.rechteck(x - 4, y, 4, 1, (255, 130, 30))
    b.rechteck(x - 2, y + 1, 2, 1, (255, 130, 30))


def schneemann(b, dx, ab):
    """Weißer Schneemann ohne Gesicht; ab = so viele Zeilen sind oben schon abgefallen."""
    x0 = MX - 7 + dx
    for r, z in enumerate(SCHNEEMANN):
        if r >= ab:
            b.figur(x0, 1 + r, [z], SF)
            if r in (8, 10):                            # zwei Knöpfe
                b.rechteck(MX - 1 + dx, 1 + r, 2, 1, (70, 60, 110))


def extra(bild, f, leer):
    winternacht(bild, leer, ((10, 1), (46, 3), (55, 1)), HIMMEL)
    for e in (bild, leer):
        for x in (4, 50, 59):
            tanne(e, x, 13, (20, 104, 104), False)
    dx = 0
    if SCHUETTELT <= f < FREI:
        dx = (0, 1, 1, 0, -1, -1)[(f // 2) % 6]
    ab = 0 if f < SCHUETTELT + 6 else round(wegpunkt(f, ((SCHUETTELT + 6, 0), (FREI, 13))))
    if ab:                                              # der Weihnachtsmann kommt zum Vorschein
        z = list(SANTA)
        if f < FREI + 14 and (f // 5) % 2 or f >= FREI and (f // 9) % 4 == 0:
            z[4] = z[4].replace("k", "h")
        hop = huepft(f, 1, 10) if f >= FREI + 14 else 0
        mal(bild, MX + dx, 13 - hop, z, SANTAF, links=True)
    schneemann(bild, dx, ab)
    if ab and ab < 13:                                  # Schnee fliegt nach beiden Seiten
        for k in range(10):
            u = (f - SCHUETTELT + 5 * k) % 16
            s = -1 if k % 2 else 1
            px, py = MX + s * (6 + u * (0.4 + 0.05 * k)), 2 + ab - 1.6 * u * (1 - u / 12)
            if 0 <= py < 13:
                bild.rechteck(round(px), round(py), 2, 2, SF["w"])
    # Augen im Schnee: erst zu sehen, wenn er blinzelt
    if BLINZELT <= f < SCHUETTELT + 6:
        auf = f >= BLINZELT + 14 or (f // 4) % 2
        for x in (MX - 3, MX + 2):
            if auf:
                bild.rechteck(x + dx, 2, 1, 2, (30, 24, 60))
            else:
                bild.rechteck(x + dx - (x < MX), 3, 2, 1, (120, 130, 190))
    # Möhre: erst trägt sie die Maus, dann sitzt sie im Gesicht, am Schluss knabbert die Maus daran
    mx = wegpunkt(f, ((KOMMT, 2), (STAUNT, 16), (SCHRECK, 16), (SCHRECK + 14, 9), (FREI, 9), (GIBT, 17)))
    geht = KOMMT <= f < STAUNT or FREI + 14 <= f < GIBT
    hop = 0
    if SCHRECK <= f < SCHRECK + 14:
        hop = huepft(f - SCHRECK, 4, 14)
    elif WIRFT - 8 <= f < WIRFT + 4 or f >= GIBT:
        hop = huepft(f, 2, 10)
    elif geht:
        hop = (f // 4) % 2
    if f >= 6:
        maus(bild, mx, 13 - hop, f, schal=(255, 214, 60))
    if f < WIRFT:                                       # aufrecht getragen, das Grün oben
        if f >= 6:
            moehre_steil(bild, round(mx) + 5, 12 - hop)
    elif f < SITZT:
        px, py = wurf((f - WIRFT) / (SITZT - WIRFT), 21, 9, MX, 5, 2)
        moehre_steil(bild, round(px), round(py) + 2)
    elif ab < 4:
        nase(bild, MX + dx, 5)
    else:                                               # sie fällt mit dem Schnee herunter und steckt neben ihm im Schnee
        moehre_steil(bild, 42, min(14, 8 + (f - SCHUETTELT - 18) // 2))
    zeichen(bild, f, "ausruf", SCHRECK, 20, 8, 1, (255, 220, 60))
    if f >= GIBT + 6:
        herzchen(bild, 23, 2 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
