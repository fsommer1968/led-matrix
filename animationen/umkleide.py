"""Die kahle kleine Tanne verschwindet in der Umkleidekabine, der Vorhang geht zu und wieder auf, da steht sie mit Schwimmring, Sonnenhut und Sonnenbrille da, und die Maus schüttelt den Kopf. Beim zweiten Mal trägt sie Zylinder und Schnurrbart, wieder nichts, da leuchtet es hinter dem Vorhang, er geht auf, und sie strahlt über und über mit Lichtern und Stern."""
from szene import szene
from _buehne import huepft, weich
from _figurinen import pinguin
from _form import mal, tannenbaum
from _gestalten import maus
from _kramladen import kreuz
from _manege import herzen
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "umkleide"
TITEL = "In der Umkleidekabine"
MODELL = "Opus 5.6"

WAND = (74, 58, 140)
INNEN, POSTEN = (255, 232, 190), (255, 200, 60)
ROT, ROT_D = (232, 40, 70), (170, 20, 50)
X, LI, RE = 32, 21, 43                                  # Mitte und Pfosten der Kabine
ZU1, AUF1, ZU2, AUF2, ZU3, GLANZ, AUF3, ENDE = 24, 46, 84, 106, 144, 158, 176, 254
LAMPEN = ((255, 70, 80), (255, 225, 60), (90, 190, 255), (255, 130, 230), (255, 160, 40))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def vorhang(f):
    """0 = offen, 1 = geschlossen."""
    p = 0
    for zu_, auf in ((ZU1, AUF1), (ZU2, AUF2), (ZU3, AUF3)):
        p = max(p, weich(f, zu_, zu_ + 8) - weich(f, auf, auf + 8))
    return p


def tanne(b, f, art):
    """Die Tanne mit Füßen und Gesicht, Spitze in Zeile 4."""
    b.rechteck(X - 3, 12, 2, 2, (190, 110, 60))
    b.rechteck(X + 2, 12, 2, 2, (190, 110, 60))
    tannenbaum(b, X, 4, 11, stamm=False)
    k = (16, 24, 40)
    if art == "bad":
        b.rechteck(X - 3, 8, 3, 2, k)                   # die Sonnenbrille
        b.rechteck(X + 1, 8, 3, 2, k)
        b.rechteck(X - 4, 8, 9, 1, k)
        b.setze(X - 2, 8, (150, 200, 255))
        b.setze(X + 2, 8, (150, 200, 255))
        b.rechteck(X - 2, 5, 5, 1, (255, 120, 60))      # der Sonnenhut
        b.rechteck(X - 2, 4, 5, 1, (255, 205, 60))
        b.rechteck(X - 1, 3, 3, 1, (255, 205, 60))
        b.rechteck(X - 5, 6, 11, 1, (255, 205, 60))
        for dx in range(-7, 8):                         # der Schwimmring
            c = (255, 90, 160) if ((dx + 8) // 3) % 2 else (255, 255, 255)
            b.setze(X + dx, 11, c)
            if abs(dx) < 7:
                b.setze(X + dx, 12, c)
        return
    if zu(f, 46, 6):
        b.rechteck(X - 3, 9, 2, 1, k)
        b.rechteck(X + 2, 9, 2, 1, k)
    else:
        b.rechteck(X - 3, 9, 2, 1, (255, 255, 255))
        b.rechteck(X + 2, 9, 2, 1, (255, 255, 255))
        b.setze(X - 2, 9, k)
        b.setze(X + 2, 9, k)
    if art == "kahl":
        b.rechteck(X - 1, 11, 3, 1, k)                  # ein ernster Mund
    elif art == "herr":
        mal(b, X + 0.5, 11, [".mmm.mmm.", "mm.....mm"], {"m": (250, 250, 255)})
        b.rechteck(X - 2, 1, 5, 4, (110, 60, 200))
        b.rechteck(X - 2, 4, 5, 1, (255, 200, 60))
        b.rechteck(X - 4, 5, 9, 1, (110, 60, 200))
    else:
        b.setze(X - 2, 10, k)
        b.setze(X + 2, 10, k)
        b.rechteck(X - 1, 11, 3, 1, k)
        for n, (dx, y) in enumerate(((0, 6), (-3, 7), (3, 7), (-5, 10), (5, 10), (-6, 11), (6, 11), (-4, 11), (4, 11))):
            b.setze(X + dx, y, LAMPEN[(n + f // 10) % 5])
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, -1), (0, 1)) + (((2, 0), (-2, 0)) if (f // 6) % 2 else ()):
            b.setze(X + dx, 3 + dy, (255, 225, 60))


def extra(bild, f, leer):
    art = "kahl" if f < ZU1 + 10 else "bad" if f < ZU2 + 10 else "herr" if f < ZU3 + 10 else "licht"
    bild.rechteck(LI + 1, 1, RE - LI - 1, 13, INNEN if art != "licht" else (22, 26, 104))
    tanne(bild, f, art)
    p = vorhang(f)
    breit = round(2 + 9 * p)
    glueht = GLANZ <= f < AUF3 + 8
    for k in range(breit):
        for x in (LI + 1 + k, RE - 1 - k):
            c = ROT if (k + (1 if x > X else 0)) % 3 else ROT_D
            if glueht and k >= breit - 3 and (f // 4) % 2:
                c = (255, 220, 120)
            bild.rechteck(x, 1, 1, 12, c)
    if 0.2 < p and not glueht and (f // 3) % 2 and p == 1:       # drinnen wird sich umgezogen
        bild.rechteck(X - 5 + (f % 10), 9, 1, 3, ROT_D)
    bild.rechteck(LI, 0, RE - LI + 1, 1, POSTEN)
    bild.rechteck(LI, 0, 1, 14, POSTEN)
    bild.rechteck(RE, 0, 1, 14, POSTEN)
    if glueht:                                          # es leuchtet hinter dem Vorhang
        for k in range(5):
            if (f // 4 + k) % 2:
                for q in range(3):
                    bild.setze(LI - 2 - q, 2 + 2 * k, (255, 225, 110))
                    bild.setze(RE + 2 + q, 2 + 2 * k, (255, 225, 110))
    # Pinguin und Maus schauen zu
    nein = AUF1 + 10 <= f < ZU2 or AUF2 + 10 <= f < ZU3
    ja = f >= AUF3 + 8
    dreht = nein and (f // 6) % 2
    pinguin(bild, 9, 13 - (huepft(f, 2, 9) if ja else 0), f, links=bool(dreht), froh=ja)
    maus(bild, 53, 13 - (huepft(f + 5, 1, 7) if ja else 0), f, links=not dreht)
    if nein:
        kreuz(bild, 9, 2)
        kreuz(bild, 53, 3)
    if ja:
        herzen(bild, f, AUF3 + 12, ((15, 3), (46, 3)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
