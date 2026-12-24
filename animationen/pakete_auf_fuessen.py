"""Ein hoher Stapel aus drei Paketen wandert ganz allein durch den Schnee, und der kleine Bär reißt die Augen auf. Der Stapel wackelt und schwankt, und der Bär läuft davor hin und her, um ihn aufzufangen. Vor dem Christbaum setzt er sich ab, und dahinter kommt die winzige Maus hervor, die alles getragen hat."""
import math

from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _rumpelkammer import spitzenstern
from _setzkasten import herzchen
from _spielkiste import baeumchen
from _wunderkammer import schaubaer
from _zettelkasten import paeckchen

NAME = "pakete_auf_fuessen"
TITEL = "Pakete, die von allein laufen"
MODELL = "Opus 5.6"

ROT, BLAU, GELB, WEISS = (232, 44, 70), (56, 120, 240), (255, 206, 50), (255, 255, 255)
BAER, DA, AB, MAUS, FROH, ENDE = 30, 126, 138, 150, 174, 246


def hinten(bild, f, leer):
    winternacht(bild, leer, ((3, 9), (63, 2)))


def extra(bild, f, leer):
    x = wegpunkt(f, ((0, -10), (44, 13), (84, 22), (DA, 30)))
    laeuft = f < DA
    ab = f >= AB
    # wie weit schwankt der Stapel?
    schwank = math.sin(f / 7) * (0.4 if f < 40 else 1.7) if laeuft else 0
    wipp = (f // 4) % 2 if laeuft else 0
    unten = 11 - wipp if not ab else 13
    if not ab and not laeuft:
        unten = 11
    baeumchen(bild, 57, 13, f, licht=True)
    bild.rechteck(55, 2, 5, 3, (14, 22, 84))
    spitzenstern(bild, 57, 1)
    bild.setze(57, 4, (0, 150, 66))
    # die Füße unter dem Stapel
    if not ab:
        s = (f // 4) % 2 if laeuft else 0
        for k, dx in enumerate((-2, 1)):
            hebt = laeuft and (k == s)
            bild.rechteck(round(x) + dx, 12, 1, 1 if hebt else 2, (196, 200, 226))
            bild.rechteck(round(x) + dx, 13 - hebt, 2, 1, (255, 120, 160))
    # die drei Pakete, oben schwankt es am meisten
    lx = round(x)
    paeckchen(bild, lx - 5, unten, 11, 5, ROT, GELB, False)
    paeckchen(bild, lx - 4 + round(schwank * 0.6), unten - 5, 9, 4, BLAU, WEISS, False)
    paeckchen(bild, lx - 2 + round(schwank * 1.3), unten - 9, 5, 2 if unten == 13 else 2, GELB, ROT, False)
    # der Bär läuft davor her und will auffangen
    froh = f >= FROH
    if laeuft:
        bx = wegpunkt(f, ((0, 34), (BAER, 34), (50, 27), (66, 34), (84, 35), (102, 39), (DA, 44)))
        bild_y = 13 - ((f // 3) % 2 if f > BAER else 0)
        schaubaer(bild, bx, bild_y, f, blick=-1, staunt=f > 20)
    else:
        schaubaer(bild, 45, 13 - (huepft(f, 2, 9) if froh else 0), f, blick=-1, froh=froh, staunt=MAUS <= f < FROH)
    if 14 <= f < BAER + 8:
        ausruf(bild, 34, 1)
    # die Maus kommt hinter dem Stapel hervor
    if f >= MAUS:
        mx = wegpunkt(f, ((MAUS, 26), (MAUS + 14, 17)))
        if mx > 20:
            merk = [z[25:36] for z in bild.px]
            maus(bild, mx, 13, f, links=True, schal=(255, 214, 60))
            for z, m in zip(bild.px, merk):
                z[25:36] = m
        else:
            maus(bild, mx, 13 - (huepft(f + 4, 2, 9) if froh else 0), f, links=f < MAUS + 16, schal=(255, 214, 60))
        if MAUS + 6 <= f < FROH:
            ausruf(bild, 45, 1)
    if f > FROH + 10:
        herzchen(bild, 17, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
