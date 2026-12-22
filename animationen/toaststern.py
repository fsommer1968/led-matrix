"""Dem Christbaum fehlt der Stern, die Maus steckt eine Scheibe Brot in den Toaster, sie springt heraus und landet genau im Maul des Katers. Da knabbert die Maus die nächste Scheibe zurecht, bis sie fünf Zacken hat, und diesmal fliegt sie in hohem Bogen goldbraun auf die Baumspitze und leuchtet."""
from szene import szene
from _beiwerk import herz, tropfen
from _buehne import huepft, weich
from _figurinen import bogen
from _form import glanz, mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer
from _truhe import baumlicht, katersitzt

NAME = "toaststern"
TITEL = "Der Stern aus dem Toaster"
MODELL = "Opus 5.6"

WAND = (26, 58, 120)
TX, BAUM, KX, MX = 25, 54, 39, 10                       # Toaster, Baum, Kater, Maus
KRUSTE, WEICH_, BRAUN_T = (206, 120, 50), (255, 226, 160), (240, 160, 70)
BROT = [".kkk.", "kwwwk", "kwwwk", "kwwwk", "kkkkk"]
STUFEN = (BROT, [".kkk.", "kwwwk", "kwwwk", ".wwwk", "kk.kk"], ["..k..", "kwwwk", "kwwwk", ".wwwk", "kk.kk"], ["..k..", "kkwkk", ".kwk.", ".kwk.", "k...k"])
STERN = ["..k..", "kkwkk", ".kwk.", ".kwk.", "k...k"]
DENKT, HIN1, REIN1, POP1, MAMPF, NAGT, REIN2, POP2, SITZT, ENDE = 6, 34, 44, 66, 84, 104, 140, 164, 186, 248


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):                              # der Tisch
        b.rechteck(3, 11, 30, 1, (226, 150, 90))
        b.rechteck(5, 12, 2, 2, (166, 96, 60))
        b.rechteck(29, 12, 2, 2, (166, 96, 60))


def brot(b, x, y, zeilen=BROT, getoastet=False, licht=False):
    fb = {"k": KRUSTE, "w": BRAUN_T if getoastet else WEICH_}
    if licht:
        fb = {"k": (255, 205, 50), "w": (255, 250, 200)}
    mal(b, x + 0.5, y + 2, zeilen, fb)


def toaster(b, f, unten):
    glueht = REIN1 <= f < POP1 or REIN2 <= f < POP2
    w = (f // 2) % 2 if glueht and (f - REIN1 > 12 if f < POP1 else f - REIN2 > 14) else 0
    x = TX + w
    b.rechteck(x - 4, 6, 9, 5, (232, 60, 84))
    b.rechteck(x - 5, 7, 11, 4, (232, 60, 84))
    b.rechteck(x - 3, 6, 7, 1, (255, 190, 60) if glueht else (90, 20, 50))
    b.rechteck(x - 4, 9, 9, 1, (255, 170, 180))
    b.rechteck(x + 6, 7 + (2 if unten else 0), 1, 2, (240, 240, 255))


def extra(bild, f, leer):
    fertig = f >= SITZT
    baumlicht(bild, BAUM, 4, 12, f, voll=fertig)
    # der Kater unter dem Baum
    if POP1 + 4 <= f < MAMPF:
        katersitzt(bild, KX, 13, f, augen="weit", maul="auf")
    elif MAMPF <= f < NAGT:                             # er kaut
        katersitzt(bild, KX, 13, f, augen="zu", maul="zunge" if (f // 4) % 2 else "zu")
    elif POP2 <= f < SITZT + 14:
        katersitzt(bild, KX, 13, f, augen="weit", nickt=1 if f < SITZT else 0)
    else:
        katersitzt(bild, KX, 13, f, augen="links" if f < POP1 else "zu" if fertig and (f // 9) % 2 else "auf")
    # Scheiben, die hineingleiten oder herausspringen, stecken hinter dem Toaster
    if REIN1 - 6 <= f < REIN1:
        brot(bild, TX, 3 + (f - REIN1 + 6))
    if REIN2 - 6 <= f < REIN2:
        brot(bild, TX, 3 + (f - REIN2 + 6), STERN)
    if REIN1 <= f < POP1:                               # oben schaut noch ein Stück heraus
        brot(bild, TX + ((f // 2) % 2 if f - REIN1 > 12 else 0), 6, getoastet=f - REIN1 > 12)
    if REIN2 <= f < POP2:
        brot(bild, TX + ((f // 2) % 2 if f - REIN2 > 14 else 0), 6, STERN, getoastet=f - REIN2 > 14)
    toaster(bild, f, REIN1 <= f < POP1 or REIN2 <= f < POP2)
    # die Maus auf dem Tisch
    x, y = MX, 10
    if HIN1 <= f < REIN1 - 6:
        x = MX + 5 * weich(f, HIN1 - 4, REIN1 - 7)
    elif REIN1 - 6 <= f < REIN1 + 10:
        x = MX + 5 - 5 * weich(f, REIN1, REIN1 + 10)
    elif REIN2 - 16 <= f < REIN2:
        x = MX + 5 * weich(f, REIN2 - 16, REIN2 - 7)
    elif REIN2 <= f < REIN2 + 10:
        x = MX + 5 - 5 * weich(f, REIN2, REIN2 + 10)
    if fertig:
        y -= huepft(f, 2, 9)
    nagt = NAGT <= f < NAGT + 20
    maus(bild, x + (1 if nagt and (f // 3) % 2 else 0), y, f, zu_=fertig and (f // 9) % 2 == 1)
    if DENKT <= f < HIN1 - 4:                           # sie denkt an den Stern
        bild.rechteck(2, 0, 9, 1, (225, 232, 255))
        bild.rechteck(1, 1, 11, 4, (225, 232, 255))
        bild.setze(9, 5, (225, 232, 255))
        mal(bild, 6.5, 4, ["..y..", "yyyyy", ".yyy.", ".y.y."], {"y": (240, 150, 0)})
    if HIN1 - 4 <= f < REIN1 - 6:
        brot(bild, round(x) + 6, 6)
    if NAGT - 6 <= f < REIN2 - 6:
        n = 0 if f < NAGT + 5 else 1 if f < NAGT + 11 else 2 if f < NAGT + 17 else 3
        brot(bild, round(x) + 6, 6, STUFEN[n])
        if nagt:                                        # Krümel
            for k in range(3):
                u = (f + 4 * k) % 12
                bild.setze(round(x) + 5 + k + u // 5, min(10, 7 + u // 3), WEICH_)
    if MAMPF <= f < NAGT - 6:
        tropfen(bild, f, round(x) + 3, 4)
    # der erste Toast fliegt dem Kater ins Maul
    if POP1 <= f < MAMPF:
        px, py = bogen((f - POP1) / (MAMPF - POP1), TX, 4, KX, 8, 3)
        brot(bild, px, max(2, py), getoastet=True)
    if POP2 <= f < SITZT:
        px, py = bogen((f - POP2) / (SITZT - POP2), TX, 4, BAUM, 3, 2)
        brot(bild, px, max(2, py), STERN, getoastet=True)
    elif fertig:
        an = f - SITZT > 6
        brot(bild, BAUM, 2, STERN, getoastet=True, licht=an)
        if an:
            glanz(bild, f, BAUM - 6, 2, (255, 235, 140))
            glanz(bild, f + 9, BAUM + 6, 3, (255, 235, 140))
        if f > SITZT + 12:
            herz(bild, 26, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
