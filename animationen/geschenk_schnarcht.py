"""Unter dem Christbaum schnarcht ein großes Geschenk, und bei jedem Atemzug hebt sich der Deckel ein wenig. Das Kind schaut vorsichtig hinein, darin schläft die Katze, und ganz leise macht es den Deckel wieder zu."""
from szene import eff, gestalt, schnarchen, szene
from _baum_klein import baum, kugeln
from _pfad import pfad

NAME = "geschenk_schnarcht"
TITEL = "Das schnarchende Geschenk"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE = (42, 14, 34), (120, 60, 14), (70, 32, 6)
PAPIER, PAPIER2, BAND, INNEN = (0, 80, 220), (0, 55, 160), (255, 200, 0), (15, 5, 30)
ORANGE, STREIF, AUGE, WEISS, ROSA = (255, 105, 0), (150, 45, 0), (60, 16, 0), (240, 235, 235), (255, 110, 150)
KIND, KF = gestalt("kind_rot", "steht")
KGEHT = [gestalt("kind_rot", "geht", k)[0] for k in range(2)]
HAELT, _ = gestalt("kind_rot", "jubelt")            # beide Arme oben: trägt den Deckel
# Kopf der schlafenden Katze von vorn, er ruht auf dem Rand des Pakets
KOPF = ["a.....a", "aa...aa", "aaabaaa", "aeeaeea", "aaaraaa", ".wwwww."]
CF = {"a": ORANGE, "b": STREIF, "e": AUGE, "r": ROSA, "w": WEISS}
PX, PB = 25, 17                                     # Paket: linke Kante, Breite
HOERT, HEBT, OFFEN, SENKT, ZU, GEHT = 40, 82, 94, 152, 166, 184
WEG = [(0, -8, 0), (26, 4, 0), (56, 4, 0), (78, 16, 0), (GEHT, 16, 0), (GEHT + 34, 0, 0), (240, 0, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, DIELE)
        baum(b, 54, 2, 11)
        kugeln(b, 54, 2, 11)
        b.rechteck(53, 1, 3, 1, BAND)
        b.rechteck(54, 0, 1, 3, BAND)


def atem(f):
    """0 bis 2: so weit hebt sich beim Schnarchen der Deckel."""
    u = f % 42
    return 0 if u >= 26 else 1 if u < 4 or u >= 22 else 2


def deckel(bild, x, y):
    bild.rechteck(x - 1, y, PB + 2, 2, PAPIER)
    bild.rechteck(x + PB // 2 - 1, y, 3, 2, BAND)
    bild.rechteck(x + PB // 2 - 3, y - 2, 3, 2, BAND)   # Schleife
    bild.rechteck(x + PB // 2 + 1, y - 2, 3, 2, BAND)
    bild.setze(x + PB // 2 - 2, y - 1, PAPIER2)
    bild.setze(x + PB // 2 + 2, y - 1, PAPIER2)


def extra(bild, f, leer):
    auf = 0                                         # 0 = Deckel liegt auf, 1 = das Kind hält ihn über dem Kopf
    if HEBT <= f < ZU:
        auf = min(1, (f - HEBT) / (OFFEN - HEBT), (ZU - f) / (ZU - SENKT))
    # die Katze schläft im Karton, Kopf und Pfoten liegen auf dem Rand
    if auf == 0:
        bild.rechteck(PX, 6, PB, 2, INNEN)
    else:
        tief = min(5, round(6 * (1 - auf)) + (0 if atem(f) else 1))
        bild.figur(PX + 6, 2 + tief, KOPF, CF)
    bild.rechteck(PX, 8, PB, 5, PAPIER)
    bild.rechteck(PX, 12, PB, 1, PAPIER2)
    bild.rechteck(PX + PB // 2 - 1, 8, 3, 5, BAND)
    if auf > 0.3:
        for dx in (5, 12):
            bild.rechteck(PX + dx, 8, 2, 1, WEISS)
    # das Kind
    x, naechst = pfad(f, WEG)[0], pfad(f + 1, WEG)[0]
    if HEBT <= f < ZU:
        bild.figur(16, 5, HAELT, KF)
    else:
        bild.figur(round(x), 5, KGEHT[(f // 5) % 2] if x != naechst else KIND, KF, spiegeln=f >= GEHT)
    # der Deckel: hebt sich bei jedem Atemzug, dann trägt ihn das Kind
    if auf == 0:
        deckel(bild, PX, 6 - atem(f))
    else:
        p = min(1, auf * 1.6)                       # erst hoch, dann zur Seite
        q = max(0, (auf - 0.4) / 0.6)
        deckel(bild, round(PX - 14 * q), round(6 - 3 * p))
    if ZU <= f < GEHT + 24 and (f // 8) % 3:
        bild.figur(round(x) + 2, 0, ["x.x", "xxx", ".x."], {"x": (255, 0, 60)})
    if auf == 0 or auf == 1:
        schnarchen(bild, f, PX + PB, 3 if auf == 0 else 4, (170, 185, 255))


bilder = szene("kammer", [],
    [eff("frage", HOERT, 24, 12, 0)], ende=240, hinten=hinten, extra=extra)
