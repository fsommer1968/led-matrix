"""Der Bär spielt auf der Trompete, und bunte Noten hüpfen heraus. Eine davon hat zwei runde Köpfe, die rollen wie Räder, da springt die Maus hinauf und fährt davon. Mitten auf dem Weg geht dem Bären die Luft aus, und der Roller bleibt stehen, sie ruft, da holt er ganz tief Luft und saugt sie samt Roller zu sich zurück, und das Lied geht weiter."""
import math

from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import scheibe, weich
from _fundstuecke import hoch_dann_rueber
from _gestalten import huepft, maus
from _kabinett import baerseit
from _krimskrams import wegpunkt
from _manege import note
from _raffen import gerafft
from _setzkasten import herzchen, nacht

NAME = "notenroller"
TITEL = "Die Note rollt davon"
MODELL = "Opus 5.6"

STERNE = ((27, 2), (39, 1), (61, 2))
GOLD, GOLD_D, BLAU = (255, 200, 50), (206, 128, 30), (90, 200, 255)
BUNT = ((255, 90, 170), (120, 240, 130), (255, 214, 60), (190, 120, 255))
BX = 6                                                  # der Bär
SPIELT, KOMMT, LANDET, SPRUNG, FAEHRT, AUS, LUFT, WEITER, DA, ENDE = 10, 44, 62, 78, 92, 130, 168, 200, 206, 272


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def trompete(b, x, y, laut):
    """Goldene Trompete, 10 breit, das Mundstück links bei (x, y)."""
    x, y = round(x), round(y)
    b.rechteck(x, y, 7, 1, GOLD)
    b.rechteck(x + 2, y + 2, 4, 1, GOLD_D)
    b.setze(x + 1, y + 1, GOLD_D)
    b.setze(x + 6, y + 1, GOLD_D)
    for k in (2, 4):
        b.setze(x + k, y - 1 + (laut and (k // 2) % 2), (255, 240, 170))
    b.rechteck(x + 7, y - 1, 1, 3, GOLD)
    b.rechteck(x + 8, y - 2 + (not laut and 0), 1, 5, GOLD)
    b.rechteck(x + 9, y - 3, 1, 7, (255, 226, 120))


def roller(b, x, y, dreht):
    """Zwei Achtel mit gemeinsamem Balken: die beiden Köpfe sind Räder, oben auf dem Balken kann man stehen; 14 breit und 9 hoch."""
    x, y = round(x), round(y)
    b.rechteck(x - 3, y - 8, 10, 2, BLAU)               # Balken
    for s in (-3, 6):
        b.rechteck(x + s, y - 8, 1, 6, BLAU)            # Hälse
    q = int(dreht) % 4                                  # die Köpfe rollen: eine helle Speiche dreht sich
    for s in (-5, 4):
        scheibe(b, x + s, y - 2, 2.1, BLAU)
        dx, dy = ((1, 0), (1, 1), (0, 1), (-1, 1))[q]
        for k in (-1, 0, 1):
            b.setze(x + s + k * dx, y - 2 + k * dy, (30, 90, 190))


def extra(bild, f, leer):
    spielt = SPIELT <= f < AUS or f >= WEITER
    froh = f >= DA + 4
    # der Bär mit der Trompete
    leer_ = AUS <= f < LUFT
    wipp = 1 if spielt and (f // 6) % 2 else 0
    baerseit(bild, BX, 13, f, zu_=spielt and (f // 24) % 2 == 1 or leer_ and f > AUS + 6 and (f // 8) % 2 == 0)
    tief = 3 if leer_ and f > AUS + 6 else 0            # die Trompete sinkt herunter
    holt = LUFT <= f < WEITER
    if spielt or holt:                                  # beim Luftholen werden Backe und Bauch immer dicker
        dick = 1 + round(1.8 * weich(f, LUFT, WEITER - 4)) if holt else 1 + (f < WEITER + 12 and f >= WEITER)
        scheibe(bild, BX + 3, 9 - dick * 0.4, 0.6 + 0.6 * dick, (255, 150, 130))
    trompete(bild, 11, 7 + tief - wipp, spielt)
    bild.rechteck(13, 9 + tief - wipp, 2, 2, (225, 160, 96))      # die Tatze hält sie
    if leer_:
        u = f - AUS                                     # eine letzte müde Note plumpst heraus
        if u < 34:
            note(bild, 23 + min(3, u * 0.3), min(10, 5 + 0.03 * u * u), (130, 136, 176))
        tropfen(bild, f, 2, 1, weit=1)
        tropfen(bild, f + 4, 11, 1, weit=1)
    if holt:                                            # die Luft strömt in die Trompete
        for k in range(5):
            x = 60 - (f * 1.6 + 9 * k) % 40
            for q in range(3):
                if x + q > 22:
                    bild.setze(x + q, 1 + (5 * k) % 13, (170, 200, 250))
    # kleine Noten hüpfen heraus
    rx = wegpunkt(f, ((FAEHRT, 33), (AUS, 52), (LUFT + 4, 52), (WEITER, 34)))
    for k, t in enumerate((14, 25, 70, 81, 92, 103, 114, WEITER + 4, WEITER + 16, WEITER + 28, WEITER + 40)):
        u = f - t
        if 0 <= u < 26 and spielt:
            x = 23 + u * 0.8
            y = 5 - 2.2 * abs(math.sin(u * math.pi / 13)) if t < KOMMT else 1.2 - abs(math.sin(u * math.pi / 13))
            if t < KOMMT or x + 3 < rx - 4:             # sie treiben den Roller vor sich her, ohne ihn zu berühren
                note(bild, x, y, BUNT[k % 4])
    # der Roller: hüpft heraus, landet, fährt, steht, rollt zurück
    if f >= KOMMT:
        if f < LANDET:
            p = (f - KOMMT) / (LANDET - KOMMT)
            x, y = 28 + 5 * p, 9 + 4 * p - 2 * p * (1 - p)
        else:
            x, y = rx, 13
        roller(bild, x, y, x * 0.8)
        # die Maus springt hinauf
        if f < SPRUNG:
            mx, my = wegpunkt(f, ((LANDET - 6, 69), (SPRUNG - 2, 47))), 13
            maus(bild, mx, my, f, links=True, schal=(90, 230, 140))
        elif f < FAEHRT:
            mx, my = hoch_dann_rueber((f - SPRUNG) / (FAEHRT - SPRUNG - 2), 47, 13, 34.5, 4, 0)
            maus(bild, mx, my, f, links=True, schal=(90, 230, 140))
        else:
            hop = huepft(f, 1, 9) if froh or AUS <= f < LUFT else 0
            links = f >= AUS + 4
            maus(bild, x + 1.5, 4, f, links=links, schal=(90, 230, 140), zu_=froh and (f // 10) % 2 == 1)
            if AUS + 8 <= f < LUFT:
                ausruf(bild, 44, 1 + hop)
    if froh:
        herzchen(bild, 50, 4 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
