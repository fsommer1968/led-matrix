"""Dem Christbaum fehlen die Lichter, die Maus denkt nach, da geht über ihrem Kopf eine Glühbirne an, sie pflückt sie einfach herunter und hängt sie an den Baum, dann hat auch der Kater eine Idee und dann das Kind. Und als zuletzt alle drei zugleich denken, leuchtet ein großer Stern auf."""
from basis import mischen
from szene import szene
from _buehne import huepft, weich
from _figurinen import bogen, kind, stern
from _form import tannenbaum
from _gestalten import maus
from _manege import funkeln, herzen
from _raffen import gerafft
from _truhe import kater

NAME = "ideenlicht"
TITEL = "Da geht ihr ein Licht auf"
MODELL = "Opus 5.6"

DUNKEL, HELL = (22, 22, 70), (70, 52, 140)
BX = 33                                                 # der Baum
GELB, ROT, BLAU = (255, 220, 60), (255, 80, 90), (90, 190, 255)
# (denkt ab, Idee, gepflückt, hängt, Ort über dem Kopf, Farbe, Platz am Baum)
IDEEN = ((12, 34, 50, 64, (8, 3), GELB, (28, 8)), (68, 86, 98, 112, (53, 0), ROT, (39, 9)), (116, 132, 142, 156, (19, 1), BLAU, (33, 6)))
DENKT, STERN_, SITZT, ENDE = 162, 178, 196, 254
LAMPEN = (((31, 5), (29, 11), (37, 7), (25, 12), (35, 12)), ((35, 9), (31, 9), (41, 12), (33, 4), (27, 10)), ((37, 11), (31, 13), (29, 7), (33, 11), (39, 13)))


def hinten(bild, f, leer):
    n = sum(weich(f, i[3], i[3] + 6) for i in IDEEN) + weich(f, SITZT, SITZT + 6)
    for b, h in ((bild, round(n) / 4), (leer, 0)):
        b.rechteck(0, 0, 64, 14, mischen(DUNKEL, HELL, h))
        b.rechteck(0, 14, 64, 1, mischen((90, 54, 60), (190, 116, 84), h))
        b.rechteck(0, 15, 64, 1, mischen((50, 30, 44), (110, 66, 62), h))
    tannenbaum(bild, BX, 3, 12)


def birne(b, x, y, farbe, strahlen=False, f=0):
    """Glühbirne, 3 breit und 4 hoch: rundes Glas, unten die Fassung; Mitte des Glases bei (x, y)."""
    x, y = round(x), round(y)
    b.setze(x, y - 1, farbe)
    b.rechteck(x - 1, y, 3, 2, farbe)
    b.setze(x, y, (255, 255, 235))
    b.setze(x, y + 2, (200, 206, 232))
    if strahlen:
        for dx, dy in ((-3, 0), (3, 0), (-3, -2), (3, -2), (-3, 2), (3, 2)):
            if (f // 4 + dx + dy) % 2:
                b.setze(x + dx, y + dy, farbe)


def gruebelt(b, f, x, y, t):
    for k in range(3):                                  # . . .
        if (f - t) // 5 % 4 > k:
            b.setze(x - 2 + 2 * k, y, (200, 206, 250))


def extra(bild, f, leer):
    froh = f > SITZT + 4
    springt = [i[1] + 6 <= f < i[2] + 4 for i in IDEEN]
    maus(bild, 7.5, 13 - (huepft(f, 3, 8) if froh else huepft(f, 1, 8) if springt[0] else 0), f)
    kater(bild, 54, 13 - (huepft(f + 4, 2, 8) if froh else 0), f, links=True, augen="zu" if froh and (f // 9) % 2 else "weit" if springt[1] else "auf")
    kind(bild, 18, 13 - (huepft(f + 6, 2, 8) if froh else 0), f, froh=froh, farben={"r": (120, 220, 120), "b": (255, 150, 60)})
    # Lämpchen leuchten in der Farbe jeder Idee
    for n, i in enumerate(IDEEN):
        if f >= i[3]:
            for k, (x, y) in enumerate(LAMPEN[n]):
                if f >= i[3] + 3 * k + 3 and y < 13:
                    bild.setze(x, y, i[5] if (f // 12 + k) % 4 or not froh else (255, 255, 255))
    for n, (t0, t1, t2, t3, (x, y), c, (zx, zy)) in enumerate(IDEEN):
        ux, uy = x, y + 1
        if n == 1:
            uy = 1
        if t0 <= f < t1:
            gruebelt(bild, f, ux, uy + 1 if n == 0 else uy, t0)
        elif t1 <= f < t2:
            birne(bild, ux, max(1, uy), c, True, f)
        elif t2 <= f < t3:
            px, py = bogen((f - t2) / (t3 - t2), ux, uy, zx, zy, 2)
            birne(bild, px, max(1, py), c)
        elif f >= t3:
            birne(bild, zx, zy, c)
            if f < t3 + 12:
                funkeln(bild, f, zx, zy, c)
    # alle drei zugleich
    orte = ((8, 5), (19, 2), (53, 1))
    if DENKT <= f < STERN_:
        for x, y in orte:
            gruebelt(bild, f, x, y, DENKT)
    elif STERN_ <= f < SITZT:
        p = weich(f, STERN_ + 4, SITZT)
        for x, y in orte:
            px, py = x + (BX - x) * p, y + (2 - y) * p
            stern(bild, px, py, gross=False, farbe=(255, 225, 80))
    elif f >= SITZT:
        stern(bild, BX, 2)
        funkeln(bild, f, BX, 2, weit=5)
        herzen(bild, f, SITZT + 6, ((12, 4), (44, 5)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 192)
