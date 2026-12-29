"""Das Kind springt mit Anlauf in die große Pfütze, dass es nur so spritzt, und der Kater daneben ist klatschnass. Über Nacht friert die Pfütze zu, und als das Kind am Morgen wieder kommt, spannt der Kater schnell den Schirm auf, doch diesmal spritzt nichts, das Kind schlittert auf dem Hosenboden übers Eis bis vor seine Pfoten, und beide lachen."""
import math

from szene import szene
from _form import strich, zeichen
from _gestalten import wurf
from _krimskrams import himmelsfarbe, wegpunkt
from _neubau import SCHATTEN, SCHNEE, WEISS, kater, kind
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import mischen

NAME = "pfuetze_gefroren"
TITEL = "Die Pfütze ist gefroren"
MODELL = "Opus 5.6"

TAG, NACHT = (92, 164, 240), (18, 22, 80)
WASSER, EIS, EIS_H = (24, 84, 214), (176, 236, 255), WEISS
SCHIRM, SCHIRM_H = (236, 40, 66), (150, 16, 50)
REGEN = {"m": (255, 206, 50), "w": (255, 206, 50), "j": (255, 206, 50), "s": (40, 170, 90), "p": (60, 90, 200), "b": (236, 40, 66)}
LAEUFT, SPRINGT, PLATSCH, NOCHMAL, PLATSCH2, GEHT, WEG, NACHTS, EISIG, HELL, KOMMT, HOPP, KLACK, SITZT, STEHT, LACHT, ENDE = 2, 20, 32, 54, 66, 92, 106, 108, 142, 148, 150, 168, 180, 188, 200, 212, 254
KX, L, R = 7, 21, 46                                     # Kater, Rand der Pfütze links und rechts


def pfuetze(b, f):
    """Große Pfütze im Schnee; über Nacht wächst das Eis von beiden Rändern zur Mitte."""
    b.rechteck(L, 14, R - L + 1, 1, WASSER)
    b.rechteck(L + 2, 15, R - L - 3, 1, WASSER)
    if f >= NACHTS + 10:
        p = min(1, (f - NACHTS - 10) / (EISIG - NACHTS - 10))
        n = round((R - L + 2) / 2 * p)
        for x0 in (L, R - n + 1):
            b.rechteck(x0, 14, n, 1, EIS)
            b.rechteck(max(L + 2, x0), 15, min(n, R - 1 - max(L + 2, x0)), 1, EIS)
        if 0 < p < 1:                                    # Reif glitzert an der Kante
            for x in (L + n, R - n):
                for k in range(2):
                    b.setze(x - 1 + 2 * k, 13 - (f // 3 + 2 * k) % 4, EIS_H)
        if p >= 1:
            for x in (L + 4, L + 13, L + 22):            # Glanz auf dem Eis
                b.rechteck(x, 14, 4, 1, EIS_H)
                b.rechteck(x + 2, 15, 3, 1, EIS_H)


TROPFEN = ((-31, 6, 4), (-29, 8, 5), (-27, 9, 4), (-25, 7, 7), (-28, 10, 8), (-24, 9, 10), (-16, 12, 13), (-10, 10, 13), (-5, 12, 13), (4, 11, 13), (9, 9, 13), (14, 11, 13))
DAUER = 22


def spritzer(b, u, x):
    """Eine hohe Fontäne, links klatscht sie genau auf den Kater; u = Bilder seit dem Platsch."""
    if 0 <= u < DAUER + 5:
        p = min(1, u / DAUER)
        for k, (weit, hoch, ziel) in enumerate(TROPFEN):
            if k < 6 or u < DAUER:                       # auf dem Kater bleibt das Wasser noch kurz stehen und rinnt
                px, py = x + weit * p, 13 + (ziel - 13) * p - 4 * hoch * p * (1 - p) + max(0, u - DAUER)
                b.rechteck(round(px), max(0, round(py)), 3 if k < 6 else 2, 2, (WASSER, (220, 240, 255))[k % 2])


def schirm(b, x, offen):
    """Regenschirm neben dem Kater, das Dach 17 breit; offen = 0 bis 1."""
    x += 7
    b.rechteck(x, 3, 1, 10, (110, 60, 50))
    b.setze(x + 1, 13, (110, 60, 50))
    for k, w in enumerate((1, 5, 7, 8)):
        h = round(w * offen)
        for q in range(-h, h + 1):
            if k < 3 or abs(q) % 4 != 2:
                b.setze(x + q, k, SCHIRM_H if k and abs(q) in (0, 4) else SCHIRM)
    b.rechteck(x - 2, 9, 2, 2, (255, 146, 50))


def arme(b, x, y):
    """Beide Arme weit zur Seite hochgerissen."""
    x, y = round(x), round(y)
    for s in (-1, 1):
        for q in range(4):
            b.rechteck(x + s * (4 + q) - (s < 0 and q < 0), y - 4 - q, 1, 2, REGEN["j"] if q < 3 else (250, 206, 170))


def sitzkind(b, x, f, links, froh):
    """Das Kind auf dem Hosenboden, die Stiefel nach vorn gestreckt."""
    kind(b, x, 15, f, links, farben=REGEN, beine=False, froh=froh, mund="lacht" if froh else "o")
    s = -1 if links else 1
    b.rechteck(min(x + 3 * s, x + 6 * s), 12, 4, 2, REGEN["p"])
    b.rechteck(min(x + 7 * s, x + 8 * s), 12, 2, 2, REGEN["b"])
    b.setze(x + 8 * s, 11, REGEN["b"])


def extra(bild, f, leer):
    p = min(1, max(0, (f - NACHTS) / 12)) if f < HELL else 1 - min(1, (f - HELL) / 10)
    himmel = himmelsfarbe((TAG, NACHT), p)
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, TAG if e is leer else himmel)
        e.rechteck(0, 14, 64, 2, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)
        pfuetze(e, 0 if e is leer else f)
    b = bild
    if NACHTS + 9 <= f < HELL:                       # der Mond zieht auf
        my = round(wegpunkt(f, ((NACHTS + 9, 11), (NACHTS + 20, 4))))
        b.kreis(44, my, 3, (255, 240, 170))
        for x, y in ((24, 2), (31, 6), (56, 3)):
            b.setze(x, y, WEISS)
        b.rechteck(0, 14, 64, 2, mischen(SCHNEE, NACHT, 0.35))
        pfuetze(b, f)
    # der Kater: trocken, klatschnass, schlafend, unter dem Schirm, vergnügt
    nass = PLATSCH + DAUER - 5 <= f < NACHTS + 8
    augen = "zu" if NACHTS + 2 <= f < KOMMT or 0 <= f - PLATSCH - DAUER + 5 < 7 or 0 <= f - PLATSCH2 - DAUER + 5 < 7 else "froh" if f >= LACHT else "auf"
    if f >= KOMMT:
        schirm(b, KX, min(1, (f - KOMMT) / 6))
    farben = {"o": (214, 108, 44), "w": (226, 214, 220)} if nass else {}
    zittern = (f // 2) % 2 if WEG - 16 <= f < NACHTS else 0
    kater(b, KX + zittern, 13, f, augen, blick=-1, links=True, farben=farben)
    if f >= LACHT:                                       # jetzt lacht der Kater
        b.rechteck(KX, 10, 3, 1 + (f // 5) % 2, (232, 84, 120))
    if nass:                                             # es tropft von ihm herunter
        if f > PLATSCH2 + 24 or PLATSCH + 24 < f < PLATSCH2 + 16:
            for s in (-1, 1):                            # böse Brauen
                b.setze(KX + 1 + s, 6, (90, 36, 30))
                b.setze(KX + 1 + 2 * s, 6, (90, 36, 30))
                b.setze(KX + 1 + 3 * s, 5, (90, 36, 30))
        for k, x in enumerate((KX - 5, KX + 7)):
            b.rechteck(x, 6 + (f // 2 + 3 * k) % 7, 1, 2, WASSER)
    spritzer(b, f - PLATSCH, 36)
    spritzer(b, f - PLATSCH2, 36)
    # das Kind
    if LAEUFT <= f < SPRINGT:
        kind(b, wegpunkt(f, ((LAEUFT, 72), (SPRINGT, 54))), 13, f, True, True, farben=REGEN)
    elif SPRINGT <= f < PLATSCH:
        x, y = wurf((f - SPRINGT) / (PLATSCH - SPRINGT), 54, 13, 36, 13, 1.5)
        kind(b, x, y, f, True, farben=REGEN, mund="lacht")
        arme(b, x, y)
    elif PLATSCH <= f < NOCHMAL or PLATSCH2 <= f < GEHT:
        kind(b, 36, 14, f, True, froh=True, farben=REGEN, mund="lacht")
        arme(b, 36, 14)
        b.rechteck(L, 14, R - L + 1, 1, WASSER)
    elif NOCHMAL <= f < PLATSCH2:
        x, y = wurf((f - NOCHMAL) / (PLATSCH2 - NOCHMAL), 36, 13, 36, 13, 0.9)
        kind(b, x, y, f, True, farben=REGEN, mund="lacht")
        arme(b, x, y)
    elif GEHT <= f < WEG:
        kind(b, wegpunkt(f, ((GEHT, 36), (WEG, 74))), 13, f, False, True, farben=REGEN)
    elif KOMMT <= f < HOPP:
        kind(b, wegpunkt(f, ((KOMMT, 74), (HOPP, 56))), 13, f, True, True, farben=REGEN)
    elif HOPP <= f < KLACK:
        x, y = wurf((f - HOPP) / (KLACK - HOPP), 56, 13, 42, 13, 1.5)
        kind(b, x, y, f, True, farben=REGEN, mund="lacht")
        arme(b, x, y)
    elif KLACK <= f < SITZT:                             # die Füße rutschen weg
        x = wegpunkt(f, ((KLACK, 42), (SITZT, 38)))
        kind(b, x + (f // 2) % 2, 13, f, True, farben=REGEN, mund="o")
        arme(b, x + (f // 2) % 2, 13)
    elif f >= SITZT:
        x = wegpunkt(f, ((SITZT, 38), (STEHT, 28)))
        sitzkind(b, round(x), f, True, f >= LACHT)
        if f >= LACHT:                                   # beide Arme hoch
            for s in (-1, 1):
                strich(b, [(round(x) + 4 * s, 10), (round(x) + 6 * s, 8)], REGEN["j"])
                b.rechteck(round(x) + 7 * s, 6, 1, 2, (250, 206, 170))
        if SITZT <= f < STEHT:                           # Fahrtstriche auf dem Eis
            for q in range(3):
                b.setze(round(x) + 6 + 2 * q, 13, WEISS)
    if SITZT + 2 <= f < LACHT:                           # Sternchen um den Kopf
        for k in range(3):
            w = f * 0.35 + k * 2.1
            b.setze(round(x) + round(6 * math.cos(w)), 3 + round(1.4 * math.sin(w)), (255, 240, 90))
    zeichen(b, f, "ausruf", KLACK, 14, 50, 0, (230, 40, 60))
    if f >= LACHT + 10:
        herzchen(b, 42, 0 + (f // 10) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 204)
