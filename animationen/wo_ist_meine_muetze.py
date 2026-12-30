"""Der Bär sucht seine rote Mütze und wühlt hinter dem einen Schneehaufen und hinter dem anderen, und oben schaut die ganze Zeit seine rote Mütze heraus, denn sie sitzt auf seinem Kopf. Die Maus hüpft vor Lachen und rollt ihm einen großen Spiegel hin, da staunt er, lüpft die Mütze und lacht mit."""
from basis import Bild
from szene import szene
from _gesellen import BAERF, baer
from _krimskrams import wegpunkt
from _neubau import SCHATTEN, SCHNEE, TAG, WEISS, MAUSF, maus
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen

NAME = "wo_ist_meine_muetze"
TITEL = "Wo ist meine Mütze?"
MODELL = "Opus 5.6"

ROT, GOLD, GOLD_D, GLAS, BLASE = (240, 40, 60), (255, 196, 40), (214, 120, 20), (206, 236, 255), (186, 196, 255)
MUETZE = ["...www...", "...rrr...", "..rrrrr..", ".rrrrrrr.", ".wwwwwww."]
HAUFEN = ((18, 0), (6, 1))                               # Mitte der beiden Haufen
BREIT = (5, 7, 8, 8, 9)                                  # halbe Breite je Zeile, von Zeile 9 an
DENKT, LOS1, WUEHLT1, RAUS1, LOS2, WUEHLT2, RAUS2 = 8, 46, 62, 90, 100, 114, 142
VOR, SITZT, SPIEGEL_K, SPIEGEL_DA, SIEHT, FASST, NIMMT, LACHT, ENDE = 152, 170, 184, 218, 226, 246, 258, 288, 328
MAUS_K, MAUS_DA, MAUS_AB, MAUS_FORT = 66, 80, 150, 166
BX0, BX3, SP, MX = 45, 28, 43, 57                        # Bär am Anfang und am Schluss, Spiegel, Maus


def muetze(b, x, rand):
    """Rote Mütze mit weißem Bommel, 7 breit und 5 hoch, der weiße Rand liegt auf Zeile rand."""
    b.figur(round(x) - 4, round(rand) - 4, MUETZE, {"w": WEISS, "r": ROT})


def muetzenbaer(b, x, y, f, lupft=0, staunt=False, schwenkt=None, **k):
    """Der Bär mit seiner Mütze; lupft = so viele Zeilen hebt er sie an, schwenkt = er hält sie links neben sich hoch, um so viele Spalten geschwenkt."""
    baer(b, x, y, f, **k)
    x, y = round(x), round(y)
    if k.get("tief"):                                    # traurige Augen, und eine Träne kullert
        for s in (-3, 2):
            b.rechteck(x + s, y - 6, 2, 1, WEISS)
            b.setze(x + s, y - 6, (24, 14, 36))
        b.rechteck(x + 3, y - 5 + f // 5 % 4, 1, 2, (150, 226, 255))
        b.rechteck(x - 1, y - 3, 3, 1, BAERF["p"])       # die Mundwinkel hängen herunter
        for dx, dy in ((0, -3), (-1, -2), (1, -2)):
            b.setze(x + dx, y + dy, BAERF["d"])
    if staunt:
        b.rechteck(x - 1, y - 4, 3, 2, (150, 20, 50))
    if schwenkt is None:
        muetze(b, x, y - 9 + (1 if k.get("tief") else 0) - lupft)
    else:
        b.rechteck(x - 5, y - 4, 1, 2, BAERF["b"])
        b.rechteck(x - 6, y - 7, 1, 4, BAERF["b"])
        muetze(b, x - 9 + schwenkt, y - 8)
        b.rechteck(x - 6, y - 8, 1, 2, BAERF["p"])


def denkblase(b, x, punkte):
    """Denkblase mit der gesuchten Mütze und einem Fragezeichen, 19 breit und 7 hoch, oben am Bildrand; punkte = die kleinen Kreise zum Kopf hin."""
    for k, h in enumerate((7, 9, 9, 9, 9, 9, 7)):
        b.rechteck(x - h, k, 2 * h + 1, 1, BLASE)
    for px, py, g in punkte:
        b.rechteck(px, py, g, g, BLASE)
    b.figur(x - 8, 1, MUETZE, {"w": WEISS, "r": ROT})
    b.figur(x + 3, 1, ["ddd", "..d", ".dd", "...", ".d."], {"d": (70, 60, 190)})


def haufen(b, x):
    for k, h in enumerate(BREIT):
        b.rechteck(x - h, 9 + k, 2 * h + 1, 1, SCHNEE)
    for k in range(3):
        b.rechteck(x + BREIT[2 + k] - k, 11 + k, 1 + k, 1, SCHATTEN)


def spiegel(b, x, zeigt, leer):
    """Großer Spiegel im goldenen Rahmen, 15 breit und 14 hoch; zeigt(bild, x, y) zeichnet, was sich darin spiegelt."""
    x = round(x)
    b.rechteck(x - 6, 0, 13, 14, GOLD)
    b.rechteck(x - 7, 1, 15, 12, GOLD)
    b.rechteck(x - 6, 13, 13, 1, GOLD_D)
    for s in (-5, 4):                                    # zwei Füße
        b.rechteck(x + s, 14, 2, 1, GOLD_D)
    innen = Bild(GLAS)
    zeigt(innen, 20, 15)
    for y in range(1, 13):
        for q in range(-6, 7):
            if y in (1, 12) and abs(q) == 6:
                continue
            b.setze(x + q, y, innen.hole(20 + q, y))
    if leer:                                             # schräge Lichtstreifen, daran erkennt man das Glas
        for k in range(8):
            b.rechteck(x + 2 - k, 2 + k, 2, 1, WEISS)
            b.setze(x + 5 - k, 3 + k, WEISS)
    else:
        for q, r in ((5, 1), (4, 2), (5, 3), (4, 4), (-5, 2), (-6, 3)):
            b.setze(x + q, r, WEISS)


def klumpen(b, x, y, u, seite):
    """Drei Schneebälle fliegen beim Wühlen im Bogen zur Seite."""
    for weit, hoch, spaet in ((12, 5, 0), (7, 6, 3), (16, 3, 5)):
        p = (u - spaet) / 11
        if 0 <= p <= 1:
            b.rechteck(round(x + seite * weit * p), round(y - 4 * hoch * p * (1 - p) + 3 * p), 2, 2, WEISS)


def lachmaus(b, x, y, f, hop):
    """Die Maus schaut nach links, hält sich den Bauch und hüpft mit zugekniffenem Auge; davor zwei Lachstriche."""
    y -= hop
    maus(b, x, y, 20, links=True)
    b.rechteck(x - 3, y - 5, 2, 1, (90, 80, 140))        # das Auge ist nur noch ein Strich
    b.rechteck(x - 2, y - 2, 2, 1, MAUSF["a"])           # die Pfoten hält sie sich vor den Bauch
    if (f // 4) % 3:
        for dx, dy in ((-6, -7), (-7, -8), (-7, -5), (-8, -5)):
            b.setze(x + dx, y + dy, (255, 240, 110))


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, TAG)
        e.rechteck(0, 14, 64, 1, SCHNEE)
        e.rechteck(0, 15, 64, 1, SCHATTEN)
    b = bild
    wuehlt = WUEHLT1 <= f < RAUS1 or WUEHLT2 <= f < RAUS2
    k = dict(blick=1)
    x = wegpunkt(f, ((LOS1, BX0), (WUEHLT1 - 5, HAUFEN[0][0]), (LOS2, HAUFEN[0][0]), (WUEHLT2 - 4, HAUFEN[1][0]), (RAUS2 + 4, HAUFEN[1][0]), (SITZT, BX3)))
    y = 14 + wegpunkt(f, ((WUEHLT1 - 5, 0), (WUEHLT1, 2), (RAUS1 - 4, 2), (RAUS1, 0), (WUEHLT2 - 4, 0), (WUEHLT2, 2), (RAUS2 - 4, 2), (RAUS2, 0)))
    lupft = 0
    if f < LOS1:
        k["blick"] = -1 if (f // 14) % 2 else 1
    elif f < SITZT:
        k["geht"] = LOS1 <= f < WUEHLT1 - 5 or LOS2 <= f < WUEHLT2 - 4 or RAUS2 + 4 <= f
        k["blick"] = -1 if f < RAUS1 or LOS2 <= f < RAUS2 else (1 if (f // 4) % 2 else -1) if f < LOS2 else 1
        if wuehlt:
            x += (0, 1, 1, 1, 0, -1, -1, -1)[(f // 2) % 8] * (2 if f < RAUS1 else 1)
            y -= (f // 4) % 3 > 0 if WUEHLT1 + 2 < f < RAUS1 - 5 or WUEHLT2 + 2 < f < RAUS2 - 5 else 0
    elif f < SPIEGEL_DA:
        k["tief"] = True
    elif f < SIEHT:
        k["blick"] = 1
    elif f < FASST:                                      # er sieht sich
        k["blick"] = 1
        k["staunt"] = True
        k["augen"] = "offen"
    else:
        k["lacht"] = True
        if NIMMT <= f < LACHT:                           # da ist sie ja
            k["schwenkt"] = (0, 1, 0, -1)[(f // 3) % 4]
            k["blick"] = -1
        else:
            k["hoch"] = True
            lupft = (f // 4) % 2 if f < NIMMT else 0
            k["augen"] = "froh" if f >= LACHT else "auf"
    vorn = f >= VOR
    if not vorn:
        muetzenbaer(b, x, y, f, lupft, **k)
    for hx, _ in HAUFEN:
        haufen(b, hx)
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    if vorn:
        muetzenbaer(b, x, y, f, lupft, **k)
    for t0, t1, hx in ((WUEHLT1, RAUS1, HAUFEN[0][0]), (WUEHLT2, RAUS2, HAUFEN[1][0])):
        for k_, t in enumerate(range(t0, t1 - 12, 7)):    # neben ihm fliegt der Schnee auf, die Mütze bleibt frei
            s = 1 if k_ % 2 else -1
            klumpen(b, hx + 8 * s, 9, f - t, s)
    # woran er denkt
    if DENKT <= f < LOS1:
        denkblase(b, 25, ((35, 4, 2), (38, 6, 1)))
    elif SITZT + 4 <= f < SPIEGEL_DA:
        denkblase(b, 10, ((19, 6, 2),))
    # die Maus
    if MAUS_K <= f < MAUS_FORT:
        mx = wegpunkt(f, ((MAUS_K, 70), (MAUS_DA, MX), (MAUS_AB, MX), (MAUS_FORT, 71)))
        steht = MAUS_DA <= f < MAUS_AB
        if steht and f > MAUS_DA + 6:
            lachmaus(b, MX, 14, f, (0, 1, 2, 1)[(f // 2) % 4])
        else:
            maus(b, mx, 14, f, links=f < MAUS_AB, geht=not steht)
    elif f >= SPIEGEL_K:
        d = wegpunkt(f, ((SPIEGEL_K, 32), (SPIEGEL_DA, 0)))

        def zeigt(bild_, sx, sy):                        # im Spiegel ist alles seitenverkehrt
            q = dict(k)
            q["blick"] = -k["blick"]
            if "schwenkt" in q:                          # im Rahmen ist sein kahler Kopf zu sehen und der Arm
                q.pop("schwenkt")
                muetze(bild_, sx + 7, sy - 8)
                baer(bild_, sx, sy, f, **q)
                bild_.rechteck(sx + 6, sy - 7, 1, 5, BAERF["b"])
                return
            if f >= SPIEGEL_DA - 6:
                muetzenbaer(bild_, sx, sy - (14 - round(y)), f, lupft, **q)
        spiegel(b, SP + d, zeigt, f < SPIEGEL_DA - 6)
        if f >= NIMMT:
            lachmaus(b, MX, 14, 0, (f // 5) % 2)
        else:
            maus(b, MX + d, 14, f, links=True, geht=f < SPIEGEL_DA)
            b.rechteck(round(MX + d) - 7, 12, 4, 1, MAUSF["b"])
    if SIEHT <= f < SIEHT + 14:
        b.rechteck(19, 1, 2, 4, (255, 232, 80))
        b.rechteck(19, 6, 2, 2, (255, 232, 80))
    if f >= LACHT + 4:
        herzchen(b, MX, 1)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 230)
