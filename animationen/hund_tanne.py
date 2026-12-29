"""Der Hund schnuppert am frisch geschmückten Christbaum, die Nadeln kitzeln, er muss niesen, dass alles wackelt, und eine rote Kugel hüpft herunter wie ein Ball. Begeistert spielt er damit, dann hat er eine Idee, steckt die Nase mit Absicht noch einmal tief in den Baum und niest so kräftig, dass alle Kugeln herunterhüpfen."""
import math

from szene import szene
from _buehne import scheibe
from _form import STUFEN, TANNE, TANNE_H, mal, zeichen
from _gestalten import wurf
from _krimskrams import wegpunkt
from _neubau import DUNKEL, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zimmer, zu

NAME = "hund_tanne"
TITEL = "Niesen macht Bälle"
MODELL = "Opus 5.6"

WAND = (40, 52, 128)
BX = 53                                                  # Mitte des Christbaums
ROT, GELB, ROSA, TUERKIS, ORANGE = (240, 40, 60), (255, 214, 50), (255, 110, 190), (60, 220, 230), (255, 130, 30)
# Kugeln am Baum: Ort, Farbe, wohin sie am Ende hüpfen
KUGELN = ((48, 6, ROT, 2), (52, 4, ROSA, 28), (56, 7, GELB, 43), (45, 10, TUERKIS, 30), (51, 10, ORANGE, 37))
LOS = (4, 4, 32, 14, 23)                                  # so viele Bilder nach dem Niesen lösen sie sich
KOMMT, RIECHT, HA1, HATSCHI1, DREHT, RENNT, SPIELT, IDEE, ZURUECK, TIEF, HA2, HATSCHI2, FREUT, ENDE = 0, 26, 50, 68, 92, 100, 109, 147, 160, 172, 194, 214, 240, 288

STEHT = ["..........bbbb..", ".........dbbbbb.", ".........ddbkbbb", "t........ddbbbbn", ".t.......dbbwww.", ".bbbbbbbbrrrr...", ".bbbbbbbbbbb....", ".bbbbbbbwwbb....", ".bb.bb..bb.bb...", ".bb.bb..bb.bb..."]
SCHNUPPERT = ["................", "t...............", ".t..............", ".bbbbbbbb.......", ".bbbbbbbbrbbbb..", ".bbbbbbbrdbbbbb.", ".bbbbbbbrddbkbbb", ".bbbbbbwwddbbbbn", ".bb.bb..bdbbwww.", ".bb.bb..bb.bb..."]
HA = ["............bbn.", "..........bbbbb.", ".........dbdbww.", "t........ddbbm..", ".t.......dbbww..", ".bbbbbbbbrrrr...", ".bbbbbbbbbbb....", ".bbbbbbbwwbb....", ".bb.bb..bb.bb...", ".bb.bb..bb.bb..."]
NIEST = ["................", "................", "........ddbbb...", "t......dddbbbb..", ".tbbbbbbbrbdbbb.", ".bbbbbbbbrbbdbbn", ".bbbbbbbbrbdmmm.", ".bbbbbbbwwbbbww.", ".bb.bb..bb.bb...", ".bb.bb..bb.bb..."]
HF = {"b": (244, 184, 104), "d": (150, 78, 44), "k": DUNKEL, "n": (30, 16, 40), "w": (255, 246, 226), "r": (230, 40, 70), "t": (244, 184, 104), "m": (190, 40, 70)}


def hund(b, x, y, f, haltung="steht", links=False, geht=False, froh=False, wedelt=False):
    z = list({"steht": STEHT, "riecht": SCHNUPPERT, "ha": HA, "niest": NIEST}[haltung])
    if haltung == "steht" and (zu(f, 56, 20) or froh and (f // 9) % 2):
        z[2] = z[2].replace("k", "d")
    if geht and (f // 3) % 2:
        z[8], z[9] = "..bbb....bbb....", "..b.bb..bb.b...."
    if wedelt and (f // 3) % 2 and haltung in ("steht", "riecht"):
        q = 3 if haltung == "steht" else 1
        z[q], z[q + 1] = "." + z[q][1:], "tt" + z[q + 1][2:]
    mal(b, x, y, z, HF, links)


def ball(b, x, y, farbe):
    """Runde Christbaumkugel mit Glanzlicht, 4 breit und 4 hoch, linke obere Ecke bei (x, y)."""
    x, y = round(x), round(y)
    b.rechteck(x + 1, y, 2, 4, farbe)
    b.rechteck(x, y + 1, 4, 2, farbe)
    b.setze(x + 1, y + 1, WEISS)


def neigung(f):
    """Wie weit sich die Spitze nach dem Niesen neigt (in Spalten)."""
    n = 0
    for t, stark, dauer in ((HATSCHI1, 3, 26), (HATSCHI2, 6, 34)):
        u = f - t
        if 0 <= u < dauer:
            n += stark * math.cos(u * 0.5) * (1 - u / dauer) if u > 3 else stark * u / 3
    return n


def versatz(f, y):
    return round(neigung(f) * (13 - y) / 13)


def baum(b, f):
    for k in range(12):
        h, y = STUFEN[k], 2 + k
        x = BX + versatz(f, y)
        b.rechteck(x - h, y, 2 * h + 1, 1, TANNE)
        if k and h > STUFEN[min(11, k + 1)] or k == 11:
            b.setze(x - h, y, TANNE_H)
            b.setze(x + h, y, TANNE_H)
    x = BX + versatz(f, 0)
    b.figur(x - 2, 0, ["..y..", "yyyyy", ".yyy.", ".y.y."], {"y": GELB})


def huepfer(u, wege):
    """Weg einer Kugel aus lauter Bögen: wege = (Bilder, x, y, Höhe) je Hüpfer, die erste Angabe ist der Anfang."""
    _, x0, y0, _ = wege[0]
    for dauer, x1, y1, hoch in wege[1:]:
        if u < dauer:
            return wurf(max(0, u) / dauer, x0, y0, x1, y1, hoch)
        u, x0, y0 = u - dauer, x1, y1
    return x0, y0


def hatschi(b, u, x, y, gross):
    """Der Nieser: aus der Nase schießt eine runde weiße Wolke, vorn dick und hinten schmal, und zerstiebt am Baum."""
    if not 0 <= u < 16:
        return
    weit = (13 if gross else 10) * min(1, (u + 2) / 7)
    if u < 9:
        for k, r in ((0.12, 0.9), (0.4, 1.2), (0.7, 1.9 if gross else 1.6), (1, 2.9 if gross else 2.2)):
            if u < 6 or k > 0.5:                         # hinten löst sie sich zuerst auf
                scheibe(b, x + weit * k, y, r, WEISS)
    else:
        for k in range(8):
            w = k * math.pi / 4
            py = y + (u - 6) * 0.8 * math.sin(w)
            if py < 14:
                b.setze(x + weit + (u - 6) * math.cos(w), py, WEISS)


def extra(bild, f, leer):
    zimmer(bild, leer, WAND)
    b = bild
    # der Hund
    links = DREHT <= f < IDEE
    x = wegpunkt(f, ((KOMMT, 6), (RIECHT, 36), (HA1, 36), (HA1 + 10, 28), (HATSCHI1 - 2, 27), (HATSCHI1 + 2, 31), (RENNT, 31), (SPIELT, 20), (ZURUECK, 20), (TIEF, 39), (HA2, 39), (HA2 + 10, 29), (HATSCHI2 - 3, 25), (HATSCHI2 + 2, 30), (HATSCHI2 + 8, 29), (FREUT - 4, 18)))
    geht = f < RIECHT or HA1 <= f < HA1 + 8 or RENNT <= f < SPIELT or ZURUECK <= f < TIEF or HA2 <= f < HA2 + 9 or HATSCHI2 + 11 <= f < FREUT - 4
    if RIECHT <= f < HA1 or TIEF <= f < HA2:
        haltung = "riecht"
        x += (0, 1)[(f // 4) % 2]
    elif HA1 <= f < HATSCHI1 or HA2 <= f < HATSCHI2:
        haltung = "ha"
    elif HATSCHI1 <= f < HATSCHI1 + 12 or HATSCHI2 <= f < HATSCHI2 + 11:
        haltung = "niest"
    else:
        haltung = "steht"
    froh = SPIELT <= f < IDEE - 6 or f >= FREUT
    if TIEF - 4 <= f < HA2:                              # diesmal steckt die Nase tief zwischen den Zweigen
        hund(b, x, 13, f, haltung, links, geht, wedelt=True)
    baum(b, f)
    for k, (kx, ky, farbe, _) in enumerate(KUGELN):      # was noch am Baum hängt, wackelt mit
        if f < (HATSCHI1 if k == 0 else HATSCHI2) + LOS[k]:
            ruettelt = (0, 1, 0, -1)[(f // 2 + k) % 4] if HATSCHI1 <= f < HATSCHI1 + 26 or f >= HATSCHI2 else 0
            ball(b, kx + versatz(f, ky) + ruettelt, ky, farbe)
    if not TIEF - 4 <= f < HA2:
        hund(b, x, 13, f, haltung, links, geht, froh, f >= RIECHT)
    # die rote Kugel: prallt vom Hundekopf ab, hüpft nach links, der Hund stupst sie immer wieder hoch
    if f >= HATSCHI1 + 4:
        kx, ky = huepfer(f - HATSCHI1 - 4, ((0, 48, 5, 0), (11, 34, 0, 2), (11, 12, 10, 3), (6, 6, 10, 3), (5, 2, 10, 1)))
        if SPIELT <= f < IDEE:
            u = (f - SPIELT) % 13
            kx, ky = 8, 5 - 20 * (u / 13) * (1 - u / 13)
            if f >= IDEE - 8:
                kx, ky = wegpunkt(f, ((IDEE - 8, 8), (IDEE, 2))), wegpunkt(f, ((IDEE - 8, 5), (IDEE, 10)))
        elif f >= IDEE:
            kx, ky = 2, 10
        ball(b, kx, ky, ROT)
    hatschi(b, f - HATSCHI1, x + 8, 9, False)
    hatschi(b, f - HATSCHI2, x + 8, 9, True)
    if f >= HATSCHI2 + 4:                                # jetzt hüpfen alle herunter
        for k, (x0, y0, farbe, ziel) in enumerate(KUGELN[1:]):
            if f < HATSCHI2 + LOS[k + 1]:
                continue
            m = x0 + (ziel - x0) * 0.6
            kx, ky = huepfer(f - HATSCHI2 - LOS[k + 1], ((0, x0 + 1, y0, 0), (10, m, 10, (2, 4, 4, 3)[k]), (6, m + (ziel - m) * 0.7, 10, 3), (4, ziel, 10, 1)))
            if k == 0 and f >= FREUT:                    # die erste fängt er mit der Nase und spielt gleich weiter
                u = (f - FREUT) % 13 / 13
                kx, ky = (wegpunkt(f, ((FREUT, ziel), (FREUT + 13, 27))), 10 - 5 * u - 22 * u * (1 - u)) if f < FREUT + 13 else (27, 5 - 20 * u * (1 - u))
            ball(b, kx, ky, farbe)
    zeichen(b, f, "ausruf", DREHT + 2, 14, round(x) + 3, 0, GELB)
    zeichen(b, f, "ausruf", IDEE + 2, 12, round(x) + 10, 1, GELB)
    if f >= FREUT + 6:
        herzchen(b, 10, 0 + (f // 10) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 204)
