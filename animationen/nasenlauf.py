"""Der Schneemann hat Schnupfen, und beim Niesen fliegt ihm die Möhrennase aus dem Gesicht, sie bekommt Beine und läuft davon, er hüpft hinterher, doch sie ist schneller. Da steht vor ihr der hungrige Hase und leckt sich das Maul, sie bremst, dreht um und springt freiwillig zurück in sein Gesicht."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, huepft, scheibe, weich
from _form import mal
from _gestalten import wurf
from _raffen import gerafft
from _stell import zu

NAME = "nasenlauf"
TITEL = "Dem Schneemann läuft die Nase"
MODELL = "Opus 5.6"

HIMMEL = (44, 84, 176)
WEISS, SCHATTEN, DUNKEL, MOEHRE, KRAUT = (255, 255, 255), (186, 204, 246), (28, 24, 60), (255, 130, 20), (90, 220, 90)
HASE = [".w..w..", ".p..p..", ".w..w..", ".wwwww.", ".wkwkw.", ".wwpww.", "wwwwwww", "wwwwww.", ".wwwww.", ".ww.ww."]
HF = {"w": (232, 214, 190), "p": (255, 140, 170), "k": (24, 16, 44), "z": (255, 80, 120)}
HX = 57                                                 # der Hase wartet hinter dem Hügel
NIEST1, NIEST2, LAEUFT, SIEHT, KEHRT, ZURUECK, DRIN, ENDE = 14, 30, 42, 96, 108, 138, 148, 250


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def schneemann(b, x, y, f, nase, augen="auf", mund=""):
    """Schneemann, 9 breit und 13 hoch, schaut nach rechts."""
    x, y = round(x), round(y)
    scheibe(b, x, y - 3, 4, WEISS)
    b.rechteck(x - 3, y + 1, 7, 1, SCHATTEN) if y < 13 else None
    scheibe(b, x, y - 9, 3, WEISS)
    b.setze(x, y - 4, DUNKEL)
    b.setze(x, y - 2, DUNKEL)
    b.rechteck(x - 2, y - 6, 5, 1, (240, 50, 80))       # Schal
    b.rechteck(x - 3, y - 5, 2, 2, (240, 50, 80))
    b.rechteck(x - 3, y - 13, 6, 1, (240, 50, 80))      # Mütze
    b.rechteck(x - 3, y - 12, 7, 1, (240, 50, 80))
    if augen == "zu":
        b.rechteck(x - 1, y - 10, 2, 1, DUNKEL)
        b.rechteck(x + 2, y - 10, 1, 1, DUNKEL)
    else:
        b.setze(x - 1, y - 10, DUNKEL)
        b.setze(x + 2, y - 10, DUNKEL)
    if nase:
        b.rechteck(x + 1, y - 9, 5, 1, MOEHRE)
        b.rechteck(x + 1, y - 8, 2, 1, MOEHRE)
    if mund == "auf":
        b.rechteck(x, y - 8, 2, 2, DUNKEL)
    elif mund == "froh":
        b.setze(x - 1, y - 8, DUNKEL)
        b.rechteck(x, y - 7, 2, 1, DUNKEL)


def moehre(b, x, y, f, links=False, laeuft=True, angst=False):
    """Die Nase auf zwei Beinen: aufrechte Möhre mit Gesicht, 5 breit und 8 hoch; Füße auf Zeile y."""
    z = ["g.g.g", ".ggg.", "ooooo", "ookok", "ooooo", ".ooo.", "..oo.", "k...k" if laeuft and (f // 3) % 2 else ".k.k."]
    if angst:
        z[3], z[4] = "owowo", "okoko"
        z[5] = ".oko."
    mal(b, x, y, z, {"o": MOEHRE, "g": KRAUT, "w": WEISS, "k": DUNKEL}, links)


def extra(bild, f, leer):
    # der Hase
    z = list(HASE)
    satt = f >= DRIN + 10
    if zu(f, 46, 12):
        z[4] = ".wwwww."
    gier = LAEUFT + 26 < f < KEHRT + 6
    if gier:
        z[6 - 1] = ".wkkkw."
        z[6] = "wwzzzww" if (f // 5) % 2 else "wwkkkww"
    if f > KEHRT + 10 and not satt:
        z[4] = ".wkwkw."
    hy = 13 - (huepft(f, 1, 6) if gier else huepft(f, 2, 9) if satt else 0)
    mal(bild, HX, hy, z, HF, True)
    # der Schneemann niest, hüpft hinterher und bekommt sie wieder
    sx, sy = 10, 13
    if NIEST1 <= f < NIEST1 + 10 or NIEST2 - 8 <= f < NIEST2:
        sx -= 1
    hatschi = NIEST1 + 10 <= f < NIEST1 + 14 or NIEST2 <= f < NIEST2 + 6
    if hatschi:
        sx += 1
    if LAEUFT + 8 <= f < KEHRT:
        p = weich(f, LAEUFT + 8, SIEHT)
        sx = 10 + 16 * p
        sy = 13 - (huepft(f - LAEUFT - 8, 1, 6) if p < 1 else 0)
    elif f >= KEHRT:
        sx = 26
        if f > DRIN + 26:
            sy -= huepft(f, 1, 9)
    augen = "zu" if NIEST1 <= f < NIEST1 + 14 or NIEST2 - 8 <= f < NIEST2 + 6 or f > DRIN and (f // 11) % 4 == 1 else "auf"
    hat = f < NIEST2 or f >= DRIN
    schneemann(bild, sx, sy, f, hat, augen, "auf" if hatschi or NIEST2 + 6 <= f < DRIN else "froh" if f >= DRIN else "")
    for t in (NIEST1 + 10, NIEST2):                     # Nieswölkchen
        u = f - t
        if 0 <= u < 10:
            for k in range(4):
                scheibe(bild, 17 + u * (0.8 + 0.3 * k), 5 + k - 1 + 0.2 * u * (k - 1.5), 0.9 if u < 6 else 0.4, (214, 232, 255))
    # die Nase
    if NIEST2 <= f < DRIN:
        if f < LAEUFT:
            x, y = wurf((f - NIEST2) / (LAEUFT - NIEST2), 16, 10, 25, 13, 1)
            if f < NIEST2 + 5:                          # erst fliegt sie noch waagrecht, dann richtet sie sich auf
                bild.rechteck(round(x), round(y) - 4, 5, 1, MOEHRE)
                bild.rechteck(round(x), round(y) - 3, 2, 1, MOEHRE)
            else:
                moehre(bild, x, y, f, laeuft=False)
        elif f < SIEHT:
            x = 25 + 21 * weich(f, LAEUFT, SIEHT)
            moehre(bild, x, 13 - (f // 3) % 2, f)
        elif f < KEHRT:
            zittert = (f // 2) % 2
            moehre(bild, 46 + zittert, 13, f, laeuft=False, angst=True)
        elif f < ZURUECK:
            x = 46 - 9 * weich(f, KEHRT, ZURUECK)
            moehre(bild, x, 13 - (f // 3) % 2, f, links=True)
        else:
            x, y = wurf((f - ZURUECK) / (DRIN - ZURUECK), 37, 13, 32, 9, 1)
            moehre(bild, x, max(7, y), f, links=True, laeuft=False)
    if SIEHT <= f < KEHRT:
        ausruf(bild, 46, 0)
    if NIEST2 + 8 <= f < LAEUFT + 10:
        ausruf(bild, 17, 1)
    if f > DRIN + 14:
        herz(bild, 38, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
