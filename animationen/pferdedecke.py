"""Das Pferd steht frierend im Schnee, der sich auf seinem Rücken türmt, und der Stallbursche bringt ihm die rote Winterdecke. Da schüttelt es sich kräftig, und aller Schnee landet auf dem Jungen, der nun selbst zittert, also nimmt das Pferd die Decke ins Maul und legt sie ihm um."""
from szene import szene
from _form import mal, zeichen
from _krimskrams import wegpunkt
from _neubau import PFERD, PFERDF, WEISS, kind, schneewurf, tag
from _setzkasten import herzchen
from _stell import zu

NAME = "pferdedecke"
TITEL = "Die Pferdedecke"
MODELL = "Opus 5.6"

ROT = (230, 40, 70)
JUNGE = {"m": (40, 160, 90), "s": (255, 206, 50), "j": (150, 80, 210), "p": (60, 90, 170)}
KOMMT, DA, SCHUETTELT, VOLL, STEHT, BIBBERT, NIMMT, LEGT, WARM, ENDE = 18, 50, 66, 84, 90, 96, 122, 144, 156, 206
PX, KX = 16, 48


def karo(q, r):
    """Muster der Decke: breite rote und schmale weiße Streifen, in den Falten etwas dunkler."""
    if r % 3 == 2:
        return WEISS if q % 4 else (206, 214, 246)
    return ROT if q % 4 else (176, 22, 56)


def decke_gefaltet(b, x, y):
    """Die gestreifte Decke hängt aus den Händen herunter, oben gerafft, unten breit mit gewelltem Saum, bis 11 breit und 7 hoch."""
    x, y = round(x), round(y)
    for r, (a, n) in enumerate(((2, 3), (0, 5), (-2, 8), (-3, 9), (-4, 10), (-5, 11), (-5, 11))):
        for q in range(a, a + n):
            if r < 6 or (q // 2) % 2:                   # der Saum wirft Falten
                b.setze(x + q, y - 1 + r, karo(q + 10, r))


def extra(bild, f, leer):
    tag(bild, leer)
    frei = f >= VOLL
    schuettelt = SCHUETTELT <= f < VOLL
    # das Pferd, zuerst mit einem dicken Schneeberg auf Rücken und Kopf
    friert = f < SCHUETTELT - 6
    dx = (f // 2) % 2 if friert and (f // 14) % 2 else (0, 1, 2, 1, 0, -1, -2, -1)[f % 8] if schuettelt else 0
    px = PX + wegpunkt(f, ((BIBBERT + 8, 0), (NIMMT, 9), (NIMMT + 12, 9), (LEGT, 14), (LEGT + 4, 14), (WARM + 10, 6)))
    geht = BIBBERT + 8 <= f < NIMMT or LEGT + 4 <= f < WARM + 10
    z = list(PFERD)
    if schuettelt or zu(f, 52, 20) or f >= WARM and (f // 9) % 2:
        z[2] = z[2].replace("k", "d")
    if geht and (f // 4) % 2:
        z[11], z[12], z[13] = "...db.b.....db.b......", "..dd..bb...dd..bb.....", "..hh..hh...hh..hh....."
    x0 = PX - 11 + dx
    mal(bild, px + dx, 13, z, PFERDF)
    if friert and (f // 14) % 2:
        for y in (3, 6, 9):                             # Zitterstriche
            bild.setze(1 + (f // 3) % 2, y, (40, 80, 190))
            bild.setze(2 + (f // 3) % 2, y + 1, (40, 80, 190))
    if not frei:
        rest = 1 if f < SCHUETTELT else max(0, 1 - (f - SCHUETTELT) / (VOLL - SCHUETTELT))
        for q in range(3, 14):                          # Schneeberg auf dem Rücken
            h = round((2 + (q % 5 != 0) + (5 < q < 11)) * rest)
            bild.rechteck(x0 + q, 6 - h + 1, 1, h, WEISS)
        if rest > 0.4:
            bild.rechteck(x0 + 15, 1, 4, 1, WEISS)
            bild.rechteck(x0 + 19, 2, 3, 1, WEISS)
    # der Junge kommt mit der Decke
    if f < KOMMT:
        kx = 72
    else:
        kx = wegpunkt(f, ((KOMMT, 72), (DA, KX)))
    if f < VOLL - 4:
        kind(bild, kx, 13, f, links=True, geht=KOMMT <= f < DA, farben=JUNGE, arme="vor")
        decke_gefaltet(bild, kx - 7, 8)
        zeichen(bild, f, "ausruf", SCHUETTELT, 18, 57, 0, (255, 60, 90))
    elif f < WARM:                                      # lauter Schnee, nur Augen und Arme schauen heraus
        zittert = (f // 2) % 2 if BIBBERT <= f < LEGT else 0
        kind(bild, KX + zittert, 13, f, links=True, farben={k: WEISS for k in "msjp"} | {"h": (232, 238, 255), "w": (214, 226, 255), "b": (200, 214, 250)})
        for r, (a, n) in enumerate(((-2, 5), (-3, 7), (-4, 9), (-4, 9))):
            bild.rechteck(KX + a + zittert, 1 + r, n, 1, WEISS)
        if f < NIMMT:
            decke_gefaltet(bild, KX - 9, 8)
        if BIBBERT <= f < LEGT:                         # Zitterstriche
            for y in (4, 7, 10):
                bild.setze(KX + 6 + (f // 3) % 2, y, (40, 90, 200))
                bild.setze(KX + 7 + (f // 3) % 2, y + 1, (40, 90, 200))
    else:
        kind(bild, KX, 13, f, links=True, froh=True, mund="lacht", farben=JUNGE)
    if schuettelt or f < STEHT:
        for k in range(4):
            u = f - SCHUETTELT - 5 * k
            schneewurf(bild, u, PX + 2, 5, 34, 2, 10, dauer=15, seite=1)
            schneewurf(bild, u - 2, PX - 2, 5, 14, 3, 5, dauer=13, seite=-1)
    # die Decke wandert mit dem Maul des Pferdes zum Jungen
    if NIMMT <= f < LEGT:
        dy = wegpunkt(f, ((NIMMT, 8), (NIMMT + 12, 5), (LEGT, 5)))
        dxx = wegpunkt(f, ((NIMMT + 12, KX - 9), (LEGT, KX - 4)))
        decke_gefaltet(bild, dxx, dy)
    elif f >= LEGT:                                     # sie liegt um seine Schultern
        n = min(6, 1 + (f - LEGT))
        for r in range(n):
            for q in range(-5 - (r > 1), 5 + (r > 1)):
                bild.setze(KX + q, 8 + r, karo(q + 10, r))
        if n == 6 and f >= WARM:
            bild.setze(KX - 2, 9, WEISS)                # ein Knopf hält sie zu
    if f >= WARM:
        herzchen(bild, 39, 0 + (f // 10) % 2)
        for k in range(8):                              # der Schnee ist abgefallen
            schneewurf(bild, f - WARM, KX, 12, 8, 5, 8)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
