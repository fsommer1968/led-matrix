"""Die Maus fährt bei Nacht mit den Skiern über zwei spitze verschneite Berge, da zuckt erst der eine und dann der andere, dazwischen gehen zwei große gelbe Lichter an. Die Berge sind die Ohren einer riesigen Katze, die schnurrt und die Maus über ihre Nase wie über eine Schanze springen lässt."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _form import mal
from _pfad import pfad
from _raffen import gerafft

NAME = "ohrenberge"
TITEL = "Die zwei spitzen Berge"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCH_D = (14, 20, 84), (230, 238, 255), (146, 164, 224)
FELL, ROSA, AUGE = (108, 112, 178), (255, 150, 180), (255, 220, 60)
MAUS = [".aa.", "bbkb", ".rr.", "ssss"]
MF = {"a": (255, 120, 160), "b": (206, 209, 234), "k": (16, 12, 30), "r": (240, 50, 70), "s": (255, 190, 60)}
LX, RX = 18, 46                                         # Spitzen der beiden Berge
ZUCKT1, ZUCKT2, LICHT, HOCH, SCHNURRT, FAEHRT, ABSPRUNG, LANDET, ENDE = 64, 80, 96, 122, 150, 168, 182, 200, 254
TIEFE = 6                                               # so weit steckt der Kopf im Schnee


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        for x, y in ((4, 2), (31, 1), (59, 3)):
            b.setze(x, y, (200, 205, 245))
    kopf(leer, 0, TIEFE, 0, 0)
    boden(leer)


def boden(b):
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCH_D)


def baeumchen(b):
    """Winzige Tannen und ein Häuschen: daneben wirken die Berge groß."""
    for x in (3, 7, 60):
        b.setze(x, 11, (0, 130, 60))
        b.rechteck(x - 1, 12, 3, 1, (0, 130, 60))
        b.setze(x, 13, (120, 70, 40))
    b.rechteck(54, 12, 4, 2, (180, 90, 60))
    b.rechteck(53, 11, 6, 1, SCHNEE)
    b.setze(55, 12, (255, 220, 90))


def kopf(b, f, dy, links, rechts, augen=0, froh=False):
    """Riesiger Katzenkopf; dy Zeilen tief im Schnee; links/rechts = so weit ist das Ohr gerade verrutscht."""
    for cx, dx in ((LX, links), (RX, rechts)):          # die Ohren
        for k in range(9):
            y = k + dy
            halb = k * 0.9
            for x in range(round(cx - halb), round(cx + halb) + 1):
                innen = abs(x - cx) < halb - 2 and 3 < k < 6
                c = SCHNEE if k < 3 and dy > 2 or k == 3 and dy > 2 and x % 2 else ROSA if innen and dy < 4 else FELL
                b.setze(x + dx * (1 if k < 5 else 0), y, c)
    if dy < TIEFE:
        for k in range(9):                              # der Schädel dazwischen
            y = k + 6 + dy
            halb = (17, 20, 21, 22, 22, 22, 21, 20, 18)[k]
            b.rechteck(32 - halb, y, 2 * halb, 1, FELL)
        if augen:
            for cx in (22, 42):
                if froh and augen < 1 or froh:
                    for k in range(5):                  # zufrieden zugekniffen
                        b.setze(cx - 2 + k, 9 + dy + (0 if k in (1, 2, 3) else 1), (40, 30, 80))
                else:
                    h = max(1, round(4 * augen))
                    b.rechteck(cx - 3, 8 + dy + (4 - h) // 2, 7, h, AUGE)
                    b.setze(cx - 3, 8 + dy, FELL)
                    b.setze(cx + 3, 8 + dy, FELL)
                    b.rechteck(cx, 8 + dy + (4 - h) // 2, 1, h, (20, 14, 40))
        b.rechteck(30, 11 + dy, 4, 1, ROSA)             # Nase, Maul, Schnurrhaare
        b.rechteck(31, 12 + dy, 2, 1, ROSA)
        for s in (-1, 1):
            b.setze(31.5 + s * 2.5, 13 + dy, (40, 30, 80))
            for k in range(6):
                b.setze(31.5 + s * (12.5 + k), 12 + dy + (1 if k > 3 else 0), (235, 235, 255))


BERG = [(0, -4, 14), (10, 11, 14), (27, LX, 6), (35, 25, 14), (39, 39, 14), (54, RX, 6)]


def extra(bild, f, leer):
    tief = round(TIEFE - 3 * weich(f, LICHT - 8, LICHT + 6) - 3 * weich(f, HOCH, HOCH + 18))
    zuckt1 = -2 if ZUCKT1 <= f < ZUCKT1 + 3 or ZUCKT1 + 6 <= f < ZUCKT1 + 9 else 0
    zuckt2 = 2 if ZUCKT2 <= f < ZUCKT2 + 3 or ZUCKT2 + 6 <= f < ZUCKT2 + 9 else 0
    if f > SCHNURRT and f % 40 < 3:
        zuckt1 = -1
    augen = weich(f, LICHT, LICHT + 8)
    if LICHT + 16 <= f < LICHT + 20:
        augen = 0.25
    froh = SCHNURRT <= f and not ABSPRUNG - 6 <= f < LANDET + 8
    schnurrt = (f // 3) % 2 if froh else 0
    kopf(bild, f, tief, zuckt1, zuckt2, augen, froh)
    if froh:                                            # es brummt um sie herum
        for s in (-1, 1):
            for k in range(3):
                bild.setze(31.5 + s * (25.5 + schnurrt), 9 + 2 * k, (255, 170, 200))
    boden(bild)
    if tief > 3:
        baeumchen(bild)
    if LICHT - 6 <= f < HOCH + 20:                      # der Schnee rutscht herunter
        for k in range(8):
            y = 7 + (f - LICHT + 6 + 5 * k) % 9
            if y < 14 and tief < TIEFE:
                bild.rechteck(12 + 5 * k, y, 2, 1, SCHNEE)
    # die Maus
    if f < 54:
        x, y = pfad(f, BERG)
        y = min(13, y - 1)
    elif f < FAEHRT:                                    # hält sich an der Spitze fest
        x, y = RX + zuckt2, max(3, tief - 1)
        if ZUCKT2 <= f < ZUCKT2 + 10:
            y -= 1
    elif f < ABSPRUNG:                                  # über die Stirn hinunter zur Nase
        p = (f - FAEHRT) / (ABSPRUNG - FAEHRT)
        x, y = RX - 13 * p, 3 + 7 * p ** 0.8
    elif f < LANDET:                                    # und im hohen Bogen davon
        p = (f - ABSPRUNG) / (LANDET - ABSPRUNG)
        x, y = 33 - 26 * p, 10 + 3 * p - 7 * math.sin(math.pi * p)
    else:
        x, y = 7 - 1 * weich(f, LANDET, LANDET + 6), 13 - huepft(f, 2, 8)
    mal(bild, x, max(3, round(y)), MAUS, MF, links=FAEHRT <= f < LANDET + 8)
    if ZUCKT1 + 4 <= f < ZUCKT1 + 16 or LICHT + 4 <= f < HOCH:
        ausruf(bild, 53, 0)
    if f >= LANDET + 10:
        herz(bild, 4, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
