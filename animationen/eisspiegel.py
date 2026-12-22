"""Der Pinguin tanzt auf dem klaren Eis, und sein Spiegelbild macht ihm alles nach. Doch als er stehen bleibt, tanzt das Spiegelbild einfach weiter, denn unter dem Eis schwimmt ein anderer Pinguin kopfunter, und bald tanzen beide zusammen."""
from basis import mischen
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen

NAME = "eisspiegel"
TITEL = "Das Spiegelbild unterm Eis"
MODELL = "Opus 5.6"

HIMMEL, WASSER, EIS, EIS_H = (120, 190, 250), (14, 74, 160), (200, 236, 255), (250, 253, 255)
F = {"k": (40, 48, 104), "w": (255, 255, 255), "o": (255, 145, 30), "a": (15, 12, 30)}
RUHE = ["..kkkk..", ".kawwak.", ".kkookk.", "kkwwwwkk", ".kwwwwk.", "..oooo.."]
WEIT = ["..kkkk..", ".kawwak.", "kkkookkk", "k.wwww.k", "..wwww..", "..oooo.."]
HOCHE = ["k.kkkk.k", "kkawwakk", ".kkookk.", "..wwww..", ".kwwwwk.", "..oooo.."]
LINKS = ["..kkkk..", ".kawwak.", ".kkookkk", "kkwwww.k", ".kwwww..", ".oo..oo."]
POSEN = (RUHE, WEIT, HOCHE, WEIT, LINKS, HOCHE)
EISZEILE = 7
X0, LOCH = 24, 48
STEHT, WINKT, STAUNT, SCHWIMMT, RAUS, ENDE = 84, 112, 132, 146, 170, 250


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, EISZEILE, HIMMEL)
        b.rechteck(0, EISZEILE, 64, 1, EIS_H)
        b.rechteck(0, EISZEILE + 1, 64, 1, EIS)
        b.rechteck(0, EISZEILE + 2, 64, 7, WASSER)
        b.rechteck(LOCH - 6, EISZEILE, 13, 2, WASSER)   # das Eisloch
        b.rechteck(LOCH - 7, EISZEILE - 1, 1, 1, EIS_H)
        b.rechteck(LOCH + 7, EISZEILE - 1, 1, 1, EIS_H)


def tanz(f):
    """Schritte im Takt: Pose, seitlicher Versatz und Hüpfer."""
    n = (f // 12) % 6
    dx = (0, 3, 5, 3, 0, -3)[n]
    vor = (0, 3, 5, 3, 0, -3)[(n + 5) % 6]
    p = min(1, (f % 12) / 5)
    return POSEN[n], vor + (dx - vor) * p, 1 if f % 12 in (1, 2, 3) else 0


def zeichne(bild, x, zeile, pose, kopfunter=False, blass=0, augenzu=False):
    """zeile = Zeile der Füße; kopfunter: die Füße stoßen von unten ans Eis."""
    z = pose[::-1] if kopfunter else pose
    if augenzu:
        z = [r.replace("a", "k") for r in z]
    oben = zeile if kopfunter else zeile - 5
    farben = {c: mischen(v, WASSER, blass) for c, v in F.items()}
    bild.figur(round(x - 4), oben, z, farben)


def extra(bild, f, leer):
    pose, dx, hoch = tanz(f)
    # oben der Pinguin
    if f < 12:
        oben = (X0, 0, RUHE)
    elif f < STEHT:
        oben = (X0 + dx, hoch, pose)
    elif f < RAUS + 12:
        oben = (X0, huepft(f - STAUNT, 1, 5) if STAUNT <= f < STAUNT + 15 else 0, HOCHE if STAUNT <= f < STAUNT + 12 else RUHE)
    else:
        oben = (X0 - 4 + dx, hoch, pose)
    ox, oh, op = oben
    zeichne(bild, ox, EISZEILE - 1 - oh, op, augenzu=f % 50 < 3)
    # unten das Spiegelbild, das keines ist
    unten = EISZEILE + 2
    if f < STEHT:
        zeichne(bild, ox, unten + oh, op, True, 0.45, augenzu=f % 50 < 3)
    elif f < SCHWIMMT:
        hell = 0.45 * (1 - weich(f, WINKT, WINKT + 12))
        if f < WINKT:
            zeichne(bild, X0 + dx, unten + hoch, pose, True, hell)
        else:                                           # winkt ihm zu
            zeichne(bild, X0, unten, HOCHE if (f // 7) % 2 else LINKS, True, hell)
    elif f < RAUS:
        p = weich(f, SCHWIMMT, RAUS)
        zeichne(bild, X0 + (LOCH - X0) * p, unten + 1, WEIT if (f // 4) % 2 else RUHE, True)
    else:
        u = f - RAUS
        if u < 12:                                      # springt aus dem Loch
            x, y = bogen(u / 12, LOCH, 13, X0 + 13, EISZEILE - 1, 3)
            for r, zeile in enumerate(RUHE):
                yy = round(y) - 5 + r
                if yy < EISZEILE + 2:
                    bild.figur(round(x - 4), yy, [zeile], F)
        else:
            zeichne(bild, X0 + 10 - dx + 2, EISZEILE - 1 - hoch, pose, augenzu=f % 50 in (20, 21, 22))
            # nun gibt es wirklich zwei Spiegelbilder
            zeichne(bild, X0 + 10 - dx + 2, unten + hoch, pose, True, 0.6)
            zeichne(bild, ox, unten + oh, op, True, 0.6)
    if f >= STEHT + 10 and f < RAUS + 10:               # Luftblasen verraten ihn
        for k in range(3):
            g = ((f + 13 * k) % 39) / 39
            bx = X0 + 9 + k if f < SCHWIMMT else X0 + (LOCH - X0) * weich(f, SCHWIMMT, RAUS) - 7 + k
            bild.setze(bx, 15 - 6 * g, (170, 220, 255))
    if RAUS <= f < RAUS + 14:                           # Spritzer
        u = f - RAUS
        for k in range(6):
            s = (k - 2.5) * 0.45
            bild.setze(LOCH + s * u, 7 - (5 + k % 2) * 4 * (u / 14) * (1 - u / 14), (225, 245, 255))


bilder = szene("kammer", [], [eff("frage", STEHT + 8, 20, 32, 0), eff("ausruf", STAUNT, 14, 31, 0), eff("herz", RAUS + 24, 24, 48, 4), eff("herz", RAUS + 48, 22, 48, 4)], ende=ENDE, hinten=hinten, extra=extra)
