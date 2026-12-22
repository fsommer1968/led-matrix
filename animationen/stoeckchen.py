"""Das Kind wirft ein Stöckchen, und der Hund bringt einen dicken Baumstamm zurück, das Kind wirft noch einmal, und er schleppt eine ganze Tanne an. Beim dritten Mal zieht er mit aller Kraft an etwas Braunem, da kommt ein riesiges Mammut heran und legt dem Kind freundlich das kleine Stöckchen vor die Füße."""
from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import draussen, huepft, weich
from _figurinen import KIND, KINDF, bogen
from _form import mal, strich
from _raffen import gerafft
from _stell import zu
from _truhe import hund

NAME = "stoeckchen"
TITEL = "Bring das Stöckchen!"
MODELL = "Opus 5.6"

HIMMEL = (70, 134, 218)
HOLZ, HOLZ_D, HOLZ_H = (176, 104, 60), (124, 70, 52), (245, 196, 120)
MAMMUT = ["....bbbb..........", "..bbbbbbbbb.......", ".bbbbbbbbbbbbbbb..", ".bbkbbbbbbbbbbbbb.", ".bbbbbdbbbbbbbbbb.", "bbbbbbdbbdbbbdbbbb", "bbwwbbbbdbbbdbbbbb", "bbbwwbbbbbbbbbbbb.", "bb.wwwbbdbbdbbdbb.", "bb...bbbbbbbbbbbb.", "bb...bbb.bb..bbbb.", "bbb..bbb.bb..bbbb.", ".bb..ddd.dd..dddd."]
MF = {"b": (196, 96, 72), "d": (128, 54, 66), "k": (20, 14, 34), "w": (255, 250, 235)}
KX = 6
W1, HOL1, DA1, W2, HOL2, DA2, W3, HOL3, DA3, GIBT, NIMMT, ENDE = 12, 40, 62, 80, 104, 134, 152, 172, 210, 216, 230, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, schnee=(236, 242, 255), schatten=(140, 160, 216))
    for b in (bild, leer):
        for x, br in ((22, 9), (47, 7)):                # Wölkchen
            b.rechteck(x, 1, br, 1, (150, 190, 240))
            b.rechteck(x + 2, 0, br - 4, 1, (150, 190, 240))


def stock(b, x, y, dreh=0):
    x, y = round(x), round(y)
    for k in range(-2, 3):
        dx, dy = ((k, 0), (k, k // 2), (k // 2, k), (k, -k // 2))[dreh % 4]
        b.setze(x + dx, y + dy, HOLZ)


def stamm(b, x, y):
    """Dicker Baumstamm, 17 breit und 3 hoch."""
    x, y = round(x), round(y)
    b.rechteck(x - 8, y - 2, 17, 3, HOLZ)
    b.rechteck(x - 8, y, 17, 1, HOLZ_D)
    b.rechteck(x - 8, y - 2, 2, 3, HOLZ_H)
    b.setze(x - 8, y - 1, HOLZ)
    b.rechteck(x + 2, y - 4, 1, 2, HOLZ)
    b.setze(x + 3, y - 4, (60, 180, 90))


def liegende_tanne(b, x, y):
    """Umgelegte Tanne: Stamm links, Spitze rechts, 24 breit und 9 hoch."""
    x, y = round(x), round(y)
    b.rechteck(x - 13, y - 5, 5, 2, HOLZ)
    b.rechteck(x - 13, y - 5, 1, 2, HOLZ_H)
    for k in range(19):
        halb = (4, 4, 3, 3, 2, 4, 3, 3, 2, 1, 3, 2, 2, 1, 1, 2, 1, 1, 0)[k]
        b.rechteck(x - 8 + k, y - 4 - halb, 1, 2 * halb + 1, (20, 130, 64) if k % 5 else (50, 180, 90))
    for dx, dy in ((-7, -8), (-2, -8), (3, -7)):        # Schnee auf den Zweigen
        b.rechteck(x + dx, y + dy, 2, 1, (255, 255, 255))


def kind(b, x, y, f, wirft=0, staunt=False, froh=False):
    z = list(KIND)
    if zu(f, 52, 12) or froh and (f // 9) % 2:
        z[3] = ".hhhh."
    if wirft == 1:
        z[5], z[6] = "bbbbbb", ".bbbbh"
        z[4] = "hhhhh."
    elif wirft == 2:
        z[4], z[5], z[6] = ".hhhhh", "bbbbbb", "hbbbb."
    if staunt:
        z[4], z[5], z[6] = "hhkkhh", "bbbbbb", ".bbbb."
    mal(b, x, y, z, KINDF)


def extra(bild, f, leer):
    wurf_ = [w for w in (W1, W2, W3) if w - 8 <= f < w + 8]
    wirft = 0 if not wurf_ else 1 if f < wurf_[0] else 2
    staunt = DA1 - 6 < f < DA1 + 10 or DA2 - 8 < f < DA2 + 10 or HOL3 + 8 < f < GIBT
    # abgelegte Beute hinter dem Kind? sie liegt am Rand und wird vom Schnee weich verdeckt
    if DA1 <= f < W2:
        stamm(bild, 24, 13)
    if DA2 <= f < W3:
        liegende_tanne(bild, 26, 13)
    if W2 <= f < W2 + 16:                               # die Beute rollt aus dem Weg
        stamm(bild, 24 + 60 * weich(f, W2, W2 + 16), 13)
    if W3 <= f < W3 + 16:
        liegende_tanne(bild, 26 + 60 * weich(f, W3, W3 + 16), 13)
    kind(bild, KX, 13 - (huepft(f, 2, 8) if f > NIMMT else 0), f, wirft, staunt, f > NIMMT)
    # das Stöckchen fliegt
    for w in (W1, W2, W3):
        if w - 8 <= f < w:
            stock(bild, KX - 2, 6, 2)
        elif w <= f < w + 18:
            x, y = bogen((f - w) / 18, KX + 3, 7, 70, 9, 6)
            stock(bild, x, max(0, y), f // 2)
    # der Hund
    warte = 15
    for start, holt, da in ((W1, HOL1, DA1), (W2, HOL2, DA2), (W3, HOL3, DA3)):
        vorher = {W1: 0, W2: DA1, W3: DA2}[start]
        if vorher <= f < start + 3:
            if start == W1:
                hund(bild, warte + 2, 13 - huepft(f, 1, 6), f, froh=True)
            else:
                hund(bild, warte + 1 if start == W2 else warte - 1, 13 - (huepft(f, 1, 6) if f > start - 12 else 0), f, links=f < start - 12, sitzt=True, froh=True)
        elif start + 3 <= f < start + 22:
            hund(bild, warte + (f - start - 3) * 3.0, 13 - (f // 3) % 2, f, geht=True)
        elif holt <= f < da:
            p = weich(f, holt, da)
            if start == W1:
                x = 78 - (78 - warte) * p
                stamm(bild, x + 9 - 2, 10 + 3 * (p > 0.97))
                hund(bild, x + 4 - 4, 13, f, links=True, geht=True)
            elif start == W2:
                x = 82 - (82 - warte) * p
                liegende_tanne(bild, x + 11, 13)
                hund(bild, x, 13, f, links=True, geht=True)
    # beim dritten Mal: ein langer brauner Rüssel und hintendran das Mammut
    if f >= HOL3:
        p = weich(f, HOL3, DA3)
        x = 88 - (88 - 46) * p
        z = list(MAMMUT)
        if zu(f, 46, 10) or f > NIMMT and (f // 9) % 2:
            z[3] = z[3].replace("k", "b")
        if f < DA3 and (f // 6) % 2:
            z[-1] = ".bb.ddd..dd.dddd.."
        mal(bild, x, 13, [".." + r[2:] if n > 6 else r for n, r in enumerate(z)], MF)
        kopf = x - 9
        q = weich(f, DA3 - 4, GIBT)
        # der Rüssel: erst zieht der Hund daran, dann reicht er über den Hund hinweg zum Kind
        spitze = (kopf - 14 + (21 - kopf + 14) * q, 9 - 6 * q)
        mitte = (kopf - 5, 9 - 1 * q)
        weg_ = [(kopf + 1, 7), (kopf - 1, 9), mitte, spitze]
        strich(bild, weg_, MF["b"], 2)
        for k in range(3):
            bild.rechteck(round(kopf - 3 - 3.5 * k), round(9 - (1.6 * k + 0.6) * q), 1, 2, MF["d"])
        bild.rechteck(round(spitze[0]), round(spitze[1]), 1, 2, (255, 170, 160))
        if f < DA3:
            hund(bild, kopf - 21, 13 - (f // 4) % 2, f, links=True, geht=True)
        else:
            hund(bild, 16, 13, f, links=True, sitzt=True, froh=True)
            if f < NIMMT:
                n = weich(f, GIBT, NIMMT)
                stock(bild, spitze[0] - 1 - 9 * n, spitze[1] + 2 * n)
            else:
                stock(bild, KX + 1, 4 - (huepft(f, 2, 8)))
        if DA3 < f < GIBT + 6:
            frage(bild, 11, 0)
    if DA1 - 4 < f < DA1 + 10 or DA2 - 6 < f < DA2 + 8 or HOL3 + 12 < f < DA3:
        ausruf(bild, KX + 6, 0)
    if f > NIMMT + 6:
        herz(bild, 19, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
