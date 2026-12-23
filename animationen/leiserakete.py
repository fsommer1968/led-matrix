"""Der Bär schläft tief im Schnee, und die Rakete will ihn nicht wecken, auf Zehenspitzen schleicht sie davon und legt den Finger an die Lippen, weit weg steigt sie ganz leise auf und öffnet sich ohne einen Knall wie eine Blume. Da schnarcht der Bär so laut, dass es sie vor Schreck in lauter Sterne zerreißt."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, scheibe, weich
from _form import mal, oval
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen
from _truhe import Ausschnitt
from _zutaten import zett

NAME = "leiserakete"
TITEL = "Die Rakete auf Zehenspitzen"
MODELL = "Opus 5.6"

NACHT = (26, 40, 134)
RAK = ["...r...", "..rrr..", ".rrrrr.", ".wwwww.", ".wkwkw.", ".wwwww.", ".wwoww.", ".wwwww.", "rrrrrrr"]
RF = {"r": (240, 50, 70), "w": (255, 255, 255), "k": (24, 14, 44), "o": (255, 130, 150)}
BEIN = (255, 200, 70)
FELL, FELL_H, NASE = (196, 120, 62), (240, 190, 130), (40, 22, 40)
BLUETE = ((255, 120, 170), (255, 170, 205), (255, 230, 120))
LOS, PAUSE1, WEITER, PAUSE2, WEITER2, DA, HEBT, OBEN, OFFEN, SCHNARCHT, PLATZT, ENDE = 18, 46, 66, 88, 104, 126, 134, 164, 176, 198, 206, 254
RX = 52                                                 # von hier steigt sie auf


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    strahlen(bild, f, PLATZT, RX - 2, 6, ((255, 250, 210), BLUETE[0]), 6, NACHT, 18)


def baer(b, f, laut=0.0, horcht=False):
    """Der Bär schläft auf der Seite, Kopf links; laut = wie weit das Maul offen steht."""
    atem = 0.6 * math.sin(f * 0.13)
    oval(b, 13, 10.2 - atem * 0.4, 8.5, 3.6 + atem * 0.5, FELL)
    b.rechteck(8, 13, 13, 1, FELL)
    oval(b, 6, 9.5, 4.2, 3.9, FELL)                     # Kopf
    for ox in (3, 8):
        b.rechteck(ox, 5 - (1 if horcht else 0), 2, 2, FELL)
    b.rechteck(3, 10, 5, 3, FELL_H)
    b.rechteck(5, 10, 2, 1, NASE)
    for ax in (3, 8):                                   # geschlossene Augen
        b.rechteck(ax, 8, 2, 1, NASE)
    if laut > 0:
        h = round(3 * laut)
        b.rechteck(4, 11, 4, h, (150, 30, 60))
        if h > 1:
            b.rechteck(5, 10 + h, 2, 1, (255, 120, 150))
    b.rechteck(17, 12, 6, 2, FELL)                      # die Tatzen
    b.setze(22, 12, FELL_H)
    b.setze(22, 13, FELL_H)


def rakete(b, x, y, f, schritt=0, pst=False, blick=0, beine=True, augen=True):
    """Rakete mit Gesicht; y = unterste Zeile der Füße."""
    z = list(RAK)
    if blick < 0:
        z[4] = ".kwkww."
    if zu(f, 44, 14) or not augen:
        z[4] = ".wwwww."
    kopf = y - 2 if beine else y
    mal(b, x, kopf, z, RF)
    x = round(x)
    if beine:                                           # lange Beine, sie geht auf den Zehen
        a, c = ((-2, 1), (-1, 2), (-2, 2), (-1, 1))[schritt % 4]
        b.rechteck(x + a - 0, y - 1, 1, 2, BEIN)
        b.rechteck(x + c - 0, y - 1, 1, 2, BEIN)
    if pst:                                             # Finger vor den Mund
        b.rechteck(x - 5, kopf - 2, 4, 1, BEIN)
        b.rechteck(x - 1, kopf - 4, 1, 2, BEIN)


def blume(b, x, y, u):
    """Die Rakete öffnet sich lautlos: sechs Blütenblätter wachsen."""
    r = 4.2 * min(1, u)
    for k in range(6):
        w = k * math.pi / 3 + math.pi / 6
        scheibe(b, x + r * math.cos(w), y + r * 0.8 * math.sin(w), 1.7 * min(1, u), BLUETE[k % 2])
    scheibe(b, x, y, 1.6, BLUETE[2])


def extra(bild, f, leer):
    laut = 0
    if f >= SCHNARCHT:
        laut = weich(f, SCHNARCHT, SCHNARCHT + 6) if f < PLATZT + 20 else 1 - weich(f, PLATZT + 20, PLATZT + 28)
    horcht = PAUSE1 <= f < PAUSE1 + 14 or PAUSE2 <= f < PAUSE2 + 10
    ueber = Ausschnitt(bild, 0, 0, 63, 13)
    baer(ueber, f, laut, horcht)
    if f < SCHNARCHT - 6 and not horcht or f > PLATZT + 34:
        zett(bild, f, 12, 2)
    # die Rakete
    if f < HEBT:
        x = 29 + 9 * weich(f, LOS, PAUSE1) + 7 * weich(f, WEITER, PAUSE2) + (RX - 45) * weich(f, WEITER2, DA)
        geht = LOS <= f < PAUSE1 or WEITER <= f < PAUSE2 or WEITER2 <= f < DA
        pst = PAUSE1 + 2 <= f < WEITER - 2 or f < LOS and f > 4 or PAUSE2 + 2 <= f < WEITER2 - 2
        hoch = 1 if geht and (f // 5) % 2 else 0
        rakete(bild, x, 13 - hoch, f, schritt=f // 5 if geht else 0, pst=pst, blick=-1 if pst else 0)
        if horcht:
            ausruf(bild, 23, 2)
    elif f < OBEN:                                      # ganz leise hinauf
        p = weich(f, HEBT, OBEN)
        y = 11 - 3 * p
        rakete(bild, RX, y, f, beine=False)
        for k in range(3):
            u = (f + 5 * k) % 15
            bild.setze(RX - 1 + (k + f // 5) % 3, round(y) + 1 + u // 4, (255, 220, 140))
    elif f < OFFEN:
        rakete(bild, RX + (f // 2) % 2, 8, f, beine=False, augen=False)
    elif f < PLATZT:
        y = 6 + (0.5 * math.sin(f * 0.2))
        u = 0.4 + (f - OFFEN) / 20
        blume(bild, RX, round(y), u)
        if f >= OFFEN + 8:                              # sie lächelt
            bild.setze(RX - 1, round(y) - 1, (60, 30, 50))
            bild.setze(RX + 1, round(y) - 1, (60, 30, 50))
            if f >= SCHNARCHT:
                bild.setze(RX, round(y) + 1, (60, 30, 50))
    # der gewaltige Schnarcher
    if SCHNARCHT + 2 <= f < PLATZT + 22:
        u = f - SCHNARCHT - 2
        for k in range(4):
            r = u * 2.2 - 9 * k
            if 15 < r < 52:
                for g in range(-3, 4):
                    w = g * 0.13
                    ueber.setze(9 + r * math.cos(w), 9 + r * math.sin(w) * 0.8 - r * 0.05, (190, 210, 255))
    if f >= PLATZT:
        u = f - PLATZT
        for k in range(14):                             # lauter Sterne fliegen auseinander und bleiben am Himmel
            w = k * 2.4
            weit = 4 + 15 * ((k * 5) % 14) / 14
            q = min(1, u / 12)
            q = q * (2 - q)
            x = RX - 6 * q + weit * 1.35 * q * math.cos(w)
            y = 6 + min(5, weit * 0.45) * q * math.sin(w)
            if x < 24 or x > 63:
                continue
            c = (BLUETE[2], (255, 255, 255), BLUETE[0])[k % 3]
            gross = u < 10 or (f // 5 + k) % 4 == 0
            bild.setze(x, y, c)
            if gross:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, c)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
