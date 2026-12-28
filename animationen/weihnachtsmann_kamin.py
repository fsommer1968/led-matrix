"""Der Weihnachtsmann springt in den Schornstein und bleibt mit seinem dicken Bauch darin stecken, er rudert mit den Armen und schwitzt, aber es geht nicht vor und nicht zurück. Da schiebt das Rentier mit der Schnauze nach, bis er mit einem Ruck hinunterflutscht und eine Rußwolke aufsteigt, und dann schaut er mit schwarzen Flecken im Gesicht wieder heraus und winkt."""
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

HIMMEL, ZIEGEL, ZIEGEL_D = (30, 46, 126), (214, 104, 80), (160, 62, 62)
DACH, SCHNEE = (170, 84, 90), (240, 244, 255)
ROT, GOLD, STIEFEL = (240, 40, 60), (255, 206, 50), (160, 120, 220)
KOPF = ["...rrrrr....", ".rrrrrrrww..", ".wwwwwwwww..", "..hkhhhkh...", "..hhhnhhh...", ".wwwwwwwww..", ".wwwwmwwww.."]
KF = {"r": ROT, "w": WEISS, "h": HAUT, "k": DUNKEL, "n": (244, 130, 110), "m": (190, 40, 70), "g": (170, 100, 90)}
RUSS = {**KF, "w": (212, 212, 232), "s": (96, 84, 124)}
RENTIER = ["g..g.g..g.....", ".gg...gg......", "..gg.gg.......", "...bbbbe......", "..bbkbbe......", "nmmbbbb.......", "mmmbbbb.......", "....bbb......w", "....rrrbbbbbbw", "....bbbbbbbbb.", "....bbbbbbbbb.", "....bb.dd.bb..", "....bb.dd.bb.."]
RF = {"g": (255, 226, 150), "b": (206, 128, 66), "d": (160, 92, 50), "e": (240, 180, 140), "k": DUNKEL, "m": (250, 214, 170), "n": (255, 40, 60), "r": (50, 180, 100), "w": (255, 250, 240)}
SPRINGT, STECKT, ZAPPELT, KOMMT, DRUECKT, FLUTSCHT, WOLKE, TAUCHT, LACHT, ENDE = 14, 30, 38, 88, 106, 136, 140, 170, 182, 226
CX, RAND = 24, 9


def hintergrund(b):
    """Nacht, verschneites Dach und darauf der gemauerte Schornstein."""
    b.rechteck(0, 0, 64, 16, HIMMEL)
    for x, y in ((3, 3), (62, 2)):
        b.setze(x, y, (190, 200, 250))
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, DACH)
    schornstein(b)


def schornstein(b):
    b.rechteck(CX - 8, RAND + 1, 17, 6, ZIEGEL)
    for r in range(6):                                  # Fugen im Verband
        if r % 3 == 2:
            b.rechteck(CX - 8, RAND + 1 + r, 17, 1, ZIEGEL_D)
        else:
            for x in range(CX - 8 + (2 if r < 3 else 5), CX + 9, 6):
                b.setze(x, RAND + 1 + r, ZIEGEL_D)
    b.rechteck(CX - 9, RAND, 19, 1, SCHNEE)


def santa(b, x, y, f, augen="auf", arme=0, beine=None, mund=""):
    """y = Zeile, in der der Bauch beginnt (darüber sieben Zeilen Kopf); arme: 0 und 1 fuchteln, 2 beide hoch; beine: Takt der Stiefel."""
    x, y = round(x), round(y)
    z = list(KOPF)
    if augen == "zu" or zu(f, 50, 14):
        z[3] = "..hghhhgh..."
    if mund == "o":
        z[5] = ".wwwwmwwww.."
    if beine is not None:                               # im Sprung sieht man noch die Stiefel
        for s in (-1, 1):
            b.rechteck(x + s * 3 - 1, y + 6, 3, 1 + (beine if s > 0 else 1 - beine), ROT)
            b.rechteck(x + s * 3 - 1, y + 7 + (beine if s > 0 else 1 - beine), 3, 2, STIEFEL)
    for r, h in enumerate((5, 7, 8, 8)):                # der Bauch ist breiter als der Schornstein
        b.rechteck(x - h, y + r, 2 * h + 1, 1, ROT)
    b.rechteck(x - 1, y, 3, 4, WEISS)
    b.rechteck(x - 6, y + 4, 13, 1, GOLD)
    b.rechteck(x - 5, y + 5, 11, 1, ROT)
    mal(b, x + 0.5, y - 1, z, KF)
    for s in (-1, 1):
        oben = arme == 2 or (arme if s > 0 else 1 - arme)
        for q in range(3):
            b.rechteck(x + s * (6 + q) - (s < 0), y + (-1 - q if oben else 0), 2, 2, ROT)
        b.rechteck(x + s * 9 - (s < 0), y + (-4 if oben else 0), 2, 2, WEISS)


def extra(bild, f, leer):
    hintergrund(bild)
    hintergrund(leer)
    # er springt von oben hinein, steckt fest, zappelt, flutscht
    if SPRINGT <= f < STECKT:
        p = (f - SPRINGT) / (STECKT - SPRINGT)
        santa(bild, CX, -11 + 18 * p ** 1.5, f, arme=2, beine=(f // 3) % 2)
        schornstein(bild)
    elif STECKT <= f < FLUTSCHT:
        zappelt = f >= ZAPPELT
        dx = (0, 1, 0, -1)[(f // 2) % 4] if zappelt and (f // 16) % 3 != 2 else 0
        druck = f >= DRUECKT and (f - DRUECKT) % 10 < 4
        santa(bild, CX + dx - druck, 7 + druck, f, augen="zu" if zappelt and (f // 8) % 3 == 0 else "auf",
              arme=2 if f >= DRUECKT - 6 else (f // 4) % 2 if zappelt else 0, mund="o" if zappelt and (f // 8) % 2 else "")
        schornstein(bild)                               # davor stehen die Ziegel, der Bauch quillt darüber
        zeichen(bild, f, "ausruf", STECKT, 14, CX + 16, 0, (255, 236, 90))
        if zappelt and f < KOMMT + 6:                   # Schweißtropfen
            for k in range(2):
                u = (f + 8 * k) % 16
                if u < 10:
                    bild.rechteck(CX - 14 if k else CX + 14, 1 + u // 2, 1, 2, (150, 220, 255))
    elif FLUTSCHT <= f < WOLKE + 6:                     # rutsch, weg ist er
        p = (f - FLUTSCHT) / (WOLKE + 6 - FLUTSCHT)
        santa(bild, CX, 8 + 16 * p * p, f, arme=2, mund="o")
        schornstein(bild)
    u = f - WOLKE                                       # die Rußwolke steigt auf
    if 0 <= u < 30:
        for k in range(6):
            px, py = CX + 6 * math.sin(k * 2.1) + (u * 0.14) * (k - 2.5), 6 - u * 0.26 - k % 3
            if u < 30 - k * 2:
                g = 3 if u < 18 else 2
                bild.rechteck(round(px - 1), round(py), g, g, (170, 166, 196) if k % 2 else (130, 126, 160))
    if f >= TAUCHT:                                     # voller Rußflecken schaut er wieder heraus
        froh = f >= LACHT
        y = 16 - wegpunkt(f, ((TAUCHT, 0), (TAUCHT + 8, 9))) - (huepft(f, 1, 8) if froh else 0)
        y = round(y)
        z = [r.replace("k", "g") if froh and (f // 9) % 2 else r for r in KOPF]
        z[3] = z[3].replace("..h", "..s", 1)
        z[4], z[5], z[6] = "..sshnhhs...", ".wswmmmsww..", ".wwwwwswww.."
        bild.rechteck(CX - 7, y + 1, 15, 4, ROT)        # Schultern, ein Arm stützt sich auf, der andere winkt
        bild.rechteck(CX - 1, y + 1, 3, 4, RUSS["w"])
        if froh:
            w = (f // 5) % 2
            bild.rechteck(CX - 9, RAND - 2, 4, 2, WEISS)
            for q in range(3):
                bild.rechteck(CX + 7 + q, y - q, 2, 2, ROT)
            bild.rechteck(CX + 9 + w, y - 5 + w, 3, 3, WEISS)
            herzchen(bild, CX + 18, 0 + (f // 10) % 2)
        mal(bild, CX + 0.5, y, z, RUSS)
        schornstein(bild)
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
