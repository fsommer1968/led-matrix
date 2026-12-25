"""Es schneit und schneit, und der rosa Flamingo wird vor Kälte ganz weiß, vom Kopf bis zu den Füßen. Da bringt ihm die Maus ein großes Glas Himbeersaft mit Strohhalm. Er trinkt, und das Glas wird leer, und er wird wieder rosa, erst der Kopf, dann der Hals und zuletzt die Beine."""
from szene import szene
from _beiwerk import herz
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu

NAME = "flamingo_wird_wieder_rosa"
TITEL = "Der Flamingo wird wieder rosa"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (40, 70, 160), (232, 239, 255), (156, 176, 236)
#        Flamingo, 12 breit und 14 hoch, schaut nach links
FLAMINGO = [".ppp........", "pkpp........", "np.pp.......", "n...pp......", "...pp.......", "...pp.pppp..", "...pppppppp.", "....pdddddpp", "....ppppppp.", ".....ppppp..",
            "......b.b...", "......b.b...", "......b.b...", ".....bbbb..."]
ROSA = {"p": (255, 90, 160), "d": (255, 170, 205), "b": (255, 70, 120), "n": (70, 50, 100), "k": (30, 16, 50)}
KALT = {"p": (250, 252, 255), "d": (190, 210, 250), "b": (206, 220, 255), "n": (70, 50, 100), "k": (30, 16, 50)}
SAFT, GLAS = (230, 20, 90), (170, 210, 250)
FX, GX = 47, 34
SCHNEIT, WEISS_, KOMMT, DA, TRINKT, VOLL, FROH, ENDE = 14, 96, 100, 140, 150, 226, 236, 306


def glas(b, x, voll):
    """Großes Glas, 7 breit und 8 hoch, Boden auf Zeile 13; voll 0 bis 1; der Strohhalm reicht zum Schnabel."""
    x = round(x)
    for k in range(8):
        b.setze(x - 3, 6 + k, GLAS)
        b.setze(x + 3, 6 + k, GLAS)
    b.rechteck(x - 3, 13, 7, 1, GLAS)
    b.rechteck(x - 2, 6, 5, 7, (70, 104, 190))
    h = round(6 * voll)
    if h:
        b.rechteck(x - 2, 13 - h, 5, h, SAFT)
        b.rechteck(x - 2, 13 - h, 5, 1, (255, 110, 160))


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    # Flamingo: die Zeilen über der Grenze sind schon verfärbt
    friert = 14 * wegpunkt(f, ((SCHNEIT + 14, 0), (WEISS_, 1)))
    trinkt = 14 * min(1, max(0, (f - TRINKT - 8) / (VOLL - TRINKT - 8)))
    zittert = 1 if WEISS_ - 20 <= f < DA and (f // 2) % 2 else 0
    froh = f >= FROH
    z = list(FLAMINGO)
    if zu(f, 54, 30) or froh and (f // 10) % 2 or TRINKT <= f < VOLL and (f // 14) % 2:
        z[1] = z[1].replace("k", "d")
    for r, zeile in enumerate(z):
        kalt = r < friert and r >= trinkt
        mal(bild, FX + zittert, r, [zeile], KALT if kalt else ROSA)
    # Schneefall
    for k in range(16):
        y = (f * 0.42 + 4.9 * k) % 15
        x = (k * 23 + 5 * (k % 3)) % 64 + (f // 11 + k) % 2
        da = SCHNEIT + 1.6 * k <= f < TRINKT + 3 * k
        if da and y < 14 and not (abs(x - GX) < 6 and f >= DA - 12):
            bild.setze(x, y, (255, 255, 255))
    # Maus schiebt das Glas herbei
    if f >= KOMMT:
        x = wegpunkt(f, ((KOMMT, -8), (DA, GX)))
        voll = 1 - min(1, max(0, (f - TRINKT) / (VOLL - TRINKT)))
        glas(bild, x, voll)
        if f >= DA:                                     # Strohhalm aus dem Glas zum Schnabel
            for k in range(6):
                bild.setze(x + 1 + k, 7 - k, (255, 255, 255) if k % 2 else (255, 60, 90))
        else:
            for k in range(3):
                bild.setze(x + 1, 5 - k, (255, 255, 255) if k % 2 else (255, 60, 90))
        geht = f < DA
        maus(bild, x - 8, 13 - ((f // 4) % 2 if geht else huepft(f, 3, 11) if froh else 0), f, schal=(255, 214, 60))
    if froh:
        herz(bild, 31, 1 + (f // 10) % 2, (255, 90, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)
