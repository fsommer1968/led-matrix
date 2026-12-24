"""Figuren und Kniffe der dreiundsechzigsten Welle in hellen Farben: große Ziffern 4 und 7, Türchen in freier Farbe, riesige Köpfe von Kater, Bär und Schwein, verschwommene Klötze, gefüllte Umrisse, dicke Eule, winziger Kater, Kater mit rotem Maul, dunkle Maus für helle Gründe, fünfzackiger Stern und eine sparsame Blende."""
from _buehne import scheibe
from _form import mal, oval, strich
from _stell import zu

DUNKEL = (30, 14, 36)
GELB = {"y": (255, 214, 60)}
VIER = ["....yy.", "...yyy.", "..yyyy.", ".yy.yy.", "yy..yy.", "yyyyyyy", "yyyyyyy", "....yy.", "....yy.", "....yy."]
SIEBEN = ["yyyyyyy", "yyyyyyy", ".....yy", "....yy.", "....yy.", "...yy..", "...yy..", "..yy...", "..yy...", "..yy..."]


def tafel(b, x0, x1, y0=0, y1=13, farbe=(206, 36, 62), rahmen=(255, 190, 80)):
    """Kalendertürchen in freier Farbe mit Rahmen; y0 = -1 lässt den oberen Rahmen aus dem Bild ragen."""
    b.rechteck(x0, y0, x1 - x0 + 1, y1 - y0 + 1, rahmen)
    b.rechteck(x0 + 1, y0 + 1, x1 - x0 - 1, y1 - y0, farbe)


def verschwommen(b, x0, x1, y0, y1, n, grund=(14, 22, 84)):
    """Rechnet den Ausschnitt in Klötze von n mal n Bildpunkten um; der Himmel (grund) zählt nur schwach mit, damit die Klötze bunt bleiben."""
    if n < 2:
        return
    for by in range(y0, y1 + 1, n):
        for bx in range(x0, x1 + 1, n):
            orte = [(x, y) for y in range(by, min(y1 + 1, by + n)) for x in range(bx, min(x1 + 1, bx + n))]
            voll = [b.px[y][x] for x, y in orte if b.px[y][x] != grund]
            p = min(1, 2.4 * len(voll) / len(orte))
            c = grund if p < 0.2 else tuple(round(g + (sum(v[k] for v in voll) / len(voll) - g) * p) // 24 * 24 for k, g in enumerate(grund))
            for x, y in orte:
                b.px[y][x] = c


def gefuellt(zeilen, zeichen="f"):
    """Umriss-Muster, dessen Inneres mit zeichen gefüllt wird."""
    breit = max(map(len, zeilen)) + 2
    g = [list("." * breit)] + [list("." + z.ljust(breit - 1, ".")) for z in zeilen] + [list("." * breit)]
    offen, aussen = [(0, 0)], {(0, 0)}
    while offen:
        x, y = offen.pop()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + dx, y + dy)
            if 0 <= q[0] < breit and 0 <= q[1] < len(g) and q not in aussen and g[q[1]][q[0]] == ".":
                aussen.add(q)
                offen.append(q)
    return ["".join(zeichen if c == "." and (x, y) not in aussen else c for x, c in enumerate(z))[1:-1] for y, z in enumerate(g)][1:-1]


def grosskater(b, x, y, augen="auf", mund="zu", blick=0, farbe=(255, 140, 40), dunkel=(206, 92, 24)):
    """Riesiger Katerkopf von vorn, 27 breit, füllt die Höhe; y = Mitte (8); augen: auf, halb, zu, froh, weit, schielt; mund: zu, lacht, o; blick -1 bis 1."""
    x, y = round(x), round(y)
    for s in (-1, 1):                                   # spitze Ohren
        for k in range(6):
            b.rechteck(x + s * 9 - (3 - k // 2) + s * (2 - k // 2), y - 3 - k, 7 - 2 * (k // 2) - (k == 5), 1, farbe)
        for k in range(3):
            b.rechteck(x + s * 10 - 1 + (k == 2 and s < 0), y - 4 - k, 3 - (k == 2) * 2 + (k == 2), 1, (255, 150, 160))
    oval(b, x, y + 0.5, 13, 7.4, farbe)
    for dx in (-3, 0, 3):                               # Streifen auf der Stirn
        b.rechteck(x + dx, y - 7 + (dx != 0), 1, 3 if dx == 0 else 2, dunkel)
    for s in (-1, 1):
        oval(b, x + s * 2.5, y + 4, 3.2, 2.2, (255, 245, 230))
        for k in (0, 1):                                # Schnurrhaare
            strich(b, [(x + s * 9, y + 3 + k), (x + s * 15, y + 2 + 3 * k)], (255, 245, 230))
    for s in (-1, 1):
        ex = x + s * 6
        if augen in ("zu", "froh"):
            b.rechteck(ex - 2, y - 1 + (augen == "zu"), 5, 1, DUNKEL)
            if augen == "froh":
                b.setze(ex - 2, y, DUNKEL)
                b.setze(ex + 2, y, DUNKEL)
                b.setze(ex - 2, y - 1, farbe)
                b.setze(ex + 2, y - 1, farbe)
            continue
        oval(b, ex, y - 1, 3, 2.4 if augen != "weit" else 3, (190, 255, 150))
        p = ex + (blick if augen != "schielt" else -s * 2)
        b.rechteck(p - (1 if s > 0 and augen == "schielt" else 0), y - 3 if augen == "weit" else y - 2, 2, 4 if augen == "weit" else 3, DUNKEL)
        if augen == "halb":                             # schwere Lider
            b.rechteck(ex - 3, y - 4, 7, 3, dunkel)
    b.rechteck(x - 1, y + 2, 3, 1, (255, 90, 130))
    b.setze(x, y + 3, (255, 90, 130))
    if mund == "lacht":
        b.rechteck(x - 3, y + 5, 7, 1, (150, 20, 60))
        b.rechteck(x - 2, y + 6, 5, 1, (255, 130, 160))
    elif mund == "o":
        b.rechteck(x - 1, y + 5, 3, 2, (150, 20, 60))
    else:
        b.rechteck(x - 2, y + 5, 2, 1, DUNKEL)
        b.rechteck(x + 1, y + 5, 2, 1, DUNKEL)
        b.setze(x, y + 4, DUNKEL)


def baerkopf(b, x, y, fell, hell, ohr, augen="auf", mund="froh", blick=(0, 0), lid=None, weit=7):
    """Riesiger Bärenkopf in freien Farben, 27 breit; y = Mitte (8); augen: ein Wort oder je eines für links und rechts (auf, zu, froh, weit, halb), weit = ihr Abstand von der Mitte; mund: froh, lacht, o, bruellt."""
    x, y = round(x), round(y)
    for s in (-1, 1):
        scheibe(b, x + s * 11, y - 5, 3.3, fell)
        scheibe(b, x + s * 11, y - 5, 1.4, ohr)
    oval(b, x, y + 0.5, 13, 7.6, fell)
    oval(b, x, y + 4, 6, 3.4, hell)
    paar = (augen, augen) if isinstance(augen, str) else augen
    for s, a in zip((-1, 1), paar):
        ex = x + s * weit
        if a == "zu":
            b.rechteck(ex - 2, y - 1, 5, 1, DUNKEL)
        elif a == "froh":
            b.rechteck(ex - 1, y - 2, 3, 1, DUNKEL)
            b.setze(ex - 2, y - 1, DUNKEL)
            b.setze(ex + 2, y - 1, DUNKEL)
        elif a in ("weit", "halb"):
            oval(b, ex, y - 2, 2.3, 2.3, (255, 255, 255))
            b.rechteck(ex - 1 + blick[0], y - 3 + blick[1], 2, 3, DUNKEL)
            if a == "halb":
                b.rechteck(ex - 2, y - 4, 5, 2, lid or fell)
        else:
            b.rechteck(ex - 1, y - 3, 3, 3, DUNKEL)
            b.setze(ex, y - 3, (255, 255, 255))
    b.rechteck(x - 1, y + 1, 3, 2, DUNKEL)
    if mund == "lacht":
        b.rechteck(x - 3, y + 4, 7, 1, DUNKEL)
        b.rechteck(x - 2, y + 5, 5, 2, (170, 30, 70))
        b.rechteck(x - 1, y + 6, 3, 1, (255, 130, 160))
    elif mund == "bruellt":                             # weit offenes Maul mit vier Zähnen
        oval(b, x, y + 5, 5, 2.4, (150, 20, 60))
        b.rechteck(x - 2, y + 6, 5, 1, (255, 130, 160))
        for dx in (-3, 3):
            b.rechteck(x + dx, y + 3, 1, 2, (255, 255, 255))
    elif mund == "o":
        b.rechteck(x - 1, y + 5, 3, 2, DUNKEL)
    else:
        b.setze(x, y + 3, DUNKEL)
        b.rechteck(x - 2, y + 5, 5, 1, DUNKEL)
        b.setze(x - 3, y + 4, DUNKEL)
        b.setze(x + 3, y + 4, DUNKEL)


ROSA, ROSAH, ROSAD = (255, 138, 176), (255, 186, 206), (206, 70, 120)


def schweinskopf(b, x, y, augen="auf", mund="froh"):
    """Riesiger Schweinskopf von vorn, 27 breit; y = Mitte (7); augen: auf, zu, froh, zwinkert."""
    x, y = round(x), round(y)
    for s in (-1, 1):                                   # Schlappohren
        for k, (a, w) in enumerate(((8, 5), (8, 6), (9, 6), (10, 5), (11, 3))):
            b.rechteck(x + s * a - (w - 1 if s < 0 else 0) + (w - 1 if s < 0 else 0) - (w // 2), y - 7 + k, w, 1, ROSAD)
    oval(b, x, y + 0.5, 12, 6.6, ROSA)
    oval(b, x, y + 2, 5, 2.6, ROSAH)
    for s in (-1, 1):
        b.rechteck(x + s * 2 - (s < 0), y + 1, 2, 2, ROSAD)
        ex = x + s * 7
        a = augen if augen != "zwinkert" else ("auf" if s < 0 else "froh")
        if a == "auf":
            b.rechteck(ex - 1, y - 3, 3, 3, DUNKEL)
            b.setze(ex, y - 3, (255, 255, 255))
        else:
            b.rechteck(ex - 1, y - 2, 3, 1, DUNKEL)
            if a == "froh":
                b.setze(ex - 2, y - 1, DUNKEL)
                b.setze(ex + 2, y - 1, DUNKEL)
    if mund == "froh":
        b.rechteck(x - 2, y + 5, 5, 1, (150, 20, 60))
        b.setze(x - 3, y + 4, (150, 20, 60))
        b.setze(x + 3, y + 4, (150, 20, 60))


EULEDICK = [".ee.....ee.", ".eeeeeeeee.", "eewwwewwwee", "eewkwewkwee", "eewwwowwwee", "eeeeeoeeeee", "efefefefefe", ".efefefefe.", "...oo.oo..."]
EDF = {"e": (210, 130, 66), "f": (255, 205, 140), "w": (255, 255, 255), "k": (20, 14, 34), "o": (255, 190, 50)}


def dicke_eule(b, x, y, f, augen="auf", fluegel=0):
    """Dicke Eule von vorn, 11 breit und 9 hoch; fluegel: 0 angelegt, 1 oben, 2 unten."""
    z = list(EULEDICK)
    if augen == "zu" or augen == "auf" and zu(f, 54, 30):
        z[2], z[3], z[4] = "eeeeeeeeeee", "eeekeeekeee", "eekekokekee"
    mal(b, x + 0.5, y, z, EDF)
    x, y = round(x), round(y)
    for s in (-1, 1):
        if fluegel == 1:
            for k in range(4):
                b.rechteck(min(x + s * (5 + k), x + s * (6 + k)), y - 5 - k, 2, 2, EDF["e"])
        elif fluegel == 2:
            for k in range(4):
                b.rechteck(min(x + s * (5 + k), x + s * (6 + k)), y - 5 + k, 2, 2, EDF["e"])


MINIKATER = ["......o...o", "......ooooo", "o.....gkogk", ".ooooowwnww", ".oooooo....", ".o.o.oo...."]


def minikater(b, x, y, f, links=False, zittert=False):
    """Winziger Kater auf vier Pfoten, 11 breit und 6 hoch, schaut nach rechts."""
    z = list(MINIKATER)
    if zu(f, 50, 20):
        z[2] = "o.....ooooo"
    mal(b, x + ((f // 2) % 2 if zittert else 0), y, z, {"o": (255, 140, 40), "g": (150, 255, 130), "k": (20, 12, 36), "w": (255, 245, 230), "n": (255, 90, 130)}, links)


def stern5(b, x, y, farbe=(255, 214, 60), kern=(255, 250, 200)):
    """Fünfzackiger Stern, 5 breit und 5 hoch, um (x, y)."""
    mal(b, x + 0.5, y + 2, ["..s..", "sssss", ".sks.", ".sss.", "s...s"], {"s": farbe, "k": kern})


def seitenkater(b, x, y, f, links=False, geht=False, augen="auf", maul="zu", nickt=0):
    """Kater von der Seite wie in _truhe, aber mit dunkelrotem statt schwarzem Maul."""
    from _truhe import kater
    kater(b, x, y, f, links=links, geht=geht, augen=augen, maul=maul, nickt=nickt)
    if maul == "auf":
        x0, y0 = round(round(x) + (-0.5 if links else 1.5) - 3.5), round(y) - 3 + nickt
        b.rechteck(x0 + 2, y0 - 1, 3, 1, (150, 20, 60))
        b.rechteck(x0 + 2, y0, 3, 1, (255, 130, 160))


def dunkle_maus(b, x, y, f, links=False, schal=None, zu_=False, fell=(112, 114, 158)):
    """Die kleine Maus in dunklerem Grau für helle Gründe."""
    from _gestalten import MAUS
    z = list(MAUS)
    if zu_ or zu(f, 44, 8):
        z[2] = z[2].replace("k", "b")
    if schal:
        z[3] = ".sssb."
    mal(b, x, y, z, {"a": (236, 70, 120), "b": fell, "k": (10, 10, 20), "s": schal or (0, 0, 0)}, links)


def sparblende(bilder, schritt=24, rand=8):
    """Rundet beim Ein- und Ausblenden nur die Mischfarben; alles, was auch sonst vorkommt (der Himmel, der Schnee), bleibt genau, damit nichts flackert."""
    def weniger():
        alle = bilder()
        fest = {c for b in alle[rand:-rand] for z in b.px for c in z} | {c for z in alle[0].px for c in z}
        for b in alle[1:rand] + alle[-rand:-1]:
            b.px = [[c if c in fest else tuple(min(255, round(v / schritt) * schritt) for v in c) for c in z] for z in b.px]
        return alle
    return weniger
