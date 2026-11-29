"""Mitternachtsglocke: Nahaufnahme eines verschneiten Kirchturms in der Silvesternacht. Oben das
große, dunkle Zifferblatt mit goldenen Strichen statt Ziffern; der große Zeiger springt Minute für
Minute auf zwölf (bei jedem Sprung zuckt er hell auf). Dann schwingt im Schallfenster darunter die
große Glocke unter ihrem Holzbalken, bei jedem Anschlag läuft ein Schallring über Mauer und Himmel.
Unten auf dem Platz links und rechts vom Turm gehen kleine Paare aufeinander zu und umarmen sich,
danach stoßen sie an, die Sektgläser blitzen, und links und rechts steigen Raketen auf und platzen
bunt (die Gläser spiegeln ihr Licht). Zum Schluss verklingt die Glocke, die Paare senken die
Gläser, und der große Zeiger läuft im Zeitraffer einmal herum bis acht vor zwölf – 255 Bilder,
die Runde geht ohne Sprung in sich über.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum ein schlichter Turm aus gleichen Mauerspalten, ein dunkles
Zifferblatt (wenige helle Pixel), zwei Sterne, je Rakete nur acht Funken und nur sieben Raketen.
Alle Paare bestehen aus denselben zwei Figuren (gleiche Spalten kosten fast nichts), und die
Schallringe bleiben klein, meist auf der Turmmauer.
"""
import math

from basis import (B, GELB, GOLD, HAUT, HELLBLAU, HELLBRAUN, LILA, PINK, ROT, TUERKIS, WEISS, Bild,
                   dimmen)

NAME = "mitternachtsglocke"
TITEL = "Mitternachtsglocke"
MODELL = "Opus 5.5 hoch"

HIMMEL = (0, 0, 18)
STEIN = (52, 50, 84)                           # Turmmauer (große Fläche, gedämpft)
KANTE = (72, 70, 108)                          # Ecklisenen des Turms, etwas heller
SCHNEE = (180, 190, 230)                       # Schnee auf Gesims und Platz
PLATZ = (95, 105, 150)                         # Schnee auf dem Platz (gedämpft)
BLATT = (6, 6, 30)                             # dunkles Zifferblatt
STRICH = (150, 110, 40)                        # Stundenstriche
VIERTEL = (255, 220, 140)                      # Striche bei 12, 3, 6 und 9
ZEIGER = GOLD
FENSTER = (10, 12, 44)                         # Schallfenster innen
BALKEN = HELLBRAUN                             # Glockenbalken aus Holz (sehr dunkel, auf blauem Grund)
BRONZE = (255, 140, 0)
KLOEPPEL = (255, 235, 150)
SEKT = (255, 230, 120)
STERN = (255, 240, 200)
STERNE = [(5, 1, 0, 51), (58, 2, 40, 85)]     # x, y, Phase, Periode (teilen 255)

TURM = (21, 43)                                # Turm von … bis (einschließlich)
MX, MY, R = 32, 5, 5.4                         # Zifferblatt
GX, GY = 32, 12                                # Aufhängung der Glocke

# ── Ablauf ──
SPRUENGE = [8, 20, 32, 44]                     # hier springt der große Zeiger eine Stufe weiter
START_WINKEL = -48                             # acht vor zwölf (Grad ab zwölf)
ZWOELF = SPRUENGE[-1]
SCHWUNG = 16                                   # Bilder je ganzer Schwingung (zwei Anschläge)
LAEUTEN = (ZWOELF + 2, 214)                    # die Glocke schwingt von … bis
VOLL_BIS = ZWOELF + 2 + 6 * SCHWUNG            # zwölf kräftige Schläge, danach klingt sie aus
RUECK = 226                                    # ab hier läuft der große Zeiger im Zeitraffer herum

# Paare: x der linken Figur, Mütze/Mantel links, Mütze/Mantel rechts, Verzug
ER = (ROT, (0, 90, 230))                       # Mütze, Mantel
SIE = (GELB, (190, 20, 130))
PAARE = [(2, ER, SIE, 0), (12, SIE, ER, 3), (45, ER, SIE, 2), (55, SIE, ER, 5)]
HOSE = (20, 20, 50)
FIGUR = ["mmm", "hhh", "jjj", "jjj", "b.b"]    # 3 breit, 5 hoch, Füße auf Zeile 14

# Raketen: Start, x, Höhe des Platzers, Farbe
STEIG, BLUETE = 7, 18
RAKETEN = [(136, 9, 3, ROT), (146, 52, 4, HELLBLAU), (156, 15, 2, GOLD), (166, 58, 3, PINK),
           (176, 5, 4, TUERKIS), (186, 48, 2, GELB), (196, 12, 3, LILA)]


def _r(v):
    """Kaufmännisch runden, von null weg (links und rechts gleich)."""
    return int(math.copysign(math.floor(abs(v) + 0.5), v))


def winkel(f):
    """Großer Zeiger in Grad ab zwölf."""
    if f < RUECK:
        stufe = sum(1 for s in SPRUENGE if f >= s)
        return START_WINKEL + stufe * 12
    s = (f - RUECK) / (255 - RUECK)
    return 360 * (s * s * (3 - 2 * s)) * (312 / 360)       # 0 → 312 Grad (= -48)


def zifferblatt(bild, f):
    hell = any(0 <= f - s < 2 for s in SPRUENGE)            # beim Sprung zuckt der Zeiger hell
    blitz = 0 <= f - ZWOELF < 6
    bild.kreis(MX, MY, R, BLATT)
    for k in range(12):
        w = math.radians(k * 30)
        farbe = (WEISS if blitz else VIERTEL) if k % 3 == 0 else STRICH     # Viertel heller
        bild.setze(MX + _r(4.6 * math.sin(w)), MY - _r(4.6 * math.cos(w)), farbe)
    bild.setze(MX, MY - 1, ZEIGER)                          # kleiner Zeiger: steht fast oben
    bild.setze(MX, MY - 2, ZEIGER)
    w = math.radians(winkel(f))
    farbe = WEISS if hell else ZEIGER
    for i in range(1, 4):
        bild.setze(MX + _r(i * math.sin(w)), MY - _r(i * math.cos(w)), farbe)
    bild.setze(MX, MY, farbe)


def schwingung(f):
    """Auslenkung der Glocke (-1.5 … 1.5) und ob gerade angeschlagen wird."""
    a, e = LAEUTEN
    if not a <= f < e:
        return 0.0, None
    t = f - a
    amp = min(1.0, t / 6) * (1.0 if f < VOLL_BIS else max(0.0, 1 - (f - VOLL_BIS) / (e - VOLL_BIS)))
    s = 1.5 * amp * math.sin(2 * math.pi * t / SCHWUNG)
    p = t % SCHWUNG
    schlag = 1 if p == SCHWUNG // 4 else (-1 if p == 3 * SCHWUNG // 4 else None)
    return s, (schlag if amp > 0.2 else None)


def anschlaege():
    """Bilder, in denen der Klöppel anschlägt, mit Stärke."""
    liste = []
    for f in range(*LAEUTEN):
        s, schlag = schwingung(f)
        if schlag:
            _, e = LAEUTEN
            st = 1.0 if f < VOLL_BIS else max(0.25, 1 - (f - VOLL_BIS) / (e - VOLL_BIS))
            liste.append((f, st))
    return liste


ANSCHLAEGE = anschlaege()


def schallringe(bild, f):
    """Ringe um die Glocke, nur auf Mauer und Himmel."""
    for start, st in ANSCHLAEGE:
        t = f - start
        dauer = 6 if st == 1.0 else 4                       # beim Ausklingen kleiner und kürzer
        if 0 <= t < dauer:
            r = 5 + t * 1.5
            h = round(st * (1 - t / dauer) * 4) / 4
            if h < 0.25:
                continue
            farbe = dimmen(GELB, h)
            for y in range(0, 16):
                for x in range(B):
                    if abs(math.hypot(x - GX, (y - 14) * 1.2) - r) < 0.6 and bild.hole(x, y) in (HIMMEL, STEIN, KANTE):
                        bild.setze(x, y, farbe)


def turm(bild, f):
    a, e = TURM
    bild.rechteck(a, 0, e - a + 1, 16, STEIN)
    bild.rechteck(a, 0, 2, 16, KANTE)
    bild.rechteck(e - 1, 0, 2, 16, KANTE)
    zifferblatt(bild, f)
    bild.rechteck(a, 11, e - a + 1, 1, SCHNEE)            # verschneites Gesims
    bild.rechteck(27, 13, 11, 3, FENSTER)                    # Schallfenster mit rundem Bogen
    bild.rechteck(28, 12, 9, 1, FENSTER)


def glocke(bild, f):
    s, schlag = schwingung(f)
    bild.rechteck(28, 12, 9, 1, BALKEN)
    bild.setze(GX, GY, BRONZE)
    for dy, halb in ((1, 1), (2, 1), (3, 2)):                # Haube, Flanke, ausgestellter Rand
        v = _r(s * dy / 3)
        bild.rechteck(GX - halb + v, GY + dy, 2 * halb + 1, 1, BRONZE)
    if schlag:                                              # der Klöppel trifft den Rand
        bild.setze(GX + _r(s) + schlag * 2, 15, KLOEPPEL)


def paar(bild, f, x0, links, rechts, verzug):
    """Zwei Figuren: stehen, umarmen sich, stoßen an, schauen den Raketen zu."""
    t = f - verzug
    # Abstand zwischen den beiden: 2 = getrennt, 0 = Umarmung
    if ZWOELF + 4 <= t < ZWOELF + 52:
        k = t - (ZWOELF + 4)
        luecke = max(0, 2 - k // 3) if k < 44 else min(2, (k - 44) // 2)
    else:
        luecke = 2
    umarmt = luecke == 0
    wiegen = 1 if umarmt and (t // 8) % 2 else 0
    xa = x0 + (1 if luecke < 2 else 0) + wiegen
    xb = x0 + 5 - (1 if luecke == 0 else 0) + wiegen
    for x, (muetze, mantel) in ((xa, links), (xb, rechts)):
        bild.figur(x, 10, FIGUR, {"m": muetze, "h": HAUT, "j": mantel, "b": HOSE})
    if umarmt:                                              # Arme um den anderen
        bild.setze(xa + 3, 12, links[1])
        bild.setze(xb - 1, 12, rechts[1])
        return None
    # Gläser in der Lücke: unten gehalten, zum Anstoßen gehoben
    hoch = ZWOELF + 58 <= t < 232
    gy = 11 if hoch else 13
    return (xa + 3, xb - 1, gy, luecke)


def feuerwerk(bild, f):
    """Raketen links und rechts; liefert die Farbe des frischesten Platzers (oder None)."""
    schein = None
    for start, x, zy, farbe in RAKETEN:
        t = f - start
        if t < 0 or t >= STEIG + BLUETE:
            continue
        if t < STEIG:
            s = t / STEIG
            y = round(14 - (14 - zy) * (1 - (1 - s) ** 2))
            bild.setze(x, y, (255, 235, 170))
            bild.setze(x, y + 1, dimmen(GOLD, 0.5))
            continue
        k = t - STEIG
        if k < 5:
            schein = farbe
        h = round((1.0 if k <= 6 else 1 - (k - 6) / (BLUETE - 6)) * 4) / 4
        if h < 0.25:
            continue
        r = 4.2 * (1 - math.exp(-(k + 0.5) / 2.5))
        for i in range(8):
            w = i * math.pi / 4
            px = x + _r(r * math.cos(w))
            py = zy + _r(r * math.sin(w) * 0.9 + 0.02 * k * k)
            if TURM[0] - 1 <= px <= TURM[1] + 1:
                continue
            bild.setze(px, py, dimmen(farbe, h))
        if k < 2:
            bild.setze(x, zy, WEISS)
    return schein


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        for x, y, phase, periode in STERNE:
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        schein = feuerwerk(bild, f)
        bild.rechteck(0, 15, B, 1, PLATZ)
        turm(bild, f)
        glocke(bild, f)
        schallringe(bild, f)
        for x0, links, rechts, verzug in PAARE:
            g = paar(bild, f, x0, links, rechts, verzug)
            if g:
                xa, xb, gy, luecke = g
                t = f - verzug
                klirr = any(0 <= t - k < 2 for k in (ZWOELF + 64, ZWOELF + 76))
                farbe = WEISS if klirr else (schein or SEKT)
                if luecke == 2:
                    bild.setze(xa, gy, farbe)
                    bild.setze(xb, gy, farbe)
                if klirr:
                    bild.setze(xa, gy - 2, WEISS)
                    bild.setze(xb, gy - 2, WEISS)
        liste.append(bild)
    return liste
