"""Die Maus sitzt im Dunkeln und glaubt, sie sei ganz allein, dabei blinzeln ringsum lauter Augen. Da geht am Adventskranz die erste Kerze an, und neben ihr sitzt der Hase. Bei der zweiten sitzt da auch der kleine Bär und bei der dritten der Pinguin, und bei der vierten leuchtet der große Christbaum auf."""
from basis import mischen
from szene import szene
from _beiwerk import ausruf
from _fundus import ebene
from _gestalten import huepft, maus, wurf
from _raffen import gerafft
from _rappelkiste import dochtkerze, gesichtsbaum, stube
from _rumpelkammer import spitzenstern
from _schatulle import sparblende
from _setzkasten import herzchen, pingu
from _spielkiste import haeschen
from _wunderkammer import schaubaer

NAME = "gar_nicht_allein"
TITEL = "Gar nicht allein"
MODELL = "Opus 5.6"

AN = (44, 88, 132, 178)
FROH, ENDE = 194, 262
STUFE = ((12, 12, 46), (34, 28, 82), (56, 42, 112), (80, 58, 140), (112, 80, 170))
MX, KX = 20, (26, 30, 34, 38)


def extra(bild, f, leer):
    n = sum(f >= t for t in AN)
    froh = f >= FROH
    stube(leer, leer, STUFE[0], None, (90, 50, 48), (52, 28, 34))
    stube(bild, bild, STUFE[n], None, (90 + 16 * n, 50 + 9 * n, 48 + 4 * n), (52 + 10 * n, 28 + 5 * n, 34 + 3 * n))
    # erst sieht man von den anderen nur die Augen, dann rückt das Licht sie Stück für Stück heran
    blinzelt = f % 40 in (6, 7, 8)
    for t, augen in zip(AN, (((44, 9), (47, 9)), ((10, 9), (14, 9)), ((5, 8),))):
        if f < t and not blinzelt:
            for x, y in augen:
                bild.setze(x, y, (150, 160, 226))

    def zeigen(t, male):
        q = min(1, (f - t + 3) / 12)
        if q >= 1:
            male(bild)
        elif q > 0:
            e = ebene()
            male(e)
            for y in range(16):
                for x in range(64):
                    if e.px[y][x] is not None:
                        bild.px[y][x] = mischen(bild.px[y][x], e.px[y][x], round(q * 3) / 3)

    def baum(b):
        gesichtsbaum(b, 57, 4, 12, f, augen="ohne", licht=True)
        spitzenstern(b, 57, 0)

    zeigen(AN[3], baum)
    zeigen(AN[0], lambda b: haeschen(b, 46, 13 - (huepft(f + 5, 1, 9) if froh or AN[0] + 12 <= f < AN[0] + 34 else 0), f, froh=froh))
    zeigen(AN[1], lambda b: schaubaer(b, 12, 13 - (huepft(f, 1, 9) if froh or AN[1] + 12 <= f < AN[1] + 34 else 0), f, blick=0 if froh else 1, froh=froh))
    zeigen(AN[2], lambda b: pingu(b, 4, 13 - (huepft(f + 3, 1, 9) if froh or AN[2] + 12 <= f < AN[2] + 34 else 0), f, froh=froh))
    # Kranz und Kerzen
    bild.rechteck(24, 12, 17, 2, (0, 130, 66) if n else (0, 64, 52))
    bild.rechteck(25, 11, 15, 1, (0, 130, 66) if n else (0, 64, 52))
    for k, x in enumerate(KX):
        dochtkerze(bild, x, 11, 5, k < n, f, farbe=(255, 236, 206) if k < n else (255, 226, 190), k=k)
    for x in (25, 28, 32, 36, 39):                      # rote Beeren im Kranz
        bild.setze(x, 12, (255, 70, 80) if n else (110, 34, 60))
    for t, x in zip(AN, KX):                            # ein goldener Funke hüpft von der Maus zum Docht
        if t - 9 <= f < t:
            fx, fy = wurf((f - t + 9) / 9, 23, 8, x, 5, 1.5)
            bild.rechteck(round(fx), round(fy), 2, 2, (255, 220, 90))
        if t <= f < t + 6:
            for dx, dy in ((-3, 0), (3, 0), (-2, -3), (2, -3)):
                bild.setze(x + dx, 5 + dy, (255, 236, 160))
    hop = any(t - 13 <= f < t - 5 for t in AN)
    maus(bild, MX, 13 - (2 if hop else huepft(f, 1, 9) if froh else 0), f, links=AN[1] + 4 <= f < AN[1] + 26, schal=(255, 90, 110))
    for t in AN[:3]:
        if t + 6 <= f < t + 26:
            ausruf(bild, MX, 3)
    if froh and f > FROH + 8:
        herzchen(bild, 20, 2 + (f // 10) % 2)


bilder = sparblende(gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206), 40)
