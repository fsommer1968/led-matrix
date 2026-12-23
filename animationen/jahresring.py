"""Jedes Jahr bekommt der alte Baum einen neuen Ring, und um Mitternacht wirft ihm der Mond einen goldenen herunter. Der Baum wackelt mit den Hüften und lässt ihn um seinen dicken Stamm kreisen wie einen Hula-Reifen, da wollen die Maus und der kleine Bär auch einen, und nun tanzen alle drei mit ihren Ringen ins neue Jahr."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import NACHT, draussen, weich
from _gestalten import huepft, maus
from _pfad import pfad
from _raffen import gerafft
from _sammelsurium import baerchen, mond
from _strahlen import strahlen

NAME = "jahresring"
TITEL = "Der neue Jahresring"
MODELL = "Opus 5.6"

GOLD, GOLD_D = (255, 220, 70), (220, 140, 30)
BX, MX, CX, LX = 13, 33, 48, 58                         # Baum, Maus, Bärchen, Mond
WIRFT, SITZT, WIRFT2, WIRFT3, FEST, ENDE = 30, 62, 112, 128, 160, 254
RINDE, RINDE_H, RINDE_D = (206, 124, 84), (240, 170, 120), (140, 74, 70)


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def ring(b, x, y, rx, w, vorn, farbe=GOLD, dunkel=GOLD_D, dreh=0.0):
    """Eine Hälfte des kreisenden Reifens; er schaukelt dabei auf und ab."""
    n = max(8, round(rx * 5))
    for k in range(n + 1):
        a = math.pi * k / n + (0 if vorn else math.pi)
        px, py = x + rx * math.cos(a), y + 1.3 * math.sin(a) + 0.9 * math.sin(a + w)
        b.setze(px, py, (farbe if math.cos(a - w) < 0.6 else (255, 255, 230)) if vorn else dunkel)


def baum(b, f, w, froh):
    """Dicker alter Baum mit Gesicht; w = Schwung der Hüften."""
    def dx(y):
        return round(1.4 * math.sin(w) * max(0, 1 - abs(y - 9) / 5)) if w is not None else 0
    # die verschneite Krone, dazwischen schauen die Äste heraus
    for y, breit in enumerate((5, 8, 10, 10, 8)):
        b.rechteck(BX - breit, y, 2 * breit + 1, 1, (240, 246, 255) if y < 3 else (176, 200, 246))
    for s in (-1, 1):
        for q, y in ((3, 4), (4, 3), (5, 3), (6, 2), (7, 2), (2, 2), (3, 1)):
            b.setze(BX + s * q, y, RINDE_D)
    for y in range(4, 14):
        breit = 3 if y < 12 else 4 + (y == 13)
        x = BX + dx(y)
        b.rechteck(x - breit, y, 2 * breit + 1, 1, RINDE)
        b.setze(x - breit, y, RINDE_H)
        b.setze(x + breit, y, RINDE_D)
    x = BX
    zwinkert = f % 56 in (20, 21, 22) or froh and (f // 11) % 3 == 0
    for s in (-1, 1):
        if zwinkert:
            b.rechteck(x + (1 if s > 0 else -2), 6, 2, 1, (60, 24, 50))
        else:
            b.rechteck(x + 2 * s, 5, 1, 2, (60, 24, 50))
    if froh:
        b.setze(x - 2, 7, (60, 24, 50))
        b.setze(x + 2, 7, (60, 24, 50))
    b.rechteck(x - 1, 8, 3, 1, (60, 24, 50))


def extra(bild, f, leer):
    if f >= FEST:
        for t, x, farben in ((FEST + 4, 29, ((255, 250, 190), (255, 110, 90))), (FEST + 26, 42, ((225, 250, 255), (90, 200, 255))), (FEST + 48, 29, ((255, 235, 250), (255, 110, 210))), (FEST + 64, 43, ((230, 255, 220), (110, 240, 120)))):
            strahlen(bild, f, t, x, 3, farben, r=3, grund=NACHT, dauer=26)
    w = f * 0.34
    mond(bild, LX, 4, 4, f, blick=-1, mund="auf" if any(t - 4 <= f < t + 6 for t in (WIRFT, WIRFT2, WIRFT3)) else "froh")
    # der Baum und sein Ring
    kreist = f >= SITZT
    if kreist:
        ring(bild, BX + 1.4 * math.sin(w), 10, 8, -w, False)
    baum(bild, f, w if kreist else None, kreist)
    if kreist:
        ring(bild, BX + 1.4 * math.sin(w), 10, 8, -w, True)
    elif f >= WIRFT:                                    # der Ring fliegt herunter und wird größer
        x, y = pfad(f, [(WIRFT, 51, 3), (WIRFT + 16, 30, 3), (WIRFT + 24, BX, 1), (SITZT, BX, 10)])
        r = 2 + 6 * weich(f, WIRFT, WIRFT + 22)
        if f < WIRFT + 22:
            ring(bild, x, y, r, 0.4, False)
        ring(bild, x, y, r, 0.4, True)
    # Maus und Bärchen schauen zu, dann bekommen sie auch einen
    for n, (x, t, r) in enumerate(((MX, WIRFT2, 4.6), (CX, WIRFT3, 5.4))):
        farbe, dunkel = (((255, 120, 190), (190, 60, 130)), ((120, 230, 255), (50, 140, 200)))[n]
        fliegt = t <= f < t + 22                        # der Ring kommt vom Mond und fällt über den Kopf
        if fliegt:
            u = weich(f, t, t + 22)
            rx, ry = 53 + (x - 53) * weich(f, t, t + 13), 2 + 9 * weich(f, t + 11, t + 22)
            ring(bild, rx, ry, 2 + (r - 2) * u, 0.4, False, farbe=farbe, dunkel=dunkel)
        hat = f >= t + 22
        schwung = round(math.sin(w + 1.5 * n)) if hat else 0
        yr = 11
        if hat:
            ring(bild, x + schwung, yr, r, -w - n, False, farbe=farbe, dunkel=dunkel)
        hebt = huepft(f, 2, 8, 4 * n) if SITZT + 16 <= f < t - 6 else 0
        if n == 0:
            maus(bild, x + schwung, 13 - hebt, f, links=f < t - 6, zu_=hat and (f // 12) % 2)
        else:
            baerchen(bild, x + schwung, 13 - hebt, f, froh=hat, staunt=WIRFT <= f < SITZT + 10)
        if hat:
            ring(bild, x + schwung, yr, r, -w - n, True, farbe=farbe)
        elif fliegt:
            ring(bild, rx, ry, 2 + (r - 2) * u, 0.4, True, farbe=farbe)
    if SITZT + 14 <= f < SITZT + 34:
        ausruf(bild, 40, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 176)
