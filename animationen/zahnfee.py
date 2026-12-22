"""Von links schleicht der Weihnachtsmann ins dunkle Kinderzimmer und von rechts die Zahnfee, über dem Bett erschrecken sie voreinander, da setzt sich das Kind auf. Schnell stülpt er sich den Lampenschirm über und steht da wie eine Stehlampe, und sie setzt sich als Spitze auf den Christbaum, und das Kind schläft beruhigt weiter."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import weich
from _figurinen import paket
from _form import mal, tannenbaum
from _raffen import gerafft
from _requisiten import santa
from _stell import zimmer
from _zutaten import zett

NAME = "zahnfee"
TITEL = "Weihnachtsmann trifft Zahnfee"
MODELL = "Opus 5.6"

WAND = (34, 34, 104)
FEE = ["..yyy..", ".yhhhy.", ".yhkhk.", "f.hhh.f", "ffpppff", ".fpppf.", "..ppp..", ".ppppp."]
FF = {"y": (255, 215, 70), "h": (250, 208, 175), "k": (24, 16, 44), "p": (255, 130, 200), "f": (190, 235, 255)}
LX, BETT, TX = 4, 22, 55                                # Stehlampe, linke Spalte des Betts, Christbaum
TRIFFT, WACH, TARNT, SIEHT_R, SCHLAEFT, KICHERT, GESCHENK, GEHT, ENDE = 48, 60, 68, 96, 118, 132, 152, 194, 238


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (104, 62, 74), (60, 34, 50))


def schirm(b, x, y, an):
    """Lampenschirm, 8 breit und 5 hoch; unterste Zeile y."""
    c, r = ((255, 225, 90), (255, 170, 50)) if an else ((206, 160, 90), (166, 120, 74))
    for k, halb in enumerate((2, 2, 3, 3, 4)):
        b.rechteck(round(x) - halb, round(y) - 4 + k, 2 * halb, 1, r if k == 4 else c)


def extra(bild, f, leer):
    getarnt = TARNT + 6 <= f < KICHERT
    # Christbaum rechts, niedrig genug, dass die Fee darauf Platz hat
    tannenbaum(bild, TX, 8, 12)
    for k, (dx, y) in enumerate(((0, 9), (-1, 10), (2, 11), (-2, 12))):
        bild.setze(TX + dx, y, ((255, 80, 90), (255, 210, 60), (90, 180, 255))[k % 3])
    # das Bett mit dem Kind
    bild.rechteck(BETT, 7, 2, 7, (190, 120, 74))
    bild.rechteck(BETT + 18, 10, 2, 4, (190, 120, 74))
    sitzt = WACH <= f < SCHLAEFT
    if sitzt:
        blick = -1 if f < SIEHT_R else 1
        mal(bild, BETT + 6, 10, [".bbbb.", ".bbbb.", ".hhhh.", ".hhhh.", ".pppp.", "pppppp"], {"b": (226, 150, 60), "h": (250, 208, 175), "p": (130, 220, 160)})
        for ex in (BETT + 5 + blick, BETT + 7 + blick):
            bild.setze(ex, 7, (24, 16, 44)) if f % 40 > 2 else None
    else:
        bild.rechteck(BETT + 2, 9, 4, 2, (245, 248, 255))
        mal(bild, BETT + 5, 10, ["bbbb", "bhhh", "bhhh"], {"b": (226, 150, 60), "h": (250, 208, 175)})
        zett(bild, f, BETT + 9, 4) if f < TRIFFT or f > SCHLAEFT else None
    bild.rechteck(BETT + 2, 11, 16, 3, (70, 150, 240))
    bild.rechteck(BETT + (8 if not sitzt else 9), 10, 10 if not sitzt else 9, 1, (70, 150, 240))
    bild.rechteck(BETT + 2, 12, 16, 1, (150, 205, 255))
    bild.rechteck(LX, 5, 1, 8, (190, 170, 150))
    bild.rechteck(LX - 1, 13, 3, 1, (190, 170, 150))
    # der Weihnachtsmann von links
    if f < TARNT:
        sx = -6 + 19 * weich(f, 6, TRIFFT)
    elif f < KICHERT + 6:
        sx = 13
    elif f < GEHT:
        sx = 13
    else:
        sx = 13 - 20 * weich(f, GEHT, GEHT + 26)
    zuckt = TRIFFT <= f < TRIFFT + 10 and (f // 2) % 2
    if sx > -6:
        santa(bild, sx, 13 - (1 if zuckt else 0), f, links=f >= GEHT, geht=6 < f < TRIFFT or f > GEHT, froh=KICHERT + 6 < f < GEHT, blinzelt=not getarnt)
    # der Lampenschirm: auf der Stehlampe oder auf seinem Kopf
    p = weich(f, TARNT, TARNT + 6) - weich(f, KICHERT, KICHERT + 8)
    schirm(bild, LX + 1 + (sx - LX - 1) * p if p else LX + 1, 5 + 1 * p, an=getarnt)
    # die Zahnfee von rechts
    schweb = round(math.sin(f * 0.2))
    if f < TARNT:
        fx, fy = 70 - 21 * weich(f, 6, TRIFFT), 8 + schweb
    elif f < KICHERT:
        q = weich(f, TARNT, TARNT + 6)
        fx, fy = 49 + (TX + 0.5 - 49) * q, 8 - 1 * q
    elif f < GEHT:
        q = weich(f, KICHERT, KICHERT + 8)
        fx, fy = TX + 0.5 + (48 - TX) * q, 7 + 1 * q + (schweb if q == 1 else 0)
    else:
        q = weich(f, GEHT, GEHT + 26)
        fx, fy = 48 + 22 * q, 8 - 2 * q
    if TRIFFT <= f < TRIFFT + 10:
        fx += (f // 2) % 2
    z = list(FEE)
    if getarnt:                                         # mucksmäuschenstill, die Arme ausgebreitet
        z[2] = ".yhhhh."
    elif (f // 3) % 2:
        z[3], z[4] = "..hhh..", "f.ppp.f"
    elif KICHERT + 6 < f < GEHT and (f // 9) % 2:
        z[2] = ".yhhhh."
    fx = round(fx)
    mal(bild, fx, round(fy), z, FF, links=f < GEHT)
    if f < GESCHENK + 12:                               # im Arm trägt jeder etwas: Päckchen und Taler
        if not getarnt and f < GESCHENK:
            paket(bild, sx + 5, 11, 4, 4, (90, 210, 120), (255, 240, 120))
            bild.rechteck(fx - 6, round(fy) - 4, 2, 2, (255, 215, 60))
    if f >= GESCHENK:
        q = weich(f, GESCHENK, GESCHENK + 10)
        paket(bild, 18, 11 + round(2 * q), 4, 4, (90, 210, 120), (255, 240, 120))
        bild.rechteck(round(42 + 2 * q), round(5 + 7 * q), 2, 2, (255, 215, 60))
        bild.setze(round(42 + 2 * q), round(5 + 7 * q), (255, 250, 200))
    if TRIFFT <= f < WACH:
        ausruf(bild, 19, 1)
        ausruf(bild, 42, 1)
    if WACH + 10 <= f < SCHLAEFT - 6:
        frage(bild, BETT + 11, 1)
    if KICHERT + 12 <= f < GEHT + 14:
        herz(bild, 40, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
