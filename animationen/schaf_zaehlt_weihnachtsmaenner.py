"""Das Schaf liegt im Bett und kann nicht einschlafen. Da springt ein kleiner Weihnachtsmann über den Zaun und dann noch einer und noch einer, und das Schaf zählt sie alle, und die Augen werden ihm schwer. Der letzte bleibt oben auf dem Zaun sitzen und ist selbst eingeschlafen, und nun schnarchen sie beide."""
from szene import szene
from _form import mal
from _krabbelkiste import KSF, KLEINSANTA, kleinsanta
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _zettelkasten import schlafz

NAME = "schaf_zaehlt_weihnachtsmaenner"
TITEL = "Das Schaf zählt Weihnachtsmänner"
MODELL = "Opus 5.6"

HIMMEL = (18, 26, 98)
ZX = 21                                                 # Mitte des Zauns
LEGT, STARTS, TAKT, LETZT, SITZT, SCHLAEFT, ENDE = 22, (34, 70, 106, 142), 38, 176, 202, 218, 306
WEISS, GRAU, LILA, LILA_D, K = (250, 251, 255), (196, 208, 246), (132, 116, 192), (92, 78, 150), (20, 14, 40)


def zaun(b):
    for x in (ZX - 5, ZX, ZX + 5):
        b.rechteck(x - 1, 9, 2, 5, (226, 160, 100))
        b.setze(x - 1, 9, (255, 206, 150))
    b.rechteck(ZX - 7, 10, 14, 1, (196, 126, 76))
    b.rechteck(ZX - 7, 12, 14, 1, (196, 126, 76))


def schaf(b, y, offen, beine, decke, f):
    """Großes Schaf, schaut nach links zum Zaun: wolliger runder Leib, dunkles Gesicht mit Ohr, unterste Zeile des Leibs auf y."""
    if beine:
        for x in (47, 50, 55, 58):
            b.rechteck(x, y + 1, 1, 2, LILA_D)
    for dy, (x0, w) in enumerate(((50, 7), (47, 13), (46, 15), (46, 15), (46, 15), (47, 13))):
        b.rechteck(x0, y - 5 + dy, w, 1, WEISS)
    for x in (49, 53, 57):                              # Locken
        b.setze(x, y - 6, WEISS)
        b.rechteck(x - 1, y - 2, 2, 1, GRAU)
    if decke:
        b.rechteck(51, y - 3, 11, 5, (90, 130, 240))
        b.rechteck(51, y - 3, 1, 5, (190, 214, 255))
        for x, d in ((54, -2), (58, -1), (55, 1), (60, 0)):
            b.setze(x, y + d, (255, 230, 110))
    b.rechteck(42, y - 6, 5, 6, LILA)                   # Gesicht
    b.rechteck(41, y - 3, 1, 3, LILA)
    b.setze(41, y - 3, (255, 150, 180))                 # rosa Nase
    b.rechteck(42, y - 1, 2, 1, (255, 150, 180))
    b.rechteck(42, y - 7, 6, 1, WEISS)                  # lockiger Schopf
    b.rechteck(43, y - 8, 2, 1, WEISS)
    b.rechteck(46, y - 8, 2, 1, WEISS)
    b.setze(42, y - 6, WEISS)
    b.rechteck(46, y - 6, 3, 2, LILA_D)                 # das Ohr hängt nach hinten
    b.setze(48, y - 4, LILA_D)
    if offen == 0:
        b.rechteck(43, y - 4, 2, 1, K)
    else:
        b.rechteck(43, y - 5 + (offen == 1), 2, 3 - offen % 2 - 1, WEISS)
        b.setze(43, y - 4 if offen == 1 or f % 40 < 20 else y - 5, K)


def bett(b, f, offen):
    """Rechts steht das Bett; erst steht das Schaf darauf, dann legt es sich hin und deckt sich zu."""
    b.rechteck(40, 12, 24, 2, (196, 126, 76))           # Matratze und Fußende
    b.rechteck(41, 11, 22, 1, (232, 238, 255))
    if f < LEGT:
        schaf(b, 8, offen, True, False, f)
    else:
        b.rechteck(41, 10, 8, 1, (232, 238, 255))       # Kissen
        schaf(b, 10, offen, False, f >= LEGT + 6, f)
    b.rechteck(62, 4, 2, 10, (196, 126, 76))            # Kopfende


def extra(bild, f, leer):
    winternacht(bild, leer, ((4, 2), (27, 0), (60, 1)), HIMMEL)
    zaun(leer)
    zaun(bild)
    gezaehlt = sum(f >= t + 24 for t in STARTS)
    schlaeft = f >= SCHLAEFT
    offen = 0 if schlaeft else 2 if gezaehlt < 2 else 1 if gezaehlt < 4 else (1 if (f // 12) % 2 else 0)
    if f % 52 in (3, 4) and offen == 2:
        offen = 0
    bett(bild, f, offen)
    for t in STARTS:
        u = f - t
        if 0 <= u < TAKT + 6:
            lauf = u / (TAKT + 6)
            x = -5 + 45 * lauf
            sprung = max(0, 1 - ((x - ZX) / 13) ** 2)
            y = 13 - round(6 * sprung ** 0.8)
            if x > 35:                                  # er läuft vor dem Bett nicht weiter
                continue
            kleinsanta(bild, x, y, f, geht=sprung == 0, arme=1 if sprung > 0.1 else 0)
    if f >= LETZT:                                      # der letzte bleibt auf dem Zaun sitzen
        if f < SITZT:
            p = (f - LETZT) / (SITZT - LETZT)
            x = -5 + (ZX + 5) * p
            y = 13 if x < 8 else round(wegpunkt(x, ((8, 13), (15, 7), (ZX, 9))))
            kleinsanta(bild, x, y, f, geht=x < 8)
        else:
            z = list(KLEINSANTA)
            z[3] = z[3].replace("k", "h")
            nickt = 1 if (f // 16) % 2 else 0
            mal(bild, ZX, 9, z if not nickt else ["........"] + z[:7], KSF)
            for dx in (-1, 2):                          # geschlossene Augen als Strich
                bild.setze(ZX + dx - 1, 5 + nickt, (150, 90, 80))
    if schlaeft:
        schlafz(bild, f, 27, 3)
        schlafz(bild, f + 20, 36, 3)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
