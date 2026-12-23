"""Die Maus sitzt am Heiligabend ganz allein neben dem Christbaum, da faltet sie ein Blatt Papier, schnippelt daran herum und zieht es auseinander, und heraus kommen vier weiße Papiermäuse Hand in Hand. Sie schlagen die Augen auf, nehmen sie in die Mitte, und alle tanzen zusammen."""
from szene import szene
from _buehne import huepft, weich
from _figurinen import bogen
from _manege import blase, funkeln, herzen, note
from _raffen import gerafft
from _stell import zimmer
from _truhe import baumlicht, mausvorn

NAME = "papiermaeuse"
TITEL = "Die Papiermäuse"
MODELL = "Opus 5.6"

WAND = (112, 40, 74)
PAPIER, KNICK = (255, 255, 255), (176, 190, 230)
FARBEN = {"a": (255, 255, 255), "b": (255, 255, 255), "k": (40, 50, 110)}
STERN = (255, 225, 90)
BLATT, FALTET, SCHNEIDET, ZIEHT, LEBT, MITTE, TANZ, ENDE = 34, 48, 66, 98, 122, 134, 148, 254
PLATZ = (24, 31, 38, 45)                                # hier stehen die vier nach dem Ausziehen


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (190, 116, 70), (126, 74, 50))


def schere(b, x, y, auf):
    """Kleine Schere mit rotem Griff, schneidet nach links."""
    for s in (-1, 1):
        for k in range(4):
            b.setze(x - k, y + s * (k // 2 if auf else 0) + (s if auf else 0) * 0, (220, 230, 250))
        b.rechteck(x + 1, y + (1 if s > 0 else -2), 2, 2, (250, 70, 90))
    b.setze(x + 1, y, (220, 230, 250))


def extra(bild, f, leer):
    # der Christbaum
    baumlicht(bild, 9, 2, 12, f, voll=f >= TANZ and (f // 8) % 2 == 0)
    for dx, dy in ((0, 0), (1, 1), (-1, 1), (0, 1)):
        bild.setze(9 + dx, dy, STERN)
    allein = f < BLATT
    # sie träumt von Freunden
    if 6 <= f < BLATT - 2:
        blase(bild, 40, 4, 11, 3.6, (236, 240, 255), (50, 9))
        for k in range(3):
            x = 34 + 6 * k
            bild.rechteck(x - 1, 3, 3, 3, (150, 156, 200))
            bild.setze(x - 2, 2, (255, 120, 160))
            bild.setze(x + 2, 2, (255, 120, 160))
            bild.setze(x - 1, 4, (30, 20, 60))
            bild.setze(x + 1, 4, (30, 20, 60))
    # das Blatt: erst groß, dann zweimal gefaltet
    if BLATT <= f < ZIEHT:
        breit, hoch = 16, 9
        if f >= FALTET:
            breit = 9
        if f >= FALTET + 9:
            breit = 5
        if f >= SCHNEIDET - 4:
            hoch = 7
        y = 13 - hoch + 1 - (3 * (1 - weich(f, BLATT, BLATT + 8)))
        x0 = 43 - breit
        bild.rechteck(x0, round(y), breit, hoch, PAPIER)
        if breit < 16:
            bild.rechteck(x0, round(y), 1, hoch, KNICK)
        if f >= SCHNEIDET:                              # Schnipsel fliegen
            k = (f - SCHNEIDET) // 8                    # nach und nach fehlen Ecken
            for n, (dx, dy) in enumerate(((0, 0), (4, 0), (0, 6), (4, 6))):
                if k > n:
                    bild.setze(x0 + dx, round(y) + dy, WAND)
            schere(bild, 45 - ((f // 4) % 2), 9 - (f // 8) % 3, (f // 4) % 2)
            for n in range(3):
                u = (f + 5 * n) % 14
                bild.setze(41 - u * 0.6 - n, 8 - 3 + 0.12 * u * u - 0.5 * u + n, PAPIER)
    # die Papiermäuse
    if f >= ZIEHT:
        p = weich(f, ZIEHT, LEBT - 6)
        m = weich(f, MITTE, TANZ)
        for k, x1 in enumerate(PLATZ):
            x = 41 + (x1 - 41) * p + (7 * m if k > 1 else 0)
            tanz = f >= TANZ
            hoch = huepft(f + 4 * k, 2, 9) if tanz else (1 if LEBT + 4 <= f < LEBT + 10 and k % 2 else 0)
            x += (2 if (f // 18) % 2 else -2) * (1 if tanz else 0)
            links_an = k > 0 and not (k == 2 and f >= MITTE)
            if links_an:                                # Hand in Hand
                bild.rechteck(round(x) - 4, 12 - hoch, 2, 1, PAPIER)
            wach = f >= LEBT
            fb = dict(FARBEN)
            mausvorn(bild, x, 13 - hoch, f, versatz=5 * k, froh=tanz, farben={**fb, "a": (255, 190, 215) if wach else (232, 238, 255)}, zu_=not wach)
            if wach and not tanz and f < LEBT + 8:
                funkeln(bild, f, round(x), 8, (255, 240, 150), 4)
    # die Maus
    if f < ZIEHT:
        mausvorn(bild, 54 - 3 * weich(f, BLATT, FALTET), 13, f, zu_=allein and 10 < f % 24 < 16)
        if allein:                                      # eine Träne
            u = f % 18
            if 6 <= u < 14:
                bild.setze(52, 11 + (u - 6) // 4, (150, 220, 255))
    elif f < MITTE:                                     # sie zieht das Papier auseinander
        x = 47 + 5 * weich(f, ZIEHT, LEBT - 6)
        mausvorn(bild, x, 13, f, froh=f >= LEBT)
        bild.rechteck(round(x) - 4, 12, 2, 1, PAPIER)
    elif f < TANZ:                                      # und hüpft in die Lücke
        x, y = bogen(weich(f, MITTE, TANZ - 2), 52, 13, 38, 13, 7)
        mausvorn(bild, x, y, f, froh=True)
    else:
        x = 38 + (2 if (f // 18) % 2 else -2)
        h = huepft(f + 8, 2, 9)
        bild.rechteck(x - 4, 12 - h, 2, 1, PAPIER)
        bild.rechteck(x + 3, 12 - h, 2, 1, PAPIER)
        mausvorn(bild, x, 13 - h, f, froh=True)
        herzen(bild, f, TANZ, ((31, 4), (46, 4)))
        for k, (nx, c) in enumerate(((20, (150, 230, 255)), (56, (255, 235, 120)))):
            if (f // 16 + k) % 2:
                note(bild, nx, 2 + (f // 6) % 2, c)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
