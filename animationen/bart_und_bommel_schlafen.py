"""Der Weihnachtsmann schaut ganz groß aus dem Bild, da macht der weiße Bommel an seiner Mütze die Augen auf, hüpft herunter und läuft davon, denn es ist eine weiße Maus. Und dann steht auch noch sein Bart auf und spaziert davon, denn der ist ein Schaf. Nun hat er ein ganz nacktes Kinn und friert, da kommen beide zurück und kuscheln sich wieder an."""
from szene import szene
from _buehne import scheibe
from _form import mal, oval
from _gestalten import wurf
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu

NAME = "bart_und_bommel_schlafen"
TITEL = "Bart und Bommel schlafen nur"
MODELL = "Opus 5.6"

WAND = (44, 40, 128)
HAUT, HAUT_D, WEISS, GRAU, ROT, ROT_D, K = (246, 204, 170), (226, 160, 136), (250, 251, 255), (196, 208, 246), (232, 36, 56), (170, 16, 50), (30, 20, 54)
MX = 30
BOMMEL_AUF, BOMMEL_WEG, BOMMEL_FORT, BART_AUF, BART_WEG, BART_FORT, FRIERT, BART_DA, MAUS_DA, ENDE = 34, 58, 92, 104, 128, 170, 176, 226, 250, 304
BX, BY = 47, 6                                          # hier hängt der Bommel


def kopf(b, f, blick, mund, zittert):
    x = MX + zittert
    b.rechteck(x - 13, 14, 27, 2, ROT)                  # Schultern
    b.rechteck(x - 8, 4, 17, 8, HAUT)                   # Gesicht
    b.rechteck(x - 7, 12, 15, 2, HAUT)
    b.rechteck(x - 5, 14, 11, 1, HAUT_D)
    for s in (-1, 1):                                   # Ohren
        b.rechteck(x + 9 if s > 0 else x - 9, 6, 1, 3, HAUT_D)
    # Mütze mit weißem Rand, der Zipfel hängt nach rechts herunter
    b.rechteck(x - 7, 0, 16, 2, ROT)
    b.rechteck(x + 9, 0, 5, 2, ROT)
    b.rechteck(x + 12, 1, 5, 2, ROT)
    b.rechteck(x + 15, 2, 4, 2, ROT_D)
    b.rechteck(x - 10, 2, 21, 2, WEISS)
    # Augen, Backen, Nase
    lid = zu(f, 60, 16)
    for s in (-1, 1):
        ax = x + 4 * s + (0 if s > 0 else -1)
        if lid:
            b.rechteck(ax, 7, 2, 1, K)
        else:
            b.rechteck(ax - (blick < 0), 6, 3, 2, WEISS)
            b.rechteck(ax + (blick > 0) - (blick < 0), 6, 2 if not blick else 1, 2, K)
        b.rechteck(ax, 4, 2, 1, WEISS)
        b.rechteck(x + 6 * s - (s < 0), 9, 2, 1, (255, 130, 120))
    b.rechteck(x - 1, 8, 3, 2, (240, 130, 116))
    if mund == "o":
        b.rechteck(x - 1, 11, 3, 2, (150, 30, 60))
    elif mund == "zitter":
        b.rechteck(x - 2, 11, 5, 1, (206, 90, 96))      # ein kleiner trauriger Mund
        b.setze(x - 3, 12, (206, 90, 96))
        b.setze(x + 3, 12, (206, 90, 96))


def bart(b, x, y, f, wach, geht, zu_=False, rechts=False):
    """Der Bart ist ein liegendes Schaf: runder weißer Leib; ist es wach, sieht man den Kopf, und zum Laufen hat es Beine."""
    x, y = round(x), round(y)

    def p(dx, dy, w, h, c):
        b.rechteck(x - dx - w + 1 if rechts else x + dx, y + dy, w, h, c)
    if geht:
        for k, dx in enumerate((-6, -3, 4, 7)):
            p(dx + (f // 4 + k) % 2, 3, 1, 3, (112, 98, 170))
    oval(b, x, y, 10, 3.2, WEISS)
    for dx in (-6, 0, 6):                               # Wolle
        b.rechteck(x + dx - 1, y + 2, 3, 1, GRAU)
    if wach:
        p(-12, -3, 5, 4, (128, 112, 188))
        p(-11, 1, 3, 1, (128, 112, 188))
        p(-10, -4, 3, 1, WEISS)
        p(-8, -2, 3, 1, (92, 78, 150))                  # Ohr
        if zu_ or zu(f, 40, 8):
            p(-11, -1, 2, 1, K)
        else:
            p(-11, -2, 2, 2, WEISS)
            p(-11, -1, 1, 1, K)


def bommelmaus(b, x, y, f, wach, laeuft=False):
    """Weiße Maus: schlafend ein runder Bommel, 5 breit; wach mit Ohren und Augen."""
    x, y = round(x), round(y)
    if wach:
        z = [".pp...", ".pwww.", "wwwkwp", "wwwww.", ".www.."]
        if laeuft:
            z[3], z[4] = ".wwww.", "pw..w." if (f // 3) % 2 else "p.ww.."
        if zu(f, 30, 4):
            z[2] = "wwwwwp"
        if laeuft:                                      # der lange Schwanz weht hinterher
            for k in range(3):
                b.setze(x - 3 - k, y + 1 - (k + f // 4) % 2, (255, 130, 170))
        mal(b, x + 0.5, y + 2, z, {"w": WEISS, "p": (255, 130, 170), "k": K})
        return
    scheibe(b, x, y, 2.3, WEISS)
    b.setze(x + 1, y + 1, GRAU)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 16, WAND)
        for x in range(4, 64, 10):                      # schlichte Tapete
            e.rechteck(x, 0, 2, 16, (52, 48, 142))
    blick = 1 if BOMMEL_AUF + 12 <= f < BOMMEL_FORT or MAUS_DA - 24 <= f < MAUS_DA else -1 if BART_AUF + 8 <= f < BART_FORT or FRIERT + 24 <= f < BART_DA else 0
    zittert = (f // 2) % 2 if FRIERT <= f < BART_DA - 10 else 0
    kopf(bild, f, blick, "zitter" if FRIERT <= f < BART_DA else "o", zittert)
    # der Bart
    if f < BART_WEG:
        hebt = 0 if f < BART_AUF else 1 if (f // 6) % 2 else 0
        bart(bild, MX, 12 - hebt, f, f >= BART_AUF, False)
    elif f < BART_FORT:
        bart(bild, wegpunkt(f, ((BART_WEG, MX), (BART_FORT, -16))), 11, f, True, True)
    elif BART_FORT + 14 <= f < BART_DA:                 # es kommt von links zurück
        bart(bild, wegpunkt(f, ((BART_FORT + 14, -16), (BART_DA, MX))), 11, f, True, True, rechts=True)
    elif f >= BART_DA:
        bart(bild, MX, 12, f, f < BART_DA + 40, False, zu_=f >= BART_DA + 14, rechts=True)
    # der Bommel
    if f < BOMMEL_WEG:
        bommelmaus(bild, BX, BY - (1 if BOMMEL_AUF + 10 <= f and (f // 5) % 2 else 0), f, f >= BOMMEL_AUF)
    elif f < BOMMEL_WEG + 10:
        x, y = wurf((f - BOMMEL_WEG) / 10, BX, BY, 53, 11, 1)
        bommelmaus(bild, x, y, f, True, True)
    elif f < BOMMEL_FORT:
        bommelmaus(bild, wegpunkt(f, ((BOMMEL_WEG + 10, 53), (BOMMEL_FORT, 70))), 11, f, True, True)
    elif f >= MAUS_DA:
        bommelmaus(bild, BX, BY, f, f < MAUS_DA + 16)
    elif f >= MAUS_DA - 24:
        p = (f - MAUS_DA + 24) / 24
        x, y = wurf(p, 70, 12, BX, BY, 1)
        bommelmaus(bild, x, y, f, True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
