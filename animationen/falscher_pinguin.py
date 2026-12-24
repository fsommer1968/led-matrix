"""Vier Pinguine watscheln im Takt, nach links und nach rechts, nur der dritte wackelt immer verkehrt herum. Da springt ein Fisch aus dem Eisloch, und dem dritten fällt vor Aufregung der Schnabel ab, denn er ist der Kater. Alle schauen ihn an, und dann setzen sich die anderen drei auch Katzenohren auf."""
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen
from _figurinen import bogen
from _raffen import gerafft
from _setzkasten import herzchen
from _spielkiste import fisch
from _wunderkiste import spritzer

NAME = "falscher_pinguin"
TITEL = "Der dritte wackelt verkehrt"
MODELL = "Opus 5.6"

HIMMEL = (70, 136, 226)
PINGU = [".kkkkk.", "kkkkkkk", "kwwkwwk", "kwewewk", "kwooowk", "kkwowkk", "kwwwwwk", "kwwwwwk", "kwwwwwk", ".oo.oo."]
KATER = [".ooooo.", "ooooooo", "oggoggo", "ogeoego", "owwnwwo", "kwwwwwk", "kwwwwwk", "kwwwwwk", "kwwwwwk", ".oo.oo."]
PF = {"k": (40, 48, 120), "w": (255, 255, 255), "e": (16, 14, 44), "o": (255, 150, 30)}
KF = {**PF, "o": (255, 140, 40), "g": (140, 250, 130), "n": (255, 90, 130), "w": (255, 250, 240)}
ORTE = (6, 19, 32, 45)
LOCH = 58
TAKT = 16
FISCH, SCHNABEL, LIEGT, SCHAUT, OHREN, FROH, ENDE = 92, 108, 122, 128, 164, 196, 272


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        b.rechteck(LOCH - 5, 14, 11, 2, (20, 66, 170))
        b.setze(LOCH - 6, 14, (255, 255, 255))
        b.setze(LOCH + 6, 14, (255, 255, 255))


def ohren(b, x, y, p=1.0):
    """Spitze orange Katzenohren an den oberen Ecken des Kopfs (oberste Zeile y); p = 0 bis 1 wachsen sie heraus."""
    for s in (-1, 1):
        b.setze(x + 3 * s, y, KF["o"])
        if p >= 0.5:
            b.rechteck(x + (1 if s > 0 else -3), y - 1, 3, 1, KF["o"])
        if p >= 1:
            b.setze(x + 2 * s, y - 1, (255, 170, 160))
            b.rechteck(x + (2 if s > 0 else -3), y - 2, 2, 1, KF["o"])
            b.setze(x + 3 * s, y - 3, KF["o"])


def dx_(r, lehnt):
    """So weit neigt sich die Zeile r beim Watscheln zur Seite."""
    return 2 * lehnt if r < 5 else lehnt if r < 8 else 0


def extra(bild, f, leer):
    froh = f >= FROH
    for n, x in enumerate(ORTE):
        ist_kater = n == 2
        # Watscheln im Takt: Füße heben und neigen; der dritte immer andersherum
        phase = f if f < FISCH - 4 or froh else 0
        links = (phase // TAKT) % 2 == 0
        if ist_kater and not froh:
            links = not links
        lehnt = 0
        if f < FISCH - 4 or froh:
            u = (phase % TAKT) / TAKT
            lehnt = (-1 if links else 1) * (1 if 0.12 < u < 0.88 else 0)
        z = list(KATER if ist_kater and f >= SCHNABEL else PINGU)
        fb = KF if ist_kater and f >= SCHNABEL else PF
        if ist_kater and SCHNABEL - 6 <= f < SCHNABEL:
            z[4], z[5] = "kwwowwk", "kkoookk"            # der Schnabel rutscht
        if (f + 13 * n) % 60 in (5, 6, 7) or froh and (f // 9 + n) % 3 == 0:
            z[2] = z[2].replace("g", "o") if fb is KF else z[2]
            z[3] = "oeeoeeo" if fb is KF else "kwwwwwk"
        if not ist_kater and SCHAUT <= f < OHREN:       # die anderen schauen zu ihm
            z[3] = "kwwewek" if n < 2 else "kewewwk"
        x0, y0 = round(x - 3), 4
        for r, zeile in enumerate(z):
            if ist_kater and SCHNABEL <= f < SCHNABEL + 10 and r > (f - SCHNABEL) * 0.6 and r < 6:      # die Kapuze rutscht herunter
                bild.figur(x0 + dx_(r, lehnt), y0 + r, [PINGU[r].replace("o", "w")], PF)
                continue
            dx = dx_(r, lehnt)
            y = y0 + r
            if r == 9 and lehnt:                        # ein Fuß in der Luft
                zeile = ".oo...." if lehnt < 0 else "....oo."
            bild.figur(x0 + dx, y, [zeile.ljust(7, ".")], fb)
        # Ohren: dem Kater springen sie unter der Kapuze hervor, die anderen setzen sich welche auf
        t = SCHNABEL + 6 if ist_kater else OHREN + 8 * (n if n < 2 else 2)
        if f >= t:
            ohren(bild, x + 2 * lehnt, 4, min(1, (f - t) / 5))
    # der Fisch springt aus dem Loch
    u = f - FISCH
    if 0 <= u < 30:
        p = u / 30
        y = 15 - 40 * p * (1 - p)
        if y < 14:
            fisch(bild, LOCH - 1 + 2 * p, y, (255, 90, 120), links=True)
        if u < 14:
            spritzer(bild, LOCH, 13, u, (220, 240, 255), 5, 1.6, 12)
        if u > 24:
            spritzer(bild, LOCH, 13, u - 24, (220, 240, 255), 5, 1.6, 6)
    # der falsche Schnabel fällt herunter
    if SCHNABEL <= f:
        p = min(1, (f - SCHNABEL) / (LIEGT - SCHNABEL))
        x, y = bogen(p, 32, 8, 38, 13, 0.8)
        bild.rechteck(round(x) - 1, round(y) - 1, 3, 1, PF["o"])
        bild.setze(round(x), round(y), PF["o"])
    if SCHAUT <= f < SCHAUT + 24:
        ausruf(bild, 24, 0)
        ausruf(bild, 40, 0)
    if froh:
        herzchen(bild, LOCH, 4 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
