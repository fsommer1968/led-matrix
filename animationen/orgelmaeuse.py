"""Der Wichtel spielt auf der Orgel, und bei jedem Ton schaut hinter seinem Rücken ein Mäuschen aus einer Pfeife. Er dreht sich verdutzt um, da sind alle weg, doch beim Schlussakkord hüpfen alle zugleich in die Höhe und singen mit."""
import math

from szene import eff, szene
from basis import mischen

NAME = "orgelmaeuse"
TITEL = "Die Orgelmäuse"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE = (58, 20, 44), (140, 72, 18), (76, 36, 8)
HOLZ, HOLZ_H, SILBER, SCHATTEN, MUND = (120, 58, 16), (170, 92, 30), (168, 180, 210), (104, 114, 152), (24, 14, 34)
WF = {"r": (225, 20, 40), "w": (245, 248, 255), "h": (225, 178, 146), "k": (25, 14, 10), "g": (0, 165, 60), "b": (95, 50, 20), "m": (170, 0, 30)}
# der Wichtel sitzt auf dem Orgelbock, Blick nach links zu den Tasten
SPIELT = ["...w....", "...rr...", "..rrrr..", ".wwwwww.", ".hkhhhh.", ".wwhhhh.", ".wwwggg.", "..wgggg.", "..ggggg.", ".ggggg..", "bb......"]
SCHAUT = ["....w...", "...rr...", "..rrrr..", ".wwwwww.", ".hhhhkh.", ".hhhhww.", ".gggwww.", ".ggggw..", "..ggggg.", ".ggggg..", "bb......"]
LACHT = SCHAUT[:4] + [".hhhkkh.", ".hhhwmw.", ".gggwww."] + SCHAUT[7:]
MF = {"b": (190, 190, 205), "a": (255, 120, 160), "k": (10, 10, 20), "n": (255, 60, 110), "m": (150, 0, 40)}
MAUS = ["aa.aa", "abbba", "bkbkb", "bbnbb", ".bbb.", ".bbb.", "bbbbb"]
SINGT = ["aa.aa", "abbba", "bkbkb", "bbnbb", ".bmb.", ".bbb.", "bbbbb"]
OBEN = (8, 7, 6, 7, 8)                                  # oberste Zeile der fünf Pfeifen
PX = [29 + 7 * k for k in range(5)]                     # linke Kante, jede 5 breit
FARBEN = ((255, 60, 80), (255, 190, 0), (60, 190, 255), (255, 190, 0), (255, 60, 80))
# (Beginn, Pfeife) der einzelnen Töne
TOENE = ((16, 0), (30, 3), (43, 4), (55, 1), (66, 2), (75, 0))
DREHT, ZURUECK, LUGEN = 88, 112, 117
AKKORDE = (132, 148, 164)
SIEHT, ENDE = 177, 214
DAUER = 17


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, DIELE)
        # Spieltisch mit Tasten ganz links
        b.rechteck(0, 8, 6, 6, HOLZ)
        b.rechteck(0, 7, 8, 1, WF["w"])
        b.rechteck(0, 1, 5, 6, (240, 232, 210))         # Notenblatt
        b.rechteck(1, 2, 3, 1, (40, 30, 50))
        b.rechteck(1, 4, 3, 1, (40, 30, 50))
        for x in (26, 63):                              # das Orgelgehäuse
            b.rechteck(x, 6, 1, 8, HOLZ)
            b.setze(x, 5, (255, 200, 40))
        b.rechteck(12, 12, 8, 1, HOLZ_H)                # Orgelbock
        b.rechteck(15, 13, 2, 1, HOLZ_H)


def hoehe(f, k):
    """Wie weit das Mäuschen k aus seiner Pfeife schaut (0 bis 5, beim Akkord mit einem Satz höher)."""
    for t, n in TOENE:
        if n == k and t <= f < t + DAUER and f < DREHT - 2:
            u = f - t
            return min(5, u * 1.3, (DAUER - u) * 1.3, max(0, (DREHT - 2 - f) * 1.3))
    if LUGEN <= f < AKKORDE[0]:                         # erst schauen nur die Ohren wieder heraus
        return min(3, max(0, (f - LUGEN - abs(k - 2) * 1.5) * 0.4))
    for n, t in enumerate(AKKORDE):
        if t <= f < t + 16:
            u = f - t
            return min(5, 3 + u) + round(1.4 * math.sin(math.pi * u / 16))
    if f >= AKKORDE[-1] + 16:
        return 5 + round(1.3 * abs(math.sin((f + abs(k - 2) * 7) * 0.22)))
    return 0


def klingt(f, k):
    if any(n == k and t <= f < t + 12 for t, n in TOENE):
        return True
    return any(t <= f < t + 11 for t in AKKORDE)


def pfeife(bild, f, k):
    x, y = PX[k], OBEN[k]
    an = klingt(f, k)
    farbe = mischen(SILBER, FARBEN[k], 0.75) if an else SILBER
    bild.rechteck(x, y, 5, 12 - y, farbe)
    bild.rechteck(x + 4, y, 1, 12 - y, mischen(SCHATTEN, FARBEN[k], 0.6) if an else SCHATTEN)
    bild.rechteck(x + 1, 12, 3, 1, farbe)               # unten läuft sie spitz zu
    bild.rechteck(x + 2, 13, 1, 1, farbe)
    bild.rechteck(x + 1, 11, 3, 1, MUND)                # der Pfeifenmund


def note(bild, x, y, farbe):
    bild.figur(round(x), round(y), ["..xx", "..x.", "xxx.", "xx.."], {"x": farbe})


def extra(bild, f, leer):
    for k in range(5):                                  # die Mäuschen, dann die Pfeifen davor
        h = hoehe(f, k)
        if h >= 1:
            singt = klingt(f, k) or f >= AKKORDE[0] and (f // 5 + abs(k - 2)) % 2
            form = SINGT if singt else MAUS
            h = round(h)
            bild.figur(PX[k], OBEN[k] - h, form[:h], MF)
        pfeife(bild, f, k)
    # der Wichtel
    drueckt = any(t <= f < t + 8 for t, _k in TOENE) or any(t <= f < t + 12 for t in AKKORDE)
    if DREHT <= f < ZURUECK or f >= SIEHT:
        froh = f >= SIEHT + 8
        hopp = (f // 5) % 2 if froh else 0
        bild.figur(12, 2 - hopp, LACHT if froh else SCHAUT, WF)
        bild.rechteck(12, 9, 1, 1, WF["g"])
    else:
        wiegt = 1 if drueckt and f >= AKKORDE[0] else 0
        bild.figur(12, 2 - wiegt, SPIELT, WF)
        hand = 6 if drueckt else 4                      # die Arme: beim Ton hinunter auf die Tasten
        spiel = (f // 6) % 2
        bild.linie(13, 9 - wiegt, 9, hand + 1, WF["g"])
        bild.rechteck(6 + spiel, hand, 2, 1, WF["h"])
    # die Töne
    for n, (t, k) in enumerate(TOENE):
        u = f - t
        if 0 <= u < min(16, (TOENE + ((DREHT, 0),))[n + 1][0] - t):
            note(bild, 21, 5 - u * 0.2, FARBEN[k])
    if f >= SIEHT + 10:                                 # am Ende singen alle weiter
        for n in range(2):
            u = (f - SIEHT + n * 12) % 24
            note(bild, 21, 8 - u * 0.4, FARBEN[n])


bilder = szene("kammer", [], [eff("frage", DREHT + 4, 22, 23, 1), eff("ausruf", SIEHT, 9, 22, 1)], ende=ENDE, hinten=hinten, extra=extra)
