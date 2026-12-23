"""Die Maus geht in den Fotoautomaten, und es blitzt, dann quetscht sich der Kater dazu, und es blitzt, dann der dicke Bär, dass der ganze Kasten wackelt. Heraus kommt der lange Bildstreifen, auf dem ersten Bild ist die Maus allein, auf dem zweiten sind es zwei, auf dem dritten drei, und auf dem vierten sieht man nur noch Bärenbauch, da geht der Vorhang auf, und alle drei schauen heraus."""
from szene import szene
from _beiwerk import baer
from _buehne import weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer
from _truhe import Ausschnitt, katersitzt

NAME = "fotoautomat"
TITEL = "Zu dritt im Fotoautomaten"
MODELL = "Opus 5.6"

WAND = (56, 40, 112)
KASTEN, KASTEN_D, HANG, HANG_D = (60, 190, 210), (30, 120, 160), (240, 60, 100), (180, 30, 80)
MX = 10                                                 # Mitte des Automaten
# (kommt herein, ist drin, Blitz)
GAESTE = ((8, 26, 36), (44, 66, 76), (84, 110, 120))
LETZTER, STREIFEN, RAUS, ENDE = 136, 150, 196, 254
FELL, BAUCH = (190, 114, 54), (235, 180, 115)
FARBEN = {"m": (196, 200, 226), "a": (255, 120, 160), "k": (24, 14, 34), "o": (255, 140, 40), "g": (120, 255, 120), "w": (255, 245, 230),
          "n": (255, 90, 130), "b": FELL, "h": (245, 208, 155),  "B": BAUCH, "-": (110, 60, 30)}
FOTOS = (
    [".........", ".........", "..a...a..", "...mmm...", "..mkmkm..", "...mam...", "...mmm...", ".mmmmmmm.", ".mmmmmmm."],
    ["...o...o.", "...oo.oo.", "...ooooo.", "...gkogk.", "a..awnww.", ".mmmowwo.", "mkmkmooo.", ".mammooo.", ".mmm.ooo."],
    ["bb....bb.", "bbbbbbbb.", "bkbbbbkb.", "bbbhkhbbb", "a..ao...o", "mmmmooooo", "kmmkgkogk", "mammwwnww", "mmmmooooo"],
    ["bbbbbbbbb", "bbbbbbbbb", "bbBBBBBbb", "bBBBBBBBb", "bBBB-BBBb", "bBBBBBBBb", "bBBBBBBBb", "obBBBBBbb", "oobbbbbbb"])


def blitzt_gerade(f):
    return any(b <= f < b + 5 for b in [b for *_, b in GAESTE] + [LETZTER])


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (232, 160, 116), (156, 90, 96))
    if blitzt_gerade(f):                                # das Blitzlicht erhellt auch das Zimmer
        bild.rechteck(0, 0, 64, 14, (112, 96, 176))


def automat(b, x, f, blitzt, drin, auf=0.0):
    """Der Kasten mit Vorhang; unter dem Vorhang schauen die Füße heraus."""
    dick = 1 if drin == 3 else 0
    b.rechteck(x - 8 - dick, 1, 17 + 2 * dick, 13, KASTEN)
    b.rechteck(x - 8 - dick, 13, 17 + 2 * dick, 1, KASTEN_D)
    b.rechteck(x - 8 - dick, 0, 17 + 2 * dick, 1, (255, 225, 90) if (f // 8) % 2 else (255, 170, 60))
    b.rechteck(x - 6, 2, 13, 12, (255, 255, 255) if blitzt else (30, 24, 70))
    fuesse = (((-4, (255, 120, 160)), (-2, (255, 120, 160))), ((0, (255, 140, 40)), (1, (255, 140, 40)), (2, (255, 140, 40))), ((3, FELL), (4, FELL), (5, FELL)))
    for k in range(drin):
        for dx, c in fuesse[k]:
            b.rechteck(x + dx, 12, 1, 2, c)
    wellt = (f // 5) % 2 if drin else 0
    if auf > 0:                                         # der Vorhang geht auf, drei Gesichter schauen heraus
        z = list(FOTOS[2])
        if f % 34 in (6, 7, 8):
            z[2], z[6] = z[2].replace("k", "h"), z[6][:4].replace("k", "m") + z[6][4:]
        mal(b, x + 0.5, 11, z, FARBEN)
    for k in range(13):
        if abs(k - 6) < 5 * auf:
            continue
        c = HANG if (k + wellt) % 3 else HANG_D
        b.rechteck(x - 6 + k, 2, 1, 9 + ((k + wellt) % 3 == 0), (255, 214, 226) if blitzt else c)


def extra(bild, f, leer):
    drin = sum(f >= d for _, d, _ in GAESTE)
    blitzt = blitzt_gerade(f)
    # der Kasten wackelt, wenn sich jemand hineinzwängt
    dx = 0
    for (_, d, b), stark in zip(GAESTE, (0, 1, 1)):
        if d <= f < b and stark:
            dx = 1 if (f // 2) % 2 else -1
    # wer noch draußen ist, kommt von rechts gelaufen
    automat(bild, MX + (dx if drin else 0), f, blitzt, drin, weich(f, RAUS + 4, RAUS + 16))
    for n, (kommt, d, _) in enumerate(GAESTE):
        if kommt <= f < d:
            u = (f - kommt) / (d - kommt)
            x = 72 + (MX + 4 - 72) * u
            y = 13 - (f // 3) % 2
            zeichne = (lambda b: maus(b, x, y, f, links=True), lambda b: katersitzt(b, x, y, f, augen="links"), lambda b: baer(b, x, y, f))[n]
            zeichne(Ausschnitt(bild, MX + 10, 0, 63, 15))   # er verschwindet an der Kante hinter dem Kasten
    # der Bildstreifen schiebt sich nach rechts heraus
    if f >= STREIFEN:
        lang = round(41 * weich(f, STREIFEN, RAUS))
        x0 = MX + 11
        for k in range(lang):
            sp = 41 - lang + k                          # Spalte des Streifens, das erste Bild kommt zuletzt heraus
            for z in range(11):
                farbe = (255, 255, 255)
                if 0 < z < 10 and sp % 10 != 0:
                    foto = FOTOS[sp // 10]
                    farbe = FARBEN.get(foto[z - 1][sp % 10 - 1], (90, 160, 235))
                bild.setze(x0 + k, 2 + z, farbe)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 255)
