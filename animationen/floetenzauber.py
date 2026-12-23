"""Die Maus spielt auf der Flöte, und aus dem Korb steigt die grüne Schlange und tanzt. Da richtet sich nebenan auch der Schwanz des Katers auf und tanzt mit, und er schaut ihm verdutzt zu, dann fängt der lange Schal des Bären an, und um Mitternacht schlängeln sich sogar die Raketen im Takt über den Himmel."""
import math

from szene import szene
from _beiwerk import baer
from _buehne import NACHT, draussen, weich
from _form import mal
from _gestalten import maus
from _manege import note
from _raffen import gerafft
from _requisiten import KATER, KATERF
from _strahlen import strahlen
from _truhe import SITZT, _gesicht

NAME = "floetenzauber"
TITEL = "Die Zauberflöte der Maus"
MODELL = "Opus 5.6"

SPIELT, SCHLANGE, SCHWANZ, SCHAL, FEST, ENDE = 14, 26, 74, 116, 160, 254
MX, KORB, KX, BX = 4, 18, 34, 55
GRUEN, GRUEN_H, ROT, ROT_H = (60, 210, 90), (180, 250, 130), (255, 60, 80), (255, 170, 180)


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def tanzt(b, x, unten, hoch, f, farbe, hell, versatz=0.0, dick=2, weit=1.6):
    """Etwas Langes richtet sich ab Zeile unten auf und schlängelt sich; liefert die Spitze."""
    px, py = x, unten
    for k in range(round(hoch * 2) + 1):
        h = k / 2
        px = x + weit * min(1, h / 3) * math.sin(h * 0.8 - f * 0.2 + versatz)
        py = unten - h
        b.rechteck(round(px), round(py), dick, 1, hell if round(h) % 4 == 3 else farbe)
    return round(px), round(py)


def extra(bild, f, leer):
    # die Raketen schlängeln sich im Takt hinauf
    if f >= FEST:
        for t, x, farben in ((FEST, 26, ((255, 250, 190), (255, 170, 50))), (FEST + 14, 45.4, ((225, 250, 255), (90, 200, 255))), (FEST + 36, 26, ((255, 235, 250), (255, 110, 210))),
                             (FEST + 50, 45.4, ((230, 255, 220), (110, 240, 120)))):
            u = f - t
            platzt = x == 26                            # rechts ist kein Platz, dort zischt sie oben hinaus
            if 0 <= u < (20 if platzt else 34):
                kopf = 13 - 0.55 * u
                for k in range(26):
                    y = kopf + k / 2
                    if y <= 13.4:
                        bild.setze(x + (1.6 if platzt else 0.8) * math.sin(y * 0.9 + 0.4), y, (255, 255, 255) if k < 2 else farben[1])
            if platzt:
                strahlen(bild, f, t + 20, x, 3, farben, r=3, grund=NACHT, dauer=26)
    # die Maus mit der Flöte
    spielt = f >= SPIELT
    wiegt = (f // 8) % 2 if spielt else 0
    maus(bild, MX, 13 - wiegt, f, zu_=spielt and (f // 22) % 2)
    bild.rechteck(MX + 3, 11 - wiegt, 5, 1, (255, 215, 110))
    bild.setze(MX + 5, 10 - wiegt, (255, 245, 200))
    if spielt:
        for k, c in enumerate(((255, 220, 90), (255, 130, 200))):
            u = (f + 14 * k) % 28
            if u < 24:
                note(bild, MX + 1 + (k * 4) - 2 + (u // 9), 4 - u // 7, c)
    # die Schlange im Korb
    if f >= SCHLANGE:
        sx, sy = tanzt(bild, KORB - 1, 9, 5.5 * weich(f, SCHLANGE, SCHLANGE + 26), f, GRUEN, GRUEN_H, weit=1.2)
        bild.rechteck(sx - 2, sy - 2, 5, 2, GRUEN)       # Kopf mit zwei hellen Augen
        bild.rechteck(sx - 1, sy, 3, 1, GRUEN)
        for dx in (-1, 1):
            bild.setze(sx + dx, sy - 2, (255, 255, 255))
            bild.setze(sx + dx, sy - 1, (20, 16, 40))
        if f % 30 < 6:
            bild.setze(sx, sy + 1, ROT)
    for k, breit in enumerate((9, 9, 9, 7, 7)):
        for dx in range(breit):
            bild.setze(KORB - breit // 2 + dx, 9 + k, (240, 180, 90) if (dx + k) % 2 else (190, 116, 70))
    bild.rechteck(KORB - 5, 9, 11, 1, (255, 214, 130))
    # der Kater schaut seinem eigenen Schwanz zu
    wach = f >= SCHWANZ
    if wach:
        tanzt(bild, KX + 6, 12, 9 * weich(f, SCHWANZ, SCHWANZ + 24), f, KATERF["o"], (255, 214, 140), 1.5, weit=1.3)
        bild.rechteck(KX + 3, 12, 4, 2, KATERF["o"])
    else:
        bild.rechteck(KX + 4, 13, 2, 1, KATERF["o"])
        bild.setze(KX + 6, 12 + (f // 9) % 2, KATERF["o"])
    mal(bild, KX + 0.5, 13, SITZT, KATERF)
    z = _gesicht(list(KATER), "weit" if SCHWANZ + 6 <= f < SCHWANZ + 50 else "zu" if f % 52 in (14, 15, 16) or f >= FEST and (f // 12) % 3 == 0 else "auf", "zu")
    mal(bild, KX + 0.5, 9, z, KATERF)
    # der Bär und sein langer Schal
    baer(bild, BX - 1, 13 - (wiegt if f >= SCHAL + 20 else 0), f, froh=f >= SCHAL + 20, schreck=SCHAL + 4 <= f < SCHAL + 20)
    by = 13 - (wiegt if f >= SCHAL + 20 else 0)
    bild.rechteck(BX - 5, by - 4, 8, 1, ROT)
    if f < SCHAL:
        bild.rechteck(BX + 3, by - 4, 2, 5, ROT)
        bild.rechteck(BX + 3, by, 2, 1, ROT_H)
    else:
        u = weich(f, SCHAL, SCHAL + 22)
        bild.rechteck(BX + 3, 9, 3, 1, ROT)
        if u < 0.2:
            bild.rechteck(BX + 3, 9, 2, 4, ROT)
        tanzt(bild, BX + 5, 9, 7.5 * u, f, ROT, ROT_H, 3.0, weit=1.1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 176)
