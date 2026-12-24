"""In dem großen dunklen Haus geht ein Fenster nach dem anderen an, und alle zusammen leuchten sie wie ein Christbaum. Nur ganz oben, wo der Stern hingehört, bleibt es dunkel, denn dort schläft der kleine Bär. Da wirft die Maus einen Schneeball an seine Scheibe, er macht verschlafen das Licht an, und der Baum hat seinen Stern."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _figurinen import stern
from _form import mal, oval
from _fundstuecke import mischbild
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, herzchen, lupe
from _stoeberkiste import BRAUN, DUNKEL, HELL
from _zutaten import zett
from basis import Bild

NAME = "hochhausbaum"
TITEL = "Der Christbaum aus Fenstern"
MODELL = "Opus 5.6"

HIMMEL, HAUS, DACH, LEER = (12, 18, 72), (92, 74, 146), (232, 240, 255), (44, 36, 88)
X0, MX = 21, 34                                         # linke Hauswand, Mitte des obersten Fensters
STERNE = ((3, 1), (52, 4), (57, 1), (61, 7))
FARBEN = ((60, 230, 100), (60, 230, 100), (255, 90, 90), (60, 230, 100), (255, 210, 70))
AN0, TAKT, FERTIG, HIN, NAH, WEG, WIRFT, TRIFFT, REIN, LICHT, RAUS, STERN, ENDE = 14, 4, 78, 84, 98, 130, 142, 156, 162, 186, 206, 218, 284


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x, y in STERNE:
            b.setze(x, y, (190, 200, 250))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def haus(b, f):
    """Das Haus mit neun Fenstern in vier Stockwerken; die Fenster des Baums gehen nacheinander an."""
    b.rechteck(X0 - 1, 0, 29, 1, DACH)
    b.rechteck(X0, 1, 27, 13, HAUS)
    n = 0
    for stock in range(4):
        for k in range(9):
            weit = abs(k - 4)
            x, y = X0 + 3 * k, 2 + 3 * stock
            c = LEER
            if stock and weit <= stock:
                n += 1
                t = AN0 + TAKT * (15 - n)               # von unten nach oben
                if f >= t:
                    c = (255, 255, 230) if f < t + 3 else FARBEN[(n * 3) % 5]
                    if f >= STERN and (f // 8 + n) % 7 == 0:
                        c = (255, 255, 220)
            if not stock and k == 4 and f >= LICHT:     # oben hat der Bär das Licht angemacht
                c = (255, 214, 60)
            b.rechteck(x + 1, y, 2, 2, c)
    b.rechteck(X0 + 12, 13, 4, 1, (206, 128, 76))


def zimmer(b, f, hell, wach):
    """Hinter dem obersten Fenster: der kleine Bär liegt im Bett."""
    b.rechteck(0, 0, 64, 16, (255, 206, 96) if hell else (26, 30, 92))
    # Bett mit Kissen und Decke
    b.rechteck(12, 8, 14, 5, (250, 250, 255) if hell else (150, 160, 214))
    y = 8
    for s in (-1, 1):
        oval(b, 24 + s * 7, y - 4, 2.4, 2.4, BRAUN)
    oval(b, 24, y, 8, 5, BRAUN)
    oval(b, 24, y + 2, 3.4, 2.2, HELL)
    for s in (-1, 1):                                   # Augen
        ex = 24 + s * 5
        if not wach:
            b.rechteck(ex - 1, y, 3, 1, DUNKEL)
        elif f < LICHT + 6 or f % 40 in (3, 4, 5):
            b.rechteck(ex - 1, y - 1 + (s < 0), 3, 1 if s < 0 else 2, DUNKEL)
        else:
            b.rechteck(ex, y - 2, 2, 3, DUNKEL)
    b.rechteck(23, y + 1, 3, 1, DUNKEL)
    if wach and f >= LICHT + 6:
        b.rechteck(22, y + 3, 5, 1, DUNKEL)
    else:
        b.rechteck(24, y + 3, 1, 1, DUNKEL)
    b.rechteck(10, 12, 36, 4, (226, 60, 90) if hell else (120, 36, 90))
    b.rechteck(10, 12, 36, 1, (255, 140, 150) if hell else (150, 66, 116))
    # Nachttisch mit Lampe
    b.rechteck(50, 11, 8, 5, (206, 128, 76) if hell else (92, 60, 84))
    b.rechteck(53, 8, 2, 3, (240, 240, 255) if hell else (110, 110, 160))
    mal(b, 54, 8, ["..ll..", ".llll.", "llllll", "llllll"], {"l": (255, 255, 210) if hell else (90, 90, 150)})
    b.rechteck(0, 0, 64, 1, HAUS)                       # der Fensterrahmen
    b.rechteck(0, 0, 3, 16, HAUS)
    b.rechteck(61, 0, 3, 16, HAUS)


def extra(bild, f, leer):
    haus(bild, f)
    if f >= STERN:                                      # das oberste Fenster ist der Stern
        gross = f >= STERN + 4
        stern(bild, MX, 3, (255, 214, 60) if (f // 7) % 2 or not gross else (255, 240, 140))
    froh = f >= STERN + 12
    # die Maus vor dem Haus
    x = wegpunkt(f, ((0, -4), (40, 9)))
    y = 13 - (huepft(f, 2, 9) if froh or FERTIG <= f < HIN else 0)
    if WIRFT - 4 <= f < WIRFT + 4:
        y -= 1
    maus(bild, x, y, f, schal=(255, 90, 110), zu_=froh and (f // 10) % 2 == 1)
    if FERTIG - 2 <= f < HIN + 4:
        frage(bild, 13, 1)
    if WEG + 6 <= f < WIRFT:                            # sie hat eine Idee und formt einen Ball
        bild.rechteck(12, 11 - (f - WEG - 6) // 4, 3, 3, (255, 255, 255))
    if WIRFT <= f < TRIFFT:
        p = (f - WIRFT) / (TRIFFT - WIRFT)
        bx, by = 13 + (MX - 13) * p, 9 - 6 * p - 5 * p * (1 - p)
        g = 3 if p < 0.4 else 2
        bild.rechteck(round(bx) - 1, round(by) - 1, g, g, (255, 255, 255))
    if TRIFFT <= f < REIN + 2:
        bild.rechteck(MX - 1, 2, 3, 3, (255, 255, 255))
        for dx, dy in ((-3, 0), (3, 1), (-2, 3), (2, -2)):
            bild.setze(MX + dx, 3 + dy, (255, 255, 255))
    if froh:
        herzchen(bild, 14, 2 + (f // 10) % 2)
    # hinein ins oberste Fenster und wieder heraus
    q = max(weich(f, HIN, NAH) - weich(f, WEG - 12, WEG), weich(f, REIN, REIN + 10) - weich(f, RAUS, STERN - 2))
    if q > 0:
        s = 1 + 9 * q
        nah = Bild()
        nah.px = [list(z) for z in bild.px]
        e = min(1, q * 3)
        lupe(bild, nah, 31.5 + (MX + 0.5 - 31.5) * e, 7.5 - 5 * e, s)
        if q > 0.45:
            innen = Bild()
            hell = f >= LICHT and (f >= LICHT + 5 or (f // 2) % 2)
            zimmer(innen, f, hell, f >= REIN + 14)
            if f < WEG:
                zett(innen, f, 36, 6)
            if REIN + 6 <= f < REIN + 22:
                ausruf(innen, 40, 3)
            mischbild(bild, innen, min(1, (q - 0.45) / 0.35))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
