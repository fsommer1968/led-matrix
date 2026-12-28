"""Zwei Kinder stehen auf der kahlen Wiese und lassen zwei Luftballons steigen, auf den einen haben sie eine Schneeflocke gemalt und auf den anderen einen Schneemann. Hoch oben stupsen die Ballons eine schlafende Wolke an, sie versteht sofort und lässt es schneien, bis unten wirklich ein Schneemann steht."""
import math

from szene import szene
from _form import mal
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import SCHATTEN, WEISS, kind, zuschneien
from _setzkasten import herzchen
from _wunderkammer import pustewolke

NAME = "wunschballons"
TITEL = "Wunschballons"
MODELL = "Opus 5.6"

HIMMEL, SEIL = (34, 58, 150), (120, 150, 230)
WIESE, WIESE_D = (104, 150, 70), (76, 112, 56)
FLOCKE = ["w.w.w", ".www.", "wwwww", ".www.", "w.w.w"]
MANN = [".hhh.", ".www.", ".wow.", "wwwww", "wwkww", ".www."]
SCHNEEMANN = ["...hhhhh...", "...hhhhh...", "..hhhhhhh..", "...wwwww...", "...wkwkw...", "...wwoow...", "...rrrrr...", "..wwwwwww..", "..wwwkwww..", "..wwwwwww..", "..wwwkwww..", "...wwwww..."]
SF = {"h": (120, 76, 214), "w": WEISS, "k": (24, 14, 44), "o": (255, 140, 40), "r": (236, 40, 66)}
LOS, OBEN, STUPST, WACH, SCHNEIT, RUNTER, UNTEN, ENDE = 34, 78, 88, 98, 112, 124, 158, 206
HOCH = 19


def grossballon(b, x, y, farbe, muster):
    """Luftballon, 9 breit und 9 hoch, mit einem weißen Bild darauf; y = oberste Zeile."""
    x, y = round(x), round(y)
    for dy, w in enumerate((5, 7, 9, 9, 9, 9, 7, 5, 3)):
        b.rechteck(x - w // 2, y + dy, w, 1, farbe)
    b.setze(x, y + 9, farbe)
    mal(b, x + 0.5, y + 6, muster, {"w": WEISS, "h": (90, 40, 150), "o": (255, 130, 30), "k": (30, 30, 60)})


def extra(bild, f, leer):
    c = round(wegpunkt(f, ((LOS + 4, 0), (OBEN, HOCH), (RUNTER, HOCH), (UNTEN, 0))))
    weiss = min(1, max(0, (f - SCHNEIT) / 40))
    for e, w in ((bild, weiss), (leer, 1 if f > SCHNEIT else 0)):
        k = c if e is bild else 0
        e.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((5, -15), (14, -8), (57, -13), (50, -6), (31, 2), (61, 3)):
            e.setze(x, y + k, (190, 200, 250))
        e.rechteck(0, 14 + k, 64, 2, WIESE)
        e.rechteck(0, 15 + k, 64, 1, WIESE_D)
        zuschneien(e, 14 + k, 1, w)                     # die Wiese wird Fleck für Fleck weiß
        zuschneien(e, 15 + k, 1, w, SCHATTEN)
    # die Wolke hoch oben
    wy = -11 + c
    wach = f >= WACH
    ruck = (f // 2) % 2 if STUPST <= f < WACH else 0
    pustewolke(bild, 32 + ruck, wy, f, augen="auf" if wach else "zu", froh=f >= WACH + 6)
    # Ballons
    if f < UNTEN:
        steigt = wegpunkt(f, ((LOS, 0), (OBEN, 17)))
        for k, (x, ziel, farbe, muster, hand) in enumerate(((22, 14, (240, 50, 74), FLOCKE, 15), (42, 50, (40, 170, 110), MANN, 49))):
            bx = x + (ziel - x) * min(1, steigt / 17) + math.sin(f * 0.16 + k * 2) * 0.8
            if STUPST - 8 <= f < STUPST + 4:            # sie stupsen die Wolke an
                bx += (1 if k == 0 else -1) * 5 * math.sin((f - STUPST + 8) * math.pi / 12)
            by = 0 - steigt + c
            grossballon(bild, bx, by, farbe, muster)
            x0, y0 = round(bx), round(by) + 10
            if f < LOS:
                n = 11 - y0
                for q in range(max(1, n)):
                    bild.setze(x0 + (hand - x0) * (q + 1) / max(1, n), y0 + q, SEIL)
            else:
                for q in range(4):
                    bild.setze(x0 + (q // 2 + f // 8) % 2, y0 + q, SEIL)
    # Kinder
    froh = f >= UNTEN
    hop = huepft(f, 1, 7) if froh else 0
    oben = "hoch" if f >= LOS and f < OBEN or froh else "vor"
    kind(bild, 8, 13 + c - hop, f, arme=oben, froh=froh, mund="lacht" if froh else "")
    kind(bild, 55, 13 + c - hop, f, links=True, arme=oben, froh=froh, mund="lacht" if froh else "", versatz=9,
         farben={"m": (255, 200, 50), "s": (240, 60, 90), "j": (170, 70, 200), "p": (60, 90, 170)})
    # Schnee fällt aus der Wolke
    if f >= SCHNEIT:
        for k in range(20):
            y = ((f - SCHNEIT) * 0.6 + k * 7.3) % 34 - 9 - HOCH + 10
            if (f - SCHNEIT) * 0.6 > (k * 7.3) % 34 - 20 or f > UNTEN:
                x = (k * 23 + 5) % 64 + (f // 8 + k) % 2
                yy = round(y + c)
                if yy > wy + 5 and yy < 14 + c and (f < UNTEN or not 20 < x < 44):
                    bild.setze(x, yy, WEISS)
    if SCHNEIT - 6 <= f < UNTEN:                        # zuerst rieselt es direkt aus der Wolke
        for k in range(9):
            u = (f - SCHNEIT + 6) * 0.5 - (k * 5) % 9
            if u > 0 and wy + 6 + u % 9 < 14 + c:
                bild.setze(24 + 2 * k + (f // 8 + k) % 2, round(wy + 6 + u % 9), WEISS)
    if f >= UNTEN - 14:                                 # der Schneemann wächst Zeile für Zeile
        n = min(12, max(0, (f - UNTEN + 14) // 2))
        for r in range(12 - n, 12):
            for q, z in enumerate(SCHNEEMANN[r]):
                if z != ".":
                    bild.setze(27 + q, 2 + r + c, SF[z])
    if froh and f > UNTEN + 14:
        herzchen(bild, 20, 0)
        herzchen(bild, 44, 0)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
