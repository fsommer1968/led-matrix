"""Zwei Pinguine angeln Rücken an Rücken an zwei Eislöchern, beide spüren einen gewaltigen Ruck und ziehen mit aller Kraft, doch unter dem Eis haben sich nur ihre beiden Haken verfangen. Da verschwindet der eine in seinem Loch und kommt am Haken des anderen wieder heraus."""
import math

from szene import szene
from _beiwerk import ausruf, herz, tropfen
from _buehne import weich
from _form import mal, strich
from _raffen import gerafft
from _stell import zu

NAME = "angelduell"
TITEL = "Der dicke Fang"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D, WASSER, WASSER_D = (110, 180, 245), (246, 250, 255), (176, 210, 250), (24, 90, 196), (14, 60, 150)
PINGU = ["..kkkk.", ".kkkkk.", ".kwkwoo", "kkwwwk.", "kwwwwwk", "kwwwwwk", ".wwwww.", ".oo.oo."]
PF = {"k": (40, 46, 104), "w": (255, 255, 255), "o": (255, 150, 30)}
FISCH = ["..ooo..o", ".owooooo", ".okooooo", "..ooo..o"]
FF = {"o": (255, 140, 50), "w": (255, 250, 235), "k": (20, 14, 40), "m": (150, 40, 60)}
LA, LB = 13, 50                                         # Mitte der beiden Löcher
AX, BX = 25, 38                                         # die beiden Pinguine
WIRFT, BEISST, ZIEHT, WEG, AUFTAUCHT, OBEN, LACHT, ENDE = 24, 60, 76, 142, 172, 186, 204, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 8, HIMMEL)
        b.rechteck(0, 8, 64, 1, EIS)
        b.rechteck(0, 9, 64, 1, EIS_D)
        b.rechteck(0, 10, 64, 5, WASSER)
        b.rechteck(0, 15, 64, 1, WASSER_D)
        for x in (LA, LB):
            b.rechteck(x - 3, 8, 7, 2, WASSER)


def zug(f):
    """Wer zieht gerade stärker? -1 = der linke, 1 = der rechte."""
    if not ZIEHT <= f < WEG:
        return 0
    return math.sin((f - ZIEHT) * 0.19) * min(1, (f - ZIEHT) / 10)


def pinguin(bild, x, y, f, links, muehe=False, froh=False):
    z = list(PINGU)
    if muehe or zu(f, 48, 10 if links else 30) or froh and (f // 8) % 2:
        z[2] = ".kwwwoo"
    if muehe and (f // 3) % 2:
        z[-1] = "oo...oo"
    mal(bild, x, y, z, PF, links)


def extra(bild, f, leer):
    zg = zug(f)
    schnur, holz = (255, 240, 200), (170, 96, 50)
    # die Schnüre: hängen erst locker, verfangen sich in der Mitte, dann straff
    haken_y = 13
    if f >= WIRFT and f < WEG:
        p = weich(f, WIRFT, BEISST)
        mx = 31.5 + 7 * zg
        spitze_a, spitze_b = (LA, 2 - round(abs(min(0, zg)) * 1)), (LB, 2 - round(max(0, zg) * 1))
        for spitze, loch, s in ((spitze_a, LA, 1), (spitze_b, LB, -1)):
            if f < BEISST:
                ende = (loch + s * (16 * p), 9 + 4 * weich(f, WIRFT, WIRFT + 14))
                strich(bild, [spitze, (loch, 9), ((loch + ende[0]) / 2, ende[1]), ende], schnur)
            else:
                strich(bild, [spitze, (loch, 10), (loch + s * 3, 12), (mx - s, 13)], schnur)
        if f >= BEISST:                                 # die beiden Haken ineinander
            m = round(mx)
            for dx, dy in ((-1, 0), (0, 1), (1, 0), (0, -1), (-2, -1), (2, -1), (1, 1), (-1, 1)):
                bild.setze(m + dx, haken_y + dy, (255, 90, 110) if dy <= 0 else (255, 220, 80))
    elif WEG <= f < OBEN:                               # jetzt gibt nur noch einer nach
        p = weich(f, WEG + 6, AUFTAUCHT)
        px = LA + (LB - LA) * p
        strich(bild, [(LB, 2), (LB, 11), (px + 3, 12)], schnur)
    # der Fisch schaut sich das an und lacht
    fx = 32 + 14 * math.sin(f * 0.05) if f < BEISST - 10 else 32
    z = list(FISCH)
    if f >= BEISST + 14:
        fy = 14
        if (f // 7) % 2:
            z[2] = ".mmooooo"
        fx = 5
    else:
        fx, fy = 5 + 24 * weich(f, 0, 30) - 24 * weich(f, BEISST - 14, BEISST + 14), 14
    mal(bild, fx, fy, z, FF, links=f >= BEISST - 14 or f < 30)
    if f >= WEG + 24 and (f // 5) % 2:
        bild.setze(10, 10, (190, 225, 255))
    # der rechte Pinguin
    muehe = ZIEHT <= f < WEG
    bx = BX - 1 * (zg if muehe else 0) + (2 * (1 - zg) - 2 if muehe else 0)
    if WEG <= f < OBEN:
        bx = BX - 3 * weich(f, WEG, WEG + 8)
    froh = f >= LACHT
    pinguin(bild, bx, 7, f, False, muehe, froh)
    # Rute rechts
    if f < OBEN + 4:
        strich(bild, [(bx + 3, 5), (bx + 7, 3), (LB, 1 if muehe and zg > 0 else 2)], holz)
    # der linke Pinguin
    if f < WEG:
        ax = AX + (2 * zg if muehe else 0)
        pinguin(bild, ax, 7, f, True, muehe)
        strich(bild, [(ax - 3, 5), (ax - 7, 3), (LA, 1 if muehe and zg < 0 else 2)], holz)
    elif f < WEG + 8:                                   # rutscht zum Loch und hinein
        p = (f - WEG) / 8
        x, y = AX - (AX - LA) * p, 7 + 4 * p * p
        pinguin(bild, x, y, f, True)
    elif f < AUFTAUCHT:                                 # quer durchs Wasser
        p = weich(f, WEG + 6, AUFTAUCHT)
        z = ["....kkkkkk..", "oo.kkkkkkwk.", "..kwwwwwwwoo", "oo.wwwwwww..", "....kk......"]
        mal(bild, LA + (LB - LA) * p, 14, z, PF)
        for k in range(3):
            bild.setze(LA + (LB - LA) * p - 8 - 3 * k, 12 - (f // 3 + k) % 3, (190, 225, 255))
    elif f < OBEN:                                      # und am anderen Loch heraus
        p = (f - AUFTAUCHT) / (OBEN - AUFTAUCHT)
        pinguin(bild, LB + 8 * max(0, p * 2 - 1), 14 - 7 * min(1, p * 1.6), f, True)
    else:                                               # tropfnass steht er auf der anderen Seite
        pinguin(bild, LB + 8, 7, f, True, froh=froh)
        if f < LACHT + 30:
            tropfen(bild, f, LB + 3, 4, weit=-1)
            bild.setze(LB + 6 + (f // 4) % 3, 7 - (f // 2) % 3, (200, 235, 255))
    # die Löcher und das Eis davor, damit niemand durch das Eis ragt
    for x in range(64):
        im_loch = abs(x - LA) <= 3 or abs(x - LB) <= 3
        if not im_loch:
            bild.setze(x, 8, EIS)
            bild.setze(x, 9, EIS_D)
    if WEG + 4 <= f < WEG + 14 or AUFTAUCHT - 2 <= f < AUFTAUCHT + 8:       # platsch
        x0, u = (LA, f - WEG - 4) if f < WEG + 14 else (LB, f - AUFTAUCHT + 2)
        for k in range(-2, 3):
            bild.setze(x0 + k * (1 + 0.4 * u), 7 - 5 * math.sin(math.pi * u / 10) + abs(k), (230, 244, 255))
    if BEISST + 4 <= f < ZIEHT + 6:
        ausruf(bild, 31, 0, (230, 40, 70))
    if OBEN <= f < LACHT:
        ausruf(bild, 31, 0, (230, 40, 70))
    if f >= LACHT:
        herz(bild, LB - 2, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
