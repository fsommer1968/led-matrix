"""Dem kleinen Bären platscht ein Schneeball auf den Kopf. Er schaut die Maus an, die schüttelt den Kopf, da kommt schon der nächste, und er schaut den Hasen an, und der war es auch nicht. Beim dritten Mal schaut er endlich nach oben, die Wolke zieht weg, und dahinter sitzt der Mond und kichert."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import scheibe
from _figurinen import bogen
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import mond
from _setzkasten import nacht
from _spielkiste import haeschen
from _stell import platzer
from _wunderkammer import schaubaer

NAME = "wer_wirft_da"
TITEL = "Wer wirft denn da?"
MODELL = "Opus 5.6"

STERNE = ((5, 3), (17, 1))
MX, BX, HX, OX, OY = 8, 24, 39, 54, 6                   # Maus, Bär, Hase, Mond
TREFFER = (40, 98, 156)                                 # dann platscht der Ball auf den Kopf
FLUG, ZIEHT, WEG, KICHERT, ENDE = 18, 176, 204, 204, 262
WEISS = (255, 255, 255)


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def wolke(b, x, y):
    for dx, dy, r in ((-5, 1, 4.3), (4, 1, 4.6), (0, -2, 4.3), (-1, 2, 4.3)):
        scheibe(b, x + dx, y + dy, r, (196, 206, 240))
    for dx, dy, r in ((-4, 0, 3.3), (3, -1, 3.6)):
        scheibe(b, x + dx, y + dy, r, (232, 238, 255))


def extra(bild, f, leer):
    n = sum(1 for t in TREFFER if f >= t)
    # der Mond und davor die Wolke
    if f >= ZIEHT:
        kichert = f >= KICHERT
        mond(bild, OX, OY + (1 if kichert and (f // 4) % 2 else 0), 5, f, blick=-1, mund="auf" if kichert and (f // 8) % 2 else "froh", zu_=kichert and (f // 8) % 2 == 1)
    if f < WEG + 4:
        wolke(bild, wegpunkt(f, ((ZIEHT, OX), (WEG + 4, 78))), OY)
    # die drei Bälle kommen aus der Wolke
    for t in TREFFER:
        p = (f - t + FLUG) / FLUG
        if 0 <= p < 1:
            x, y = bogen(p, OX - 7, 4, BX, 5, 3.4)
            scheibe(bild, x, max(1, y), 1.4, WEISS)
            bild.setze(round(x) + 1, round(max(1, y)) + 1, (170, 190, 240))
    # der Bär, mit immer mehr Schnee auf dem Kopf
    blick, staunt = 0, False
    for k, t in enumerate(TREFFER):
        if t <= f < t + 8:
            staunt = True
        if t + 8 <= f < t + 44:
            blick = (-1, 1, 2)[k]
    if ZIEHT <= f:
        blick = 1
    froh = f >= KICHERT + 14
    schaubaer(bild, BX, 13 - (huepft(f, 2, 9) if froh else 0), f, blick=blick, staunt=staunt or WEG - 12 <= f < WEG + 10, froh=froh, haube=n)
    for t in TREFFER:
        platzer(bild, f, t, BX, 5, WEISS, 6, 12)
    # die Maus schüttelt den Kopf, danach der Hase
    s1, s2 = TREFFER[0] + 18 <= f < TREFFER[0] + 38, TREFFER[1] + 18 <= f < TREFFER[1] + 38
    maus(bild, MX, 13 - (huepft(f, 2, 9) if froh else 0), f, links=s1 and (f // 4) % 2 == 0, schal=(90, 210, 255))
    haeschen(bild, HX + ((f // 4) % 2 * 2 - 1 if s2 else 0), 13 - (huepft(f + 4, 1, 9) if froh else 0), f, froh=froh)
    if TREFFER[0] + 8 <= f < TREFFER[0] + 30:
        frage(bild, 14, 3)
    if TREFFER[1] + 8 <= f < TREFFER[1] + 30:
        frage(bild, 31, 2)
    if TREFFER[2] + 8 <= f < ZIEHT + 6:
        ausruf(bild, 30, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
