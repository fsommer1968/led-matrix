"""Drei Tannen stehen nebeneinander, und die erste ist ganz weiß vor lauter Schnee. Sie schüttelt sich, und der ganze Schnee landet auf der zweiten, die schüttelt sich auch, und nun hat ihn die dritte. Die schüttelt sich am allermeisten, und er plumpst auf den Bären, und der schüttelt sich so, dass alle drei wieder weiß sind."""
from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft
from _knopfdose import sitzbaer
from _raffen import gerafft
from _stell import zu

NAME = "schnee_wandert_weiter"
TITEL = "Der Schnee wandert weiter"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (30, 62, 150), (240, 244, 255), (166, 184, 238)
GRUEN, GRUEN_D, HELL, STAMM = (0, 150, 76), (0, 104, 62), (70, 210, 110), (150, 84, 40)
HALB = (0, 1, 2, 3, 2, 4, 5, 4, 5, 6)
XE = (7, 22, 37)
BX = 55
S1, D = 26, 46                                          # erster Schüttler, Abstand der Schüttler
SCHUETTELT, FLIEGT = 18, 18
FROH, ENDE = S1 + 4 * D + 6, 296


def tanne(b, x, f, weiss, augen, mund):
    """Tanne mit Gesicht, 13 breit und 12 hoch; weiss = Anteil der Zeilen (von oben), auf denen Schnee liegt."""
    x = round(x)
    grenze = round(weiss * len(HALB))
    for k, h in enumerate(HALB):
        c = SCHNEE if k < grenze else GRUEN
        b.rechteck(x - h, 2 + k, 2 * h + 1, 1, c)
        if k + 1 == len(HALB) or HALB[k + 1] < h:
            b.rechteck(x - h, 2 + k, 2 * h + 1, 1, SCHATTEN if k < grenze else GRUEN_D)
            b.setze(x - h, 2 + k, c if k < grenze else HELL)
            b.setze(x + h, 2 + k, c if k < grenze else HELL)
    b.rechteck(x - 1, 12, 3, 2, STAMM)
    b.rechteck(x - 3, 7, 7, 4, SCHNEE if grenze > 5 else GRUEN)   # Gesicht
    for s in (-1, 1):
        ex = x + 2 * s
        if augen == "zu" or zu(f, 58, 9 + x):
            b.rechteck(ex - 1, 8, 2, 1, (10, 40, 50))
        else:
            b.rechteck(ex, 7, 1, 2, (20, 16, 50))
            if grenze <= 5:
                b.rechteck(ex - 1 if s < 0 else ex + 1, 7, 1, 2, (255, 255, 255))
    if mund == "o":
        b.rechteck(x, 9, 1, 2, (140, 20, 60))
    else:
        b.rechteck(x - 1, 10, 3, 1, (255, 100, 130))


def ladung(b, u, x0, x1, breit=5):
    """Der ganze Schnee fliegt in dicken Brocken im Bogen von x0 nach x1."""
    if not 0 <= u < FLIEGT + 6:
        return
    for k in range(14):
        p = (u - (k % 5)) / FLIEGT
        if 0 <= p < 1:
            dx, dy = (k * 5) % (2 * breit + 1) - breit, (k * 3) % 7
            x = x0 + (x1 - x0) * p + dx * 0.9
            y = 4 + dy * (0.6 + 0.4 * p) - 14 * p * (1 - p)
            b.rechteck(round(x), max(0, round(y)), 2, 2, SCHNEE if k % 4 else SCHATTEN)


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    alle = S1 + 3 * D
    for k, x in enumerate(XE):
        t = S1 + k * D
        da = -99 if k == 0 else t - D + SCHUETTELT // 2 + FLIEGT       # wann der Schnee bei ihr ankommt
        weg = t + SCHUETTELT // 2
        w = min(1, max(0, (f - da) / 6)) * (1 - min(1, max(0, (f - weg) / 8)))
        zurueck = alle + SCHUETTELT // 2 + FLIEGT
        if f >= weg + 8:
            w = min(1, max(0, (f - zurueck + 2 * k) / 8))
        schuettelt = t <= f < t + SCHUETTELT
        dx = ((f // 2) % 2 * 2 - 1) if schuettelt else 0
        getroffen = da <= f < t and k > 0 or f >= zurueck and f < zurueck + 14
        tanne(bild, x + dx, f, w, "zu" if schuettelt else "auf", "o" if getroffen else "froh")
    # der Bär
    t = alle
    da = t - D + SCHUETTELT // 2 + FLIEGT
    weg = t + SCHUETTELT // 2
    schuettelt = t <= f < t + SCHUETTELT
    dx = ((f // 2) % 2 * 2 - 1) if schuettelt else 0
    weiss = da + 2 <= f < weg
    froh = f >= FROH + 20
    fell = {"b": (236, 240, 255), "o": (255, 255, 255), "n": (245, 208, 155)} if weiss else None
    sitzbaer(bild, BX + dx, 13 - (huepft(f, 2, 11) if froh else 0), f, blick=-1, augen="zu" if schuettelt else "weit" if weiss else "froh" if froh else "auf",
             mund="o" if weiss else "froh" if froh else "zu", farben=fell)
    if da + 4 <= f < t:
        ausruf(bild, 47, 0)
    # die fliegenden Ladungen
    for k in range(3):
        ziel = XE[k + 1] if k < 2 else BX
        ladung(bild, f - S1 - k * D - SCHUETTELT // 2, XE[k], ziel)
    for k, x in enumerate(XE):
        ladung(bild, f - alle - SCHUETTELT // 2 + 2 * k, BX, x)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)
