"""Der Weihnachtsmann steckt ein Päckchen in die erste Socke, dann in die zweite, doch die Reihe der Socken an der Leine hört gar nicht mehr auf. Erschöpft kommt er mit dem leeren Sack ans Ende, und dort winkt der Tausendfüßler, dem sie alle gehören."""
from szene import szene
from _buehne import huepft, scheibe
from _figurinen import paket
from _form import mal
from _raffen import gerafft
from _schwenk import Blick
from _stell import zimmer, zu

NAME = "sockenreihe"
TITEL = "Die endlose Sockenreihe"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (30, 44, 116), (190, 112, 60), (112, 62, 34)
SANTA = ["....ww..", "..rrrw..", ".rrrrr..", ".wwwwww.", ".hhkhkh.", ".hhhhnn.", ".wwwwww.", "rrwwwwr.", "rrrwwrrh", "rryyyrr.", ".rrrrrr.", ".kk..kk."]
MUEDE = SANTA[:4] + [".hhhhhh.", ".hhhhnn.", ".wwwrww."] + SANTA[7:]
SF = {"w": (255, 255, 255), "r": (230, 35, 50), "h": (245, 200, 165), "k": (40, 28, 56), "n": (250, 140, 120), "y": (255, 205, 50)}
FARBEN = ((240, 50, 70), (70, 200, 110), (255, 200, 50), (90, 160, 255), (255, 120, 200), (255, 130, 40))
GRUEN, GRUEN_H = (110, 215, 90), (160, 240, 130)
ABSTAND, ANZAHL, ERSTE = 15, 12, 18                     # Socken an der Leine
# (Bild, Mitte des Weihnachtsmanns): er bleibt vor jeder Socke stehen, dann wird er immer schneller
WEG = ((0, -6), (16, 11), (34, 11), (46, 26), (60, 26), (70, 41), (82, 41), (90, 56), (99, 56), (150, 173), (164, 178), (300, 178))
VOLL = (26, 54, 77, 95) + tuple(103 + 6 * k for k in range(8))
KOMMT_AN, WINKT, ZIEHT_AN, ENDE = 156, 166, 184, 254
TX = 190                                                # Beginn des Tausendfüßlers


def ort(f):
    for (t0, a), (t1, b) in zip(WEG, WEG[1:]):
        if f < t1:
            return a + (b - a) * (f - t0) / (t1 - t0), a != b
    return WEG[-1][1], False


def socke(b, x, y, farbe, voll=False):
    """Socke mit weißem Bund, Spitze nach rechts; oben links bei (x, y)."""
    if voll:                                            # das Päckchen schaut heraus
        b.rechteck(x, y - 1, 4, 1, (255, 250, 200))
        b.rechteck(x + 1, y - 1, 1, 1, (255, 90, 90))
    b.rechteck(x, y, 4, 1, (255, 255, 255))
    b.rechteck(x, y + 1, 4, 3, farbe)
    b.rechteck(x, y + 4, 6, 2, farbe)
    b.setze(x + 5, y + 4, (255, 255, 255))
    b.setze(x + 5, y + 5, (255, 255, 255))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=BODEN, dunkel=BODEN_D)


def extra(bild, f, leer):
    x, laeuft = ort(f)
    blick = max(0, x - 19)
    b = Blick(bild, blick)
    # Leine mit Pfosten am Ende
    ende = ERSTE + ANZAHL * ABSTAND - 5
    for k in range(max(0, round(blick)), min(ende, round(blick) + 64)):
        b.setze(k, 1, (235, 235, 250) if k // 2 % 2 else (240, 60, 80))
    for n in range(ANZAHL):
        sx = ERSTE + n * ABSTAND
        if f < ZIEHT_AN:
            socke(b, sx, 2, FARBEN[n % 6], f >= VOLL[n])
        elif f < ZIEHT_AN + 12 and n >= ANZAHL - 2:                         # die Socken hüpfen von der Leine an die Füße
            p = (f - ZIEHT_AN) / 12
            socke(b, round(sx + (TX + 10 - sx) * p), round(2 + 6 * p), FARBEN[n % 6])
    # der Tausendfüßler am Ende der Reihe
    if f > 130:
        froh = f >= WINKT
        socken = max(0, (f - ZIEHT_AN - 8) // 2)
        for k in range(8):
            cx = TX + 5 * k + 8
            hoch = 10 - (huepft(f + 3 * k, 1, 8) if f > ZIEHT_AN + 34 else 0)
            for nr, fx in ((2 * k, cx - 2), (2 * k + 1, cx + 1)):
                b.rechteck(fx, 12, 2, 2, FARBEN[nr % 6] if socken > nr else (245, 200, 165))
            scheibe(b, cx, hoch, 2.2, GRUEN if k % 2 else GRUEN_H)
        # Kopf links, mit Mütze
        kx, ky = TX + 3, 8 - (huepft(f, 1, 8) if froh else 0)
        scheibe(b, kx, ky, 3.1, GRUEN_H)
        b.rechteck(kx - 2, ky - 1, 2, 2, (255, 255, 255))
        b.rechteck(kx + 1, ky - 1, 2, 2, (255, 255, 255))
        if zu(f, 40, 20):
            b.rechteck(kx - 2, ky - 1, 5, 1, GRUEN)
        b.setze(kx - 2, ky, (20, 20, 40))
        b.setze(kx + 1, ky, (20, 20, 40))
        b.rechteck(kx - 1, ky + 2, 3, 1, (220, 50, 70))
        for s in (-2, 2):
            b.setze(kx + s, ky - 4, (255, 200, 60))
        if froh and f < ZIEHT_AN + 60:                  # zwei Füßchen winken
            wx = kx - 5 + ((f // 5) % 2)
            b.setze(kx - 4, ky + 1, GRUEN)
            b.rechteck(wx, ky - 1, 1, 2, (245, 200, 165))
    # der Weihnachtsmann mit seinem Sack, der immer leerer wird
    rest = 1 - sum(f >= t for t in VOLL) / len(VOLL)
    wippt = 1 if laeuft and (f // 4) % 2 else 0
    r = 1.2 + 2.6 * rest
    if rest > 0:
        scheibe(b, x - 5.5, 10 - r * 0.6 - wippt, r, (190, 128, 74))
        b.setze(x - 4, 7 - wippt, (255, 215, 90))
    else:                                               # leer und schlaff
        b.rechteck(round(x) - 7, 10, 3, 4, (190, 128, 74))
    ermattet = f >= KOMMT_AN
    z = list(MUEDE if ermattet and f < WINKT + 8 or zu(f, 50, 30) else SANTA)
    if laeuft and (f // 4) % 2:
        z[-1] = "..kkkk.."
    mal(b, x, 13 - wippt, z, SF)
    if KOMMT_AN - 20 < f < WINKT + 10:                  # Schweißtropfen
        u = f % 12
        b.setze(x + 5, 3 + u // 3, (150, 220, 255))
        b.setze(x - 4, 2 + (u + 6) % 12 // 3, (150, 220, 255))
    # ein Päckchen wandert in die Socke
    for n, t in enumerate(VOLL[:4]):
        if t - 9 <= f < t:
            p = (f - t + 9) / 9
            paket(b, x + 4 + 4 * p, 8 - 6 * p, 3, 3, (255, 250, 200), (255, 90, 90))
    if f >= ZIEHT_AN + 24:                              # ein Herz für den Weihnachtsmann
        u = min(3, (f - ZIEHT_AN - 24) // 6)
        for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
            b.setze(x + 6 + dx, 4 - u + dy, (255, 40, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
