"""Der Wichtel stellt den Hefeteig zum Gehen hin und nickt ein. Der Teig wird dicker und dicker, steigt aus der Schüssel und geht wirklich: Auf zwei Beinen spaziert er davon, der Wichtel rennt mit dem Nudelholz hinterher, und gleich darauf ist es umgekehrt."""
import math

from szene import eff, schnarchen, szene
from _buehne import weich
from _stell import stell, zimmer

NAME = "teig_geht"
TITEL = "Der Teig geht"
MODELL = "Opus 5.6"

WAND = (28, 74, 120)
TEIG, TEIG_D, KNOPF = (255, 226, 160), (222, 172, 96), (20, 14, 20)
BLAU, BLAU_H, WEISS = (215, 45, 60), (255, 130, 120), (255, 255, 255)
HOLZ, HOLZ_H, GRIFF = (225, 160, 90), (245, 200, 140), (160, 90, 40)
SX = 22                                                 # Mitte der Schüssel
NICKT, WAECHST, AUGEN, STEIGT, UNTEN, GEHT, WACH, LAUF, WEG, RUECK, ENDE = 14, 20, 82, 98, 112, 118, 132, 146, 166, 174, 226


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (235, 205, 160), (185, 140, 90))
    for b in (bild, leer):
        schuessel(b)


def schuessel(b):
    b.rechteck(SX - 9, 9, 19, 1, BLAU_H)
    b.rechteck(SX - 8, 10, 17, 2, BLAU)
    b.rechteck(SX - 6, 12, 13, 1, BLAU)
    b.rechteck(SX - 4, 13, 9, 1, BLAU)
    for dx in (-5, 0, 5):
        b.setze(SX + dx, 11, WEISS)


def klumpen(bild, x, unten, breit, hoch, augen=0, blick=1, schreit=False):
    """Ein weicher Teigklumpen; augen: 0 keine, 1 zu, 2 offen."""
    x, unten = round(x), round(unten)
    for k in range(round(hoch)):
        p = 1 - k / hoch
        halb = round(breit / 2 * min(1, math.sqrt(max(0.05, 1 - (1 - p) ** 2)) * 1.05)) if k else round(breit / 2 - 1)
        halb = round(breit / 2 * math.sqrt(max(0.12, 1 - (k / hoch) ** 2.4)))
        bild.rechteck(x - halb, unten - k, 2 * halb + 1, 1, TEIG if k else TEIG_D)
    oben = unten - round(hoch) + 1
    if augen:
        for dx in (-2, 2):
            ax = x + dx + blick
            if augen == 1:
                bild.rechteck(ax, oben + 3, 2, 1, KNOPF)
            else:
                bild.rechteck(ax, oben + 2, 2, 2, KNOPF)
        if schreit:
            bild.rechteck(x + blick, oben + 5, 3, 2, (170, 30, 50))
        elif augen == 2:
            for dx, dy in ((-1, 5), (0, 6), (1, 6), (2, 6), (3, 5)):
                bild.setze(x + dx + blick - 1 + (0 if blick > 0 else 1), oben + dy, (170, 60, 50))


def teig_laeuft(bild, x, f, blick, schnell=False, schreit=False):
    takt = 3 if schnell else 5
    s = (f // takt) % 2
    hopp = s
    for n, dx in enumerate((-3, 2)):                    # zwei stramme Beine
        hebt = 1 if (n == s) else 0
        bild.rechteck(round(x) + dx, 11, 2, 3 - hebt, TEIG_D)
        bild.rechteck(round(x) + dx + (0 if blick > 0 else -1), 13 - hebt, 3, 1, TEIG_D)
    klumpen(bild, x, 11 - hopp, 14, 10, 2, blick, schreit)
    # Ärmchen
    ax = round(x)
    for r in (-1, 1):
        bild.rechteck(ax + r * 8 - (1 if r < 0 else 0), 7 - hopp + (1 if (s ^ (r > 0)) else -1), 2, 2, TEIG)


def nudelholz(bild, x, y):
    bild.rechteck(x, y, 9, 2, HOLZ)
    bild.rechteck(x + 1, y, 7, 1, HOLZ_H)
    bild.rechteck(x - 1, y, 1, 1, GRIFF)
    bild.rechteck(x + 9, y, 1, 1, GRIFF)


def wichtel(bild, f):
    if f < WACH:
        nickt = f >= NICKT
        stell(bild, "wichtel", 6, 13 + (1 if nickt and (f // 12) % 2 else 0), "steht", 0, oben=8 - (1 if nickt and (f // 12) % 2 else 0))
        if nickt:
            y = 13 + (1 if (f // 12) % 2 else 0)
            bild.rechteck(5, y - 4, 3, 1, (214, 173, 143))   # Augen zu
            schnarchen(bild, f, 7, 4, (220, 230, 255))
    elif f < LAUF:
        y = 13 - (2 if f < WACH + 6 else 0)
        stell(bild, "wichtel", 6, y, "jubelt", 0)
    elif f < WEG:
        x = 6 + 3.1 * (f - LAUF)
        stell(bild, "wichtel", x, 13, "geht", f // 3)
        for dx in (-3, 3):                              # hoch über dem Kopf
            bild.rechteck(round(x) + dx, 5, 1, 5, (0, 170, 0))
        nudelholz(bild, round(x) - 4, 3 + (f // 3) % 2)
    elif f >= RUECK:                                    # und jetzt läuft er selbst davon
        x = 68 - 2.05 * (f - RUECK)
        stell(bild, "wichtel", x, 13, "geht", f // 3, True)


def extra(bild, f, leer):
    if f < STEIGT:                                      # der Teig geht auf
        p = weich(f, WAECHST, AUGEN)
        hoch = 2 + 6.4 * p + (0.6 * math.sin(f * 0.3) if WAECHST < f else 0)
        klumpen(bild, SX, 9, 10 + 7 * p, hoch, 0 if f < AUGEN else 1 if f < AUGEN + 6 else 2)
        schuessel(bild)
    elif f < UNTEN:                                     # hopp, aus der Schüssel heraus
        p = (f - STEIGT) / (UNTEN - STEIGT)
        x, y = SX + 19 * p, 9 + 2 * p - 5 * p * (1 - p)
        for dx in (-3, 2):
            bild.rechteck(round(x) + dx, round(y) + 1, 2, 2, TEIG_D)
        klumpen(bild, x, y, 14, 9, 2)
        schuessel(bild)
    elif f < WEG:
        x = SX + 19 + 0.55 * max(0, min(f, LAUF) - GEHT) + 2.4 * max(0, f - LAUF)
        if x < 74:
            teig_laeuft(bild, x, f if f >= GEHT else 0, 1, f >= LAUF, f >= LAUF)
    if f >= RUECK:
        x = 92 - 2.05 * (f - RUECK)
        if x < 74:
            teig_laeuft(bild, x, f, -1, True)
            nudelholz(bild, round(x) - 14, 4 + (f // 3) % 2)
    wichtel(bild, f)


bilder = szene("kammer", [], [eff("ausruf", WACH, 14, 13, 2), eff("note", GEHT + 2, 20, 56, 4)], ende=ENDE, hinten=hinten, extra=extra)
