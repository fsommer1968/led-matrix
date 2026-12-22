"""Am Christbaum hängt ein großer roter Apfel, die Maus will hineinbeißen, da schaut ein Wurm mit Zipfelmütze heraus. Er richtet sich ein, erst leuchtet ein Fenster, dann eine Tür, dann raucht ein Schornstein, und die Maus klopft höflich an."""
from szene import eff, szene
from _buehne import weich
from _form import oval
from _stell import platzer, stell, zimmer, zu

NAME = "wurmapfel"
TITEL = "Das Apfelhaus"
MODELL = "Opus 5.6"

WAND = (24, 44, 96)
APFEL, APFEL_H, APFEL_D = (225, 20, 40), (255, 130, 130), (150, 5, 30)
ZWEIG, ZWEIG_H, STIEL = (0, 120, 50), (40, 180, 85), (130, 80, 35)
WURM, WURM_D, LOCH = (170, 240, 80), (95, 180, 45), (70, 0, 20)
LICHT, TUER, KRANZ = (255, 215, 80), (120, 60, 25), (40, 190, 80)
AX, AY = 40, 8                                          # Mitte des Apfels
KOMMT, BEISST, RAUS, WEG, FENSTER, TUERE, KAMIN, KLOPFT, OFFEN, FREUT, ENDE = 6, 38, 46, 84, 104, 126, 148, 180, 198, 208, 244


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        b.rechteck(20, 0, 44, 1, ZWEIG)                 # der Zweig
        for x in range(21, 64, 3):
            b.rechteck(x, 1, 2, 1, ZWEIG_H if x % 2 else ZWEIG)
        apfel(b)


def apfel(b):
    b.rechteck(AX, 0, 1, 3, STIEL)
    oval(b, AX, AY, 7, 5.4, APFEL)
    b.setze(AX, 2, APFEL_D)
    b.rechteck(AX - 1, 3, 3, 1, APFEL_D)
    b.rechteck(AX - 5, 5, 2, 2, APFEL_H)
    b.rechteck(AX - 3, 4, 1, 1, APFEL_H)
    b.rechteck(AX - 4, 13, 9, 1, APFEL_D)
    b.rechteck(AX + 1, 1, 3, 1, ZWEIG_H)                # ein Blatt


def kopf(bild, x, y, links=True, auge=True):
    """Wurmkopf 4×3 mit roter Zipfelmütze, linke obere Ecke bei (x, y)."""
    bild.rechteck(x, y, 4, 3, WURM)
    bild.setze(x + 1 if links else x + 2, y + 1, (10, 25, 10) if auge else WURM_D)
    bild.setze(x + (0 if links else 3), y + 2, (230, 90, 90))
    bild.rechteck(x, y - 1, 4, 1, (255, 255, 255))
    bild.rechteck(x + 1, y - 2, 3, 1, (255, 40, 60))
    bild.setze(x + (4 if links else -1), y - 2, (255, 255, 255))


def wurm(bild, f):
    if f < RAUS:
        return
    if f < WEG + 8:                                     # links heraus und nach oben gereckt
        p = weich(f, RAUS, RAUS + 10) * (1 - weich(f, WEG, WEG + 8))
        bild.rechteck(33, 7, 2, 3, LOCH)
        if p <= 0.05:
            return
        n = round(6 * p)
        bild.rechteck(34 - n, 7, n, 3, WURM)
        for k in range(1, n, 2):
            bild.rechteck(34 - k, 9, 1, 1, WURM_D)
        if n >= 5:
            w = (f // 8) % 2 if f > RAUS + 14 else 0    # er nickt
            kopf(bild, 27, 5 + w, True, not zu(f, 30))
        elif n >= 2:
            kopf(bild, 33 - n, 7)
    elif f < TUERE:
        bild.rechteck(33, 7, 2, 3, LOCH)


def haus(bild, f):
    if f >= FENSTER:                                    # rechts oben ein Fenster
        bild.rechteck(41, 5, 5, 4, (255, 255, 255))
        innen = LICHT if f >= FENSTER + 6 else LOCH
        bild.rechteck(42, 5, 4, 3, innen)
        if f >= KAMIN + 12 and f < OFFEN:               # er schaut hinaus
            kopf(bild, 42, 6, True, not zu(f, 40))
            bild.rechteck(41, 8, 5, 1, (255, 255, 255))
        else:
            bild.rechteck(43, 5, 1, 3, (255, 255, 255))
    if f >= TUERE:                                      # links unten die Tür
        bild.rechteck(34, 7, 5, 7, (255, 255, 255))
        if f < OFFEN:
            bild.rechteck(35, 8, 3, 6, TUER)
            for dx, dy in ((0, 0), (1, -1), (2, 0), (1, 1)):    # ein Türkranz
                bild.setze(35 + dx, 10 + dy, KRANZ)
            bild.setze(36, 11, (255, 60, 60))
        else:
            bild.rechteck(35, 8, 3, 6, LICHT)
    if f >= KAMIN:
        bild.rechteck(43, 1, 3, 3, (200, 90, 60))
        bild.rechteck(42, 1, 5, 1, (255, 255, 255))
    if f >= OFFEN:                                      # er kommt an die Tür
        n = round(5 * weich(f, OFFEN + 2, OFFEN + 12))
        if n:
            bild.rechteck(36 - n + 1, 11, n + 1, 3, WURM)
            nick = 1 if f >= FREUT and (f // 7) % 2 else 0
            kopf(bild, 35 - n, 9 + nick, True, not zu(f, 34))


def rauch(bild, f):
    if f >= KAMIN + 6:                                  # Rauch zieht vor dem Zweig nach rechts
        for k in range(3):
            u = (f + 9 * k) % 27
            bild.rechteck(46 + u // 2, 1 - (u > 14), 2, 1, (190, 195, 215) if u < 18 else (110, 120, 160))


def maus(bild, f):
    x, y, h = 21, 13, "steht"
    if f < BEISST - 6:
        x = -6 + 27 * weich(f, KOMMT, BEISST - 10)
        h = "geht" if f < BEISST - 10 else "steht"
    elif f < RAUS:                                      # Mund auf …
        x = 21 + 6 * weich(f, BEISST - 6, BEISST + 4)
    elif f < RAUS + 14:                                 # … und schnell zurück
        p = weich(f, RAUS, RAUS + 8)
        x, y, h = 27 - 11 * p, 13 - 16 * p * (1 - p), "schreck"
    elif f < KLOPFT - 16:
        x = 16
    else:
        x = 16 + 9 * weich(f, KLOPFT - 16, KLOPFT - 2)
        h = "geht" if f < KLOPFT - 2 else "steht"
        if KLOPFT <= f < OFFEN:                         # klopf, klopf
            x += 3 if (f // 4) % 2 else 1
        elif f >= OFFEN:
            x = 25 - 5 * weich(f, OFFEN, OFFEN + 10)
            if f >= FREUT and (f // 7) % 2 == 0:
                y -= 1
    stell(bild, "maeuschen", x, y, h, f // 4)


def extra(bild, f, leer):
    haus(bild, f)
    wurm(bild, f)
    rauch(bild, f)
    platzer(bild, f, FENSTER, 43, 6, (255, 170, 170), 6, 8)
    platzer(bild, f, TUERE, 36, 10, (255, 170, 170), 6, 8)
    platzer(bild, f, KAMIN, 44, 2, (255, 170, 170), 5, 8)
    maus(bild, f)


bilder = szene("kammer", [], [eff("ausruf", RAUS + 2, 14, 16, 1), eff("frage", FENSTER + 2, 16, 17, 1), eff("herz", FREUT + 4, 28, 24, 4)], ende=ENDE, hinten=hinten, extra=extra)
