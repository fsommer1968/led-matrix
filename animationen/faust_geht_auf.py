"""Ein riesiger roter Handschuh zählt die letzten Sekunden, erst mit drei Fingern, dann mit zwei und dann mit einem, und Bär und Maus hüpfen bei jeder Zahl. Zuletzt ist es eine geschlossene Faust, die zittert und wackelt. Da geht sie auf, und mitten aus der Hand platzt das Feuerwerk, und dann winkt sie den beiden zu."""
import math

from szene import szene
from _gestalten import huepft, maus
from _krabbelkiste import handschuh
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import herzchen
from _wunderkammer import schaubaer

NAME = "faust_geht_auf"
TITEL = "Der Handschuh, der herunterzählt"
MODELL = "Opus 5.6"

KOMMT, DREI, ZWEI, EINS, FAUST, ZITTERT, AUF, WINKT, ENDE = 6, 24, 58, 90, 122, 134, 156, 204, 256
X = 32
FARBEN = ((255, 214, 60), (255, 90, 110), (90, 200, 255), (120, 230, 130), (255, 130, 220), (255, 160, 60))


def hinten(bild, f, leer):
    winternacht(bild, leer, ((4, 2), (60, 3)))


def extra(bild, f, leer):
    froh = f >= AUF + 6
    finger = 3 if f < ZWEI else 2 if f < EINS else 1 if f < FAUST else 0 if f < AUF else 4
    y = wegpunkt(f, ((KOMMT, 30), (DREI, 13)))
    for t in (ZWEI, EINS, FAUST):                       # bei jeder Zahl ein kleiner Ruck nach unten
        if t <= f < t + 4:
            y += 1
    dx = (1 if (f // 2) % 2 else -1) if ZITTERT <= f < AUF else 0
    if f >= WINKT:
        dx = round(1.6 * ((f // 6) % 2) - 0.8)
    # das Feuerwerk aus der Hand: Funken schießen hinter den Fingern nach allen Seiten
    for n, t0 in enumerate((AUF, AUF + 16, AUF + 32, AUF + 48)):
        u = f - t0
        if 0 <= u < 34:
            for k in range(14):
                w = math.pi * (1 + (k + 0.5 * (n % 2)) / 13)
                for q in range(4):
                    r = 6 + u * 1.15 - q * 1.6
                    if r > 5 and u < 34 - 2 * q:
                        c = FARBEN[(k + n) % 6]
                        bild.setze(X + r * math.cos(w), 9 + r * 0.8 * math.sin(w), (255, 250, 210) if q == 0 else c)
    handschuh(bild, X + dx, y, finger, daumen=f >= AUF)
    if AUF <= f < AUF + 14:                             # es blitzt mitten in der Handfläche
        g = 2 if (f // 2) % 2 else 1
        for q in range(-g - 1, g + 2):                  # als Stern mit acht Zacken
            for dx, dy in ((q, 0), (0, q), (q * 0.7, q * 0.7), (q * 0.7, -q * 0.7)):
                bild.setze(X + dx, 8 + dy, (255, 250, 210))
    for z in (14, 15):
        for x in range(64):
            bild.px[z][x] = leer.px[z][x]
    # Bär und Maus hüpfen bei jeder Zahl
    hop = 0
    for t in (DREI, ZWEI, EINS):
        if t <= f < t + 11:
            hop = huepft(f - t, 3, 11)
    schaubaer(bild, 12, 13 - (huepft(f, 2, 9) if froh else hop), f, blick=0 if froh else 1, froh=froh, staunt=FAUST <= f < AUF)
    maus(bild, 52, 13 - (huepft(f + 4, 2, 9) if froh else hop), f, links=True, schal=(255, 214, 60))
    if f >= WINKT + 6:
        herzchen(bild, 5, 1 + (f // 10) % 2)
        herzchen(bild, 58, 2 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
