"""Die Maus dreht mit dem Zauberstab ihren Hut um und holt eine rote Kugel heraus und dann einen Stern. Dann schaut etwas Grünes heraus, und das wächst und wächst, bis ein ganzer Christbaum in dem kleinen Hut steht. Die Kugel und der Stern springen hinauf, und der Bär hüpft vor Staunen."""
from szene import szene
from _beiwerk import ausruf
from _form import tannenbaum
from _gestalten import huepft, maus, wurf
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rumpelkammer import lampen, zauberhut
from _schelme import buehne
from _setzkasten import herzchen
from _spielkiste import ball
from _wunderkammer import schaubaer

NAME = "baum_aus_dem_hut"
TITEL = "Was steckt noch alles in dem Hut?"
MODELL = "Opus 5.6"

WAND = (36, 30, 96)
HX = 26
Z0, DREH, Z1, KUGEL, Z2, STERN, Z3, WAECHST, GROSS, DRAUF, ENDE = 14, 22, 42, 52, 78, 88, 114, 124, 168, 182, 256
KX, SX = 40, 40


def hinten(bild, f, leer):
    buehne(bild, leer, WAND)


def kugel(b, x, y):
    ball(b, x, y + 2, (250, 40, 60))
    b.setze(round(x) - 1, round(y) - 2, (255, 214, 60))


def stern(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 2, y, 5, 1, (255, 214, 60))
    b.rechteck(x, y - 2, 1, 5, (255, 214, 60))
    b.rechteck(x - 1, y - 1, 3, 3, (255, 214, 60))
    b.setze(x, y, (255, 250, 210))


def extra(bild, f, leer):
    froh = f >= DRAUF + 12
    # der Baum wächst aus der Öffnung (Zeile 8) nach oben
    p = wegpunkt(f, ((WAECHST, 0), (WAECHST + 16, 0.35), (WAECHST + 24, 0.35), (GROSS, 1)))
    oben = 8 - round(7 * p)
    if p > 0:
        halb = (0, 1, 2, 3, 2, 4, 5)                 # nur der Teil über dem Hutrand ist zu sehen
        for k in range(8 - oben):
            w = halb[k]
            bild.rechteck(HX - w, oben + k, 2 * w + 1, 1, (0, 145, 60))
            if halb[k] in (3, 5):
                bild.setze(HX - w, oben + k, (40, 190, 90))
                bild.setze(HX + w, oben + k, (40, 190, 90))
    if froh:
        lampen(bild, ((HX - 2, 4), (HX + 2, 4), (HX - 3, 6), (HX + 3, 6), (HX + 4, 7), (HX - 4, 7)), f)
    # Kugel und Stern: aus dem Hut heraus, später auf den Baum
    if KUGEL <= f:
        if f < DRAUF:
            x, y = wurf(min(1, (f - KUGEL) / 16), HX, 6, KX, 11, 1.6)
        else:
            x, y = wurf(min(1, (f - DRAUF) / 12), KX, 11, HX - 2, 5, 0.8)
        if f - KUGEL < 3:
            y = 6
        if f < DRAUF + 12:
            kugel(bild, x, y)
        else:                                           # am Baum hängt sie kleiner, damit man ihn noch sieht
            bild.rechteck(HX - 2, 5, 2, 2, (250, 40, 60))
    if STERN <= f:
        if f < DRAUF + 4:
            x, y = wurf(min(1, (f - STERN) / 16), HX, 6, SX + 6, 11, 1.4)
        else:
            x, y = wurf(min(1, (f - DRAUF - 4) / 12), SX + 6, 11, HX, 2, 0.3)
        stern(bild, x, max(2, y))
    ruckt = 0
    for t in (KUGEL, STERN):
        if t - 6 <= f < t:
            ruckt = (f // 2) % 2
    if WAECHST - 8 <= f < GROSS:
        ruckt = (f // 3) % 2
    if f < DREH:
        zauberhut(bild, HX, 13, False)
    elif f < DREH + 14:                                 # er springt hoch und kommt umgedreht wieder herunter
        u = (f - DREH) / 14
        zauberhut(bild, HX, 13 - round(4 * 5 * u * (1 - u)), u > 0.5)
    else:
        zauberhut(bild, HX + ruckt, 13)
    # die Maus mit dem Zauberstab
    schwingt = any(t <= f < t + 10 for t in (Z0, Z1, Z2, Z3))
    mx = 13
    hop = huepft(f, 2, 9) if froh else 0
    maus(bild, mx, 13 - hop, f, schal=(255, 214, 60))
    wx, wy = (18, 6) if schwingt and (f // 3) % 2 else (18, 8)
    bild.linie(mx + 2, 12 - hop, wx - 1, wy - hop + 1, (190, 150, 255))
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):  # ein Stern an der Spitze
        bild.setze(wx + dx, wy - hop + dy, (255, 226, 80))
    if schwingt:                                        # Funken am Stab
        for k in range(3):
            bild.setze(wx + (3, 0, 2)[k], wy - 2 - (f // 2 + k) % 3, (255, 240, 180))
    # der Bär schaut zu
    staunt = WAECHST + 4 <= f < DRAUF
    schaubaer(bild, 54, 13 - (huepft(f, 2, 9) if froh or KUGEL + 14 < f < KUGEL + 30 or STERN + 14 < f < STERN + 30 else 0), f, blick=-1, staunt=staunt, froh=froh)
    if WAECHST + 26 <= f < GROSS + 8:
        ausruf(bild, 54, 1)
    if f > DRAUF + 24:
        herzchen(bild, 44, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
