"""Die riesige Eule schaut der Maus nach, die vor ihr nach rechts läuft, und dann nach links und wieder nach rechts. Die Maus läuft schneller und immer schneller hin und her, und die großen Augen kommen kaum noch mit. Da drehen sich lauter Kringel darin, und der Eule ist ganz schwindlig, und die Maus hüpft vor Freude."""
import math

from szene import szene
from _buehne import scheibe
from _form import oval
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import NACHT, SCHATTEN, SCHNEE
from _stell import zu

NAME = "eule_schaut_hinterher"
TITEL = "Der Eule wird schwindlig"
MODELL = "Opus 5.6"

FELL, FELL_D, HELL, GELB, DUNKEL, SCHNABEL, LID = (190, 120, 66), (132, 76, 50), (240, 200, 140), (255, 226, 90), (24, 14, 34), (255, 150, 40), (212, 146, 84)
STERNE = ((5, 3), (11, 7), (55, 2), (60, 6))
CX, AY = 32, 5                                          # Mitte der Eule, Zeile der Augen
#        der Weg der Maus wird immer schneller
WEG = ((8, 6), (44, 57), (56, 57), (86, 6), (94, 6), (116, 57), (120, 57), (136, 6), (138, 6), (150, 57), (151, 57), (162, 6), (163, 6), (173, 57), (174, 57), (184, 6), (185, 6), (200, 52))
WIRR, LACHT, ENDE = 176, 204, 282


def eule(b, blicke, lid, neigt, wirr=None):
    """Riesiger Eulenkopf von vorn, 33 breit, mit Federohren; blicke = Versatz der Pupillen links und rechts, lid = Zeilen, um die die Lider hängen, neigt = so weit schwankt er zur Seite, wirr = Winkel der Spiralen statt der Pupillen."""
    cx = CX + neigt
    oval(b, cx, AY + 3, 16, 6.7, FELL)
    for s in (-1, 1):
        for k in range(4):                              # Federohren
            b.rechteck(cx + s * (9 + k) - (2 if s < 0 else 1), 3 - k, 4 - (k == 3), 1, FELL if k < 3 else FELL_D)
        for y in range(8, 13):                          # Flügel an den Seiten
            b.rechteck(cx + s * (15 - max(0, y - 10)) - (s > 0), y, 2, 1, FELL_D)
        scheibe(b, cx + s * 8, AY, 5.2, HELL)
        scheibe(b, cx + s * 8, AY, 4.2, GELB)
    for (dx, dy), s in zip(blicke, (-1, 1)):
        ex, ey = cx + s * 8, AY
        if wirr is not None:                            # Spiralen: ihr ist schwindlig
            for k in range(60):
                w = k * 0.17
                r = 0.4 + 0.36 * w
                if r <= 4.1:
                    b.setze(ex + r * math.cos(s * (w - wirr)), ey + r * math.sin(s * (w - wirr)), DUNKEL)
            continue
        scheibe(b, ex + dx, ey + dy, 1.9, DUNKEL)
        b.setze(ex + round(dx) - 1, ey + round(dy) - 1, (255, 255, 255))
        for y in range(ey - 5, ey - 4 + lid):           # Lider
            for x in range(ex - 5, ex + 6):
                if math.hypot(x - ex, y - ey) <= 4.4:
                    b.setze(x, y, LID)
    for k, h in enumerate((3, 3, 1)):                    # Schnabel
        b.rechteck(cx - h // 2, AY + 2 + k, h, 1, SCHNABEL)
    for q, y in ((0, 11), (1, 12)):                      # Brustfedern
        for k in range(4 - q):
            b.rechteck(cx - 10 + 6 * k + 3 * q, y, 2, 1, FELL_D)


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        for x, y in STERNE:
            b.setze(x, y, (190, 200, 250))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    x = wegpunkt(f, WEG)
    davor = wegpunkt(f - 1, WEG)
    laeuft = abs(x - davor) > 0.15
    links = x < davor - 0.05 if laeuft else x > 40 and f < LACHT or f >= LACHT
    if f < WIRR:                                        # die Augen folgen ihr
        ziel = max(-2.2, min(2.2, (x - CX) / 10))
        blicke, lid = ((ziel, 0.6 if abs(ziel) < 1.4 else 0.3),) * 2, 5 if zu(f, 60, 30) and f < 130 else 0
    else:                                               # nun drehen sich Spiralen darin, und sie schwankt
        blicke, lid = ((0, 0), (0, 0)), 0
    wirr = (f - WIRR) * 0.3 if f >= WIRR else None
    neigt = round(1.6 * math.sin((f - WIRR) * 0.16)) if f >= WIRR else 0
    eule(bild, blicke, lid, neigt, wirr)
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    bild.rechteck(0, 15, 64, 1, SCHATTEN)
    hop = (f // 3) % 2 if laeuft else huepft(f, 2, 8) if f >= LACHT else 0
    if laeuft and f > 120:                              # Staub hinter den Füßen
        s = 1 if x > davor else -1
        for k in range(3):
            bild.setze(x - s * (4 + 2 * k + f % 2), 13 - k % 2, (236, 240, 255))
    maus(bild, x, 13 - hop, f, links=links, schal=(255, 60, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 196)
