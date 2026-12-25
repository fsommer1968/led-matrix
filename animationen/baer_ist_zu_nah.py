"""Maus, Hase und Pinguin stellen sich mit ihren Hütchen für ein Foto auf, und der Bär drückt auf den Knopf und rennt los. Die Kamera zählt 3, 2, 1, und es blitzt. Auf dem Foto sieht man nur sein riesiges Gesicht, denn er war noch zu nah, und alle lachen."""
from szene import szene
from _brotdose import ziffer
from _figurinen import hase
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _knopfdose import sitzbaer
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import hut
from _setzkasten import pingu
from _stoeberkiste import baergesicht

NAME = "baer_ist_zu_nah"
TITEL = "Das Silvesterfoto"
MODELL = "Opus 5.6"

GOLD, WEISS = (255, 214, 60), (255, 255, 255)
GEHAEUSE, GEHAEUSE_D, LINSE, BEIN = (150, 120, 230), (96, 72, 170), (120, 230, 255), (190, 190, 226)
KX = 58
DRUECKT, DREI_, ZWEI_, EINS_, BLITZ, FOTO, WEG, LACHT, ENDE = 20, 34, 58, 82, 106, 114, 206, 214, 292


def kamera(b, blinkt):
    """Kamera auf drei Beinen, schaut nach links."""
    b.rechteck(KX - 3, 4, 7, 5, GEHAEUSE)
    b.rechteck(KX - 1, 3, 3, 1, GEHAEUSE_D)
    b.rechteck(KX - 5, 5, 2, 3, LINSE)
    b.setze(KX - 5, 5, WEISS)
    b.setze(KX + 2, 5, (255, 60, 70) if blinkt else (120, 40, 80))
    for k in range(5):
        b.setze(KX - round(0.7 * k), 9 + k, BEIN)
        b.setze(KX + round(0.7 * k), 9 + k, BEIN)
        b.setze(KX, 9 + k, BEIN)


def gruppe(b, f, froh, dy=0):
    h = (lambda v: huepft(f + v, 1, 9)) if froh else (lambda v: 0)
    maus(b, 6, 13 - h(0), f, schal=(255, 214, 60))
    hut(b, 5, 8 - h(0), "party")
    hase(b, 15, 13 - h(3), f, froh=froh)
    hut(b, 15, 5 - h(3), "party")
    pingu(b, 25, 13 - h(6), f, schal=(255, 80, 110), froh=froh)
    hut(b, 25, 5 - h(6), "party")


def foto(b, f):
    """Das fertige Bild mit weißem Rand: vorn der riesige Bär, dahinter schauen die anderen gerade noch hervor."""
    b.rechteck(0, 0, 64, 16, (90, 160, 236))
    maus(b, 8, 13, 30, schal=(255, 214, 60))
    hut(b, 7, 8, "party")
    pingu(b, 58, 13, 30, links=True, schal=(255, 80, 110))
    hut(b, 58, 5, "party")
    baergesicht(b, 33, 8, augen="weit", mund="o", blick=0)
    b.rechteck(0, 0, 64, 1, WEISS)
    b.rechteck(0, 14, 64, 2, WEISS)
    b.rechteck(0, 0, 2, 16, WEISS)
    b.rechteck(62, 0, 2, 16, WEISS)


def extra(bild, f, leer):
    winternacht(bild, leer, ((10, 1), (50, 1)))
    if FOTO <= f < WEG:
        foto(bild, f)
    else:
        froh = f >= LACHT
        gruppe(bild, f, froh)
        zaehlt = DREI_ <= f < BLITZ
        kamera(bild, zaehlt and (f // 5) % 2)
        # der Bär drückt und rennt los, doch der Weg ist weit
        if f < WEG:
            x = wegpunkt(f, ((EINS_ - 30, 47), (BLITZ, 43)))
            geht = EINS_ - 30 < f < BLITZ
            sitzbaer(bild, x, 13 - ((f // 3) % 2 if geht else 1 if DRUECKT <= f < DRUECKT + 6 else 0), f, blick=1 if f < EINS_ - 30 else -1)
        else:
            sitzbaer(bild, 43, 13 - (huepft(f, 1, 8) if froh else 0), f, augen="froh" if froh else "auf", mund="froh" if froh else "zu", blick=-1)
        if zaehlt:
            z = "3" if f < ZWEI_ else "2" if f < EINS_ else "1"
            ziffer(bild, z, 33, 7, GOLD)
    if BLITZ <= f < FOTO:                               # es blitzt
        p = 1 if f < FOTO - 3 else 0.6
        for y in range(16):
            bild.rechteck(0, y, 64, 1, tuple(round(255 * p + 90 * (1 - p)) for _ in range(3)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 196)
