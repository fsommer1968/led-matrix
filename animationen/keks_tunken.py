"""Die Maus tunkt ihren großen Keks in den Kakao, da bricht er ab, und die untere Hälfte versinkt im Glas. Der Kater holt den langen Löffel und fischt das Stück heraus, sie halten beide Hälften aneinander, und der Keks ist wieder ganz, dann bekommt jeder eine Hälfte."""
from szene import szene
from _form import mal, strich, zeichen
from _krimskrams import wegpunkt
from _neubau import DUNKEL, WEISS, kater
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import zu

NAME = "keks_tunken"
TITEL = "Der Keks bricht im Kakao ab"
MODELL = "Opus 5.6"

WAND, TUCH, TUCH_H = (70, 104, 206), (220, 40, 60), (255, 236, 236)
GLAS, KAKAO, SCHAUM = (214, 236, 255), (104, 48, 30), (190, 120, 80)
KEKS, SCHOKO = (255, 196, 90), (90, 40, 30)
LOEFFEL, LOEFFEL_D, PULLI = (255, 216, 60), (226, 150, 30), (40, 190, 100)
NIMMT, UEBER, TAUCHT, TIEF, BRICHT, HOCH, ZURUECK, HOLT, STEIL, DRIN, UNTER, HEBT, OBEN, PASST, TEILT, DA, BEISST, ENDE = 12, 24, 29, 36, 52, 60, 70, 86, 96, 108, 118, 124, 138, 148, 166, 180, 188, 234
MX, KX = 8, 55                                          # Maus und Kater
GL, GR = 22, 41                                         # Glas von Spalte bis Spalte
RAND, SPIEGEL, GRUND = 6, 8, 13                         # Zeilen: Glasrand, Kakaospiegel, Glasboden
MAUS = ["...bb......", "..baab.b...", "..baabbbb..", "...bbbbkbb.", "...bbbbbbba", "..ppppppb..", "a.pppppp...", "a.pppppp...", ".aabb.bb..."]
MF = {"a": (255, 120, 160), "b": (212, 214, 236), "k": DUNKEL, "d": (120, 110, 150), "w": WEISS, "p": PULLI, "m": (200, 30, 70)}
GANZ = ["..ooo..", ".osooo.", "ooooso.", "oosoooo", "oooooso", ".ooso..", "..ooo.."]
KF = {"o": KEKS, "s": SCHOKO}
NASS = {"o": (190, 112, 44), "s": SCHOKO}               # vollgesogen mit Kakao


def tisch(b):
    b.rechteck(0, 14, 64, 1, TUCH_H)
    b.rechteck(0, 15, 64, 1, TUCH)


def glas(b, f):
    """Großes Glas Kakao von der Seite, man sieht bis auf den Grund; obenauf Schaum und ein Marshmallow."""
    b.rechteck(GL + 1, SPIEGEL, GR - GL - 1, GRUND - SPIEGEL, KAKAO)
    b.rechteck(GL + 1, SPIEGEL, GR - GL - 1, 1, SCHAUM)
    b.rechteck(35, SPIEGEL - 1, 4, 2, WEISS)
    for x in (GL, GR):
        b.rechteck(x, RAND, 1, GRUND - RAND, GLAS)
    b.rechteck(GL, GRUND, GR - GL + 1, 1, GLAS)


def dampf(b, f):
    for x, v in ((33, 0), (38, 9)):
        for k in range(5):
            b.setze(x + ((f + v) // 6 + k // 2) % 2, 1 + k, (150, 176, 240))


def keks(b, x, y, teil="ganz", biss=0):
    """Runder Keks mit Schokostücken, 7 breit und 7 hoch, Mitte bei (x, y); teil: ganz, oben (3 Zeilen), unten (4 Zeilen, vollgesogen); biss 0 bis 3 = so weit ist er aufgegessen."""
    if teil == "ganz":
        z = GANZ
    elif teil == "oben":
        z = [["..ooo..", ".osooo.", "ooooso.", ".o..o.."], ["....o..", "...ooo.", "ooooso.", ".o..o.."], [".......", ".......", ".oooso.", ".o..o.."], []][biss]
    else:
        z = [[], [], []] + [["oosoooo", "oooooso", ".ooso..", "..ooo.."], ["oos....", "ooooo..", ".ooso..", "..ooo.."], [".......", ".......", ".oos...", "..ooo.."], []][biss]
    for k, r in enumerate(z):
        b.figur(round(x) - 3, round(y) - 3 + k, [r], NASS if teil == "unten" else KF)


def maus(b, x, y, f, augen="auf"):
    """Maus von der Seite, 11 breit und 9 hoch, schaut nach rechts."""
    z = list(MAUS)
    if augen == "zu" or augen == "auf" and zu(f, 46, 9) or augen == "froh" and (f // 9) % 2:
        z[3] = "...bbbddbb."
    if augen == "froh":
        z[4] = "...bbbbmmba"
    elif augen == "weit":
        z[3] = "...bbbwkbb."
        z[5] = "..ppppppm.."
    mal(b, x + 0.5, y, z, MF)


def loeffel(b, bx, by, px, py):
    """Langer Löffel: Schale 7 breit mit der Mitte bei bx, ihr Rand auf Zeile by; der Stiel führt zur Pfote (px, py)."""
    bx, by = round(bx), round(by)
    strich(b, [(bx + 3, by), (px, py)], LOEFFEL)
    strich(b, [(bx + 3, by + 1), (px, py + 1)], LOEFFEL)
    b.setze(bx - 3, by, LOEFFEL)
    b.rechteck(bx - 3, by + 1, 7, 1, LOEFFEL)
    b.rechteck(bx - 2, by + 1, 5, 1, LOEFFEL_D)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 14, WAND)
        tisch(e)
        glas(e, f)
    b = bild
    if f < TIEF:
        dampf(b, f)
    # der Keks auf seinem Weg ins Glas und zurück
    kx = wegpunkt(f, ((NIMMT + 5, 18), (UEBER, 27), (HOCH, 27), (ZURUECK, 18), (OBEN - 4, 18), (PASST, 27), (TEILT, 27), (DA, 18)))
    ky = wegpunkt(f, ((NIMMT, 9), (NIMMT + 8, 3), (UEBER, 3), (TAUCHT, 3), (TIEF, 8), (BRICHT, 8), (HOCH, 3), (ZURUECK - 4, 3), (ZURUECK + 4, 11), (OBEN - 8, 11), (OBEN, 3), (TEILT + 8, 3), (DA, 11)))
    if TIEF <= f < BRICHT:                              # genüsslich auf und ab
        ky -= (f // 6) % 2
    biss = min(3, max(0, 1 + (f - BEISST) // 12)) if f >= BEISST else 0
    # die untere Hälfte sinkt auf den Grund, der Löffel fischt sie heraus
    if f >= BRICHT:
        ux = wegpunkt(f, ((TEILT, 27), (TEILT + 4, 27), (DA, 46)))
        uy = wegpunkt(f, ((BRICHT, 8), (BRICHT + 10, 9), (UNTER - 5, 9), (UNTER, 7), (HEBT, 7), (OBEN, 3), (TEILT, 3), (TEILT + 6, 2), (DA, 5)))
        keks(b, ux, uy, "unten", biss)
        if BRICHT + 2 <= f < BRICHT + 26:               # Blasen steigen auf
            for k in range(3):
                b.setze(25 + 2 * k, 11 - ((f + 3 * k) // 3) % 4, SCHAUM)
    # die Maus und ihr Arm
    froh = f >= OBEN + 4
    maus(b, MX, 13, f, "weit" if BRICHT <= f < HOLT + 4 else "froh" if froh or TIEF <= f < BRICHT else "auf")
    q = min(1, max(0, (kx - 18) / 9))                   # vor dem Bauch fasst sie ihn von der Seite, über dem Glas von oben
    ax, ay = round(kx) - 4, round(ky + (1 if f < BRICHT else -1) * (1 - q) - 3 * q)
    knick = [(20, min(ay, 4))] if kx > 21 else []       # der Arm geht über den Glasrand
    for d in (0, 1):
        strich(b, [(x, y + d) for x, y in [(MX + 1, 10), (MX + 4, 10)] + knick + [(ax - 1, min(ay, 4) if knick else ay)]], PULLI)
    b.rechteck(ax, ay, 2, 2, MF["a"])
    keks(b, kx, ky, "ganz" if f < BRICHT else "oben", biss=biss)
    if f < BRICHT and f >= TAUCHT + 6 and ky > 6:       # was im Kakao steckt, ist schon dunkel
        for r in range(3, 7):
            b.figur(round(kx) - 3, round(ky) - 3 + r, [GANZ[r]], NASS)
    zeichen(b, f, "ausruf", BRICHT + 3, 16, 9, 0, (255, 236, 90))
    if ZURUECK + 5 <= f < HEBT + 4:                             # eine dicke Träne
        b.rechteck(MX + 4, 7 + (f - ZURUECK) // 4 % 4, 1, 2, (120, 220, 255))
    # der Kater mit dem langen Löffel
    kater(b, KX, 13, f, "weit" if BRICHT <= f < HOLT else "froh" if froh else "auf", blick=-1)
    px = wegpunkt(f, ((HOLT, 48), (STEIL, 47), (DRIN, 43), (TEILT, 43), (DA, 50)))
    py = wegpunkt(f, ((HOLT, 11), (STEIL, 5), (DRIN, 2), (TEILT, 2), (DA, 9)))
    if f >= HOLT:
        lx = wegpunkt(f, ((HOLT, 45), (STEIL, 42), (STEIL + 6, 36), (DRIN, 36), (UNTER, 27), (TEILT + 4, 27), (DA, 46)))
        ly = wegpunkt(f, ((HOLT, 11), (STEIL, 1), (STEIL + 6, 1), (DRIN, 11), (UNTER, 11), (HEBT, 10), (OBEN, 6), (TEILT, 6), (TEILT + 6, 5), (DA, 8)))
        loeffel(b, lx, ly, px, py)
        strich(b, [(KX - 4, 10), (px, py)], (255, 146, 50), 2)
        b.rechteck(round(px) - 1, round(py), 2, 2, WEISS)
        if TEILT + 4 <= f < DA + 6:                          # es tropft
            for k in range(2):
                y = ly + 3 + (f + 4 * k) % 8 * 0.8
                if y < SPIEGEL:
                    b.setze(lx - 1 + 2 * k, y, KAKAO)
    if f >= BEISST and biss < 3 and (f // 3) % 2:       # es krümelt
        b.setze(20, 13 - (f // 3) % 3, KEKS)
        b.setze(47, 13 - (f // 3) % 3, NASS["o"])
    if f >= PASST + 2:
        herzchen(b, 55 if f < DA else 32, 0 + (f // 10) % 2, (255, 110, 150))


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 190)
