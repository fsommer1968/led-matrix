"""Die Maus klopft spät am Abend an ein stilles Haus, da machen die zwei runden Fenster die Läden auf, und es sind Augen. Um Mitternacht geht die Tür auf wie ein Mund, und heraus rollt sich eine lange gestreifte Tröte, und aus dem Schornstein fliegt Konfetti, und die Maus tutet mit ihrer winzigen Tröte zurück."""
from szene import szene
from _beiwerk import ausruf, herz, note
from _buehne import scheibe, weich
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import nacht

NAME = "troetenhaus"
TITEL = "Das Haus macht Tröt"
MODELL = "Opus 5.6"

WAND, DACH, KANTE = (255, 196, 110), (220, 60, 90), (244, 248, 255)
HX = 17                                                 # Mitte des Hauses
BUNT = ((255, 90, 100), (255, 220, 80), (100, 220, 255), (130, 240, 130), (255, 140, 220))
KOMMT, KLOPFT, WACH, BLICK, TROET, ENDE = 24, 30, 54, 70, (100, 140, 178), 254


def hinten(bild, f, leer):
    nacht(bild, leer, ((38, 3), (46, 1), (55, 4), (62, 2)))


def auge(b, x, y, offen, blick, froh):
    """Rundes Fenster; offen = 0 (Laden zu) bis 1."""
    scheibe(b, x, y, 2.3, (150, 84, 70))
    if froh:
        scheibe(b, x, y, 2.3, (255, 255, 240))
        b.rechteck(x - 1, y - 1, 3, 1, (30, 20, 60))
        b.setze(x - 2, y, (30, 20, 60))
        b.setze(x + 2, y, (30, 20, 60))
        return
    h = round(5 * offen)
    if h >= 1:
        for dy in range(-2, 3):
            if dy >= 3 - h:
                w = 1 if abs(dy) == 2 else 2
                b.rechteck(x - w, y + dy, 2 * w + 1, 1, (255, 255, 240))
        if h >= 3:
            b.rechteck(x + blick - (blick > 0), y, 2, 2, (30, 20, 60))
    else:
        b.rechteck(x - 2, y, 5, 1, (90, 44, 50))


def troete(b, lang, f):
    """Die Tröte kommt aus der Tür: gestreifter Schlauch, vorn eingerollt; lang = Spalten."""
    x0, y = HX + 3, 10
    n = round(lang)
    for k in range(n):
        c = ((255, 80, 110), (255, 226, 90), (110, 210, 255))[((k + 60 - n) // 3) % 3]
        b.rechteck(x0 + k, y, 1, 3, c)
    r = 2.3 if 8 < lang < 24 else 1.4                   # je länger, desto kleiner die Rolle
    if n > 0:
        cx, cy = x0 + n + round(r) - 1, y + 2 - round(r)
        scheibe(b, cx, cy, r, (255, 80, 110))
        b.setze(cx, cy, (255, 226, 90))
        if r > 2:
            b.setze(cx + 1, cy - 1, (255, 226, 90))
            b.setze(cx - 1, cy - 1, (255, 226, 90))


def extra(bild, f, leer):
    b = bild
    # wie weit ist die Tröte draußen?
    lang = 0
    mund = 0
    blaest = False
    for t in TROET[:2]:
        u = f - t
        if -10 <= u < 34:
            mund = 1
        if 0 <= u < 30:
            lang = 25 * (weich(u, 0, 7) - weich(u, 20, 30))
            blaest = u < 20
    # Haus mit Dach und Schornstein
    b.rechteck(HX + 6, 0, 3, 3, (190, 110, 100))
    b.rechteck(HX - 11, 4, 23, 10, WAND)
    for k in range(3):
        b.rechteck(HX - 13 + 3 * k, 4 - k, 27 - 6 * k, 1, DACH)
        b.rechteck(HX - 13 + 3 * k, 4 - k, 3, 1, KANTE)
        b.rechteck(HX + 11 - 3 * k, 4 - k, 3, 1, KANTE)
    b.rechteck(HX - 4, 1, 9, 1, KANTE)
    offen = weich(f, WACH, WACH + 10)
    if f % 58 in (0, 1, 2) and f > WACH + 12:
        offen = 0.2
    blick = 1 if f >= BLICK else 0
    antwort = TROET[2] <= f < TROET[2] + 30
    froh = blaest or f >= TROET[2] + 34 and (f // 12) % 2 == 0
    for x in (HX - 6, HX + 6):
        auge(b, x, 7, offen, blick, froh)
    # die Tür ist der Mund
    if mund:
        b.rechteck(HX - 3, 10, 7, 4, (130, 24, 60))
        b.rechteck(HX - 2, 9, 5, 1, (130, 24, 60))
        if not lang:
            b.rechteck(HX - 2, 12, 5, 2, (255, 80, 110))
    else:
        b.rechteck(HX - 3, 10, 7, 4, (180, 60, 70))
        b.rechteck(HX - 2, 9, 5, 1, (180, 60, 70))
        b.setze(HX + 2, 11, (255, 226, 110))
    if lang > 0.5:
        troete(b, lang, f)
    # Konfetti sprudelt aus dem Schornstein und rieselt neben dem Haus herunter
    for t in TROET[:2] + (TROET[2] + 30,):
        for k in range(14):
            u = f - t - k
            if 0 <= u < 40:
                x = HX + 8 + u * (0.32 + 0.09 * (k % 5))
                y = 1 - 0.12 * u + 0.012 * u * u + (k % 3) * 0.4
                if 0 <= y < 13 and x > HX + 9 and x < 41:
                    b.setze(x, y, BUNT[k % 5])
    # die Maus klopft, weicht zurück und hüpft im Takt
    x = 72 - 38 * weich(f, 0, KOMMT) + 3 * weich(f, WACH + 4, BLICK) + 16 * weich(f, TROET[0] - 12, TROET[0])
    klopft = KLOPFT <= f < WACH - 6 and (f // 5) % 2 == 0
    fertig = f >= TROET[1]
    hops = huepft(f, 2, 10) if blaest or f >= TROET[2] + 34 else 0
    maus(b, x - klopft, 13 - hops, f, links=True, zu_=fertig and (f // 12) % 3 == 0)
    if klopft:
        for dx, dy in ((-5, -4), (-5, -1)):
            b.setze(x + dx + 1, 12 + dy, (255, 240, 150))
    if WACH + 6 <= f < BLICK + 14:
        ausruf(b, 44, 2)
    if antwort:                                         # jetzt trötet die Maus: eine winzige Tröte zurück
        n = round(9 * (weich(f, TROET[2], TROET[2] + 6) - weich(f, TROET[2] + 20, TROET[2] + 30)))
        for k in range(n):
            b.setze(x - 4 - k, 11, ((255, 80, 110), (255, 226, 90))[(k // 2) % 2])
        if n:
            b.rechteck(round(x) - 5 - n, 10, 2, 2, (255, 80, 110))
    if blaest or antwort:
        note(b, f, 50, 2, (255, 235, 120))
        note(b, f + 10, 58, 3, (140, 240, 255))
    if f >= TROET[2] + 40:
        herz(b, 44, 3 + (f // 10) % 2, gross=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 185)
