"""An der Wand hängen drei Bilder, da fährt der kleine Skifahrer aus dem Bild mit dem Schneeberg über den Rahmen hinaus, saust durch das Bild mit dem Meer, dass es spritzt, und landet im dritten auf dem Kopf der feinen Dame. Als die Maus nachschaut, halten alle still, als wäre nichts gewesen."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "bilderski"
TITEL = "Durch drei Bilder"
MODELL = "Opus 5.6"

WAND, GOLD, GOLD_D = (96, 30, 66), (255, 200, 70), (196, 134, 40)
BLAU, SCHNEE, SCHNEE_D = (90, 170, 245), (245, 248, 255), (170, 194, 240)
HIMMEL2, MEER, MEER_H = (170, 225, 255), (30, 110, 220), (120, 190, 255)
SKI = ["..rr..", "..hk..", ".yyyo.", "ssssss"]
SF = {"r": (240, 50, 70), "h": (245, 200, 165), "k": (24, 14, 40), "y": (255, 210, 50), "o": (240, 150, 30), "b": (60, 60, 150), "s": (230, 40, 160)}
RAHMEN = (1, 22, 43)                                    # linke Kanten, jeder 20 breit und 11 hoch
FAEHRT, RAUS1, REIN2, RAUS2, LANDET, WUNDERT, KOMMT, SCHAUT, GEHT, WEG, ENDE = 22, 52, 62, 92, 112, 124, 138, 160, 198, 224, 254


def rahmen(b):
    for x in RAHMEN:
        b.rechteck(x, 0, 20, 1, GOLD)
        b.rechteck(x, 10, 20, 1, GOLD_D)
        b.rechteck(x, 0, 1, 11, GOLD)
        b.rechteck(x + 19, 0, 1, 11, GOLD_D)


def bild1(b, f):
    """Der Schneeberg: oben links der Gipfel, der Hang läuft nach rechts hinunter."""
    x = RAHMEN[0] + 1
    b.rechteck(x, 1, 18, 9, BLAU)
    for k in range(18):
        y = hang(k)
        b.rechteck(x + k, y, 1, 10 - y, SCHNEE)
        if k > 3 and k % 4 == 1:                        # Spuren im Hang
            b.rechteck(x + k, y + 1, 1, 9 - y, SCHNEE_D)
    b.rechteck(x + 14, 2, 2, 2, (255, 240, 130))


def hang(k):
    return 5 if k < 5 else min(9, 5 + (k - 1) // 4)


def bild2(b, f, spritzt=None):
    x = RAHMEN[1] + 1
    b.rechteck(x, 1, 18, 9, HIMMEL2)
    s = 0 if f is None else (f // 12) % 2
    b.rechteck(x, 7, 18, 3, MEER)
    for k in range(0, 18, 6):
        b.rechteck(x + k + 2 * s, 7, 2, 1, MEER_H)
    bx = x + 12
    b.rechteck(bx - 2, 6, 5, 1, (180, 80, 50))          # ein kleines Boot
    b.rechteck(bx, 2, 1, 4, (120, 70, 50))
    b.rechteck(bx + 1, 3, 2, 2, (255, 255, 255))
    b.rechteck(bx + 1, 2, 1, 1, (255, 255, 255))


def bild3(b, f, staunt=False, starr=False, zwinkert=False):
    """Die feine Dame mit hochgestecktem Haar und Perlenkette."""
    x = RAHMEN[2] + 1
    b.rechteck(x, 1, 18, 9, (90, 180, 150))
    z = [".ooooooo.", "ooooooooo", "oohhhhhoo", "ookhhhkoo", "oohhnhhoo", "y.hrrrh.y"]
    if staunt:
        z[2], z[3], z[5] = "oowhhhwoo", "ookhhhkoo", "y.hhkhh.y"
    if zwinkert:
        z[3] = "ookhhhdoo"
    mal(b, x + 9.5, 9, z, {"o": (130, 56, 30), "h": (246, 205, 172), "k": (30, 20, 50), "n": (250, 150, 120), "r": (230, 50, 80), "w": (255, 255, 255), "d": (190, 120, 90), "y": (255, 215, 70)})


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, zeile=15)
    for b, t in ((bild, f), (leer, 0)):
        bild1(b, t)
        bild2(b, t)
        if b is leer:
            bild3(b, 0)
            rahmen(b)
    staunt = LANDET - 6 <= f < WUNDERT + 8
    bild3(bild, f, staunt=staunt, zwinkert=f >= WEG and (f // 7) % 2 or zu(f, 60, 14) and f < LANDET - 8)
    rahmen(bild)


def skifahrer(b, x, y, links=False):
    mal(b, x, y, SKI, SF, links)


def extra(bild, f, leer):
    x1, x2 = RAHMEN[0] + 1, RAHMEN[1] + 1
    kopf = RAHMEN[2] + 10
    if f < FAEHRT:                                      # er steht oben und wackelt mit den Skiern
        x, y = x1 + 3 + ((f // 5) % 2 if f > 10 else 0), 4
    elif f < RAUS1:                                     # den Hang hinunter
        p = ((f - FAEHRT) / (RAUS1 - FAEHRT)) ** 1.6
        x = x1 + 3 + 14 * p
        y = hang(x - x1) - 1
    elif f < REIN2:                                     # hopp, über den Rahmen
        x, y = bogen((f - RAUS1) / (REIN2 - RAUS1), x1 + 17, 8, x2 + 3, 6, 1.5)
    elif f < RAUS2 - 10:                                # quer über das Wasser
        p = (f - REIN2) / (RAUS2 - 10 - REIN2)
        x, y = x2 + 3 + 11 * p, 6 - (f // 4) % 2
    elif f < LANDET:                                    # und in hohem Bogen hinüber
        p = (f - RAUS2 + 10) / (LANDET - RAUS2 + 10)
        x, y = bogen(p, x2 + 14, 6, kopf, 3, 0.2)
    else:
        x, y = kopf, 3
    froh = f >= WEG
    if f >= LANDET:
        x = kopf + ((f // 4) % 2 if f < WUNDERT + 8 or froh else 0)
    skifahrer(bild, x, y)
    if froh and (f // 5) % 2:                           # er winkt
        bild.rechteck(round(x) + 3, 0, 1, 2, SF["y"])
    if REIN2 - 2 <= f < RAUS2 - 4:                      # Wasser spritzt
        for k in range(5):
            u = (f + 4 * k) % 9
            bild.setze(x - 3 - u * 0.7, 6 - (u * (9 - u)) // 6 + k % 2, (255, 255, 255))
    if FAEHRT + 6 <= f < RAUS1:
        for k in range(3):
            bild.setze(x - 4 - (f + 2 * k) % 4, y - k, (255, 255, 255))
    # die Maus schaut nach dem Rechten
    if f >= KOMMT:
        mx = 70 - 24 * weich(f, KOMMT, SCHAUT) if f < GEHT else 46 + 26 * weich(f, GEHT, WEG + 4)
        geht = f < SCHAUT or f >= GEHT
        links = f < GEHT and not SCHAUT + 14 <= f < SCHAUT + 24
        maus(bild, mx, 14 - ((f // 4) % 2 if geht else 0), f, links=links)
        s = -1 if links else 1
        lx = round(mx) + 5 * s
        bild.rechteck(lx - 1, 11, 3, 3, (255, 225, 90))
        bild.rechteck(lx, 12, 1, 1, (255, 255, 240))
        bild.rechteck(lx - 1, 10, 3, 1, (120, 90, 140))
    if f >= WEG + 6:
        herz(bild, 57, 2 + (f // 10) % 2)
    if LANDET <= f < WUNDERT + 6:
        ausruf(bild, 60, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
