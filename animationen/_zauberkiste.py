"""Figuren der fünfundsechzigsten Welle in hellen Farben: riesiger Hasenkopf, Geschenkschleife und große Köpfe von Maus, Hase, Bär und Rentier in einer Reihe, auf Wunsch mit dicker roter Nase."""
from _form import mal, oval
from _stell import zu

DUNKEL, WEISS = (30, 14, 36), (255, 255, 255)
HASE, ROSA = (246, 246, 255), (255, 140, 176)


def hasenkopf(b, x, y, f, augen="auf", mund="zu", blick=0):
    """Riesiger Hasenkopf von vorn ohne Ohren, 23 breit; y = Mitte (11); augen: auf, zu, froh, weit; mund: zu, lacht."""
    x, y = round(x), round(y)
    oval(b, x, y, 11, 5.6, HASE)
    for s in (-1, 1):
        oval(b, x + s * 8, y + 1.5, 1.6, 1, (255, 190, 212))
        ex = x + s * 5
        if augen in ("zu", "froh") or augen == "auf" and zu(f, 52, 20):
            b.rechteck(ex - 1, y - 1, 3, 1, DUNKEL)
            if augen == "froh":
                b.setze(ex - 2, y, DUNKEL)
                b.setze(ex + 2, y, DUNKEL)
        else:
            b.rechteck(ex - 1 + blick, y - 2, 3, 2 + (augen == "weit"), DUNKEL)
            b.setze(ex + blick, y - 2, (176, 170, 226))
    b.rechteck(x - 1, y, 3, 1, ROSA)
    b.setze(x, y + 1, ROSA)
    if mund == "lacht":
        b.setze(x - 3, y + 2, (150, 20, 60))
        b.setze(x + 3, y + 2, (150, 20, 60))
        b.rechteck(x - 2, y + 3, 5, 1, (150, 20, 60))
    else:
        b.rechteck(x - 2, y + 2, 2, 1, (170, 150, 190))
        b.rechteck(x + 1, y + 2, 2, 1, (170, 150, 190))


def bausch(b, x, y, farbe=(240, 46, 66), dunkel=(150, 20, 60)):
    """Geschenkschleife mit zwei Bauschen, 11 breit und 5 hoch; Mitte bei x, unterste Zeile y."""
    mal(b, x + 0.5, y, [".rrr...rrr.", "rrrrr.rrrrr", "rrddrrrddrr", "rrrrrrrrrrr", ".rr..r..rr."], {"r": farbe, "d": dunkel})


KOEPFE = {
    "maus": [".aaa.....aaa.", "aaaaa...aaaaa", "aaaaabbbaaaaa", ".aabbbbbbbaa.", "..bbbbbbbbb..", "..bbkbbbkbb..", "..bbkbbbkbb..", "..bbbbbbbbb..", "..bbbbbbbbb..", "...bbbbbbb...", "....bbbbb...."],
    "hase": [".ww...ww.", ".wp...pw.", ".wp...pw.", ".ww...ww.", ".wwwwwww.", "wwwwwwwww", "wwkwwwkww", "wwkwwwkww", "wwwwwwwww", "wwwwwwwww", ".wwwwwww.", "..wwwww.."],
    "baer": [".bb.......bb.", "bobb.bbb.bbob", "bbbbbbbbbbbbb", ".bbbbbbbbbbb.", ".bbbkbbbkbbb.", ".bbbkbbbkbbb.", ".bbboooooobb.", ".bbooooooobb.", ".bbooooooobb.", "..bbooooobb..", "...bbbbbbb..."],
    "rentier": ["ggg.g.....g.ggg", "..ggg.....ggg..", "...bbbbbbbbb...", ".eebbbbbbbbbee.", "...bbkbbbkbb...", "...bbkbbbkbb...", "...mmmmmmmmm...", "..mmmmmmmmmmm..", "..mmmmmmmmmmm..", "..mmmmmmmmmmm..", "...mmmmmmmmm..."],
}
KOPFF = {"a": (255, 120, 160), "b": (206, 210, 232), "k": (18, 12, 34), "w": (246, 246, 255), "p": (255, 150, 180), "o": (246, 210, 160), "g": (250, 226, 170), "e": (240, 190, 140), "m": (246, 208, 160)}
NASE_IN = {"maus": (8, (255, 90, 130), 1), "hase": (8, (255, 120, 160), 3), "baer": (7, (30, 14, 36), 3), "rentier": (8, (30, 14, 36), 3)}


def kopf(b, art, x, y, augen="auf", rot=False, glanz=True):
    """Kopf von vorn in einer Reihe (maus, hase, baer, rentier), Mitte bei x, Kinn auf Zeile y; augen: auf, zu, froh; rot = mit dicker roter Nase."""
    z = list(KOEPFE[art])
    n = next(k for k, r in enumerate(z) if "k" in r)
    fell = "w" if art == "hase" else "b"
    if augen != "auf":
        z[n] = z[n].replace("k", fell)
        if augen == "froh":                             # lachende Augen: ein kleiner Bogen
            r = z[n + 1]
            m = [k for k, c in enumerate(r) if c == "k"]
            z[n] = "".join("k" if k in m else c for k, c in enumerate(z[n]))
            z[n + 1] = "".join("k" if k - 1 in m or k + 1 in m else fell if k in m else c for k, c in enumerate(r))
        else:
            z[n + 1] = "".join("k" if c == "k" or 0 < k < len(z[n + 1]) - 1 and "k" == z[n + 1][k + (1 if k < len(z[n + 1]) // 2 else -1)] else c for k, c in enumerate(z[n + 1]))
    fb = dict(KOPFF)
    if art in ("baer", "rentier"):
        fb["b"] = (190, 114, 54) if art == "baer" else (206, 132, 68)
    mal(b, x + 0.5, y, z, fb)
    x, oben = round(x), round(y) - len(z) + 1
    zeile, c, breit = NASE_IN[art]
    if rot:
        zeile += art == "hase"                          # nicht zwischen die Augen
        for dy, w in ((-1, 3), (0, 5), (1, 5), (2, 3)):  # eine runde Kugel mit Glanzpunkt, sonst sieht sie aus wie ein Mund
            b.rechteck(x - w // 2, oben + zeile + dy, w, 1, (255, 32, 44))
        if glanz:
            b.rechteck(x - 1, oben + zeile, 1, 1, WEISS)
            b.setze(x - 1, oben + zeile - 1, (255, 150, 150))
    else:
        b.rechteck(x - breit // 2, oben + zeile, breit, 1, c)
        if breit == 3:
            b.setze(x, oben + zeile + 1, c)
