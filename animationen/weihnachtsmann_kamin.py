"""Der Weihnachtsmann springt in den Schornstein, und weil man hineinsehen kann, sieht man sofort, dass sein dicker Bauch darin feststeckt, oben fuchteln die Arme, und unten strampeln die Stiefel in der Luft. Das Rentier schiebt mit der Schnauze nach, bis er mit einem Ruck hinunterflutscht und eine Rußwolke aufsteigt, und dann schaut er mit schwarzem Gesicht wieder heraus und lacht."""
import math

from szene import szene
from _form import mal, zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import DUNKEL, HAUT, WEISS
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu

NAME = "weihnachtsmann_kamin"
TITEL = "Festgesteckt!"
MODELL = "Opus 5.6"

HIMMEL, ZIEGEL, ZIEGEL_D, SCHACHT = (30, 46, 126), (214, 104, 80), (160, 62, 62), (84, 62, 104)
DACH, SCHNEE = (170, 84, 90), (240, 244, 255)
ROT, GOLD, STIEFEL = (240, 40, 60), (255, 206, 50), (160, 120, 220)
KOPF = ["...rrrrr....", ".rrrrrrrww..", ".wwwwwwwww..", "..hkhhhkh...", "..hhhnhhh...", ".wwwwwwwww..", ".wwwwmwwww.."]
KF = {"r": ROT, "w": WEISS, "h": HAUT, "k": DUNKEL, "n": (244, 130, 110), "m": (190, 40, 70), "g": (170, 100, 90)}
RUSS = {**KF, "w": (206, 206, 226), "h": (92, 80, 118), "k": WEISS, "n": (120, 100, 130), "m": (255, 130, 150), "g": (170, 166, 200)}
RENTIER = ["g..g.g..g.....", ".gg...gg......", "..gg.gg.......", "...bbbbe......", "..bbkbbe......", "nmmbbbb.......", "mmmbbbb.......", "....bbb......w", "....rrrbbbbbbw", "....bbbbbbbbb.", "....bbbbbbbbb.", "....bb.dd.bb..", "....bb.dd.bb.."]
RF = {"g": (255, 226, 150), "b": (206, 128, 66), "d": (160, 92, 50), "e": (240, 180, 140), "k": DUNKEL, "m": (250, 214, 170), "n": (255, 40, 60), "r": (50, 180, 100), "w": (255, 250, 240)}
SPRINGT, STECKT, ZAPPELT, KOMMT, DRUECKT, FLUTSCHT, WOLKE, TAUCHT, LACHT, ENDE = 14, 30, 38, 88, 106, 136, 140, 170, 182, 226
CX, RAND = 24, 8


def hintergrund(b):
    """Nacht, verschneites Dach und der aufgeschnittene Schornstein: zwei gemauerte Wände, dazwischen der Schacht."""
    b.rechteck(0, 0, 64, 16, HIMMEL)
    for x, y in ((3, 3), (62, 2)):
        b.setze(x, y, (190, 200, 250))
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, DACH)
    b.rechteck(CX - 5, RAND + 1, 11, 7, SCHACHT)
    waende(b)


def waende(b):
    for x0 in (CX - 9, CX + 6):
        b.rechteck(x0, RAND + 1, 4, 7, ZIEGEL)
        for y in (RAND + 3, RAND + 6):
            b.rechteck(x0, y, 4, 1, ZIEGEL_D)
    for x0 in (CX - 10, CX + 6):                        # Schnee auf dem Rand
        b.rechteck(x0, RAND, 5, 1, SCHNEE)


def santa(b, x, y, f, augen="auf", arme=0, beine=0, mund=""):
    """y = Zeile, in der der Bauch beginnt (darüber sieben Zeilen Kopf); arme: 0 und 1 fuchteln, 2 beide hoch; beine: Takt der Stiefel."""
    x, y = round(x), round(y)
    z = list(KOPF)
    if augen == "zu" or zu(f, 50, 14):
        z[3] = "..hghhhgh..."
    if mund == "o":
        z[5] = ".wwwwmwwww.."
    for s in (-1, 1):                                   # zwei strampelnde Stiefel
        hoch = beine if s > 0 else 1 - beine
        b.rechteck(x + s * 3 - 1, y + 6, 3, 2 - hoch, ROT)
        b.rechteck(x + s * 3 - 1, y + 8 - hoch, 3, 2, STIEFEL)
    for r, h in enumerate((5, 7, 7, 7)):                # der Bauch ist breiter als der Schacht
        b.rechteck(x - h, y + r, 2 * h + 1, 1, ROT)
    b.rechteck(x - 1, y, 3, 4, WEISS)
    b.rechteck(x - 5, y + 4, 11, 1, GOLD)
    b.rechteck(x - 4, y + 5, 9, 1, ROT)
    mal(b, x + 0.5, y - 1, z, KF)
    for s in (-1, 1):
        oben = arme == 2 or (arme if s > 0 else 1 - arme)
        for q in range(3):
            b.rechteck(x + s * (6 + q) - (s < 0), y + (-1 - q if oben else 0), 2, 2, ROT)
        b.rechteck(x + s * 9 - (s < 0), y + (-4 if oben else 0), 2, 2, WEISS)


def nur_im_schacht(bild, vorher):
    """Unterhalb des Rands bleibt außerhalb des Schachts alles, wie es vorher war."""
    for y in range(RAND, 16):
        for x in range(64):
            if not CX - 5 <= x <= CX + 5:
                bild.px[y][x] = vorher[y][x]


def extra(bild, f, leer):
    hintergrund(bild)
    hintergrund(leer)
    # er springt von oben hinein, steckt fest, zappelt, flutscht
    if SPRINGT <= f < STECKT:
        p = (f - SPRINGT) / (STECKT - SPRINGT)
        santa(bild, CX, -11 + 18 * p ** 1.5, f, arme=2, beine=(f // 3) % 2)
    elif STECKT <= f < FLUTSCHT:
        zappelt = f >= ZAPPELT
        dx = (0, 1, 0, -1)[(f // 2) % 4] if zappelt and (f // 16) % 3 != 2 else 0
        druck = f >= DRUECKT and (f - DRUECKT) % 10 < 4
        santa(bild, CX + dx - druck, 7 + druck, f, augen="zu" if zappelt and (f // 8) % 3 == 0 else "auf",
              arme=2 if f >= DRUECKT - 6 else (f // 4) % 2 if zappelt else 0, beine=(f // 3) % 2, mund="o" if zappelt and (f // 8) % 2 else "")
        zeichen(bild, f, "ausruf", STECKT, 14, CX + 16, 0, (255, 236, 90))
        if zappelt and f < KOMMT + 6:                   # Schweißtropfen
            for k in range(2):
                u = (f + 8 * k) % 16
                if u < 10:
                    bild.rechteck(CX - 14 if k else CX + 14, 1 + u // 2, 1, 2, (150, 220, 255))
    elif FLUTSCHT <= f < WOLKE + 6:                     # rutsch, weg ist er
        p = (f - FLUTSCHT) / (WOLKE + 6 - FLUTSCHT)
        vorher = [list(z) for z in bild.px]
        santa(bild, CX, 8 + 16 * p * p, f, arme=2, mund="o")
        nur_im_schacht(bild, vorher)
    u = f - WOLKE                                       # die Rußwolke steigt auf
    if 0 <= u < 30:
        for k in range(6):
            px, py = CX + 6 * math.sin(k * 2.1) + (u * 0.14) * (k - 2.5), 6 - u * 0.26 - k % 3
            if u < 30 - k * 2:
                g = 3 if u < 18 else 2
                bild.rechteck(round(px - 1), round(py), g, g, (170, 166, 196) if k % 2 else (130, 126, 160))
    if f >= TAUCHT:                                     # mit rußigem Gesicht schaut er wieder heraus
        froh = f >= LACHT
        y = 15 - wegpunkt(f, ((TAUCHT, 0), (TAUCHT + 8, 8)))
        hop = huepft(f, 1, 8) if froh else 0
        vorher = [list(z) for z in bild.px]
        z = [r.replace("k", "g") if froh and (f // 9) % 2 else r for r in KOPF]
        z[5] = ".wwwmmmwww.."
        mal(bild, CX + 0.5, y - hop, z, RUSS)
        nur_im_schacht(bild, vorher)
        if froh:
            bild.rechteck(CX - 9, RAND - 2, 4, 2, WEISS)     # eine Hand hält sich am Rand fest, die andere winkt
            w = (f // 5) % 2
            for q in range(4):
                bild.rechteck(CX + 5 + q, RAND - 2 - q, 2, 2, ROT)
            bild.rechteck(CX + 8 + w, 1 + w, 3, 3, WEISS)
            herzchen(bild, CX + 17, 0 + (f // 10) % 2)
    # das Rentier schiebt von der Seite nach
    if f >= KOMMT:
        x = wegpunkt(f, ((KOMMT, 76), (DRUECKT - 4, 45), (FLUTSCHT, 45), (WOLKE + 8, 53)))
        druck = DRUECKT <= f < FLUTSCHT and (f - DRUECKT) % 10 < 4
        z = list(RENTIER)
        if zu(f, 52, 20) or f >= LACHT and (f // 9) % 2 or druck:
            z[4] = z[4].replace("k", "d")
        if DRUECKT - 4 > f and (f // 4) % 2:
            z[11], z[12] = "....dd.bb.dd..", "...dd...bb.dd."
        mal(bild, x - 4 * druck, 13, z, RF)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
