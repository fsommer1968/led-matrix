"""Das neue Jahr wird geladen, und im großen Balken leuchtet ein buntes Feld nach dem anderen auf, nur das letzte bleibt leer, und nichts geht mehr. Da hüpft die Maus hinauf und legt sich selbst in die Lücke, und jetzt ist der Balken voll, und alle Felder steigen als Feuerwerk auf."""
from szene import szene
from _buehne import weich
from _figurinen import bogen
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import feuerblume, herzchen, nacht
from _truhe import mausvorn

NAME = "ladebalken"
TITEL = "Fast geladen"
MODELL = "Opus 5.6"

RAHMEN = (214, 220, 250)
FARBEN = ((255, 80, 90), (255, 150, 50), (255, 214, 60), (110, 230, 110), (80, 200, 255), (110, 130, 255), (220, 110, 255))
X0, FELD = 4, 7                                         # erstes Feld, Breite mit Zwischenraum
ERST, TAKT, STOCKT, KOMMT, SPRUNG, DRIN, BLINKT, LOS, ENDE = 10, 8, 66, 74, 112, 124, 130, 154, 254
LUECKE = X0 + 7 * FELD                                  # linke Spalte des letzten Feldes


def hinten(bild, f, leer):
    nacht(bild, leer, ())


def rahmen(b, farbe):
    b.rechteck(2, 0, 60, 1, farbe)
    b.rechteck(2, 8, 60, 1, farbe)
    b.rechteck(1, 1, 1, 7, farbe)
    b.rechteck(62, 1, 1, 7, farbe)


def extra(bild, f, leer):
    voll = f >= DRIN
    if f < LOS:
        blink = f >= BLINKT and (f // 4) % 2
        rahmen(bild, (255, 255, 255) if blink else RAHMEN)
        for k in range(7):
            u = f - ERST - TAKT * k
            if u >= 0:
                c = FARBEN[k]
                if u < 3 or blink:
                    c = tuple(min(255, v + 90) for v in c)
                bild.rechteck(X0 + FELD * k, 2, FELD - 1, 5, c)
        if not voll and f >= STOCKT and (f // 8) % 2:   # das letzte Feld ist nur ein blinkender Umriss
            for x in range(LUECKE, LUECKE + 6, 2):
                bild.setze(x, 2, (190, 200, 250))
                bild.setze(x + 1, 6, (190, 200, 250))
            for y in (3, 5):
                bild.setze(LUECKE, y, (190, 200, 250))
                bild.setze(LUECKE + 5, y + 1 - 2 * (y > 4), (190, 200, 250))
    # zwei Mäuse unten; die eine wartet, die andere springt in die Lücke
    froh = f >= LOS + 10
    maus(bild, 14, 13 - (huepft(f, 1, 9) if froh else 0), f, zu_=STOCKT + 6 <= f < KOMMT + 14 and (f // 9) % 3 > 0 or froh and (f // 10) % 2 == 0)
    x = 30 + 24 * weich(f, KOMMT + 8, SPRUNG - 2)
    if f < SPRUNG:
        maus(bild, x, 13, f)
    elif f < LOS:
        x, y = bogen((f - SPRUNG) / (DRIN - SPRUNG), 54, 13, LUECKE + 3, 6, 1.4) if not voll else (LUECKE + 3, 6)
        if voll:
            bild.rechteck(LUECKE, 2, FELD - 1, 5, (255, 232, 130) if (f // 4) % 2 or f < BLINKT else (255, 255, 230))
            mausvorn(bild, LUECKE + 2.5, 6, f)          # sie schaut von vorn heraus und passt genau hinein
        else:
            maus(bild, x, max(6, y), f)
    else:                                               # der Rahmen ist weg, sie plumpst weich herunter
        p = min(1, (f - LOS) / 12)
        x, y = bogen(p, LUECKE + 3, 6, 50, 13, 0.5)
        x -= 26 * weich(f, LOS + 16, LOS + 44)          # und läuft zu ihrem Freund zurück
        maus(bild, x, y - (huepft(f, 1, 10) if froh else 0), f, links=True, zu_=froh and (f // 10) % 2 == 1)
    # die Felder steigen als Feuerwerk auf, eines nach dem anderen
    if f >= LOS:
        for k in range(7):
            u = f - LOS - 5 * ((k * 3) % 7)
            if u < 0:
                bild.rechteck(X0 + FELD * k, 2, FELD - 1, 5, FARBEN[k])
        for k in range(7):
            u = f - LOS - 5 * ((k * 3) % 7)
            feuerblume(bild, u, X0 + FELD * k + 3, 3, FARBEN[k], 3, 30)
            feuerblume(bild, u - 44, X0 + FELD * ((k * 2) % 7) + 6, 3, FARBEN[k], 3, 30) if k % 2 == 0 else None
    if f >= LOS + 40:
        herzchen(bild, 33, 8 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 185)
