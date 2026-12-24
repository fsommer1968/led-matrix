"""Der kleine Zug fährt mit Bär und Hase los, da kommt der kleine Pinguin angerannt und hat ihn verpasst. Traurig steht er allein am Gleis und schaut hinterher. Da kommt der Zug rückwärts wieder herein, die beiden winken, der Pinguin hüpft auf den letzten freien Platz, und nun fahren sie zusammen."""
from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft, wurf
from _krimskrams import wegpunkt
from _naehkaestchen import dampf, lok
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import SCHATTEN, SCHNEE, herzchen, pingu, tanne
from _spielkiste import haeschen
from _wunderkammer import schaubaer
from _zettelkasten import tropfen_rollt

NAME = "zug_kommt_zurueck"
TITEL = "Der Zug, der noch einmal umkehrt"
MODELL = "Opus 5.6"

HIMMEL, FERN = (110, 176, 244), (84, 140, 206)
ROT, BLAU, RAD, RAD_D = (236, 60, 80), (50, 110, 230), (110, 76, 120), (240, 200, 110)
FAEHRT, WEG, STEHT, KOMMT, HAELT, SPRINGT, SITZT, AB, ENDE = 34, 76, 84, 122, 158, 170, 186, 212, 262


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x in (6, 31, 56):
            tanne(b, x, 12, FERN, False)
        b.rechteck(0, 12, 64, 1, (226, 234, 255))
        b.rechteck(0, 13, 64, 1, SCHNEE)
        b.rechteck(0, 14, 64, 1, (120, 104, 150))       # die Schiene
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        for x in range(1, 64, 4):
            b.rechteck(x, 15, 2, 1, (150, 110, 120))


def wagen(b, x, farbe, f, faehrt):
    """Offener Wagen, 14 breit; x = linke Spalte."""
    x = round(x)
    b.rechteck(x, 8, 14, 4, farbe)
    b.rechteck(x, 8, 14, 1, tuple(min(255, v + 60) for v in farbe))
    b.rechteck(x - 2, 11, 2, 1, RAD)
    for r in (2, 9):
        b.rechteck(x + r, 11, 3, 3, RAD)
        k = (f // 3) % 4 if faehrt else 0
        dx, dy = ((0, -1), (1, 0), (0, 1), (-1, 0))[k]
        b.setze(x + r + 1 + dx, 12 + dy, RAD_D)


def extra(bild, f, leer):
    # der Zug: x ist die linke Spalte des letzten Wagens
    x = wegpunkt(f, ((FAEHRT, 14), (FAEHRT + 10, 18), (WEG, 80), (KOMMT, 80), (HAELT, 16), (AB, 16), (AB + 10, 20), (AB + 44, 84)))
    faehrt = FAEHRT < f < WEG or KOMMT < f < HAELT or f > AB
    ruck = 1 if faehrt and (f // 4) % 3 == 0 else 0
    froh = f >= SITZT
    lx = x + 32
    if lx < 70:
        if f < WEG or f > AB:
            dampf(bild, lx + 9, 2, f, n=3, weht=-0.8, farbe=(246, 250, 255))
    if x < 66:
        # Hase und Bär sitzen vorn, hinten ist ein Platz frei
        hebt = 1 if (KOMMT < f < HAELT + 10 or froh) and (f // 5) % 2 else 0
        blick = -1 if KOMMT < f < SITZT else 1
        haeschen(bild, x + 20, 10 - ruck - hebt, f, froh=froh)
        schaubaer(bild, x + 27, 10 - ruck - (1 - hebt if froh else hebt), f, blick=blick, froh=froh)
        if f >= SITZT:
            pingu(bild, x + 7, 10 - ruck - (huepft(f, 1, 9)), f, froh=True, schal=(255, 80, 100))
        wagen(bild, x, BLAU, f, faehrt)
        wagen(bild, x + 16, ROT, f, faehrt)
        lok(bild, lx, 13, f, faehrt)
    # der Pinguin kommt zu spät
    if FAEHRT + 4 < f < SPRINGT:
        px = wegpunkt(f, ((FAEHRT + 4, -6), (STEHT, 12), (KOMMT + 14, 12), (HAELT - 10, 8)))
        rennt = f < STEHT
        pingu(bild, px, 13 - ((f // 3) % 2 if rennt else huepft(f, 2, 8) if f > KOMMT + 12 else 0), f, schal=(255, 80, 100), staunt=not rennt)
        if WEG < f < KOMMT + 4:
            tropfen_rollt(bild, round(px) + 3, 9, f, (30, 70, 220))
        if KOMMT + 10 <= f < HAELT - 8:
            ausruf(bild, 17, 1, (226, 40, 60))
    elif SPRINGT <= f < SITZT:
        px, py = wurf((f - SPRINGT) / (SITZT - SPRINGT), 8, 13, x + 7, 10, 1.4)
        pingu(bild, px, max(8, py), f, schal=(255, 80, 100), staunt=True)
        wagen(bild, x, BLAU, f, False)
    if froh and SITZT + 2 <= f < AB + 16:
        herzchen(bild, x + 13, 1, (240, 30, 80))


bilder = sparblende(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208))
