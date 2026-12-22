"""Der Wichtel will das riesige Paket mit dem Gabelstapler anheben, doch statt des Pakets geht hinten der Gabelstapler in die Höhe, da setzen sich zwei Mäuse als Gegengewicht hinten drauf, und das Paket schwebt hinauf. Beide hüpfen jubelnd herunter, da kippt er wieder, und der Wichtel fliegt in hohem Bogen oben auf das Paket."""
from szene import szene
from _beiwerk import ausruf, frage, herz, tropfen
from _buehne import huepft, weich
from _figurinen import paket
from _gestalten import maus, wurf
from _raffen import gerafft
from _stell import zimmer
from _truhe import baumlicht
from _werkbank import gekippt, wichtelsitzt

NAME = "gabelstapler"
TITEL = "Der Gabelstapler braucht ein Gegengewicht"
MODELL = "Opus 5.6"

WAND = (44, 48, 128)
WAGEN = ["............o.........", "yyyyyyyyyyyyyyyyyyyy..", "ooooooooooooyyyyyyyy..", "..kkk.........kkk.....", "..kwk.........kwk.....", "..kkk.........kkk....."]
WF = {"y": (255, 200, 40), "o": (230, 110, 20), "k": (18, 14, 40), "w": (190, 196, 230), "g": (170, 180, 225)}
STEHT, ANGEL, PX = 14, 15, 43
DA, HEBT1, HEBT2, SPRUNG1, SPRUNG2, HOCH, JUBEL, KIPPT, SITZT, ENDE = 28, 32, 50, 74, 94, 108, 130, 146, 168, 250


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def neigung(f):
    n = 0.3 * (weich(f, HEBT1, HEBT1 + 6) - weich(f, HEBT1 + 9, HEBT1 + 14))
    n += 0.3 * weich(f, HEBT2, HEBT2 + 7)
    n -= 0.14 * weich(f, SPRUNG1 + 11, SPRUNG1 + 15)
    n -= 0.16 * weich(f, SPRUNG2 + 11, SPRUNG2 + 15)
    n += 0.5 * weich(f, KIPPT, KIPPT + 5) - 0.5 * weich(f, KIPPT + 12, KIPPT + 20)
    return max(0, n)


def extra(bild, f, leer):
    baumlicht(bild, 57, 6, 12, f, voll=True)
    bild.rechteck(56, 5, 3, 1, (255, 220, 70))
    bild.rechteck(57, 4, 1, 3, (255, 220, 70))
    x0 = STEHT - 38 * (1 - weich(f, -4, DA))
    n = neigung(f)
    hub = round(4 * weich(f, HOCH, HOCH + 16) * (1 - weich(f, KIPPT, KIPPT + 5)))
    wackelt = 1 if HEBT1 <= f < HEBT1 + 12 and (f // 2) % 2 else 0
    # das Paket mit der Gabel darunter
    paket(bild, PX, 13 - hub, 13, 8, (235, 40, 70), (255, 220, 80))
    gekippt(bild, x0, 13 - wackelt * (n > 0.05), WAGEN, WF, ANGEL, n)
    bild.rechteck(round(x0) + 20, 3, 2, 11, WF["g"])    # Mast und Gabel
    bild.rechteck(round(x0) + 21, 13 - hub + (1 if hub else 0), 9, 1, (225, 230, 255))

    def deck(sp):                                       # Zeile, auf der man über Spalte sp des Wagens sitzt
        return 8 - max(0, round((ANGEL - sp) * n))
    # die zwei Mäuse
    for k, (t, sp, wo) in enumerate(((SPRUNG1, 3, 5), (SPRUNG2, 9, 11))):
        x, y, links = -8, 13, False
        if f < t:
            x = -6 + (4 + 6) * weich(f, t - 22, t - 2)
        elif f < t + 12:
            x, y = wurf((f - t) / 12, 4, 13, STEHT + sp, deck(sp), 3 if k else 2)
        elif f < JUBEL + 4 * k:
            x, y = STEHT + sp, deck(sp)
            if f > HOCH + 14:
                y -= huepft(f + 3 * k, 1, 6)
        elif f < JUBEL + 12 + 4 * k:
            x, y = wurf((f - JUBEL - 4 * k) / 12, STEHT + sp, 8, wo - 1, 13, 2)
            links = True
        else:
            x, y = wo - 1, 13 - huepft(f + 4 * k, 2, 8)
        if x > -7:
            maus(bild, x, y, f, links, versatz=9 * k)
    # der Wichtel: am Steuer, dann im Flug, dann obenauf
    if f < KIPPT + 2:
        wichtelsitzt(bild, x0 + 15.5, 9 - round(max(0, 1.5 * n)), f, froh=HOCH + 14 < f < KIPPT, schreck=HEBT1 + 3 < f < HEBT1 + 12)
        bild.rechteck(round(x0) + 18, 7, 1, 2, WF["k"])
    elif f < SITZT:
        x, y = wurf((f - KIPPT - 2) / (SITZT - KIPPT - 2), STEHT + 15.5, 8, PX, 5, 2)
        wichtelsitzt(bild, x, max(6, y), f, schreck=True)
    else:
        wichtelsitzt(bild, PX, 5 + (1 if f < SITZT + 5 else 0), f, froh=f > SITZT + 14)
    if HEBT2 + 8 <= f < SPRUNG1 + 8:
        frage(bild, 37, 0)
        tropfen(bild, f, 34, 3)
    if KIPPT + 4 <= f < SITZT:
        ausruf(bild, 8, 1)
    if f > SITZT + 20:
        herz(bild, 27, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
