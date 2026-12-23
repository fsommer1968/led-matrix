"""Zwei rote Strümpfe hängen an der Leine, und der Bär greift links hinein, da kommt seine Tatze rechts wieder heraus und stibitzt der Maus den Keks. Beim zweiten Mal legt sie ihm ein kleines Päckchen in die Tatze, und er zieht es verdutzt aus seinem Strumpf und freut sich."""
from szene import szene
from _beiwerk import ausruf, baer, frage, herz
from _buehne import weich
from _figurinen import paket
from _form import mal, strich
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import zimmer
from _wunderkiste import keks

NAME = "zauberstrumpf"
TITEL = "Links hinein, rechts heraus"
MODELL = "Opus 5.6"

WAND = (40, 52, 116)
FELL = (222, 142, 74)
BX, S1, S2, MX = 7, 25, 38, 58                          # Bär, linker und rechter Strumpf, Maus
STRUMPF = ["wwwwww..", "wwwwww..", "rrrrrr..", "rrrrrr..", "rrrrrrr.", "rrrrrrrr", ".rrrrrrr"]
STF = {"w": (255, 255, 255), "r": (235, 40, 60)}
HINEIN = [(BX + 4, 8), (BX + 7, 4), (BX + 10, 1), (S1 - 4, 0), (S1 - 1, 1), (S1 - 1, 7)]     # Arm des Bären in den linken Strumpf
HERAUS = [(S2 - 1, 7), (S2 - 1, 1), (S2 + 2, 0), (S2 + 8, 1), (S2 + 14, 5)]                 # und aus dem rechten wieder heraus
GREIFT1, NIMMT, ZURUECK1, ISST, FRAGT, GREIFT2, GIBT, ZURUECK2, STAUNT, ENDE = 18, 46, 56, 84, 96, 128, 156, 166, 194, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        b.rechteck(18, 5, 30, 1, (150, 170, 230))       # die Leine
        for x in (18, 47):
            b.rechteck(x, 4, 1, 3, (255, 220, 120))


def weg(punkte, p):
    """Der Anfang des Linienzugs bis zum Anteil p seiner Länge; liefert die Punkte."""
    laengen = [max(abs(b[0] - a[0]), abs(b[1] - a[1])) for a, b in zip(punkte, punkte[1:])]
    rest, liste = p * sum(laengen), [punkte[0]]
    for (a, b), n in zip(zip(punkte, punkte[1:]), laengen):
        if rest <= 0:
            break
        q = min(1, rest / n)
        liste.append((a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q))
        rest -= n
    return liste


def extra(bild, f, leer):
    # wie weit steckt der Arm drin, wie weit schaut er drüben heraus?
    p = q = 0.0
    for a, n, z in ((GREIFT1, NIMMT, ZURUECK1), (GREIFT2, GIBT, ZURUECK2)):
        if a <= f < z + 26:
            p = weich(f, a, a + 12) * (1 - weich(f, z + 12, z + 26))
            q = weich(f, a + 12, n) * (1 - weich(f, z, z + 13))
    froh = f >= STAUNT + 8
    kaut = ISST <= f < FRAGT + 14
    baer(bild, BX, 13 - (huepft(f, 2, 9) if froh else 0), f, froh=froh or kaut and (f // 4) % 2)
    if p > 0:
        arm = weg(HINEIN, p)
        strich(bild, arm, FELL, 2)
    # die Beute kommt mit dem Arm aus dem linken Strumpf
    if p > 0 and f >= ZURUECK1 + 12 and f < ISST or p > 0 and f >= ZURUECK2 + 12:
        x, y = arm[-1]
        x, y = x + 1, max(2, y)
        if p < 0.9:
            if f < ISST:
                keks(bild, x + 1, max(2, y))
            else:
                paket(bild, x + 1, max(5, y + 3), 5, 4, (90, 210, 120), (255, 230, 90))
    elif ISST - 3 <= f < ISST + 12:
        weg_ = 2 * max(0, (f - ISST) // 5)              # Biss für Biss rückt er zum Maul
        keks(bild, BX + 7 - weg_, 8, rest=1 - 0.2 * weg_)
    elif f >= ZURUECK2 + 26:
        paket(bild, BX + 8, 13, 5, 4, (90, 210, 120), (255, 230, 90))
    # der Arm aus dem rechten Strumpf, vorn eine Tatze mit drei Krallen
    if q > 0:
        arm = weg(HERAUS, q)
        strich(bild, arm, FELL, 2)
        x, y = round(arm[-1][0]), round(arm[-1][1])
        if q > 0.35:
            bild.rechteck(x, y, 3, 3, FELL)
            bild.setze(x + 2, y + 1, (250, 215, 165))
        if f >= NIMMT and f < ISST and q > 0.2:
            keks(bild, x + 4, max(2, y + 1))
        if f >= GIBT and q > 0.2:
            paket(bild, x + 4, max(5, y + 4), 5, 4, (90, 210, 120), (255, 230, 90))
    # die beiden Strümpfe
    beule1, beule2 = 0.4 < p, q > 0 or 0.8 < p
    for x, beule in ((S1, beule1), (S2, beule2)):
        bild.rechteck(x - 3, 5, 6, 1, (120, 20, 50) if not beule else FELL)     # die Öffnung
        mal(bild, x + 1, 12, STRUMPF, STF)
        if beule:
            bild.rechteck(x - 4, 8 + (f // 4) % 2, 1, 2, STF["r"])
    # die Maus: erst hat sie einen Keks, dann keinen mehr, dann schenkt sie
    hops = 0
    if f < NIMMT:
        keks(bild, MX - 1, 6)
    if GREIFT2 - 14 <= f < GIBT:
        paket(bild, MX - 1, 8, 5, 4, (90, 210, 120), (255, 230, 90))
    if NIMMT + 6 <= f < FRAGT:
        ausruf(bild, 59, 2)
    if FRAGT + 2 <= f < GREIFT2 - 18:
        frage(bild, 57, 2)
    if froh:
        hops = huepft(f, 2, 8)
    maus(bild, MX, 13 - hops, f, links=not (f < NIMMT + 6), zu_=froh and (f // 9) % 2)
    if froh and f >= STAUNT + 14:
        herz(bild, 57, 2 + (f // 10) % 2)
        herz(bild, 16, 1 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
