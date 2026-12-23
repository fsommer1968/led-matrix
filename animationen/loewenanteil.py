"""Auf der Platte steht die große Torte in fünf Stücken, der Löwe nimmt sich eines, dann noch eines und noch eines und noch eines, bis für die drei Mäuse nur das kleinste übrig bleibt. Er ist so rund, dass er nicht mehr aufstehen kann, da beißen die Mäuse in ihr Stück, und genau darin steckt das ganze Feuerwerk."""
from szene import szene
from _buehne import huepft
from _figurinen import bogen
from _form import mal, oval
from _manege import LOEWE, LOEWEF
from _raffen import gerafft
from _stell import zimmer, zu
from _strahlen import strahlen
from _truhe import mausvorn

NAME = "loewenanteil"
TITEL = "Der Löwenanteil"
MODELL = "Opus 5.6"

WAND = (44, 44, 118)
NIMMT = (24, 50, 76, 102)                               # vier Stücke für den Löwen
RUND, SPRUNG, BEISST, KNALL, ENDE = 128, 134, 152, 180, 254
LX = 53
STUECK = ["..r.", "wwww", "pppp", "ssss", "jjjj", "ssss"]
KLEIN = [".r..", "www.", "ppp.", "jjj.", "sss."]
SF = {"r": (255, 40, 70), "w": (255, 250, 250), "p": (255, 130, 190), "s": (255, 226, 160), "j": (220, 60, 110)}


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(200, 120, 90), dunkel=(130, 74, 60))
    if f >= KNALL:
        farben = (((255, 220, 90), (255, 250, 210)), ((120, 230, 255), (255, 255, 255)), ((255, 130, 200), (255, 225, 245)), ((150, 255, 140), (255, 250, 170)))
        for k in range(7):                              # nur dort, wo keiner steht
            x, y = ((22, 4), (38, 4))[k % 2]
            strahlen(bild, f, KNALL + 10 * k, x, y, farben[k % 4], 4, dauer=20)


def loewe(b, f, gegessen, offen, froh=False, schreck=False):
    """Der Löwe von vorn; mit jedem Stück wird der Bauch runder."""
    z = list(LOEWE[:8])
    if offen or schreck:
        z[5] = "mhfwkkkwfhm"
        z[6] = ".mmfkkkfmm."
    if zu(f, 50, 9) or gegessen and not offen and not schreck and (f // 5) % 4 == 0 and f < RUND + 6:
        z[3] = "mhfofffofhm"
    rx = 4 + 1.0 * gegessen
    fb = {**LOEWEF, "o": (190, 120, 50)}
    oval(b, LX, 10.6, rx, 2.8, LOEWEF["f"])
    oval(b, LX, 11, rx * 0.6, 1.9, LOEWEF["w"])
    for s in (-1, 1):
        b.rechteck(round(LX + s * rx * 0.7) - 1, 13, 3, 1, LOEWEF["m"])
    mal(b, LX + 0.5, 8 if gegessen > 2 else 9, z, fb)


def extra(bild, f, leer):
    # die Platte und die Stücke
    bild.rechteck(19, 13, 23, 1, (225, 234, 255))
    gegessen = 0
    offen = False
    flug = None
    for k, t in enumerate(NIMMT):
        x0 = 37.5 - 4 * k + 1.5
        if f < t:
            mal(bild, x0, 12, STUECK, SF)
        elif f < t + 12:
            flug = bogen((f - t) / 12, x0, 12, LX, 9, 2)
            offen = True
        gegessen += min(1, max(0, (f - t - 12) / 6))
    schreck = f >= KNALL
    loewe(bild, f, gegessen, offen, schreck=schreck)
    if flug:
        mal(bild, flug[0], flug[1], STUECK, SF)
    # das kleinste Stück
    rest = 5 if f < BEISST else max(0, 5 - (f - BEISST) // 7)
    if f < KNALL and rest:
        mal(bild, 22.5, 12, KLEIN[5 - rest:] if rest < 5 else KLEIN, SF)
    if BEISST + 14 <= f < KNALL and (f // 2) % 2:       # es glitzert schon darin
        for x, y in ((20, 7), (25, 7), (22, 5)):
            bild.setze(x, y, (255, 240, 140))
    # die drei Mäuse
    froh = f >= KNALL
    isst = BEISST <= f < KNALL
    for n, x in enumerate((8, 15, 3)):
        y = 13
        if n == 2 and f >= SPRUNG:                      # die dritte springt auf die andere Seite
            x, y = bogen((f - SPRUNG) / 14, 3, 13, 30, 12, 9)
        elif n == 2:
            x = 2.5
        if froh:
            y -= huepft(f + 3 * n, 1, 7)
        elif isst and (f // 4 + n) % 2:
            y -= 1
        mausvorn(bild, x, y, f, versatz=6 * n, froh=froh, schreck=any(t <= f < t + 12 for t in NIMMT[2:]))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
