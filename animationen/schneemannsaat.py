"""Die Maus steckt eine Möhre in den Schnee und gießt sie fleißig mit der Gießkanne. Da rumpelt es, und aus dem Boden wächst ein ganzer Schneemann mit der Möhre als Nase, sie pflanzt gleich noch eine winzige daneben, und da wächst ein ganz kleiner."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import zittern
from _form import mal
from _gestalten import huepft, maus
from _manege import SCHNEEMANN, SCHNEEMANNF
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, herzchen, moehre_steil
from _truhe import Ausschnitt

NAME = "schneemannsaat"
TITEL = "Schneemann gesät"
MODELL = "Opus 5.6"

HIMMEL, FERN = (52, 104, 200), (90, 140, 226)
KLEIN = ["..hhh..", "..hhh..", ".hhhhh.", ".wwwww.", ".wkwkw.", ".wwoow.", ".rrrrr.", "wwwwwww", "wwwkwww", "wwwwwww", ".wwwww."]
SF = {**SCHNEEMANNF, "h": (104, 66, 190)}
GROSSX, KLEINX = 45, 23
KANNE = [".kkk....", "k...k..h", "kkkkk.kh", "kkkkkkk.", "kkkkk...", "kkkkk..."]
KOMMT, STECKT, GIESST, RUMPELT, WAECHST, DA, GEHT, STECKT2, GIESST2, WAECHST2, DA2, ENDE = 16, 26, 40, 74, 82, 116, 124, 146, 158, 184, 206, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        for x in range(64):
            h = 11 + round(1.5 * math.sin(x * 0.16 + 1))
            b.rechteck(x, h, 1, 14 - h, FERN)


def gesteckt(b, x, klein, wackelt=0):
    """Die Möhre steckt im Schnee: nur das Grün und ein Rand Orange schauen heraus."""
    b.rechteck(x - 3, 13, 7, 1, SCHNEE)
    b.rechteck(x - (0 if klein else 1), 12, 1 if klein else 3, 1, (255, 130, 30))
    for dx, dy in ((0, -1), (-1, -2), (1, -2)) + (() if klein else ((0, -2), (-2, -3), (2, -3), (0, -3))):
        b.setze(x + dx + (wackelt if dy < -1 else 0), 12 + dy, (90, 230, 100))


def kanne(b, x, y, giesst, f):
    """Gelbe Gießkanne mit Bügel, die Tülle rechts; zum Gießen hebt und neigt sie sich, dann fallen Tropfen."""
    fb = {"k": (255, 206, 70), "h": (255, 240, 170)}
    x0, y0 = round(x) - 4, round(y) - 5
    for r, z in enumerate(KANNE):
        for c, art in enumerate(z):
            if art != ".":
                b.setze(x0 + c, y0 + r + ((c + 1) // 3 - 3 if giesst else 0), fb[art])
    if giesst:
        for k in range(5):
            u = (f + 3 * k) % 9
            b.setze(x0 + 7 + k % 3, y0 + 3 + u // 2, (236, 250, 255))


def waechst(b, x, zeilen, p, f, wach):
    """Der Schneemann schiebt sich aus dem Boden; p = 0 noch ganz unten, 1 ganz da."""
    n = len(zeilen)
    z = list(zeilen)
    if not wach or f % 50 < 4:
        z = [r.replace("wkw", "www") if "o" not in r and k < n - 5 else r for k, r in enumerate(z)]
    a = Ausschnitt(b, 0, 0, 63, 13)
    mal(a, x, 13 + round(n * (1 - p)), z, SF)
    b.rechteck(round(x) - 7, 13, 14, 1, SCHNEE) if p < 1 else None


def extra(bild, f, leer):
    # der große
    if STECKT <= f < WAECHST:
        gesteckt(bild, GROSSX, False, zittern(f) if f >= RUMPELT else 0)
    elif f >= WAECHST:
        waechst(bild, GROSSX, SCHNEEMANN, weich(f, WAECHST, DA), f, f >= DA)
        if f < DA:
            for k in range(6):                          # Schnee stiebt zur Seite
                u = (f + 3 * k) % 9
                bild.setze(GROSSX + (6 + k + u // 3) * (1 if k % 2 else -1), 13 - (u * (8 - u)) // 6, (255, 255, 255))
    # der kleine
    if STECKT2 <= f < WAECHST2:
        gesteckt(bild, KLEINX, True, zittern(f) if f >= WAECHST2 - 8 else 0)
    elif f >= WAECHST2:
        waechst(bild, KLEINX, KLEIN, weich(f, WAECHST2, DA2), f, f >= DA2)
    # die Maus: hin zum ersten Beet, zurück zum zweiten
    x = -8 + (GROSSX - 17 + 8) * weich(f, 0, KOMMT) - (GROSSX - KLEINX) * weich(f, GEHT, STECKT2 - 6)
    froh = f >= DA2 + 6
    links = GEHT <= f < STECKT2 - 6
    y = 13 - (huepft(f, 2, 10) if froh else 0)
    maus(bild, x, y, f, links=links, zu_=froh and (f // 10) % 2 == 0)
    beet = GROSSX if f < GEHT else KLEINX
    if f < STECKT:
        p = weich(f, KOMMT, STECKT)
        moehre_steil(bild, x + 4 + (beet - x - 4) * p, 12 - 7 * math.sin(p * math.pi) + 2 * p)
    elif f < STECKT2 and f >= GEHT:
        p = weich(f, STECKT2 - 6, STECKT2)
        mx, my = x + (4 if not links else -5) + (beet - x - 4) * p, 12 - 8 * math.sin(p * math.pi)
        bild.rechteck(round(mx) - 1, round(my) - 1, 3, 1, (255, 130, 30))
        bild.setze(mx, my, (255, 130, 30))
        bild.setze(round(mx) - 1, round(my) - 2, (90, 230, 100))
        bild.setze(round(mx) + 1, round(my) - 2, (90, 230, 100))
    giesst = GIESST <= f < RUMPELT or GIESST2 <= f < WAECHST2 - 8
    # die Kanne steht von Anfang an bereit, später trägt sie sie zum zweiten Beet
    kx = GROSSX - 9 if f < GEHT else min(GROSSX - 9, x + 8)
    kanne(bild, kx + 2 * giesst, 13, giesst, f)
    if RUMPELT <= f < DA - 10:
        ausruf(bild, round(x) - 1, 3)
    if froh:
        herzchen(bild, 32, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)
