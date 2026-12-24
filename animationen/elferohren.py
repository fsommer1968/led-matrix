"""Auf dem Türchen steht eine große 11, und die Maus kitzelt die eine Eins, da zuckt sie. Sie kitzelt die andere, und die zuckt auch. Da rutscht das Türchen hinunter, und die beiden Einsen sind die Ohren von einem riesigen Hasen, der die ganze Zeit dahinter gesessen hat, und er kichert."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _figurinen import zittern
from _gestalten import huepft, maus
from _krimskrams import schneestaub, wegpunkt
from _raffen import gerafft
from _schatulle import tafel
from _setzkasten import SCHATTEN, SCHNEE, herzchen, nacht
from _zauberkiste import HASE, ROSA, hasenkopf

NAME = "elferohren"
TITEL = "Wem gehört die Elf?"
MODELL = "Opus 5.6"

STERNE = ((5, 4), (10, 1), (47, 1), (61, 6))
GELB = (255, 214, 60)
CX, L, R = 31, 26, 35                                   # Mitte des Hasen, linke Spalten der beiden Einsen (je 3 breit)
EINS, ZWEI, BEIDE, RUTSCHT, UNTEN, OHREN, LACHT, ENDE = 46, 86, 112, 128, 150, 150, 182, 256


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def ohr(b, x, seite, zuckt, p, knick=0):
    """Eine Eins, 3 breit und 7 hoch mit Häkchen, die mit p zum weißen Ohr wird; zuckt = Spalten, um die sie oben ausweicht."""
    for r in range(7):
        dx = zuckt if r < 4 else 0
        c = HASE if p > (6 - r) / 7 else GELB
        weg = seite * 2 if knick and r < 2 else 0
        breit = 3 if 0 < r else 2
        for k in range(breit):
            b.setze(x + dx + k + (1 if r == 0 and seite < 0 else 0) + weg, 1 + r + (2 if knick and r < 2 else 0), c)
        if p > (6 - r) / 7 and 0 < r < 6:
            b.setze(x + dx + 1, r + 1, ROSA)
    if p <= 0:                                          # das Häkchen der Eins
        b.setze(x + zuckt - 1, 3, GELB)
        b.setze(x + zuckt - 1, 2, GELB)
        b.setze(x + zuckt - 2, 3, GELB)


def extra(bild, f, leer):
    p = weich(f, OHREN, OHREN + 22)
    tief = round(15 * weich(f, RUTSCHT, UNTEN))
    froh = f >= LACHT
    if f >= RUTSCHT:                                    # der Hase hinter dem Türchen
        augen = "froh" if froh and (f // 16) % 3 != 2 else "zu" if f < UNTEN + 4 else "auf"
        hasenkopf(bild, CX, 10, f, augen=augen, mund="lacht" if froh else "zu", blick=1 if UNTEN + 4 <= f < LACHT else 0)
    if f < UNTEN:
        tafel(bild, CX - 12, CX + 12, tief - 1, 15)
        bild.rechteck(CX + 9, 8 + tief, 2, 2, GELB)     # der Knauf vom Türchen
    links = zittern(f) if EINS <= f < EINS + 14 or BEIDE <= f < RUTSCHT else 0
    rechts = zittern(f + 1) if ZWEI <= f < ZWEI + 14 or BEIDE <= f < RUTSCHT else 0
    ohr(bild, L, -1, -links, p, knick=froh and (f // 20) % 4 == 3)
    ohr(bild, R, 1, rechts, p, knick=froh and (f // 20) % 4 == 1)
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    bild.rechteck(0, 15, 64, 1, SCHATTEN)
    if f >= UNTEN - 8:
        schneestaub(bild, CX, 13, f - UNTEN + 8, 12)
    # die Maus kitzelt erst die linke, dann die rechte Eins und läuft dann zur Seite
    x = wegpunkt(f, ((0, -5), (22, 14), (30, 14), (40, 27), (60, 27), (78, 36), (100, 36), (116, 54), (LACHT, 54), (LACHT + 14, 49)))
    hop = 0
    for t in (EINS - 4, ZWEI - 4):
        if t <= f < t + 16:
            hop = huepft(f - t, 3, 8)
    if froh and f >= LACHT + 14:
        hop = huepft(f, 2, 9)
    maus(bild, x, 13 - hop, f, links=f >= 116, schal=(90, 210, 255))
    if 20 <= f < 32:
        frage(bild, 13, 2)
    if UNTEN - 6 <= f < LACHT - 6:
        ausruf(bild, 54, 2)
    if f >= LACHT + 18:
        herzchen(bild, 53, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
