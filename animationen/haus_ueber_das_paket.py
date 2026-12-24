"""Bär und Maus bringen ein Geschenk nach Hause, das ist viel zu groß für die kleine Haustür, sie schieben und schieben, und es geht nicht hinein. Da hat der Bär eine Idee, er hebt das Haus an einer Seite hoch, und die Maus schiebt das Geschenk darunter. Das Haus klappt zu, und oben schaut die rote Schleife aus dem Schornstein."""
import math

from szene import szene
from _beiwerk import ausruf, frage, tropfen
from _form import mal
from _fundus import ebene
from _gestalten import huepft, maus
from _krabbelkiste import dach, hauswand, ruck
from _krimskrams import schneestaub, wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import herzchen
from _wunderkammer import schaubaer
from _wundertuete import gedrehte_ebene
from _zauberkiste import bausch
from _zettelkasten import paeckchen

NAME = "haus_ueber_das_paket"
TITEL = "Zu groß für die Tür"
MODELL = "Opus 5.6"

HX, L, R = 50, 40, 60
ROT, GOLD = (60, 200, 110), (240, 40, 66)
KOMMT, STOSS1, STOSS2, RATLOS, IDEE, HEBT, OBEN, REIN, DRIN, KLAPP, FROH, ENDE = 6, 44, 60, 76, 100, 124, 140, 146, 168, 174, 190, 250


def hinten(bild, f, leer):
    winternacht(bild, leer, ((5, 3), (20, 1)))


def extra(bild, f, leer):
    froh = f >= FROH
    hebt = HEBT <= f < KLAPP + 2
    if hebt:                                            # der Bär steht hinter dem Geschenk und hält das Haus hoch
        kante = 13 - round((R - 40) * math.sin(0.38 if f >= OBEN else wegpunkt(f, ((HEBT, 0), (OBEN, 0.38)))))
        schaubaer(bild, 37, 13, f, blick=1)
        for y in range(max(4, kante), 8):
            bild.rechteck(39, y, 2, 1, (190, 114, 54))
        if f < REIN + 16:
            tropfen(bild, f, 33, 5, weit=-1)
    elif IDEE + 8 <= f < HEBT:                          # auch auf dem Weg dorthin läuft er hinter dem Geschenk vorbei
        schaubaer(bild, wegpunkt(f, ((IDEE + 8, 14), (HEBT - 1, 37))), 13 - (f // 3) % 2, f, blick=1)
    # das Geschenk
    px = wegpunkt(f, ((KOMMT, -10), (STOSS1 - 8, 25), (STOSS1, 29), (STOSS1 + 5, 27), (STOSS2 - 4, 27), (STOSS2, 29), (STOSS2 + 5, 27), (RATLOS + 4, 26), (IDEE, 26), (HEBT, 20), (REIN, 20), (DRIN, 45)))
    if f < KLAPP + 8:
        paeckchen(bild, round(px), 13, 11, 7, ROT, GOLD, False)
        bausch(bild, round(px) + 5, 6, GOLD, (150, 14, 50))
    # das Haus, um die rechte untere Ecke gekippt
    if f < HEBT:
        winkel = 0.0
    elif f < KLAPP:
        winkel = wegpunkt(f, ((HEBT, 0), (OBEN, 0.38), (KLAPP - 2, 0.38)))
    else:
        winkel = max(0, 0.38 * (1 - ((f - KLAPP) / 6) ** 2)) + abs(ruck(f - KLAPP - 6, 0.06, 4, 12)) * (f >= KLAPP + 6)
    e = ebene()
    dach(e, HX, 7, 23, 4, schornstein=5)
    hauswand(e, HX, 13, 21, 6, an=True, fenster=(4, 3))
    stoss = 1 if any(t <= f < t + 4 for t in (STOSS1, STOSS2)) else 0
    if winkel < 0.02:
        for y in range(16):
            for x in range(64):
                if e.px[y][x] is not None:
                    bild.setze(x + stoss, y, e.px[y][x])
    else:
        gedrehte_ebene(bild, e, R, 13, winkel)
    if f >= KLAPP + 8:                                  # die Schleife schaut aus dem Schornstein
        hoch = min(1, (f - KLAPP - 8) / 4)
        mal(bild, HX + 5.5, 4 - round(2 * hoch), ["rr...rr", "rrrdrrr", ".rrdrr."], {"r": GOLD, "d": (150, 14, 50)})
    schneestaub(bild, HX, 13, f - KLAPP - 6, 10, dauer=14)
    # der Bär: erst schiebt er, dann hebt er das Haus
    schiebt = f < RATLOS
    if schiebt:
        bx = px - 4
    else:
        bx = wegpunkt(f, ((RATLOS, 23), (IDEE - 6, 14), (IDEE + 8, 14), (HEBT - 1, 37), (KLAPP + 4, 36), (FROH, 31)))
    if not hebt and not IDEE + 8 <= f < HEBT:
        laeuft = f < STOSS1 or RATLOS <= f < IDEE - 6
        schaubaer(bild, bx, 13 - (huepft(f, 2, 9) if froh else (f // 3) % 2 if laeuft else 0), f, blick=0 if froh else 1, froh=froh)
    # die Maus schiebt hinter ihm
    mx = px - 11 if f < RATLOS else wegpunkt(f, ((RATLOS, 15), (IDEE - 6, 5), (REIN - 4, 15), (REIN, 16), (DRIN, 29), (KLAPP, 29), (KLAPP + 10, 20)))
    if REIN <= f < DRIN:
        mx = min(px - 4, 29)                            # den Rest rutscht es allein
    hop = huepft(f + 4, 2, 9) if froh else (f // 3) % 2 if f < STOSS1 or REIN <= f < DRIN else 0
    maus(bild, mx, 13 - hop, f, schal=(255, 214, 60))
    if RATLOS + 2 <= f < IDEE - 6:
        frage(bild, round(bx) - 1, 0, (255, 214, 0))
    if IDEE - 5 <= f < IDEE + 8:
        ausruf(bild, 14, 1)
    if f > FROH + 8:
        herzchen(bild, 26, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
