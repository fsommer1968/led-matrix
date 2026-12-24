"""Der linke Christbaum hat nur rote Kugeln und der rechte nur blaue, und jeder schaut neidisch zum anderen hinüber. Da wirft der eine eine rote hinüber und der andere eine blaue zurück, immer hin und her, und die Maus in der Mitte schaut ihnen nach. Bei den letzten stoßen eine rote und eine blaue zusammen, und herunter fällt eine lila Kugel genau für die Maus."""
from szene import szene
from _form import tannenbaum
from _gestalten import huepft, maus, wurf
from _krabbelkiste import ruck
from _kramkiste import winternacht
from _raffen import gerafft
from _rumpelkammer import spitzenstern
from _setzkasten import herzchen
from _spielkiste import ball
from _stell import platzer, zu

NAME = "rot_und_blau_tauschen"
TITEL = "Rote Kugeln gegen blaue Kugeln"
MODELL = "Opus 5.6"

ROT, BLAU, LILA, DUNKEL = (255, 50, 70), (80, 160, 255), (190, 90, 255), (20, 12, 40)
LX, RX = 12, 51
ORTE = ((-5, 7), (4, 7), (-8, 11), (-4, 11), (3, 11), (7, 11))
WUERFE = ((0, 1, 40), (1, 0, 62), (0, 3, 84), (1, 2, 106))   # wer wirft (0 links, 1 rechts), welche Kugel, wann
FLUG, BEIDE, STOSS, LILA_DA, UNTEN, FROH, ENDE = 20, 130, 150, 164, 176, 186, 250


def hinten(bild, f, leer):
    winternacht(bild, leer, ((1, 4), (62, 3)))


def zwei(b, x, y, c):
    b.rechteck(round(x), round(y), 2, 2, c)
    b.setze(round(x), round(y), tuple(min(255, v + 90) for v in c))


def extra(bild, f, leer):
    froh = f >= FROH
    farben = [[ROT] * 6, [BLAU] * 6]
    flug = []
    dreht = [0, 0]
    for wer, k, t in WUERFE:
        if f >= t:
            c = farben[wer][k]
            farben[wer][k] = None
            ziel = 1 - wer
            if f < t + FLUG:
                flug.append((wer, k, (f - t) / FLUG, c))
            else:                                       # sie hängt nun drüben auf dem Platz, der dort frei wird
                farben[ziel].append((k, c))
            dreht[wer] += ruck(f - t, 1.6)
            dreht[ziel] += ruck(f - t - FLUG, 1.2)
    if f >= BEIDE:
        farben[0][4] = farben[1][4] = None
        for w in (0, 1):
            dreht[w] += ruck(f - BEIDE, 1.6)
    for w, x in ((0, LX), (1, RX)):
        s = 1 if w == 0 else -1
        dx = round(dreht[w]) * s
        tannenbaum(bild, x + dx, 1, 12)
        for k in range(6):
            if farben[w][k]:
                zwei(bild, x + dx + ORTE[k][0] * s - (s < 0), ORTE[k][1], farben[w][k])
        for k, c in farben[w][6:]:                      # fremde Kugeln: auf den Platz, der hier leer ist
            j = GEGEN[(w, k)]
            zwei(bild, x + dx + ORTE[j][0] * s - (s < 0), ORTE[j][1], c)
        # das Gesicht: beide schauen zueinander
        for e in (-1, 1):
            ex = x + dx + 2 * e + (s if e != s else 0)      # das innere Auge bleibt vom Rand weg
            if zu(f, 50, 12 + 9 * w) or froh and (f // 9 + w) % 2:
                bild.rechteck(ex, 7, 1, 1, DUNKEL)
            else:
                bild.rechteck(ex, 6, 1, 2, DUNKEL)
        if f < WUERFE[0][2] - 4:
            bild.rechteck(x + dx, 9, 2 if s > 0 else 2, 1, DUNKEL)
        else:
            bild.rechteck(x + dx - 1, 9, 3, 1, (230, 50, 90))
        if froh:
            spitzenstern(bild, x + dx, 0)
    # Kugeln in der Luft
    mitte = 0
    for wer, k, p, c in flug:
        s = 1 if wer == 0 else -1
        x0, x1 = (LX, RX) if wer == 0 else (RX, LX)
        a, y0 = x0 + ORTE[k][0] * s, ORTE[k][1]
        j = GEGEN[(1 - wer, k)]
        e, y1 = x1 - ORTE[j][0] * s, ORTE[j][1]
        x, y = wurf(p, a, y0, e, y1, 7)
        zwei(bild, x, max(1, y), c)
        mitte = -1 if x < 32 else 1
    if BEIDE <= f < STOSS:
        p = (f - BEIDE) / (STOSS - BEIDE)
        for s, x0, c in ((1, LX, ROT), (-1, RX, BLAU)):
            zwei(bild, x0 + 3 * s + (32 - 3 * s - x0 - 3 * s) * p, 11 - 13 * p + 5 * p * p, c)
    # klirr: rot und blau stoßen zusammen, halb und halb, und mischen sich zu lila
    if STOSS <= f < UNTEN:
        platzer(bild, f, STOSS, 32, 4, (255, 255, 255), 9, 16)
        platzer(bild, f, STOSS + 5, 32, 4, (255, 240, 150), 7, 14)
        if f < LILA_DA:
            zitt = (f // 2) % 2
            for dy, z in enumerate((".rb.", "rrbb", "rrbb", ".rb.")):
                for k, c in enumerate(z):
                    if c != ".":
                        bild.setze(30 + k + zitt, 2 + dy, ROT if c == "r" else BLAU)
        else:
            p = (f - LILA_DA) / (UNTEN - LILA_DA)
            ball(bild, 32.5, 5 + 3 * p * p, LILA)
    # die Maus schaut den Kugeln nach
    hop = huepft(f, 2, 9) if froh else 0
    links = mitte < 0 if mitte else f % 60 < 30 and f < 40 or bool(f >= FROH and (f // 24) % 2)
    maus(bild, 32, 13 - hop, f, links=links, schal=(255, 214, 60))
    if f >= UNTEN:                                      # sie trägt die lila Kugel auf dem Kopf
        ball(bild, 32.5, 8 - hop, LILA)
        if froh and f > FROH + 12:
            herzchen(bild, 26, 1 + (f // 10) % 2)
            herzchen(bild, 39, 1 + (f // 10 + 1) % 2)


# (Baum, Kugel des anderen) -> Platz am eigenen Baum: links wird 1 und 3 frei, rechts 0 und 2
GEGEN = {(1, 1): 0, (0, 0): 1, (1, 3): 2, (0, 2): 3}

bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
