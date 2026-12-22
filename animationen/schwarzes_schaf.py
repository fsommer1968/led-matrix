"""Beim Versteckspiel im Schnee sieht man von den weißen Schafen nur die Augen, das schwarze wird jedes Mal sofort gefunden und lässt den Kopf hängen. Da geht die Sonne unter, nun leuchten die weißen Schafe in der dunklen Nacht, und vom schwarzen sieht man nur noch zwei lachende Augen."""
from basis import mischen
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import kind
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "schwarzes_schaf"
TITEL = "Das schwarze Schaf"
MODELL = "Opus 5.6"

TAG, NACHT = (196, 212, 248), (10, 10, 38)
WOLLE, GESICHT = (244, 246, 255), (200, 208, 236)
SCHWARZ, GRAU = (18, 16, 40), (120, 116, 160)
AUGE = (24, 18, 48)
SCHAF = ["..wwww....", ".wwwwwwgg.", "wwwwwwkgkg", "wwwwwwgggg", "wwwwwwwgg.", ".wwwwwww..", "..g...g..."]
TRAURIG = ["..wwww....", ".wwwwww...", "wwwwwwwgg.", "wwwwwwgggg", "wwwwwwkgkg", ".wwwwwwgg.", "..g...g..."]
FROH = ["..wwww....", ".wwwwwwgg.", "wwwwwwgggg", "wwwwwwkgkg", "wwwwwwwgg.", ".wwwwwww..", "..g...g..."]
WEISSE = ((21, 13), (47, 13), (59, 10))                 # Mitte und Fußzeile der weißen Schafe
ZAEHLT1, SUCHT1, FUND1, ZAEHLT2, SUCHT2, FUND2, ABEND, DUNKEL, SUCHT3, LACHT, ENDE = 6, 30, 46, 76, 92, 104, 122, 146, 156, 206, 254


def nacht(f):
    return weich(f, ABEND, DUNKEL)


def hinten(bild, f, leer):
    n = nacht(f)
    bild.rechteck(0, 0, 64, 16, mischen(TAG, NACHT, n))
    leer.rechteck(0, 0, 64, 16, TAG)
    # die Sonne sinkt, der Mond kommt herauf
    if f < DUNKEL:
        y = 3 + 6 * n
        scheibe(bild, 33 + 8 * n, y, 2.4, mischen((255, 214, 70), NACHT, max(0, n * 1.5 - 0.5)))
    if n > 0.5:
        q = weich(f, DUNKEL - 10, DUNKEL + 8)
        grund = mischen(TAG, NACHT, n)
        scheibe(bild, 30, 2, 1.8, mischen(grund, (255, 236, 160), q))
        for x, y in ((14, 2), (43, 3), (54, 1)):
            bild.setze(x, y, mischen(grund, (200, 206, 250), q))


def schaf(bild, x, y, f, farbe, gesicht, grund, sieht, muster=SCHAF, versatz=0, links=False, auge=AUGE):
    """Schaf; sieht = 0: ganz in der Farbe des Grundes, nur die Augen bleiben."""
    z = list(muster)
    blinzelt = zu(f, 46, 8 + versatz)
    farben = {"w": mischen(grund, farbe, sieht), "g": mischen(grund, gesicht, sieht)}
    farben["k"] = farben["g"] if blinzelt else auge
    mal(bild, x, y, z, farben, links)


def kind_ort(f):
    """(x, geht?, nach links?, hält sich die Augen zu?)"""
    if f < SUCHT1:
        return 6, False, False, f > ZAEHLT1
    if f < FUND1:
        return 6 + 19 * weich(f, SUCHT1, FUND1), True, False, False
    if f < ZAEHLT2 - 12:
        return 25, False, False, False
    if f < ZAEHLT2:
        return 25 - 19 * weich(f, ZAEHLT2 - 12, ZAEHLT2), True, True, False
    if f < SUCHT2:
        return 6, False, False, True
    if f < FUND2:
        return 6 + 19 * weich(f, SUCHT2, FUND2), True, False, False
    if f < ABEND:
        return 25, False, False, False
    if f < SUCHT3:
        return 25 - 19 * weich(f, ABEND, DUNKEL), f < DUNKEL, True, f > DUNKEL - 4
    return 6, False, False, False


def extra(bild, f, leer):
    n = nacht(f)
    grund = mischen(TAG, NACHT, n)
    sieht_w = 0.0 if n < 0.3 else min(1, (n - 0.3) / 0.6)
    # hinten das kleine, dann die anderen weißen: bei Tag nur Augen
    for k, (x, y) in enumerate(sorted(WEISSE, key=lambda q: q[1])):
        gefunden = f > SUCHT3 + 10 + 10 * k
        schaf(bild, x + (0 if not (gefunden and f < SUCHT3 + 40) else (f // 3) % 2), y, f, WOLLE, GESICHT, grund, sieht_w, FROH if (f // 16 + k) % 3 == 0 and n < 0.2 else SCHAF, 7 * k, links=x > 40)
    # das schwarze
    traurig = FUND1 + 6 < f < ZAEHLT2 - 6 or FUND2 + 6 < f < ABEND + 10
    hopp = huepft(f, 3, 9) if f > LACHT else 0
    sieht_s = 1 - max(0, min(1, (n - 0.3) / 0.6))
    x = 38
    if f < DUNKEL + 4:
        z = TRAURIG if traurig else SCHAF
        schaf(bild, x, 13, f, SCHWARZ, GRAU, grund, sieht_s, z, 20, links=True, auge=(255, 255, 255) if not traurig else (30, 24, 56))
    else:                                               # nur noch zwei lachende Augen
        ax, ay = x - 4, 9 - hopp
        lacht = f > SUCHT3 + 34 and (f // 9) % 2 or f > LACHT
        for s in (0, 3):
            if zu(f, 40, 20):
                continue
            if lacht:
                s = s * 4 // 3
                bild.setze(ax + s, ay, (255, 250, 190))
                bild.setze(ax + s + 1, ay - 1, (255, 250, 190))
                bild.setze(ax + s + 2, ay, (255, 250, 190))
            else:
                bild.rechteck(ax + s, ay - 1, 2, 2, (255, 250, 190))
    # das Kind sucht
    kx, geht, links, zu_ = kind_ort(f)
    zeigt = FUND1 <= f < FUND1 + 20 or FUND2 <= f < FUND2 + 14
    kind(bild, kx, 13 - (huepft(f, 2, 8) if zeigt else 0), f, geht=geht, links=links)
    if zu_:                                             # Hände vor den Augen
        bild.rechteck(round(kx) - 2, 9, 4, 2, (255, 214, 180))
        bild.rechteck(round(kx) - 2, 10, 4, 1, (225, 170, 135))
    if zeigt:
        h = 13 - huepft(f, 2, 8) - 3
        bild.rechteck(round(kx) + 3, h, 3, 1, (245, 200, 165))
    # Zeichen in kräftigen Farben, die auch auf Weiß gut zu sehen sind
    def ausruf(x, y, c):
        bild.rechteck(x, y, 1, 3, c)
        bild.setze(x, y + 4, c)
    if FUND1 <= f < FUND1 + 16 or FUND2 <= f < FUND2 + 14:
        ausruf(round(kx) + 1, 0, (225, 40, 60))
    for k, (x2, y2) in enumerate(sorted(WEISSE)):       # nachts findet es die weißen auf einen Blick
        t = SUCHT3 + 8 + 9 * k
        if t <= f < t + 14:
            ausruf(x2, y2 - 12 if y2 - 12 >= 0 else 0, (255, 220, 60))


bilder = gerafft(szene("kammer", [], [eff("frage", SUCHT3 + 42, 40, 6, 0)], ende=ENDE, hinten=hinten, extra=extra), 236)
