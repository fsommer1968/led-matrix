"""Die Maus kommt zu spät zum Fest und winkt, da hält eine Sternschnuppe an und nimmt sie auf ihrem Schweif mit. Unterwegs steigt der Hase zu, und dann auch noch der kleine Bär, sie rutschen immer weiter nach hinten durch, und der Stern sinkt tiefer und landet mitten auf der Wiese, wo die anderen schon warten, und alle jubeln, so eine schöne Sternschnuppe haben sie noch nie gesehen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import NACHT, draussen, weich
from _figurinen import hase, stern
from _flohmarkt import eule, tanne
from _fundgrube import kueken
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _strahlen import strahlen

NAME = "sternentaxi"
TITEL = "Das Sternentaxi"
MODELL = "Opus 5.6"

SX, WARTET = 41, 52                                     # der Stern, und davor der Platz der Wartenden
VORN, MITTE, HINTEN = 34, 25, 15                        # Plätze auf dem Schweif
KOMMT, HAELT, STEIGT1, LOS, HALT1, STEIGT2, LOS2, HALT2, STEIGT3, LOS3, LANDET, ENDE = 14, 36, 42, 62, 92, 96, 116, 144, 148, 168, 212, 254
SCHWEIF = ((255, 220, 90), (255, 150, 60), (255, 90, 130))
STERNE = ((4, 3), (19, 1), (31, 5), (46, 2), (60, 4))


def hinten(bild, f, leer):
    draussen(bild, leer)


def fahrt(f):
    """Geflogene Spalten."""
    return 60 * weich(f, LOS, HALT1) + 52 * weich(f, LOS2, HALT2) + 84 * weich(f, LOS3, LANDET)


WEG1, WEG2, ZIEL = fahrt(HALT1), fahrt(HALT2), fahrt(ENDE)


def platz(f, t, plaetze):
    """Weg eines Fahrgasts: über den Stern auf den Schweif, dann rutscht er bei jedem Halt nach hinten durch.
    plaetze = ((ab Bild, Spalte), …); liefert (x, Höhe über dem Sitz, unterwegs?)."""
    if f < t + 12:
        p = (f - t) / 12
        return WARTET + (VORN - WARTET) * p, 5.5 * math.sin(math.pi * p), True
    x, geht = VORN, False
    for a, ziel in plaetze:
        if f >= a:
            q = weich(f, a, a + 10)
            x, geht = x + (ziel - x) * q, 0 < q < 1
    return x, 0, geht


def extra(bild, f, leer):
    s = fahrt(f)
    for x, y in STERNE:                                 # Sterne ziehen langsam vorbei
        bild.setze(round((x - s * 0.33) % 66) - 1, y, (120, 130, 184))
    for x in (5, 62, 120, 172, 202):                    # Tannen unten auf der Wiese
        xx = x - s
        if -4 < xx < 68:
            tanne(bild, round(xx), 13, (24, 104, 110), (90, 70, 110))
    for k in range(7):
        bild.rechteck(round((k * 11 - s) % 77) - 6, 15, 4, 1, (170, 186, 230))
    # wo ist der Stern? Bei jedem Halt setzt er auf, dazwischen fliegt er
    if f < HAELT:
        q = weich(f, KOMMT, HAELT)
        sx, sy = -8 + (SX + 8) * q, 3 + 8 * q
    else:
        sx, sy = SX, 11
        for a, e, h in ((LOS, HALT1, 3.4), (LOS2, HALT2, 3.0), (LOS3, LANDET, 2.0)):
            if a <= f < e:
                sy = 11 - h * min(1, weich(f, a, a + 9)) * (1 - weich(f, e - 10, e)) + 0.5 * math.sin(f * 0.35) * (a + 9 < f < e - 10)
    sy = round(sy)
    faehrt = any(a < f < e for a, e in ((KOMMT, HAELT), (LOS, HALT1), (LOS2, HALT2), (LOS3, LANDET)))
    froh = f >= LANDET + 4
    # der Schweif, zwei Zeilen dick, nach hinten wird er rot
    if f >= KOMMT:
        for k in range(34 if faehrt else 31):
            x = sx - 2 - k
            welle = round(0.7 * math.sin(k * 0.5 + f * 0.5)) if k > 27 else 0
            c = SCHWEIF[min(2, k // 11)]
            if k < 28 or (k + f) % 2:
                bild.setze(x, sy + 1 + welle, c)
            if k < 26:
                bild.setze(x, sy + 2 + welle, tuple(v * 3 // 4 for v in c))
        if faehrt:                                      # Funken fallen herab
            for k in range(5):
                u = (f + 5 * k) % 14
                y = sy + 3 + u // 3
                if y < 14:
                    bild.setze(sx - 8 - 5 * k - u, y, (255, 236, 150) if (f + k) % 3 else (255, 170, 70))
    # die Fahrgäste: erst warten sie, dann sitzen sie auf
    for name, t, ort, plaetze, n in ((maus, STEIGT1, 0, ((STEIGT1 + 12, MITTE), (STEIGT2 + 2, HINTEN)), 0), (hase, STEIGT2, WEG1, ((STEIGT3 + 0, MITTE),), 1),
                                     (baerchen, STEIGT3, WEG2, (), 2)):
        if f < t:
            x, y, links = WARTET + ort - s, 13, True
            if n == 0 and f < HAELT - 4:                # sie winkt
                y -= huepft(f, 2, 8)
        else:
            x, h, unterwegs = platz(f, t, plaetze)
            u = min(1, (f - t) / 12)
            y, links = 13 + (sy - 13) * u - h - (huepft(f, 1, 8, 3 * n) if froh else 0), f < t + 12 or unterwegs
        if x < 70:
            if n == 2:
                name(bild, x, y, f, froh=froh)
            elif n == 1:
                name(bild, x, y, f, links=links, froh=froh, versatz=9)
            else:
                name(bild, x, y, f, links=links, zu_=froh and (f // 9) % 2)
    if f >= KOMMT:
        stern(bild, sx, sy)
    # die anderen warten auf der Wiese
    wx = ZIEL - s
    if wx < 30:
        eule(bild, 54 + wx, 13 - (huepft(f, 2, 9) if froh else 0), f, froh=froh, weit=LANDET - 20 <= f < LANDET + 4, blick=-1)
        kueken(bild, 61 + wx, 13 - (huepft(f, 2, 7) if froh else 0), f, links=True)
        if LANDET - 12 <= f < LANDET + 4:
            ausruf(bild, 54 + round(wx), 0)
    if LANDET - 2 <= f < LANDET + 10:                   # Funken beim Landen
        u = f - LANDET + 2
        for k in range(8):
            bild.setze(SX + (k - 3.5) * (1 + u * 0.4), 13 - (u * 0.9 - 0.08 * u * u) * (0.5 + (k % 3) * 0.4), (255, 236, 150))
    for t, x, y, c in ((LANDET + 5, 44, 4, ((255, 235, 240), (255, 70, 110))), (LANDET + 12, 5, 4, ((225, 250, 255), (80, 190, 255)))):
        strahlen(bild, f, t, x, y, c, r=4, grund=NACHT, dauer=32)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
