"""Es will und will nicht schneien, da setzt sich die Spinne an den Ast und webt, und jedes Netz wird eine große weiße Schneeflocke, und sie lässt eine nach der anderen hinunterschweben. Bald ist die ganze Wiese weiß, und die letzte und schönste landet der Maus als Häubchen auf dem Kopf."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import weich
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft

NAME = "flockenspinne"
TITEL = "Die Flockenspinne"
MODELL = "Opus 5.6"

HIMMEL, WIESE, WIESE_D, SCHNEE = (52, 74, 130), (120, 122, 70), (84, 84, 60), (240, 246, 255)
AST, AST_H = (150, 100, 90), (196, 146, 120)
SPINNE = ["l..l.l..l", ".l.vvv.l.", "..vwvwv..", "llvkvkvll", "..vvvvv..", ".l.vvv.l.", "l..l.l..l"]
SF = {"l": (190, 130, 240), "v": (150, 80, 220), "w": (255, 255, 255), "k": (24, 12, 40)}
WEBT, TAKT, LOS, ENDE = 14, 44, 30, 254                 # nach LOS Bildern schwebt eine Flocke davon
FX, FY, SX, MX = 36, 6, 49, 9                           # die Flocke in Arbeit, die Spinne, die Maus
ZIELE = (18, 26, 20)                                    # hier landen die ersten drei; die vierte ist für die Maus


def flocke(b, x, y, p=1.0, farbe=SCHNEE, kern=None):
    """Sechsarmige Schneeflocke, 7×7, aus der Mitte heraus bis zum Anteil p gewebt."""
    x, y = round(x), round(y)
    punkte = [(0, 0)]
    for r in (1, 2, 3):
        punkte += [(r, 0), (-r, 0), (r, r), (-r, r), (r, -r), (-r, -r), (0, r), (0, -r)]
    for dx, dy in punkte[: 1 + round(p * 24)]:
        b.setze(x + dx, y + dy, kern if kern and (dx + dy) % 2 else farbe)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, WIESE)
        b.rechteck(0, 15, 64, 1, WIESE_D)


def landet(k):
    return WEBT + TAKT * k + LOS + 26


def extra(bild, f, leer):
    # die Wiese wird weiß, wo eine Flocke gelandet ist
    for k, x in enumerate(ZIELE):
        breit = (14, 26, 50)[k] * weich(f, landet(k), landet(k) + 26)
        if breit >= 1:
            bild.rechteck(round(x - breit), 14, round(2 * breit) + 1, 1, SCHNEE)
            bild.rechteck(round(x - breit * 0.8), 15, round(1.6 * breit) + 1, 1, (150, 168, 220))
            if k == 2 and breit > 30:
                bild.rechteck(0, 15, 64, 1, (150, 168, 220))
    # der Baum mit dem Ast
    bild.rechteck(60, 0, 4, 14, AST)
    bild.rechteck(60, 0, 1, 14, AST_H)
    bild.rechteck(28, 0, 32, 1, AST_H)
    bild.rechteck(33, 1, 27, 1, AST)
    # vier Flocken: weben, abschneiden, schweben
    fertig = None
    for k in range(4):
        t = WEBT + TAKT * k
        u = f - t
        if 0 <= u < LOS:
            bild.rechteck(FX, 1, 1, 3, (200, 210, 245))
            flocke(bild, FX, FY, weich(u, 2, LOS - 3), kern=(255, 180, 220) if k == 3 else None)
        elif u >= LOS:
            v = u - LOS
            if k < 3:
                p = v / 26
                if p < 1:
                    x = FX + (ZIELE[k] - FX) * p + 1.6 * math.sin(v * 0.35)
                    flocke(bild, x, FY + (10 - FY) * p ** 1.3)
                elif p < 1.5:                           # sie zergeht im Gras
                    for q in range(-3, 4):
                        if q % 2 == 0:
                            bild.setze(ZIELE[k] + q * (1 + p), 13, SCHNEE)
            else:
                fertig = v
    # die Spinne am Faden
    webt = any(0 <= f - WEBT - TAKT * k < LOS - 2 for k in range(4))
    x = SX - (2 if webt and (f // 5) % 2 else 0)
    y = 9 + round(0.8 * math.sin(f * 0.2))
    bild.rechteck(x, 1, 1, y - 6, (200, 210, 245))
    z = list(SPINNE)
    if (f // 4) % 2 and webt:
        z[0], z[-1] = ".l.l.l.l.", ".l.l.l.l."
    if f % 54 in (20, 21, 22) or f > ENDE - 40 and (f // 9) % 2:
        z[2], z[3] = "..vvvvv..", "llvwvwvll"
    mal(bild, x + 0.5, y, z, SF)
    if webt:                                            # der Faden, den sie gerade zieht
        bild.linie(round(x) - 4, y - 3, FX + 3, FY + (2 if (f // 5) % 2 else -2), (200, 210, 245))
    # die Maus bibbert, bis sie ihr Häubchen hat
    hat = fertig is not None and fertig >= 26
    zittert = (f // 2) % 2 if not hat and f % 30 < 14 else 0
    hebt = huepft(f, 2, 10) if hat and f > WEBT + 4 * TAKT + 20 else 0
    maus(bild, MX + zittert, 13 - hebt, f, zu_=hat and (f // 9) % 2)
    if fertig is not None:
        p = min(1, fertig / 26)
        x, y = FX + (MX - 1 - FX) * p + 1.6 * math.sin(fertig * 0.35) * (1 - p), FY - 1 * math.sin(math.pi * p)
        if p < 1:
            flocke(bild, x, y, kern=(255, 180, 220))
        else:                                           # als Spitzenhäubchen auf ihrem Kopf
            for dy, z in enumerate(["..w.w..", ".wrwrw.", "wwwwwww", "w.....w"]):
                for dx, c in enumerate(z):
                    if c != ".":
                        bild.setze(MX - 4 + dx, 6 + dy - hebt, SCHNEE if c == "w" else (255, 180, 220))
            herz(bild, 20, 4 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
