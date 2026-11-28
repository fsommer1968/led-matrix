"""Raketenbatterie: Silvesternacht auf dem verschneiten Feld. In der Mitte steht eine Feuerwerks-
batterie im Schnee, links und rechts schauen je drei Leute zu. Die Lunte glimmt zum Kasten, dann
schießt die Batterie Salve um Salve: zuerst bunte Leuchtkugeln in weiten Bögen nach beiden Seiten,
dann Kometen mit goldenem Schweif, die oben zu kleinen Sternen zerplatzen, zum Schluss drei große
Goldregen, die bis auf den Schnee herabsinken. Nach jeder Salve zieht der Rauch nach rechts ab und
die Leute klatschen, nach dem Goldregen reißen sie die Arme hoch und hüpfen. Am Ende glimmt die
nächste Lunte – 255 Bilder, die Runde schließt ohne Sprung.

Anders als feuerwerk.py (Stadt, große Kugeln, Jahreszahl) und feuerwerk_tal.py (Tal mit Dörfern,
einzelne Raketen): hier ist die Batterie am Boden der Mittelpunkt, alles kommt aus ihren Rohren.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum ist das ganze Feuerwerk um die Mittelspalte gespiegelt (die rechte
Hälfte wiederholt die Spalten der linken), über den Zuschauern platzt nichts, die rechte Gruppe
ist eine Kopie der linken (gleiche Spaltenfolge), die Leute bestehen aus fast gleichen Spalten,
der Kasten aus zwei Spaltenformen im Wechsel; nur zwei Sterne je Seite, über den Zuschauern (in
ohnehin eigens gespeicherten Spalten, rechts als Kopie), kein Schneefall.
"""
import math

from basis import (B, GELB, GOLD, HAUT, HELLBLAU, HELLGRUEN, LILA, ORANGE, PINK, ROT, TUERKIS, WEISS,
                   Bild, dimmen, mischen)

NAME = "raketenbatterie"
TITEL = "Batteriefeuerwerk im Schnee"

HIMMEL = (0, 0, 16)
KANTE = (110, 120, 165)                        # oberste Zeile des Schnees
SCHNEE = (46, 54, 96)                          # darunter gedämpft (große Fläche)
KASTEN = (200, 0, 20)                          # Batterie: roter Karton …
BAND = (255, 190, 0)                           # … mit goldenem Band
ROHR = (95, 95, 110)                           # Rohrmündungen
KOPF = (255, 235, 170)                         # Kopf eines Kometen
RAUCH = ((84, 84, 100), (60, 60, 74), (40, 40, 52))    # frisch, dünner, fast fort
HOSE = (40, 44, 82)
BLAU = (0, 70, 255)
GRUEN = (0, 180, 40)

MITTE = 32                                     # Spiegelachse: die Spalte des mittleren Rohrs
BODEN = 13                                     # Zeile der Schneekante
ROHRE = (0, 2, 4)                              # Rohre: Abstand von der Mitte (nach beiden Seiten)
HALB = 5                                       # der Kasten reicht von MITTE - HALB bis MITTE + HALB
MUND = 9                                       # Zeile der Rohrmündungen

# Zuschauer: linke Spalte, Zeile der Mütze, Mütze, Bommel, Schal, Jacke; die rechte Gruppe steht
# VERSATZ Spalten weiter und ist sonst gleich (die Matrix speichert sie als Kopie)
LEUTE = [(2, 6, ROT, WEISS, None, BLAU), (7, 8, GELB, None, None, PINK), (12, 6, WEISS, None, ORANGE, GRUEN)]
VERSATZ = 47
# Sterne nur über den Zuschauern (dort platzt nichts), rechts dieselben VERSATZ Spalten weiter:
# Spalte, Zeile, Phase, Periode
STERN = (255, 240, 200)
STERNE = [(5, 1, 0, 51), (10, 3, 30, 85)]

# Ablauf (Bilder)
LUNTE_AB, LUNTE_DAUER = 239, 24                # die Lunte glimmt über das Ende der Runde hinweg
KLATSCHEN = [(78, 97), (166, 184)]             # nach den ersten beiden Salven
JUBEL = (220, 240)                             # nach dem Goldregen: Arme hoch und hüpfen

# 1. Salve – Leuchtkugeln in Bögen, je Fächer eine Farbe: Start, Farbe, Bögen (Verzögerung, Rohr,
# Weite, Höhe) – immer links und rechts zugleich; mal von innen nach außen, mal umgekehrt, zum
# Schluss alle Rohre auf einmal
SCHEITEL = 9                                   # so viele Bilder steigt eine Leuchtkugel, dann fällt sie
INNEN, MITTEL, AUSSEN = (2, 7, 7.5), (4, 11, 6.5), (4, 15, 5.5)
FAECHER = [(10, ROT, ((0, *INNEN), (3, *MITTEL), (6, *AUSSEN))),
           (22, HELLGRUEN, ((0, *AUSSEN), (3, *MITTEL), (6, *INNEN))),
           (34, HELLBLAU, ((0, *INNEN), (3, *MITTEL), (6, *AUSSEN))),
           (46, PINK, ((0, *AUSSEN), (3, *MITTEL), (6, *INNEN))),
           (57, GELB, ((0, *INNEN), (0, *MITTEL), (0, *AUSSEN)))]
# 2. Salve – Kometen: Start, Rohr, Abstand von der Mitte oben, Zeile oben, Farbe, Farbe der Mitte, Art
STEIG = 8                                      # so viele Bilder steigt ein Komet
STERN_DAUER = 14
KOMETEN = [(98, 0, 0, 2, TUERKIS, WEISS, 0), (103, 2, 6, 3, PINK, GELB, 1), (108, 4, 12, 4, HELLGRUEN, WEISS, 0),
           (113, 2, 5, 2, ROT, GELB, 0), (118, 0, 0, 3, LILA, WEISS, 1), (118, 4, 11, 3, HELLBLAU, WEISS, 1),
           (124, 2, 6, 4, GELB, WEISS, 0), (129, 4, 12, 2, PINK, GELB, 1), (134, 0, 0, 2, HELLGRUEN, GELB, 0),
           (139, 2, 7, 3, TUERKIS, WEISS, 1), (144, 4, 12, 4, ROT, GELB, 0)]
# 3. Salve – Goldregen: Start, Rohr, Abstand von der Mitte oben, Zeile oben
REGEN_DAUER = 40
GOLDREGEN = [(186, 4, 10, 3), (190, 0, 0, 2)]
# Arme eines Goldregens (rechte Hälfte, links gespiegelt): Winkel (-90 = nach oben), Weite, Sinken je Bild
ARME = ((-90, 0.6, 0.27), (-58, 1.0, 0.24), (-22, 1.0, 0.29), (18, 0.7, 0.25))
# Rauch: Start, Spalte – zieht nach rechts oben ab
RAUCH_DAUER = 30
WOLKEN = [(64, 31), (70, 33), (76, 30), (82, 32), (148, 31), (154, 33), (160, 30), (166, 32),
          (204, 31), (210, 33), (216, 30), (222, 32)]


def _stufe(h):
    """Helligkeit auf deutliche Stufen (feine Abstufungen zeigt die Matrix nicht)."""
    return 1.0 if h > 0.85 else 0.7 if h > 0.55 else 0.45 if h > 0.3 else 0.25 if h > 0.15 else 0.0


def kugel(t, rohr, weite, hoch, farbe):
    """Leuchtkugel t Bilder nach dem Abschuss: Punkte (Abstand von der Mitte, Zeile, Farbe, Helligkeit).
    Sie steigt SCHEITEL Bilder lang, fällt dann im Bogen bis kurz über den Schnee und zieht eine
    Leuchtspur hinter sich her."""
    fall = hoch / SCHEITEL ** 2
    ende = SCHEITEL + math.sqrt((BODEN - 2 - (MUND - 1 - hoch)) / fall)   # hier ist sie fast am Boden

    def ort(tt):
        tt = max(0.0, tt)
        return round(rohr + (weite - rohr) * tt / ende), round(MUND - 1 - hoch + fall * (tt - SCHEITEL) ** 2)
    if t >= ende:
        return []
    hell = 1.0 if t < ende - 4 else 0.25 + 0.2 * (ende - t)          # verglimmt im Fallen
    punkte, belegt = [], {ort(t)}
    for zurueck, h in ((1, 0.7), (2, 0.45), (3, 0.45), (4, 0.25), (5, 0.25), (6, 0.25)):   # Leuchtspur
        o = ort(t - zurueck)
        if t - zurueck >= 0 and o not in belegt:
            belegt.add(o)
            punkte.append((*o, farbe, hell * h))
    punkte.append((*ort(t), mischen(farbe, WEISS, 0.5) if t < 3 else farbe, hell))
    return punkte


def aufstieg(t, rohr, oben, zeile):
    """Komet steigt aus dem Rohr schräg nach außen: schnell los, oben langsamer; goldener Schweif."""
    def ort(tt):
        s = 1 - (1 - max(0.0, tt) / STEIG) ** 2
        return round(rohr + (oben - rohr) * s), round(MUND - 1 - (MUND - 1 - zeile) * s)
    punkte, belegt = [], {ort(t)}
    for zurueck, c, h in ((1, GOLD, 1.0), (2, GOLD, 0.7), (3, ORANGE, 0.45), (4, ORANGE, 0.25)):
        o = ort(t - zurueck)
        if t - zurueck >= 0 and o not in belegt:
            belegt.add(o)
            punkte.append((*o, c, h))
    punkte.append((*ort(t), KOPF, 1.0))
    return punkte


def stern(k, d, cy, farbe, farbe2, art):
    """Kleiner Stern k Bilder nach dem Platzen eines Kometen (um die eigene Achse gespiegelt):
    Art 0 eine runde Blüte aus acht Funken, Art 1 sechs lange Strahlen."""
    if k == 0:
        return [(d + dx, cy + dy, WEISS, 1.0) for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1))]
    hell = 1.0 if k <= 6 else 1 - (k - 6) / (STERN_DAUER - 6) * 0.8
    c = mischen(farbe, WEISS, 0.5) if k < 3 else farbe
    winkel, radius, spur = (((-90, -45, 0, 45, 90), 3.0, ((1.0, 1.0),)),
                            ((-90, -30, 30, 90), 3.6, ((1.0, 1.0), (0.5, 0.45))))[art]
    punkte = []
    for i, grad in enumerate(winkel):                                # rechte Hälfte, links gespiegelt
        if k >= STERN_DAUER - 6 and (i + k // 2) % 2:                # verlöschen funkelnd
            continue
        w = math.radians(grad)
        for anteil, h in spur:
            r = radius * anteil * (1 - math.exp(-(k + 0.5) / 2.4))
            dx = round(r * math.cos(w) * 1.1)
            y = round(cy + r * math.sin(w) * 0.85 + 0.008 * k * k)
            punkte.append((d + dx, y, c, hell * h))
            if dx:
                punkte.append((d - dx, y, c, hell * h))
    if k <= 7:
        punkte.append((d, cy, farbe2, 1.0))
    return punkte


def weide(k, d, cy):
    """Goldregen k Bilder nach dem Platzen: die Arme öffnen sich, hängen über und sinken als goldene
    Fäden langsam bis auf den Schnee."""
    if k == 0:
        return [(d + dx, cy + dy, WEISS, 1.0) for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1))]
    c = GELB if k < 6 else GOLD if k < 30 else ORANGE
    hell = 1.0 if k <= 28 else 1 - (k - 28) / (REGEN_DAUER - 28) * 0.7
    punkte = []
    for i, (grad, weit, sinken) in enumerate(ARME):
        if k >= REGEN_DAUER - 10 and (i + k // 2) % 2:               # verlöschen funkelnd
            continue
        w = math.radians(grad)
        for zurueck, h in ((8, 0.3), (4, 0.6), (0, 1.0)):            # Faden: der Kopf hell, darüber dunkler
            kk = k - zurueck
            if kk < 0:
                continue
            r = 4.6 * weit * (1 - math.exp(-(kk + 0.5) / 3.0))
            dx = round(r * math.cos(w) * 1.1)
            y = round(cy + r * math.sin(w) * 0.85 + sinken * max(0, kk - 3))
            punkte.append((d + dx, y, c, hell * h))
            if dx:
                punkte.append((d - dx, y, c, hell * h))
    return punkte


def feuerwerk(f):
    """Alle Lichtpunkte der linken Hälfte zum Bild f (Abstand von der Mitte, Zeile, Farbe, Helligkeit),
    die Rohre, die gerade feuern, und der Schein auf dem Schnee (Stärke 0 bis 2, Farbe)."""
    punkte, feuer, schein = [], set(), (0, WEISS)
    for start, farbe, boegen in FAECHER:
        for spaeter, rohr, weite, hoch in boegen:
            t = f - start - spaeter
            if -1 <= t <= 1:
                feuer.add(rohr)
            if 0 <= t < 3:
                schein = (2 if t < 1 else 1, farbe)
            if t >= 0:
                punkte += kugel(t, rohr, weite, hoch, farbe)
    for start, rohr, oben, zeile, farbe, farbe2, art in KOMETEN:
        t = f - start
        if -1 <= t <= 1:
            feuer.add(rohr)
        if 0 <= t < STEIG:
            punkte += aufstieg(t, rohr, oben, zeile)
        elif STEIG <= t < STEIG + STERN_DAUER:
            punkte += stern(t - STEIG, oben, zeile, farbe, farbe2, art)
            if t - STEIG < 4:
                schein = max(schein, (2 if t - STEIG < 2 else 1, farbe), key=lambda s: s[0])
    for start, rohr, oben, zeile in GOLDREGEN:
        t = f - start
        if -1 <= t <= 1:
            feuer.add(rohr)
        if 0 <= t < STEIG:
            punkte += aufstieg(t, rohr, oben, zeile)
        elif STEIG <= t < STEIG + REGEN_DAUER:
            punkte += weide(t - STEIG, oben, zeile)
            if t - STEIG < 30:
                schein = max(schein, (2 if t - STEIG < 20 else 1, GOLD), key=lambda s: s[0])
    return punkte, feuer, schein


def batterie(bild, f, feuer):
    """Der Kasten im Schnee: roter Karton mit goldenem Band, oben die Rohrmündungen."""
    for dx in range(-HALB, HALB + 1):
        x = MITTE + dx
        bild.rechteck(x, MUND + 1, 1, BODEN - MUND - 1, KASTEN)
        bild.setze(x, MUND + 2, BAND)
        if abs(dx) in ROHRE:
            bild.setze(x, MUND, GELB if abs(dx) in feuer else ROHR)  # Mündungsfeuer
    # Lunte: ein Funke glimmt von links zum Kasten
    t = (f - LUNTE_AB) % 255
    if t < LUNTE_DAUER:
        x = MITTE - HALB - 6 + t // 4
        bild.setze(x, BODEN - 1, WEISS if f % 2 else GELB)
        if f % 2:
            bild.setze(x - 1, BODEN - 2, dimmen(ORANGE, 0.45))


# Rauchwölkchen nach dem Alter: (bis Bild, Stufe in RAUCH, Form als Punkte dx, dy)
WOLKE = [(5, 0, ((0, 0), (1, 0))),
         (12, 0, ((1, -1), (2, -1), (0, 0), (1, 0), (2, 0), (3, 0))),
         (21, 1, ((1, -1), (2, -1), (3, -1), (0, 0), (1, 0), (2, 0))),
         (RAUCH_DAUER, 2, ((2, -1), (3, -1), (0, 0), (1, 0)))]


def rauch(bild, f):
    """Rauchwölkchen steigen aus den Rohren, ziehen nach rechts ab und lösen sich auf."""
    for start, x0 in WOLKEN:
        t = f - start
        if 0 <= t < RAUCH_DAUER:
            x, y = round(x0 + 0.4 * t), round(MUND - 1 - 0.18 * t)
            _, stufe, form = next(w for w in WOLKE if t < w[0])
            for dx, dy in form:
                if bild.hole(x + dx, y + dy) == HIMMEL:
                    bild.setze(x + dx, y + dy, RAUCH[stufe])


def zuschauer(bild, f):
    """Je drei Leute links und rechts: stehen, klatschen nach jeder Salve, jubeln nach dem Goldregen."""
    klatscht = any(a <= f < b for a, b in KLATSCHEN)
    jubelt = JUBEL[0] <= f < JUBEL[1]
    for versatz in (0, VERSATZ):
        for x, y, phase, periode in STERNE:                          # funkeln langsam
            bild.setze(x + versatz, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        for nr, (x0, oben, muetze, bommel, schal, jacke) in enumerate(LEUTE):
            takt = ((f + nr) // 2) % 2                               # der Mittlere klatscht versetzt
            hoch = 1 if jubelt and ((f + 2 * nr) // 3) % 2 else 0    # hüpft
            x, y, fuss = x0 + versatz, oben - hoch, BODEN - hoch
            hand = min(y + 3, fuss - 3)                              # Brusthöhe (das Kind ist kleiner)
            bild.setze(x + 1, y - 1, bommel)
            bild.rechteck(x, y, 3, 1, muetze)
            bild.rechteck(x, y + 1, 3, 1, HAUT)
            bild.rechteck(x, y + 2, 3, fuss - 2 - (y + 2), jacke)
            if schal:
                bild.rechteck(x, y + 2, 3, 1, schal)
            bild.rechteck(x, fuss - 2, 3, 2, HOSE)
            bild.setze(x + 1, fuss - 1, HIMMEL)                      # Lücke zwischen den Beinen
            if jubelt:                                               # Arme hoch
                for xx in (x - 1, x + 3):
                    bild.setze(xx, y + 1, jacke)
                    bild.setze(xx, y, HAUT)
            elif klatscht and takt:                                  # Hände auseinander
                bild.setze(x - 1, hand, HAUT)
                bild.setze(x + 3, hand, HAUT)
            elif klatscht:                                           # Hände zusammen vor der Brust
                bild.setze(x + 1, hand, HAUT)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        punkte, feuer, (stark, farbe) = feuerwerk(f)
        for d, y, c, h in punkte:                                    # links und gespiegelt rechts
            frei = y < MUND or (abs(d) > HALB and y < BODEN)         # nicht durch den Kasten
            if frei and _stufe(h):
                bild.setze(MITTE - d, y, dimmen(c, _stufe(h)))
                bild.setze(MITTE + d, y, dimmen(c, _stufe(h)))
        rauch(bild, f)
        # Schnee, im Schein des Feuerwerks leicht gefärbt
        bild.rechteck(0, BODEN, B, 1, mischen(KANTE, farbe, stark * 0.14))
        bild.rechteck(0, BODEN + 1, B, 15 - BODEN, mischen(SCHNEE, dimmen(farbe, 0.5), stark * 0.14))
        batterie(bild, f, feuer)
        zuschauer(bild, f)
        liste.append(bild)
    return liste
