"""Die Maus sitzt an Silvester ganz allein im Zimmer, da geht das Licht aus. In der Dunkelheit geht ein Paar Augen auf und dann noch eines und noch eines, bis sie ringsum lauter Augen anschauen, und sie zittert. Da geht das Licht wieder an, und alle ihre Freunde stehen da und feiern mit ihr ein Fest."""
from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import hut
from _setzkasten import herzchen, pingu
from _spielkiste import haeschen
from _stell import zimmer
from _truhe import katersitzt
from _wunderkammer import schaubaer

NAME = "augen_ueberall"
TITEL = "Wer schaut mich da an?"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D, NACHT, NACHT_B = (150, 60, 120), (206, 128, 76), (134, 80, 60), (14, 10, 40), (20, 14, 50)
AUS, AN, LACHT, ENDE = 32, 112, 128, 224
MX = 32
# wer, Mitte, Bild des Augenaufschlags
GAESTE = (("baer", 7, 46), ("kater", 57, 60), ("hase", 19, 74), ("pingu", 45, 86))
BUNT = ((255, 80, 120), (255, 220, 70), (90, 200, 255), (120, 230, 120), (230, 130, 255))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, BODEN, BODEN_D)


def girlande(b, f):
    """Bunte Wimpel hängen quer durch das Zimmer."""
    b.rechteck(0, 0, 64, 1, (255, 240, 200))
    for k, x in enumerate(range(2, 62, 5)):
        c = BUNT[k % 5]
        b.rechteck(x, 1, 3, 1, c)


def gast(b, art, x, f, hop, k):
    y = 13 - hop
    if art == "baer":
        schaubaer(b, x, y, f, blick=1, froh=(f // 24 + k) % 2 == 0)
        hut(b, x, y - 7, "party")
    elif art == "kater":
        katersitzt(b, x, 13, f)
    elif art == "hase":
        haeschen(b, x, y, f, froh=(f // 24 + k) % 2 == 0)
    else:
        pingu(b, x, y, f, links=True, froh=(f // 24 + k) % 2 == 0)
        hut(b, x + 1, y - 8, "party")


def augenpaar(b, art, x, f, t):
    """Im Dunkeln sieht man nur die Augen; sie gehen langsam auf und blinzeln."""
    u = f - t
    if u < 0:
        return
    y, weit = {"baer": (8, 1), "kater": (5, 1), "hase": (8, 1), "pingu": (7, 1)}[art]
    zu_ = u < 4 or (f + 3 * x) % 40 in (0, 1, 2)
    farbe = (170, 255, 120) if art == "kater" else (255, 255, 255)
    for s in (-1, 1):
        e = x + s * weit - (2 if s < 0 else 0)
        if zu_:
            b.rechteck(e, y + 1, 3, 1, tuple(v // 3 for v in farbe))
        else:
            b.rechteck(e, y, 3, 3, farbe)
            b.setze(e + 1, y + 1, (20, 14, 40))


def extra(bild, f, leer):
    dunkel = AUS <= f < AN
    froh = f >= LACHT
    zittert = AUS + 24 <= f < AN and (f // 2) % 2
    if f >= AN:
        girlande(bild, f)
        for k, (art, x, t) in enumerate(GAESTE):
            gast(bild, art, x, f, huepft(f + 4 * k, 1, 9) if froh else 0, k)
        for k, (_, x, _) in enumerate(GAESTE):          # Konfetti fällt
            for j in range(3):
                y = ((f - AN) * 0.6 + 5 * j + 3 * k) % 13
                bild.setze(x + (-6, 6, 7)[j], 2 + y, BUNT[(j + k) % 5])
    else:
        bild.rechteck(30, 0, 5, 1, (255, 240, 200))     # die Lampe über ihr
        bild.rechteck(31, 1, 3, 1, (255, 226, 110))
    if dunkel:
        bild.rechteck(0, 0, 64, 14, NACHT)
        bild.rechteck(0, 14, 64, 2, NACHT_B)
        # die Maus ist gerade noch zu ahnen
        maus(bild, MX + zittert, 13, f, links=(f // 26) % 2 == 0, schal=(40, 90, 120))
        for z in bild.px[8:14]:
            for x in range(MX - 5, MX + 6):
                if z[x] not in (NACHT, NACHT_B, (10, 10, 20)):
                    z[x] = tuple(v * 3 // 5 for v in z[x])
        for art, x, t in GAESTE:
            augenpaar(bild, art, x, f, t)
        if GAESTE[0][2] + 4 <= f < GAESTE[0][2] + 18 or AN - 16 <= f:
            ausruf(bild, MX, 3)
    else:
        hop = huepft(f, 1, 9) if froh else 0
        maus(bild, MX, 13 - hop, f, links=f < AUS and (f // 16) % 2 == 1, schal=(90, 210, 255))
        if froh and f > LACHT + 6:
            herzchen(bild, MX, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)
