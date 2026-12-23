"""Bär und Kater haben sich gestritten und kehren einander den Rücken, und zwischen ihnen wird die Luft dicker und dicker, bis sie als lila Klotz mitten im Zimmer steht. Die Maus schneidet sie in lauter Würfel, die steigen wie Ballons auf und zerplatzen als bunte Sterne, und beim letzten drehen sich die beiden um und vertragen sich."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import huepft, scheibe, weich
from _gestalten import maus
from _kabinett import baerseit
from _raffen import gerafft
from _stell import zimmer
from _truhe import kater

NAME = "dicke_luft"
TITEL = "Dicke Luft"
MODELL = "Opus 5.6"

WAND = (34, 40, 124)
LUFT, LUFT_H, LUFT_D = (170, 100, 220), (214, 160, 250), (110, 56, 170)
BUNT = ((255, 90, 110), (255, 220, 80), (110, 230, 255), (255, 130, 220), (130, 240, 140), (255, 160, 60), (170, 200, 255), (255, 240, 160))
WAECHST, KLOTZ, MAUS_DA, SAEGT, ZERTEILT, STEIGT, DREHT, GEHT, HERZ, ENDE = 10, 62, 74, 82, 116, 120, 200, 208, 224, 258
X0, OBEN = 20, 3
# Reihenfolge, in der die acht Würfel aufsteigen (Spalte, Reihe): der unterste in der Mitte zuletzt
FOLGE = ((0, 0), (3, 0), (1, 0), (2, 0), (0, 1), (3, 1), (1, 1), (2, 1))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (214, 140, 100), (140, 86, 80))


def wuerfel(b, x, y, g=1):
    x, y = round(x), round(y)
    b.rechteck(x, y, 5, 5, LUFT)
    b.rechteck(x, y, 5, 1, LUFT_H)
    b.rechteck(x + 4, y + 1, 1, 4, LUFT_D)


def extra(bild, f, leer):
    # Bär und Kater, erst Rücken an Rücken, dann zueinander
    dreht = f >= DREHT
    bx = 8 + 11 * weich(f, GEHT, HERZ)
    kx = 53 - 10 * weich(f, GEHT, HERZ)
    schmollt = f < KLOTZ or f < DREHT and (f // 24) % 2 == 0
    froh = f >= HERZ
    geht = GEHT <= f < HERZ
    baerseit(bild, bx, 13 - (huepft(f, 1, 9) if froh else 0), f, links=not dreht, geht=geht, zu_=schmollt or froh and (f // 10) % 2 == 0)
    kater(bild, kx + (1 if dreht else 0), 13 - (huepft(f + 5, 1, 9) if froh else 0), f, links=dreht, geht=geht, augen="zu" if schmollt or froh and (f // 10) % 2 else "auf")
    # wütender Dampf steigt auf und zieht in die Mitte
    if WAECHST - 6 <= f < KLOTZ:
        for k in range(3):
            u = (f + 8 * k) % 24
            q = u / 24
            for s in (-1, 1):
                x0 = 10 if s < 0 else 52
                scheibe(bild, x0 + (32 - x0) * q, 1 + 5 * q * q, 0.6 + q, LUFT_H if k % 2 else LUFT)
    # die Luft wird dicker und dicker
    if f < SAEGT:
        p = weich(f, WAECHST, KLOTZ)
        if p > 0.03:
            for y in range(OBEN, 14):
                for x in range(X0, X0 + 24):
                    d = max(abs(x - 31.5) / 12, abs(y - 8) / 5.6)
                    if d <= p + 0.06 * math.sin(x * 1.3 + f * 0.3) * (1 - p) + 0.02:
                        bild.setze(x, y, LUFT)
            if p > 0.95:
                bild.rechteck(X0, OBEN, 24, 1, LUFT_H)
                bild.rechteck(X0 + 23, OBEN + 1, 1, 10, LUFT_D)
        if p > 0.6:                                     # mit mürrischem Gesicht
            k = (60, 20, 100)
            bild.rechteck(27, 5, 3, 1, k)
            bild.rechteck(34, 5, 3, 1, k)
            bild.rechteck(28, 6, 2, 1, k)
            bild.rechteck(34, 6, 2, 1, k)
            bild.rechteck(30, 8, 4, 1, k)
    else:
        # Schnitt für Schnitt entstehen Würfel
        schnitte = (f - SAEGT) // 7                     # drei senkrechte, ein waagerechter
        for k, (s, r) in enumerate(FOLGE):
            t = STEIGT + 9 * k
            if f >= t + 13:
                continue
            u = max(0, f - t)
            x, y = X0 + 6 * s, (OBEN if r == 0 else OBEN + 6)
            y -= 0.09 * u * u if r == 0 else 0.09 * u * u * (9 / 5) ** 0.5 * 0.8
            if f < ZERTEILT:
                bild.rechteck(x, OBEN if r == 0 else 9, 6, 6 if r == 0 else 5, LUFT)
                bild.rechteck(x, OBEN if r == 0 else 9, 6, 1, LUFT_H if r == 0 or schnitte > 3 else LUFT)
            else:
                wuerfel(bild, x, max(0, y))
        if f < ZERTEILT:
            for n in range(min(3, schnitte) + (1 if schnitte < 3 else 0)):
                bis = 11 if n < schnitte else round(11 * ((f - SAEGT) % 7) / 6)
                bild.rechteck(X0 + 5 + 6 * n, OBEN, 1, bis, LUFT_D)
            if schnitte >= 3:
                bis = 24 if schnitte > 3 else round(24 * ((f - SAEGT) % 7) / 6)
                bild.rechteck(X0, OBEN + 5, bis, 1, LUFT_D)
        for k, (s, r) in enumerate(FOLGE):              # die Würfel zerplatzen zu bunten Sternen
            u = f - STEIGT - 9 * k - 13
            if 0 <= u < 13:
                x, y, c = X0 + 6 * s + 2, 2, BUNT[k]
                q = min(3, 1 + u // 2)
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)):
                    weit = q if dx == 0 or dy == 0 else q - 1
                    bild.setze(x + dx * weit, y + dy * weit, c)
                    if u < 7:
                        bild.setze(x + dx * (weit - 1), y + dy * (weit - 1), (255, 255, 255))
    # die Maus steht dazwischen, dann schneidet sie die Luft in Stücke
    y = 13 - (huepft(f, 1, 6) if SAEGT <= f < ZERTEILT else huepft(f, 2, 8) if f > HERZ else 0)
    maus(bild, 32, y, f, links=f < MAUS_DA and (f // 16) % 2 == 0, zu_=f > STEIGT and (f // 16) % 3 == 0)
    if MAUS_DA <= f < ZERTEILT:                     # Tortenheber als Messer für die dicke Luft
        z = (f // 3) % 3 if f >= SAEGT else 0
        bild.rechteck(35, round(y) - 6 - z, 1, 3, (150, 90, 60))
        bild.rechteck(35, round(y) - 9 - z, 2, 3, (240, 246, 255))
    if f >= HERZ:
        herz(bild, 31, 1 + (f // 9) % 2, gross=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
