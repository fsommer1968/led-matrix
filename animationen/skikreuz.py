"""Die Piratenmaus sucht mit ihrer Schatzkarte das große rote Kreuz und findet es mitten im Schnee, sie gräbt und gräbt, dass der Schnee fliegt, da zappelt das Kreuz. Und heraus plumpst der Bär, der kopfüber stecken geblieben war, denn das Kreuz waren seine Skier, und nun fahren beide zusammen weiter."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, ausruf, herz
from _buehne import huepft, weich
from _form import mal, strich
from _raffen import gerafft
from _stell import zu
from _werkbank import gedreht

NAME = "skikreuz"
TITEL = "Das Kreuz auf der Schatzkarte"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (64, 128, 214), (238, 243, 255), (140, 160, 216)
MAUS = [".kkkkk..", "kkkwkkk.", ".abbbba.", ".bbkbkk.", ".bbbbbn.", ".rwrwr..", "abbbbb..", ".b..b..."]
MF = {"k": (24, 20, 44), "w": (255, 255, 255), "a": (255, 120, 160), "b": (196, 200, 226), "n": (255, 90, 130), "r": (235, 50, 60)}
ROT = (240, 30, 50)
KX = 46                                                 # hier steckt das Kreuz im Schnee
GEHT, DA, VERGLEICHT, GRAEBT, ZAPPELT, RAUS, STEHT, STEIGT, FAEHRT, ENDE = 14, 62, 66, 88, 130, 148, 168, 188, 198, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 2, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        for k, x in enumerate((57, 5)):                 # zwei ferne Tannen
            for q in range(4):
                b.rechteck(x - q, 9 + q - k, 2 * q + 1, 1, (40, 130, 110))
            b.rechteck(x - 3, 13 - k, 7, 1, SCHNEE)


def karte(b, x, y, auf=1.0):
    """Schatzkarte mit rotem Kreuz und gestricheltem Weg, 13 breit und 7 hoch."""
    x, y, br = round(x), round(y), max(2, round(13 * auf))
    b.rechteck(x - br // 2, y - 6, br, 7, (250, 220, 150))
    b.rechteck(x - br // 2, y - 6, 1, 7, (206, 150, 80))
    b.rechteck(x - br // 2 + br - 1, y - 6, 1, 7, (206, 150, 80))
    if auf > 0.9:
        for k in range(3):
            b.setze(x + 2 + k, y - 4 + k, ROT)
            b.setze(x + 4 - k, y - 4 + k, ROT)
        for dx, dy in ((-4, -1), (-3, -2), (-1, -2), (0, -3)):
            b.setze(x + dx, y + dy, (130, 80, 50))


def kreuz(b, x, y, f, zappelt):
    w = 1 if zappelt and (f // 2) % 2 else 0
    for s in (-1, 1):
        x0, x1 = x - 4 * s, x + 4 * s + (w if s > 0 else -w)
        strich(b, [(x0, y), (x1, y - 8)], ROT, 1)
        strich(b, [(x0 + 1, y), (x1 + 1, y - 8)], ROT, 1)
        b.setze(x1 + (1 if s > 0 else 0), y - 9, (255, 130, 120))


def piratenmaus(b, x, y, f, links=False, geht=False, froh=False):
    z = list(MAUS)
    if zu(f, 46, 12) or froh and (f // 9) % 2:
        z[3] = ".bbbbkk."
    if geht and (f // 4) % 2:
        z[-1] = "..bb...."
    mal(b, x, y, z, MF, links)


def baer(b, x, y, f, froh=False):
    """Bär auf roten Skiern, 10 breit und 12 hoch."""
    z = list(BAER)
    if froh and (f // 9) % 2 or zu(f, 50, 16):
        z[2] = "bbnbbbbnbb"
    if froh:
        z[5] = ".bbbkkbbb."
    mal(b, x, y - 1, z, BAERF)


def extra(bild, f, leer):
    # das Kreuz und die Grube
    tief = weich(f, GRAEBT, ZAPPELT)
    if f < RAUS:
        kreuz(bild, KX, 12, f, f >= ZAPPELT)
        haufen = round(4 * tief)
        for k in range(haufen):                         # der ausgegrabene Schnee links daneben
            bild.rechteck(20 + k, 12 - k, 12 - 2 * k, 1, SCHNEE)
        if tief > 0.3:                                  # die Grube
            n = round(9 * tief)
            bild.rechteck(KX - 5, 13, n + 2, 1, (150, 170, 225))
    elif f < RAUS + 60:
        for k in range(4):
            bild.rechteck(20 + k, 12 - k, 12 - 2 * k, 1, SCHNEE)
    # die Maus mit der Karte
    if f < GRAEBT:
        x = 10 + 24 * weich(f, GEHT, DA)
        geht = GEHT < f < DA
        if f < VERGLEICHT + 14:
            auf = 1 if f < VERGLEICHT + 8 else 1 - (f - VERGLEICHT - 8) / 6
            piratenmaus(bild, x, 13, f, geht=geht)
            karte(bild, x - 1 if f >= GEHT + 6 else x, 5 + (1 if geht and (f // 4) % 2 else 0), auf)
        else:
            piratenmaus(bild, x, 13 - huepft(f, 2, 7), f)
        if f >= DA:
            ausruf(bild, 45 if f < VERGLEICHT + 14 else 39, 0)
    elif f < RAUS:
        # sie gräbt mit dem Spaten
        hub = (f // 4) % 2 if f < ZAPPELT else 0
        x = 36
        piratenmaus(bild, x, 13, f)
        if f < ZAPPELT:
            strich(bild, [(x + 3, 6 + hub), (x + 5, 12 + hub)], (190, 130, 80), 1)
            bild.rechteck(x + 4, 11 + hub, 3, 2, (150, 170, 220))
            for k in range(5):
                u = ((f * 1.2 + 4 * k) % 20) / 20
                bild.rechteck(round(41 - (13 + k) * u), round(11 - 26 * u * (1 - u) - k * 0.3), 2, 1, SCHNEE)
        else:
            ausruf(bild, 33, 0)
    # plopp – der Bär kommt mit den Beinen voran heraus und dreht sich in der Luft
    if RAUS <= f < STEHT:
        p = (f - RAUS) / (STEHT - RAUS)
        w = math.pi * (1 - min(1, p * 1.3))
        x, y = KX + 4 * p, 9 - 6 * p * (1 - p)
        gedreht(bild, x, y - 1, BAER, BAERF, w)
        c, q = math.cos(w), math.sin(w)
        for k in range(-6, 7):                          # die Skier an seinen Füßen
            bild.setze(x + c * k - q * 6, y - 1 + q * k + c * 6, ROT)
        for k in range(8):                              # Schnee stiebt
            u = f - RAUS
            if u < 14:
                bild.setze(KX + (k - 3.5) * (1 + u * 0.18), 12 - u * (1.5 - abs(k - 3.5) * 0.25) + 0.1 * u * u, SCHNEE)
    elif f >= STEHT:
        fahrt = weich(f, FAEHRT, FAEHRT + 46)
        bx = KX + 4 - 14 * fahrt
        hop = huepft(f, 1, 8) if f < FAEHRT - 12 else 0
        zwei = f >= FAEHRT - 2
        y = 13 - hop
        bild.rechteck(round(bx) - (15 if zwei else 7), y, 24 if zwei else 15, 1, ROT)
        bild.setze(round(bx) - (16 if zwei else 8), y - 1, ROT)
        baer(bild, bx, y, f, froh=True)
        if f < FAEHRT - 2:
            p = weich(f, STEIGT, FAEHRT - 2)
            x = 36 + 4 * p
            piratenmaus(bild, x, 13 - (huepft(f + 4, 1, 8) if p == 0 else round(3 * p * (1 - p) * 4 * 0.4)), f, froh=True)
        else:
            piratenmaus(bild, bx - 10, y - 1, f, links=True, froh=True)
            for k in range(4):                          # Schneefahne hinter den Skiern
                if fahrt < 1 and (f + k) % 3:
                    bild.setze(bx + 10 + 2 * k, 12 - (f + k) % 3, (255, 255, 255))
        if f > STEHT + 6:
            herz(bild, round(bx) - (12 if zwei else 8), 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
