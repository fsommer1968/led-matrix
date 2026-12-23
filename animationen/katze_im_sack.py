"""Auf dem Markt steht ein zugebundener Sack, der wackelt so lustig, dass die Maus ihn für ein Goldstück kauft und nach Hause zieht. Unter dem Christbaum macht sie ihn auf, da schaut der Kater heraus, und sie springt vor Schreck auf ihr Päckchen, doch er zieht nur einen Käse mit Schleife aus dem Sack und hält ihn ihr hin."""
from basis import Bild
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _figurinen import bogen, paket
from _form import mal
from _gestalten import maus
from _kabinett import wenig_farben, wisch
from _kramladen import goldstueck
from _manege import herzen
from _raffen import gerafft
from _requisiten import kaese, katerkopf
from _sammelsurium import baerchen
from _schwenk import flaeche
from _stell import zimmer
from _zutaten import lichterbaum

NAME = "katze_im_sack"
TITEL = "Die Katze im Sack"
MODELL = "Opus 5.6"

WAND = (56, 70, 160)
SACK = ["s.s..s.s", ".ssssss.", "..rrrr..", ".ssssss.", "ssssssss", "sSssssss", "sSsssSss", "sssssSss", ".ssssss."]
OFFEN = ["SsssssssS", "sssssssss", "sSsssssss", "sSssssSss", "ssssssSss", "sssssssss", ".sssssss."]
SF = {"s": (226, 184, 120), "S": (176, 126, 74), "r": (240, 40, 70)}
MUENZE, ZIEHT, HEIM, AUF, SCHRECK, HOLT, GIBT, DA, ENDE = 46, 66, 98, 126, 140, 164, 178, 206, 254


def markt(b, f):
    draussen(b, b, (96, 160, 244))
    # die Bude
    b.rechteck(3, 4, 1, 10, (150, 90, 50))
    b.rechteck(24, 4, 1, 10, (150, 90, 50))
    baerchen(b, 13, 10, f, froh=f > MUENZE + 12)
    b.rechteck(3, 9, 22, 5, (196, 108, 56))
    b.rechteck(3, 9, 22, 1, (240, 170, 96))
    for k in range(24):
        b.rechteck(2 + k, 1, 1, 3, (240, 50, 70) if (k // 3) % 2 else (255, 255, 255))
    b.rechteck(2, 0, 24, 1, (255, 255, 255))
    # Sack und Maus
    p = weich(f, ZIEHT, HEIM)
    ruckelt = (f // 2) % 2 if (f // 14) % 2 and f < ZIEHT else 0
    sx = 34 + 32 * p
    mal(b, sx + ruckelt, 13, SACK, SF)
    if f < MUENZE + 14:
        mx, geht = 66 - 21 * weich(f, 6, 36), 6 < f < 36
    else:
        mx, geht = 45 + 32 * p, True
    if f >= ZIEHT - 6:
        b.linie(round(sx) + 3, 7, round(mx) - 2, 10, (240, 40, 70))
    maus(b, mx, 13 - (huepft(f, 1, 4) if geht and f > ZIEHT else 0), f, links=f < ZIEHT - 6)
    u = f - MUENZE
    if u < 0 and f > 30:
        goldstueck(b, 40, 10)
    elif 0 <= u < 14:
        goldstueck(b, *bogen(u / 13, 40, 10, 20, 7, 6))
    elif u >= 14:
        goldstueck(b, 20, 7)


def stube(b, f):
    zimmer(b, b, WAND)
    lichterbaum(b, 53, 1, 12, f)
    paket(b, 7, 13, 9, 4, (60, 170, 240), (255, 225, 90))
    if f < AUF:
        dx = (f // 2) % 2 if (f // 10) % 2 else 0
        mal(b, 33 + dx, 13, SACK, SF)
    else:
        # der Kater kommt hoch, taucht kurz ab und bringt den Käse mit
        hoch = 13 - 7 * weich(f, AUF + 4, SCHRECK) + 7 * weich(f, HOLT, HOLT + 7) - 7 * weich(f, HOLT + 7, GIBT)
        katerkopf(b, 33.5, hoch, blick=-1 if f > SCHRECK + 6 else 0, zu_=f % 40 < 3 or f > DA and (f // 12) % 2 == 0)
        mal(b, 33.5, 13, OFFEN, SF)
        if f >= HOLT + 9:
            q = weich(f, HOLT + 9, GIBT + 6)
            kx, ky = 33 - 9 * q, 13 - 4 * q
            if q > 0.3:
                b.rechteck(round(kx) + 2, round(ky) - 1, 33 - 4 - round(kx) - 1, 2, (255, 140, 40))
                kaese(b, kx, ky)
                b.rechteck(round(kx) - 1, round(ky) - 4, 1, 5, (240, 40, 90))
                b.setze(round(kx) - 2, round(ky) - 5, (240, 40, 90))
                b.setze(round(kx), round(ky) - 5, (240, 40, 90))
    # die Maus
    if f < SCHRECK:
        mx, my = 24 + (1 if AUF - 10 < f < AUF and (f // 2) % 2 else 0), 13
        links = False
    elif f < DA - 14:
        mx, my = bogen((f - SCHRECK) / 10, 24, 13, 7, 8, 1)
        links = f < SCHRECK + 10
        mx += (f // 2) % 2 if SCHRECK + 10 < f < HOLT else 0
    else:
        mx, my = bogen((f - DA + 14) / 12, 7, 8, 16, 13, 1)
        my -= huepft(f, 1, 7) if f > DA else 0
        links = False
    maus(b, mx, my, f, links=links, zu_=f > DA and (f // 10) % 2 == 0)
    if SCHRECK + 10 <= f < HOLT:
        ausruf(b, 14, 2, (255, 225, 90))
    if f >= DA + 4:
        herzen(b, f, DA + 4, ((15, 4),))


def extra(bild, f, leer):
    flaeche(leer, (24, 30, 90))
    if f < HEIM + 4:
        markt(bild, f)
    if f >= HEIM - 8:
        neu = Bild((0, 0, 0))
        stube(neu, f)
        wisch(bild, neu, weich(f, HEIM - 8, HEIM + 4))


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208), schritt=32)
