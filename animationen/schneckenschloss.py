"""Die Maus friert im Schneesturm und klopft an das winzige Haus der Schnecke, ein Türchen geht auf, und drinnen ist auf einmal ein riesiger goldener Saal mit Kronleuchter, Kamin und langer Tafel, an der schon Bär, Hase und Pinguin sitzen und ihr winken. Und draußen steht das winzige Schneckenhaus mit hellen Fensterchen im Schnee, und aus dem Schornstein kommt Rauch."""
from basis import Bild
from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import huepft, weich
from _figurinen import hase, pinguin
from _form import mal
from _gestalten import MAUS, MF, maus
from _manege import herzen, note
from _raffen import gerafft
from _sammelsurium import baerchen, iris
from _stell import zu
from _truhe import gross

NAME = "schneckenschloss"
TITEL = "Das Schloss im Schneckenhaus"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (24, 30, 104), (232, 238, 255), (130, 146, 206)
HAUS, STREIF, LEIB, TUER, LICHT = (232, 90, 70), (255, 190, 110), (250, 216, 150), (110, 40, 60), (255, 236, 130)
WAND, SAEULE, GOLD, BODEN = (150, 44, 84), (255, 214, 120), (255, 200, 60), (206, 130, 80)
SCHALE = ["...hhhhh...", "..hhhhhhh..", ".hhsssshhh.", "hhshhhhshhh", "hhshsshhshh", "hhshshhhshh", "hhshhhhshhh", "hhhsssshhhh", ".hhhhhhhhh.", "..hhhhhhh..", "...hhhhh..."]
KOMMT, KLOPFT, AUF, HINEIN, SAAL, OFFEN, RAUS, ZURUECK, ENDE = 6, 44, 62, 74, 92, 106, 190, 204, 254
HX, HY = 40, 8                                          # Mitte des Schneckenhauses


def draussen(b, f, start):
    b.rechteck(0, 0, 64, 14, NACHT)
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    if start is None:
        return
    spaet = f >= RAUS
    # die Schnecke
    x = HX
    b.rechteck(x - 8, 13, 18, 1, LEIB)
    b.rechteck(x + 6, 9, 3, 5, LEIB)
    s = (f // 16) % 2
    for dx, h in ((6, 4), (9, 5)):
        b.rechteck(x + dx, 9 - h + s + 1, 1, h - s, LEIB)
        b.rechteck(x + dx, 9 - h + s, 1, 1, (30, 20, 60))
    if not zu(f, 50, 9):
        b.setze(x + 7, 10, (30, 20, 60))
    b.setze(x + 8, 11, (240, 90, 110))
    mal(b, x + 0.5, HY + 5, SCHALE, {"h": HAUS, "s": STREIF})
    # das Türchen
    offen = AUF <= f < HINEIN + 12
    b.rechteck(x - 4, 10, 3, 4, LICHT if offen or spaet else TUER)
    if offen:
        b.rechteck(x - 6, 10, 2, 4, TUER)
        for d in range(5):
            b.rechteck(x - 7 - d, 13, 1, 1, (255, 236, 170))
    if spaet:                                           # jetzt ist drinnen Licht
        b.rechteck(x - 3, 5, 2, 2, LICHT)
        b.rechteck(x + 2, 5, 2, 2, LICHT)
        b.rechteck(x + 1, 1, 2, 3, TUER)
        for k in range(3):
            u = (f + 12 * k) % 36
            if u < 24:
                b.rechteck(x + 1 + u // 6, max(0, 1 - u // 12), 2, 1, (200, 206, 240))
        for k in range(2):
            u = (f + 17 * k) % 34
            if u < 26:
                note(b, 29 - 5 * k + (f // 9) % 2, 8 - u // 7, ((255, 235, 110), (130, 240, 255))[k])
    # Schneesturm
    for k in range(11):
        y = (k * 4.1 + f * 0.35) % 15 - 1
        px = (k * 23 + f * (1.3 if not spaet else 0.5)) % 72 - 4
        if y < 13.4 and b.hole(px, y) == NACHT:
            b.setze(px, y, (236, 242, 255))


def tuermaus(b, f):
    """Die Maus kommt frierend heran, klopft und wird an der Tür winzig klein."""
    x = -6 + (HX - 13 + 6) * weich(f, KOMMT, KLOPFT - 4)
    zittert = (f // 2) % 2
    if f < HINEIN:
        klopft = KLOPFT <= f < AUF
        maus(b, x + (0 if klopft else zittert), 13, f, schal=(255, 80, 90))
        if f < KLOPFT:
            tropfen(b, f, x + 3, 7, (170, 220, 255))
        elif klopft and (f // 4) % 2:
            b.setze(x + 4, 11, MF["a"])
            for y in (8, 10):
                b.setze(HX - 7, y, (255, 240, 130))
    elif f < HINEIN + 14:
        p = weich(f, HINEIN, HINEIN + 12)
        if p < 0.97:
            gross(b, x + 9 * p, 13, MAUS, {**MF, "k": (10, 10, 20)}, 1 - 0.55 * p)


def saal(b, f):
    """Der riesige Saal im Inneren."""
    b.rechteck(0, 0, 64, 13, WAND)
    b.rechteck(0, 13, 64, 1, GOLD)
    b.rechteck(0, 14, 64, 2, BODEN)
    for x in (2, 60):                                   # Säulen
        b.rechteck(x, 0, 2, 13, SAEULE)
        b.rechteck(x - 1, 0, 4, 1, GOLD)
    b.rechteck(32, 0, 1, 1, GOLD)                       # der Kronleuchter
    b.rechteck(26, 1, 13, 1, GOLD)
    for k, x in enumerate((26, 29, 32, 35, 38)):
        b.setze(x, 0 if k != 2 else 2, (255, 250, 200) if (f // 5 + k) % 3 else (255, 160, 50))
    b.rechteck(29, 2, 7, 1, GOLD)
    # der Kamin
    b.rechteck(50, 5, 9, 9, (210, 210, 240))
    b.rechteck(49, 4, 11, 1, (240, 240, 255))
    b.rechteck(52, 8, 5, 6, (60, 16, 50))
    for k in range(5):
        h = 2 + (f // 4 + 2 * k) % 3
        b.rechteck(52 + k, 14 - h, 1, h, (255, 120, 30))
        b.setze(52 + k, 13, (255, 220, 80))
    # die Gäste hinter der Tafel
    for n, (wer, x) in enumerate(((baerchen, 20), (hase, 30), (pinguin, 40))):
        wer(b, x, 11 - huepft(f + 5 * n, 1, 9), f, froh=True)
    b.rechteck(15, 10, 31, 1, (255, 255, 255))
    b.rechteck(15, 11, 31, 1, (220, 226, 250))
    for k, x in enumerate(range(16, 46, 3)):
        b.setze(x, 12, (220, 226, 250))
    b.rechteck(16, 12, 1, 2, (120, 60, 60))
    b.rechteck(44, 12, 1, 2, (120, 60, 60))
    for x, c in ((25, (240, 60, 90)), (35, (120, 220, 110))):
        b.rechteck(x - 1, 9, 3, 1, c)
        b.setze(x, 8, (255, 235, 120))
    # die Maus tritt ein und staunt
    x = 2 + 7 * weich(f, SAAL + 2, OFFEN + 8)
    hoch = huepft(f, 3, 9) if f >= OFFEN + 34 else 0
    maus(b, x, 13 - hoch, f, schal=(255, 80, 90))
    if OFFEN + 6 <= f < OFFEN + 30:
        ausruf(b, 13, 2)
    if f >= OFFEN + 36:
        herzen(b, f, OFFEN + 36, ((45, 4),), farbe=(255, 130, 170))


def hinten(bild, f, leer):
    draussen(leer, 0, None)
    if f < OFFEN:
        draussen(bild, f, True)
        tuermaus(bild, f)
    if SAAL <= f < ZURUECK:
        neu = Bild()
        saal(neu, f)
        if f >= RAUS:                                   # der Kreis schließt sich, und wir sind wieder draußen
            alt = neu
            neu = Bild()
            draussen(neu, f, True)
            bild.px = neu.px
            iris(bild, alt, HX - 3, 11, 48 * (1 - weich(f, RAUS, ZURUECK)))
        else:
            iris(bild, neu, HX - 3, 11, 48 * weich(f, SAAL, OFFEN))
    elif f >= ZURUECK:
        draussen(bild, f, True)
        if f >= ZURUECK + 6:
            herzen(bild, f, ZURUECK + 6, ((54, 6),), farbe=(255, 110, 160))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten), 200)
