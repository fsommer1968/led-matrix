"""Um Mitternacht dreht sich der Mond und wird zur glitzernden Discokugel. Bunte Lichtflecken wandern über den Schnee, und zwei Schneemänner fangen an zu tanzen."""
import math

from szene import eff, szene
from _buehne import SCHATTEN, SCHNEE, weich

NAME = "discomond"
TITEL = "Der Discomond"
MODELL = "Opus 5.6"

HIMMEL = (10, 12, 52)
MOND, MOND_D, AUGE, MUND = (255, 228, 130), (235, 190, 70), (40, 26, 30), (190, 50, 50)
SILBER = ((205, 214, 240), (120, 134, 190))
FARBEN = ((255, 50, 120), (60, 200, 255), (255, 210, 0), (90, 240, 110), (190, 90, 255))
F = {"w": (252, 253, 255), "k": (10, 10, 22), "o": (255, 110, 0), "a": (170, 92, 30)}
CX, CY, R = 32, 6, 6.2                                  # der Mond
MAENNER, SCHAL, HUT = (11, 53), (230, 30, 50), (255, 200, 0)
BLINZELT, DREHT, DISCO, TANZ, RUHE, ENDE = 18, 36, 66, 82, 200, 226


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, SCHATTEN)


def mond(bild, f):
    """Erst ein freundliches Gesicht, dann dreht es sich weg, und die Kacheln kommen zum Vorschein."""
    disco = weich(f, DREHT, DISCO)
    if disco > 0.95:                                    # an einem Faden hängt er jetzt auch
        bild.setze(CX, 0, SILBER[1])
    dreh = max(0, f - DREHT) * (0.06 if f < DISCO else 0.09)
    for y in range(int(CY - R), int(CY + R) + 2):
        for x in range(int(CX - R), int(CX + R) + 2):
            d = math.hypot(x - CX, y - CY)
            if d > R + 0.2:
                continue
            breite = math.sqrt(max(0.1, (R + 0.4) ** 2 - (y - CY) ** 2))
            a = math.asin(max(-1, min(1, (x - CX) / breite)))
            if disco < 1 and (a / math.pi + 0.5) > disco:           # hier ist noch der alte Mond
                bild.setze(x, y, MOND if d < R - 1 else MOND_D)
                continue
            spalte = int((a + dreh) / 0.8 + 40)
            zeile = (y + 1) // 4
            n = (spalte * 5 + zeile * 3) % 7
            glanz = (spalte * 3 + zeile + f // 9) % 9 == 0
            bild.setze(x, y, (255, 255, 255) if glanz else FARBEN[n] if n < 2 and f >= DISCO else SILBER[(spalte + zeile) % 2])
    if disco < 0.3:                                     # das Gesicht wandert mit
        v = round(-14 * disco)
        zwinkert = BLINZELT <= f < BLINZELT + 12
        for k, ax in enumerate((CX - 3, CX + 2)):
            if CX - R < ax - v < CX + R - 1:
                if zwinkert and k:
                    bild.rechteck(ax - v, CY - 1, 2, 1, AUGE)
                else:
                    bild.rechteck(ax - v, CY - 2, 2, 2, AUGE)
        bild.rechteck(CX - 1 - v, CY + 3, 3, 1, MUND)
        bild.setze(CX - 2 - v, CY + 2, MUND)
        bild.setze(CX + 2 - v, CY + 2, MUND)


def lichter(bild, f):
    """Bunte Lichtflecken wandern über den Schnee."""
    if f < DISCO:
        return
    an = weich(f, DISCO, DISCO + 12)
    for k in range(5):
        x = (k * 14 + (f - DISCO) * 0.5) % 70 - 6
        n = round(6 * an)
        bild.rechteck(round(x), 13, n, 3, FARBEN[k])


def schneemann(bild, f, n):
    x = MAENNER[n]                                      # beide tanzen genau gleich, das spart Speicher
    tanzt = TANZ <= f < RUHE
    d, hopp, arm = 0, 0, 0
    if tanzt:
        u = (f - TANZ) * math.pi / 9
        d = 2 * math.sin(u)
        hopp = 1 if math.sin(2 * u) > 0.3 else 0
        arm = 1 if math.sin(u) > 0 else -1
        if (f - TANZ) // 36 % 2:                        # und jetzt die andere Figur
            d = 0
            arm = 1 if (f // 6) % 2 else -1
    elif DISCO <= f < TANZ:                             # erst wippt nur der Kopf
        d = 0.8 * math.sin((f - DISCO) * 0.6)
    unten = 12 - hopp
    k, m = round(d), round(d / 2)
    for dy, h in ((0, 3), (-1, 4), (-2, 4), (-3, 3)):   # der Bauch
        bild.rechteck(x - h + (m if dy < -1 else 0), unten + dy, 2 * h + 1, 1, F["w"])
    bild.setze(x + m, unten - 1, F["k"])
    bild.setze(x + m, unten - 3, F["k"])
    bild.rechteck(x - 3 + k, unten - 4, 7, 1, SCHAL)
    bild.rechteck(x - 3 + k, unten - 3, 1, 2, SCHAL)
    for dy, h in ((-5, 2), (-6, 3), (-7, 3), (-8, 2)):  # der Kopf
        bild.rechteck(x - h + k, unten + dy, 2 * h + 1, 1, F["w"])
    bild.rechteck(x - 3 + k, unten - 9, 7, 1, HUT)
    bild.rechteck(x - 2 + k, unten - 11, 5, 2, HUT)
    for ax in (x - 1 + k, x + 1 + k):
        bild.setze(ax, unten - 7, F["k"])
    bild.setze(x + k, unten - 6, F["o"])
    # die Arme
    for t in (-1, 1):
        hoch = 0 if not tanzt else arm * t
        bild.linie(x + 4 * t + m, unten - 2, x + 7 * t + m, unten - 2 - (3 if hoch > 0 else -1 if hoch < 0 else 1), F["a"])


def extra(bild, f, leer):
    lichter(bild, f)
    mond(bild, f)
    schneemann(bild, f, 0)
    schneemann(bild, f, 1)


bilder = szene("kammer", [], [eff("ausruf", DISCO - 6, 12, 20, 1), eff("note", TANZ, 17, 21, 6), eff("note", TANZ + 28, 17, 42, 6), eff("note", TANZ + 56, 17, 21, 6), eff("herz", RUHE - 4, 24, 20, 4)], ende=ENDE, hinten=hinten, extra=extra)
