"""Der große Kater jagt die kleine Maus hinter das bunte Zauberzelt. Auf der anderen Seite kommt der Kater wieder hervor, aber er ist winzig klein, und hinter ihm kommt eine riesige Maus. Er zittert, doch sie gibt ihm nur einen Kuss, und als sie zusammen zurückgehen, ist alles wieder wie vorher, und sie bleiben Freunde."""
from szene import szene
from _beiwerk import ausruf
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _naehkaestchen import funkelstern
from _raffen import gerafft
from _schatulle import minikater, seitenkater
from _setzkasten import herzchen, nacht
from _stell import zu
from _truhe import Ausschnitt

NAME = "zelttausch"
TITEL = "Hinter dem Zauberzelt"
MODELL = "Opus 5.6"

STERNE = ((17, 1), (45, 1))
ZX = 32                                                 # Mitte des Zelts, 17 breit
ROT, WEISS, GOLD = (235, 45, 70), (255, 246, 236), (255, 206, 60)
JAGT, WEG, KATZRAUS, MAUSRAUS, STEHT, KUSS, FROH, HEIM, DRIN, VORN, ENDE = 6, 54, 70, 84, 108, 132, 150, 176, 200, 222, 280


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def zelt(b, f):
    """Rundes Zirkuszelt mit Spitzdach und Fahne."""
    for y in range(2, 7):                               # das Dach
        halb = 1 + (y - 2) * 2
        for dx in range(-halb, halb + 1):
            b.setze(ZX + dx, y, ROT if (dx + 30) // 3 % 2 == 0 else WEISS)
    b.rechteck(ZX - 9, 6, 19, 1, GOLD)
    for dx in range(-8, 9):                             # die Wand
        b.rechteck(ZX + dx, 7, 1, 7, ROT if (dx + 31) // 3 % 2 else WEISS)
    b.rechteck(ZX, 0, 1, 2, GOLD)
    b.rechteck(ZX + 1, 0, 3, 1, (90, 200, 255))
    b.rechteck(ZX + 1, 1, 2, 1, (90, 200, 255))


RIESE = ["...pppp......", "..bppppb.....", "..bppppbbbb..", "..bbppbbbbbb.", ".bbbbbbbkkbbb", ".bbbbbbbkwbbn", ".bbbbbbbbbbnn", "..ssssssssbb.", ".bbbssbbbb...", ".bbbssbbb....", "abbbbbbbb....", "a.bb..bb....."]


def riesenmaus(b, x, y, f, links=False, zu_=False):
    """Die Maus in ganz groß, 13 breit und 12 hoch, schaut nach rechts."""
    z = list(RIESE)
    if zu_ or zu(f, 44, 8):
        z[4], z[5] = ".bbbbbbbbbbbb", ".bbbbbbkkkbbn"
    mal(b, x, y, z, {"p": (255, 130, 165), "b": (196, 200, 222), "k": (18, 12, 34), "w": (255, 255, 255), "n": (255, 120, 160), "a": (255, 120, 160), "s": (90, 220, 255)}, links)


def extra(bild, f, leer):
    # hinter dem Zelt ist niemand zu sehen: links und rechts davon wird getrennt gezeichnet
    links, rechts = Ausschnitt(bild, 0, 0, ZX - 9, 15), Ausschnitt(bild, ZX + 9, 0, 63, 15)
    # links herein: die kleine Maus voraus, der große Kater hinterher
    if f < WEG + 14:
        maus(links, wegpunkt(f, ((JAGT, -4), (WEG - 8, ZX))), 13 - (f // 3) % 2, f, schal=(90, 220, 255))
        seitenkater(links, wegpunkt(f, ((JAGT + 6, -10), (WEG + 10, ZX))), 13 - (f // 4) % 2, f, geht=True, maul="auf")
    # rechts heraus: der winzige Kater, und hinter ihm die riesige Maus
    if KATZRAUS <= f < HEIM + 24:
        kx = wegpunkt(f, ((KATZRAUS, ZX), (MAUSRAUS + 14, 58.4), (HEIM, 58.4), (HEIM + 24, ZX)))
        heim = f >= HEIM
        if MAUSRAUS - 6 <= f:
            mx = wegpunkt(f, ((MAUSRAUS - 6, ZX - 2), (STEHT, 45), (KUSS, 45), (KUSS + 6, 46), (KUSS + 14, 45), (HEIM - 10, 45), (HEIM + 14, ZX)))
            hop = huepft(f, 1, 9) if FROH <= f < HEIM - 10 else (f // 4) % 2 if f < STEHT or f >= HEIM - 10 else 0
            riesenmaus(rechts, mx, 13 - hop, f, links=f >= HEIM - 10, zu_=KUSS <= f < KUSS + 14)
        minikater(rechts, kx, 13 - ((f // 3) % 2 if f < MAUSRAUS + 14 or heim else huepft(f, 1, 8) if f >= FROH else 0), f,
                  links=MAUSRAUS + 14 <= f, zittert=MAUSRAUS + 18 <= f < KUSS)
    if STEHT - 4 <= f < KUSS - 4:
        ausruf(bild, 55, 2)
    if KUSS + 6 <= f < HEIM - 6:
        herzchen(bild, 57, 1 + (f // 10) % 2)
    # wieder links heraus: beide so groß wie zuvor, und nun nebeneinander
    if f >= DRIN:
        mx = wegpunkt(f, ((DRIN, ZX), (VORN + 4, 4)))
        kx = wegpunkt(f, ((DRIN + 6, ZX), (VORN + 10, 13)))
        froh = f >= VORN + 12
        seitenkater(links, kx, 13 - (huepft(f, 1, 9) if froh else 0), f, links=True, geht=not froh, augen="zu" if froh and (f // 10) % 2 else "auf")
        maus(links, mx, 13 - (huepft(f + 4, 2, 9) if froh else (f // 4) % 2), f, links=not froh, schal=(90, 220, 255))
        if froh:
            herzchen(bild, 5, 1 + (f // 10) % 2)
    zelt(bild, f)
    # der Zauber: es blitzt, solange jemand dahinter ist
    if WEG - 4 <= f < MAUSRAUS or HEIM + 14 <= f < DRIN + 14:
        for k, (dx, y) in enumerate(((-5, 9), (4, 11), (0, 4), (5, 8), (-3, 12))):
            if (f // 3 + k) % 5 < 2:
                funkelstern(bild, ZX + dx, y, (255, 220, 70))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
