"""Der Kater sitzt ganz oben auf der Tanne und traut sich nicht herunter, da kommt die Maus mit dem Feuerwehrauto, fährt die Leiter aus und klettert hinauf. Doch der Kater spaziert über die Leiter hinunter, setzt sich ans Steuer und fährt davon, und nun sitzt die Maus ganz oben, da gehen die Lichter an, und sie ist die Baumspitze."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, weich
from _figurinen import bogen, zittern
from _form import mal
from _raffen import gerafft
from _stell import zu
from _truhe import baumlicht

NAME = "feuerwehrkater"
TITEL = "Feuerwehreinsatz für den Kater"
MODELL = "Opus 5.6"

HIMMEL = (30, 44, 124)
KATER = ["o...o..", "ooooo..", "kokoo..", "owoooo.", ".oooooo", ".ooooo.", ".o.o.o."]
KF = {"o": (255, 140, 40), "k": (24, 14, 36), "w": (255, 245, 230)}
MAUS = ["..rrr..", ".rrrrr.", "abkbkba", "abbabba", ".bbbbb.", "..b.b.."]
MF = {"r": (240, 40, 50), "a": (255, 120, 160), "b": (196, 200, 226), "k": (18, 12, 34)}
AUTO = [".............rrrrrr..", "............rrwwwwr..", "rrrrrrrrrrrrrrwwwwrr.", "rrrrrrrrrrrrrrwwwwrrr", "rmmmmmmmmmmmrrrrrrrry", "rrkkkrrrrrrrrkkkrrrrr", "..khk........khk....."]
AF = {"r": (235, 35, 45), "w": (190, 225, 255), "k": (96, 100, 150), "h": (210, 215, 240), "m": (255, 255, 255), "y": (255, 230, 110)}
TX, SPITZE = 11, 6                                      # die Tanne und die Zeile ihrer Spitze
AX = 48                                                 # hier hält das Auto (Mitte)
FUSS = (41, 6)                                          # Fuß der Leiter auf dem Auto
KOPF = (15, 4)
DA, LEITER, RAUF, OBEN, RUNTER, UNTEN, EIN, FAEHRT, WEG, LICHT, ENDE = 34, 44, 66, 96, 100, 132, 142, 152, 186, 196, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((3, 1), (26, 2), (45, 1), (60, 3)):
            b.setze(x, y, (190, 205, 250))


def auf_leiter(p):
    """Ort auf der Leiter, p = 0 unten bis 1 oben."""
    return FUSS[0] + (KOPF[0] - FUSS[0]) * p, FUSS[1] + (KOPF[1] - FUSS[1]) * p


def auto(b, x, f, sirene, wer=None, links=True, froh=False):
    """Feuerwehrauto, 21 breit und 7 hoch; das Führerhaus ist vorn (links)."""
    x = round(x)
    mal(b, x, 13, AUTO, AF, links=links)
    s = -1 if links else 1
    b.rechteck(x + 6 * s - (1 if links else 0), 6, 2, 1, (90, 200, 255) if sirene and (f // 4) % 2 else (40, 90, 200))
    if wer:                                             # Kopf im Fenster
        c = (255, 140, 40) if wer == "kater" else (196, 200, 226)
        fx = x - 7 if links else x + 3
        b.rechteck(fx, 8, 4, 3, c)
        for dx in (0, 3):
            b.setze(fx + dx, 7, c if wer == "kater" else (240, 40, 50))
        if wer == "maus":
            b.rechteck(fx, 8, 4, 1, (240, 40, 50))
        if not (froh and (f // 9) % 2):
            b.setze(fx + 1, 9, (18, 12, 34))
            b.setze(fx + 3 if not links else fx + 2 + 1, 9, (18, 12, 34))


def extra(bild, f, leer):
    an = f >= LICHT
    baumlicht(bild, TX, SPITZE, 12, f, an=an, voll=f > LICHT + 10)
    # das Auto
    if f < DA:
        ax = 78 - (78 - AX) * weich(f, 4, DA)
    elif f < FAEHRT:
        ax = AX
    else:
        ax = AX + 34 * weich(f, FAEHRT, WEG)
    if f < WEG:
        wer = "maus" if f < LEITER + 12 else "kater" if f >= EIN else None
        auto(bild, ax + (zittern(f) if EIN + 4 < f < FAEHRT else 0), f, f < LEITER or f >= FAEHRT - 6, wer, links=f < FAEHRT)
    elif f > LICHT + 6:                                 # er kommt zurück und staunt
        auto(bild, 80 - 32 * weich(f, LICHT + 6, LICHT + 30), f, False, "kater", froh=True)
        if f > LICHT + 32:
            herz(bild, 41, 1 + (f // 10) % 2)
    # die Leiter
    p = weich(f, LEITER, RAUF - 2) if f < EIN - 6 else 1 - weich(f, EIN - 6, EIN + 6)
    if p > 0.05:
        n = round(27 * p)
        for k in range(n):
            x, y = auf_leiter(k / 26)
            y = round(y)
            bild.setze(x, y + 1, (255, 250, 220))
            bild.setze(x, y + 3, (200, 205, 235))
            if k % 3 == 0:
                bild.setze(x, y + 2, (255, 250, 220))
    else:
        lx = ax if f < WEG else 80 - 32 * weich(f, LICHT + 6, LICHT + 30) if f > LICHT + 6 else 90
        for k in range(12):
            bild.setze(round(lx) - (3 if f < FAEHRT or f >= WEG else 9) + k, 6, (255, 250, 220) if k % 3 else (170, 180, 220))
    # der Kater: erst oben, dann über die Leiter hinunter
    z = list(KATER)
    if f < RUNTER:
        if zu(f, 50, 24):
            z[2] = "ooooo.."
        ruft = f < DA and (f // 8) % 2
        if ruft:
            z[3] = "okoooo."
        mal(bild, TX + 1 + (zittern(f) if f < DA else 0), SPITZE, z, KF, links=True)
        if ruft:
            for dx, dy in ((7, 1), (8, 0), (7, 3), (9, 3)):
                bild.setze(TX + dx, dy, (255, 235, 130))
    elif f < UNTEN:
        q = (f - RUNTER) / (UNTEN - RUNTER)
        x, y = auf_leiter(1 - q)
        if (f // 4) % 2:
            z[-1] = "..o.o.."
        mal(bild, x + 1, max(6, y), z, KF, links=True)
    elif f < EIN:
        x, y = bogen((f - UNTEN) / (EIN - UNTEN), 42, 6, 41, 10, 1)
        mal(bild, x, y, z[:max(2, round(7 - 5 * (f - UNTEN) / (EIN - UNTEN)))], KF, links=False)
    # die Maus klettert hinauf – der Kater springt über sie hinweg, dann hat sie den Platz
    if LEITER + 12 <= f < OBEN:
        q = weich(f, LEITER + 12, RAUF)
        r = max(0, (f - RAUF) / (OBEN - RAUF))
        x, y = auf_leiter(0.72 * r)
        mal(bild, x, y - (f // 4) % 2 * (r > 0), MAUS, MF, links=True)
    elif OBEN <= f < RUNTER + 8:
        x, y = auf_leiter(0.72)
        mal(bild, x, y, MAUS, MF, links=True)
    if f >= RUNTER + 8:
        z = list(MAUS)
        froh = f > LICHT + 6
        if zu(f, 44, 18) or froh and (f // 10) % 2:
            z[2] = "abbbbba"
        p = weich(f, RUNTER + 8, RUNTER + 20)
        x0, y0 = auf_leiter(0.72)
        if p < 1:
            x, y = bogen(p, x0, y0, TX + 0.5, SPITZE - 1, 0)
        else:
            x, y = TX + 0.5, SPITZE - 1
        mal(bild, x + (zittern(f) if FAEHRT < f < LICHT else 0), y, z, MF)
        if FAEHRT - 4 < f < LICHT:
            ausruf(bild, TX + 7, 0)
        if an:                                          # sie strahlt wie ein Stern
            for k, (dx, dy) in enumerate(((-5, -2), (6, -2), (-5, -5), (6, -5))):
                if (f // 6 + k) % 2:
                    bild.setze(TX + dx, SPITZE + dy, (255, 240, 140))
                    bild.setze(TX + dx + (1 if dx > 0 else -1), SPITZE + dy, (255, 240, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 212)
