"""Fünf Christbaumkugeln hängen dicht nebeneinander, der Kater stupst links die erste an, klick, da schwingt rechts nur die letzte hinaus und stupst den Hund an der Nase. Der stupst zurück, und so geht das Spiel klick klack hin und her, erst mit einer Kugel, dann mit zweien."""
import math

from szene import eff, gestalt, szene

NAME = "kugelpendel"
TITEL = "Das Kugelpendel"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE = (44, 16, 66), (140, 72, 18), (76, 36, 8)
ZWEIG, NADEL, FADEN = (0, 110, 38), (30, 165, 70), (170, 165, 150)
FARBEN = ((255, 25, 45), (255, 195, 0), (255, 25, 45), (255, 195, 0), (255, 25, 45))
GLANZ = (255, 255, 255)
X0, SCHRITT, OBEN, LANG = 22, 5, 1, 8                   # erste Kugel, Abstand, Aufhängung, Fadenlänge
MITTEN = [X0 + SCHRITT * k for k in range(5)]
KF = dict(gestalt("tiger")[1], a=(130, 34, 0))
KATZE = [gestalt("tiger", "sitzt", k)[0] for k in range(2)]
HF = {"a": (240, 226, 200), "b": (150, 76, 24), "c": (10, 8, 12), "d": (30, 24, 34), "r": (230, 20, 36), "z": (255, 110, 130)}
# der Hund sitzt, Blick nach links (gespiegelt gezeichnet)
HUND = ["...bbaaa...", "..bbbaaca..", "..bbbaaaaad", "...bbaaaaaa", "....aaaa...", "....rrrr...", "...aaaaa...", "..aaaaaa...", ".aaaaaaa...", "aaaa.aa.aa."]
WEDELT = HUND[:7] + ["a.aaaaaa...", "aaaaaaaa...", ".aaa.aa.aa."]
STUPS = 34
# (Beginn, Seite: +1 rechts hinaus, −1 links, 0 beide; Zahl der Kugeln, größter Winkel in Grad)
DAUER = 20
SCHWUENGE = [(STUPS + DAUER * k, seite, zahl, gross) for k, (seite, zahl, gross) in enumerate(((1, 1, 38), (-1, 1, 38), (1, 1, 38), (-1, 1, 38), (1, 2, 36), (-1, 2, 36), (0, 1, 38), (0, 1, 38)))]
FEST, ENDE = STUPS + 6 * DAUER, STUPS + 8 * DAUER + 10


def winkel(f):
    """Auslenkung aller fünf Kugeln in Grad (rechts positiv)."""
    w = [0.0] * 5
    if STUPS - 8 <= f < STUPS:                          # der Kater holt mit der ersten Kugel aus
        w[0] = -26 * math.sin(math.pi * (f - STUPS + 8) / 8)
    for t, seite, zahl, gross in SCHWUENGE:
        if t <= f < t + DAUER:
            a = gross * math.sin(math.pi * (f - t) / DAUER)
            for k in range(zahl):
                if seite >= 0:
                    w[4 - k] = a
                if seite <= 0:
                    w[k] = -a
    return w


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, DIELE)
        b.rechteck(15, 0, 34, 1, NADEL)                 # der Tannenzweig, an dem sie hängen
        b.rechteck(16, 1, 32, 1, ZWEIG)


def kugel(bild, cx, cy, farbe, hell):
    dunkel = tuple(c * 2 // 3 for c in farbe)
    bild.figur(cx - 2, cy - 2, [".xxx.", "xwxxx", "xxxxx", "xxxxx", ".ddd."], {"x": farbe, "d": farbe if hell else dunkel, "w": GLANZ})


def extra(bild, f, leer):
    w = winkel(f)
    # die Kugeln: Faden, dann Kugel
    orte = []
    for k, grad in enumerate(w):
        a = math.radians(grad)
        cx, cy = MITTEN[k] + LANG * math.sin(a), OBEN + LANG * math.cos(a)
        orte.append((round(cx), round(cy)))
        bild.linie(MITTEN[k], OBEN, round(cx), round(cy) - 2, FADEN)
    fest = f >= FEST
    for k, (cx, cy) in enumerate(orte):
        kugel(bild, cx, cy, FARBEN[k], fest and (f // 6 + k) % 2 == 0)
    if fest:                                            # über der Mitte schlägt ein Herz
        bild.figur(30, 2, ["xx.xx", "xxxxx", ".xxx.", "..x.."] if (f // 8) % 2 else [".....", ".x.x.", ".xxx.", "..x.."], {"x": (255, 0, 60)})
    # klick! kurze Funken, wo die Kugeln zusammenstoßen
    for t, seite, zahl, _g in SCHWUENGE:
        u = f - t
        if 0 <= u < 5:
            seiten = (1, -1) if seite == 0 else (seite,)
            for s in seiten:                            # auf der Gegenseite kommt sie gerade an
                sx = MITTEN[0] - 4 if s > 0 else MITTEN[4] + 4
                for dx, dy in ((0, -2 - u // 2), (0, 2 + u // 2)):
                    bild.setze(sx + dx, 9 + dy, (255, 255, 220))
    for t, x in ((STUPS + 46, 1), (STUPS + 66, 60), (STUPS + 86, 1)):      # klick, klack: ein kleines Lied
        if t <= f < t + 16:
            bild.figur(x, 2 - (f - t) // 6, ["..xx", "..x.", "xxx.", "xx.."], {"x": (0, 255, 170)})
    # der Kater links
    zeilen = list(KATZE[(f // 10) % 2])
    beruehrt = links_draussen(f)
    froh = fest or beruehrt
    if froh and (f // 5) % 3 or f % 80 < 3:
        zeilen[2] = zeilen[2].replace("c", "e")
    bild.figur(6, 4, zeilen, KF)
    # seine Pfote: holt die erste Kugel heran, stupst sie an, später bei jedem Besuch
    if STUPS - 16 <= f < STUPS + 6 or beruehrt:
        if f < STUPS + 6:
            px = orte[0][0] - 4 if f >= STUPS - 8 else round(14 + (MITTEN[0] - 4 - 14) * (f - STUPS + 16) / 8)
            px = min(px, 18)
        else:
            px = orte[0][0] - 4
        py = 9
        bild.linie(11, 10, max(13, px - 1), py, KF["b"])
        bild.linie(11, 11, max(13, px - 1), py + 1, KF["b"])
        bild.rechteck(max(13, px - 1), py - 1, 2, 2, KF["d"])
    # der Hund rechts
    da = rechts_draussen(f)
    form = WEDELT if (fest or f > STUPS + 12) and (f // 4) % 2 else HUND
    form = list(form)
    if da or fest and (f // 6) % 3 == 0:
        form[1] = form[1].replace("c", "b")
    nick = 1 if da else 0                               # er stupst mit der Nase nach links
    bild.figur(51, 8, form[4:], HF, spiegeln=True)
    bild.figur(51 - nick, 4, form[:4], HF, spiegeln=True)


def draussen(f, seite):
    for t, s, zahl, _g in SCHWUENGE:
        if s in (0, seite) and t + 6 <= f < t + 15:
            return True
    return False


def rechts_draussen(f):
    return draussen(f, 1)


def links_draussen(f):
    return draussen(f, -1)


bilder = szene("kammer", [], [eff("ausruf", STUPS + 9, 14, 62, 0)], ende=ENDE, hinten=hinten, extra=extra)
