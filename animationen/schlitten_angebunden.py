"""Das Rentier zieht den Schlitten und zieht und zieht, doch er kommt nur ein Stückchen weit und saust jedes Mal wieder zurück. Die Maus entdeckt, dass er hinten am Baum festgebunden ist, und knabbert das Seil durch. Da fliegt der Schlitten davon, und der Schnee vom Baum plumpst ihr auf den Kopf."""
from szene import szene
from _beiwerk import ausruf, frage, tropfen
from _form import anteil, strich
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rumpelkammer import maus_verschneit
from _tiere import rentier
from _zettelkasten import paeckchen

NAME = "schlitten_angebunden"
TITEL = "Der Schlitten will nicht"
MODELL = "Opus 5.6"

GRUEN, GRUEN_H, STAMM, SCHNEE = (0, 140, 80), (40, 190, 110), (180, 110, 80), (246, 249, 255)
ROT, KUFE, SEIL = (230, 40, 60), (255, 190, 80), (255, 226, 160)
HALB = (0, 1, 2, 2, 3, 3, 4, 5, 5)                      # halbe Breite des Baums, ab Zeile 3
SCHAUT, HIN, NAGT, REISST, WEG, PLUMPS, SCHUETTELT, ENDE = 104, 118, 134, 160, 184, 178, 216, 272
#        so weit zieht das Rentier den Schlitten nach rechts
ZUG = ((14, 0), (30, 6), (40, 7), (46, 0), (60, 0), (76, 6), (90, 7), (96, 0), (REISST - 14, 0), (REISST - 2, 6), (REISST, 7), (WEG, 58))


def baum(b, schief, schnee):
    """Verschneiter Baum, oben um schief Spalten zur Seite gebogen; schnee = es liegt noch welcher darauf."""
    b.rechteck(7, 12, 3, 2, STAMM)
    for k, h in enumerate(HALB):
        y = 3 + k
        x = 8 + round(schief * ((8 - k) / 8) ** 1.4)
        b.rechteck(x - h, y, 2 * h + 1, 1, GRUEN)
        if schnee and k in (0, 1, 3, 5, 8):
            b.rechteck(x - h, y, 2 * h + 1 if k < 2 else h + 1, 1, SCHNEE)
        elif k in (3, 5, 8):
            b.setze(x - h, y, GRUEN_H)
            b.setze(x + h, y, GRUEN_H)


def schlitten(b, x, y=13):
    """Schlitten mit zwei Päckchen, linke Spalte x, 13 breit."""
    x = round(x)
    paeckchen(b, x + 1, y - 4, 5, 4, (70, 150, 255), (255, 240, 140))
    paeckchen(b, x + 7, y - 4, 4, 3, (255, 150, 60), (255, 250, 230))
    b.rechteck(x, y - 3, 12, 2, ROT)
    b.rechteck(x, y - 5, 1, 2, ROT)
    b.setze(x + 2, y - 1, KUFE)
    b.setze(x + 9, y - 1, KUFE)
    b.rechteck(x, y, 13, 1, KUFE)
    b.setze(x + 13, y - 1, KUFE)


def extra(bild, f, leer):
    winternacht(bild, leer, ((16, 2), (31, 3), (44, 1)))
    zug = wegpunkt(f, ZUG)
    ab = f >= REISST
    zittert = (f // 2) % 2 if 30 <= f < 40 or 76 <= f < 90 else 0
    sx = 25 + zug
    # das Seil hinten am Schlitten
    if not ab:
        spannt = zug / 7
        strich(bild, [(10, 11), (17, 13 - 3 * spannt), (round(sx), 11)] if spannt > 0.4 else [(10, 11), (13, 13), (21, 13), (round(sx), 11)], SEIL)
        schief = 3.2 * spannt + (zittert * 0.8)
    else:
        u = f - REISST
        schief = -3.4 * (1 - anteil(u, 0, 26)) * (1 if (u // 5) % 2 == 0 else -1)
        strich(bild, [(10, 11), (11, 13), (15, 13)], SEIL)
        strich(bild, [(sx, 11), (sx - 5, 12)], SEIL)
    baum(bild, schief, f < PLUMPS - 8)
    # Schlitten und Rentier mit der Leine dazwischen
    zieht = 14 <= f < 40 or 60 <= f < 90 or f >= REISST - 14
    rx = sx + 26
    strich(bild, [(sx + 12, 10), (rx - 5, 8)], (190, 110, 80))
    schlitten(bild, sx)
    rentier(bild, rx - zittert, 13, f, links=False, geht=zieht, zu_=30 <= f < 40 or 76 <= f < 90)
    if 28 <= f < 44 or 74 <= f < 94:
        tropfen(bild, f, round(rx) + 7, 3)
    if REISST <= f < WEG + 8:                           # Fahrtwind
        for k in range(4):
            bild.rechteck(round(sx) - 8 - (f + 3 * k) % 5, 5 + 2 * k, 5, 1, (214, 226, 255))
    # die Maus kommt hinter dem Baum hervor
    mx = wegpunkt(f, ((SCHAUT - 16, -5), (SCHAUT, 3), (HIN, 3), (NAGT, 17)))
    geht = SCHAUT - 16 < f < SCHAUT or HIN < f < NAGT
    if f < PLUMPS:
        hop = (f // 3) % 2 if geht else huepft(f, 2, 8) if f >= REISST + 2 else 0
        maus(bild, mx, 13 - hop, f, links=f >= NAGT and not ab, schal=(255, 214, 60))
    elif f < SCHUETTELT:                                # über und über voll Schnee
        bild.rechteck(12, 12, 11, 2, SCHNEE)
        bild.rechteck(14, 11, 7, 1, SCHNEE)
        maus_verschneit(bild, mx, 12, f)
    else:
        u = f - SCHUETTELT
        w = (u // 2) % 2 if u < 14 else 0
        maus(bild, mx + w, 13 - (huepft(f, 2, 9) if u >= 18 else 0), f, schal=(255, 214, 60))
        if u < 14:
            for k in range(6):
                s = -1 if k % 2 else 1
                bild.setze(mx + s * (4 + u * (0.25 + 0.1 * k)), 9 + (k * 5) % 7 // 2 - 3 * (u < 7) + u // 4, SCHNEE)
    if SCHAUT + 2 <= f < HIN:
        ausruf(bild, 2, 3)
    if 46 <= f < 60:
        frage(bild, round(rx) + 7, 0)
    if NAGT <= f < REISST and (f // 3) % 2:             # sie knabbert
        for dx, dy in ((-4, -4), (-5, -2), (-3, -5)):
            bild.setze(mx + dx, 13 + dy, (255, 250, 220))
    # der Schnee vom Baum rutscht herunter
    if PLUMPS - 8 <= f < PLUMPS:
        p = (f - PLUMPS + 8) / 8
        x, y = 10 + 7 * p, 4 + 4 * p * p
        bild.rechteck(round(x) - 3, round(y) - 1, 7, 2, SCHNEE)
        bild.rechteck(round(x) - 2, round(y) - 2, 5, 4, SCHNEE)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)
