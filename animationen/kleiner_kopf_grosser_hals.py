"""Die Maus wandert oben über den langen Schneehügel, und hinter ihr schaut ein kleiner gelber Kopf mit zwei Hörnchen herüber, der ist auch nicht größer als sie. Dann geht es bergab, und die Maus läuft hinunter, doch der Kopf bleibt oben, und darunter kommt ein Hals heraus, der gar nicht mehr aufhört, denn es ist die Giraffe."""
from szene import szene
from _form import zeichen
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import SCHNEE, herzchen
from _zettelkasten import giraffe

NAME = "kleiner_kopf_grosser_hals"
TITEL = "Kleiner Kopf, großer Hals"
MODELL = "Opus 5.6"

HIMMEL, WEISS, SCHATTEN = (28, 48, 136), (252, 253, 255), (196, 210, 246)
TRIFFT, WEITER, UNTEN, KOPF_WEG, STEHT, STAUNT, FROH, ENDE = 44, 84, 142, 96, 188, 192, 224, 284
A, E = 21, 35                                           # hier fällt der Hügel ab


def oben(x):
    """Oberste Schneezeile des Hügels an der Spalte x."""
    if x <= A:
        return 5
    return min(14, 5 + 9 * (x - A) / (E - A))


def extra(bild, f, leer):
    winternacht(bild, leer, ((38, 4), (62, 5)), HIMMEL)
    # die Giraffe geht hinter dem Hügel
    gx = wegpunkt(f, ((20, -14), (TRIFFT, 1), (KOPF_WEG, 1), (STEHT, 43)))
    giraffe(bild, gx, 13, f, froh=f >= FROH)
    for e in (bild, leer):                              # der lange Schneehügel davor
        for x in range(0, E + 1):
            o = round(oben(x))
            e.rechteck(x, o, 1, 14 - o, SCHNEE)
            e.setze(x, o, WEISS)
        for x, y in ((6, 9), (14, 11), (3, 12)):
            e.rechteck(x, y, 4, 1, SCHATTEN)
    # die Maus geht oben auf dem Hügel voraus, dann hinunter
    mx = wegpunkt(f, ((8, -5), (TRIFFT - 6, 15), (WEITER, 15), (UNTEN, 57)))
    y = min(13, round(oben(mx)) - 1)
    links = TRIFFT <= f < WEITER - 6 or f >= UNTEN + 6
    hop = huepft(f, 1, 9) if f >= FROH else 0
    maus(bild, mx, y - hop, f, links=links, schal=(255, 90, 160), versatz=9)
    zeichen(bild, f, "ausruf", STAUNT, 30, 58, 2, (255, 230, 90))
    if f >= FROH:
        herzchen(bild, 57, 2 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
