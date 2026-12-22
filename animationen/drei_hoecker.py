"""Zwei Könige sitzen schon auf den Höckern des Kamels, für den dritten ist kein Platz mehr, und er rutscht jedes Mal wieder herunter. Da holt das Kamel tief Luft, wird rot vor Anstrengung, und mit einem Plopp wächst ihm hinten noch ein Höcker."""
from basis import mischen
from szene import eff, szene
from _buehne import weich
from _figurinen import bogen, stern
from _form import mal, strich
from _stell import platzer, zu

NAME = "drei_hoecker"
TITEL = "Der dritte Höcker"
MODELL = "Opus 5.6"

HIMMEL, SAND, SAND_D = (22, 26, 92), (190, 140, 70), (120, 84, 44)
FELL, FELL_D = (232, 178, 104), (180, 126, 66)
KOENIG = ["y.y.", "yyyy", ".hhk", "bbhh", "cccc", "cccc"]
FARBEN = (((230, 45, 70), (255, 255, 255)), ((60, 150, 250), (150, 95, 60)), ((60, 195, 95), (255, 200, 90)))
VERSUCH, NOCH, SCHAUT, HOLT, PLOPP, SPRINGT, OBEN, LOS, ENDE = 34, 62, 92, 104, 134, 146, 162, 172, 234


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x0, x1, y in ((0, 18, 12), (36, 64, 12), (44, 58, 11)):     # Dünen
            b.rechteck(x0, y, x1 - x0, 14 - y, (70, 56, 92))
        b.rechteck(0, 14, 64, 1, SAND)
        b.rechteck(0, 15, 64, 1, SAND_D)
        for x, y in ((8, 2), (24, 1), (36, 3)):
            b.setze(x, y, (170, 175, 220))
    stern(bild, 58, 3, gross=True)
    if (f // 10) % 2:
        for dx, dy in ((-4, 0), (4, 0), (0, 4)):
            bild.setze(58 + dx, 3 + dy, (255, 230, 120))


def koenig(bild, x, y, n, steht=False, f=0, links=False):
    """König mit Krone, 4 breit; sitzt er, sind nur sechs Zeilen zu sehen."""
    c, bart = FARBEN[n]
    z = list(KOENIG)
    if zu(f, 50, 9 + 14 * n):
        z[2] = ".hhh"
    if steht:
        z += ["cccc", ".c.c" if (f // 4) % 2 and steht == 2 else "c.c."]
    mal(bild, x, y, z, {"y": (255, 215, 60), "h": (240, 195, 160), "k": (20, 12, 30), "b": bart, "c": c}, links)


def kamel(bild, x, f, hoecker, dick=0.0, rot=0.0, umblick=False, geht=False):
    """Kamel nach rechts, x = Mitte des vorderen Höckers; liefert die Orte der Höcker."""
    fell = mischen(FELL, (255, 90, 70), rot)
    wippt = 1 if geht and (f // 6) % 2 else 0
    hinten_x = x - 4 - 7 * (hoecker - 1)
    b = round(hinten_x)
    breit = round(x + 5) - b
    for k, bx in enumerate((b, b + 3, b + breit - 5, b + breit - 2)):   # Beine
        vor = (1 if (f // 6 + k) % 2 else 0) if geht else 0
        bild.rechteck(bx + vor, 11, 2, 3, FELL_D if k % 2 else fell)
    bild.rechteck(b, 8 + wippt, breit, 4 - wippt, fell)
    if dick > 0:                                        # er hat tief Luft geholt
        bild.rechteck(b + 1, 12, breit - 2, 1, fell)
        bild.rechteck(b - 1, 9, 1, 2, fell)
    bild.setze(b - 1, 9 + (f // 8) % 2, FELL_D)
    orte = []
    for n in range(int(hoecker + 0.999)):
        hx = round(x - 7 * n)
        hoch = min(1, hoecker - n)
        if hoch >= 0.5:
            bild.rechteck(hx - 2, 7 + wippt, 5, 1, fell)
            bild.rechteck(hx - 1, 6 + wippt, 3, 1, fell)
        orte.append((hx, 5 + wippt))
    hx = b + breit                                      # Hals und Kopf
    strich(bild, [(hx - 1, 9 + wippt), (hx + 1, 9 + wippt), (hx + 2, 6 + wippt)], fell, 2)
    kopf = ["ff...", "fkff.", "fffff", ".fffn"]
    if zu(f, 46, 20) or 0 < rot:
        kopf[1] = "fnff."
    mal(bild, hx + (2 if umblick else 4.5), 6 + wippt, kopf, {"f": fell, "k": (20, 12, 30), "n": (120, 70, 50)}, umblick)
    if dick > 0:                                        # dicke Backe
        bild.setze(hx + 4, 7, fell)
        bild.setze(hx + 5, 7, fell)
    return orte


def extra(bild, f, leer):
    kommt = weich(f, 0, 26)
    x = -8 + 42 * kommt
    geht = f < 26
    if f >= LOS:                                        # alle zusammen dem Stern entgegen
        x = 34 + 8 * (f - LOS) / (ENDE - LOS)
        geht = True
    hoecker = 2 if f < PLOPP else 3
    dick = 1 if HOLT <= f < PLOPP else 0
    rot = 0.75 * weich(f, HOLT + 8, PLOPP - 4) if f < PLOPP else 0.75 * (1 - weich(f, PLOPP, PLOPP + 10))
    dx = ((f // 2) % 2 if HOLT + 8 <= f < PLOPP else 0)
    orte = kamel(bild, x + dx, f, hoecker, dick, rot, SCHAUT - 4 <= f < HOLT, geht)
    for n in (0, 1):
        ox, oy = orte[n]
        koenig(bild, ox + 0.5, oy + (0 if f < PLOPP or f > PLOPP + 6 else -1), n, f=f)
    # der dritte König
    if f < VERSUCH:
        koenig(bild, -20 + 32 * weich(f, 4, 32), 13, 2, 2 if f < 32 else True, f)
    elif f < SPRINGT:
        kx, ky = 12, 13
        for t in (VERSUCH, NOCH):                       # hüpft hinauf und rutscht wieder herunter
            u = f - t
            if 0 <= u < 9:
                kx, ky = bogen(u / 9, 12, 13, 19, 8, 3)
            elif 9 <= u < 20:
                q = (u - 9) / 11
                kx, ky = 19 - 7 * q, 8 + 5 * q
        koenig(bild, kx, ky, 2, True, f)
        if NOCH + 22 <= f < PLOPP and (f // 6) % 2:
            bild.setze(15, 6, (150, 210, 255))
    elif f < OBEN:
        ox, oy = orte[2]
        kx, ky = bogen((f - SPRINGT) / (OBEN - SPRINGT), 12, 13, ox + 0.5, oy, 1.5)
        koenig(bild, kx, max(7, ky), 2, f < OBEN - 8, f)
    else:
        ox, oy = orte[2]
        koenig(bild, ox + 0.5, oy, 2, f=f)
    platzer(bild, f, PLOPP, 20, 6, (255, 255, 200), 7, 10)


bilder = szene("kammer", [], [eff("frage", SCHAUT - 4, 14, 12, 0), eff("ausruf", PLOPP + 2, 12, 12, 0)], ende=ENDE, hinten=hinten, extra=extra)
