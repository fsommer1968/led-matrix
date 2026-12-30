"""Figuren des Neuversuchs vom 30.12.2026 in hellen Farben: Bär von vorn, der zur Seite schaut, und Kater von der Seite."""
from _form import mal
from _neubau import DUNKEL, WEISS
from _stell import zu

BAER = [".bb.....bb.", "bpbbbbbbbpb", ".bbbbbbbbb.", ".bwkbbbwkb.", ".bbbpppbbb.", ".bbppkppbb.", "..bbpppbb..", ".bbbbbbbbb.", "bbbbpppbbbb", ".bbbpppbbb.", ".bbb...bbb."]
TRAURIG = ["...........", ".bb.....bb.", "bpbbbbbbbpb", ".bbbbbbbbb.", ".bddbbbddb.", ".bbbpppbbb.", ".bbppkppbb.", "..bpdddpb..", "bbbbpppbbbb", ".bbbpppbbb.", ".bbb...bbb."]
BAERF = {"b": (200, 120, 56), "p": (246, 200, 140), "k": DUNKEL, "w": WEISS, "d": (116, 58, 26), "c": (255, 140, 110), "m": (150, 20, 50)}
KATER = ["...........o...o", "oo.........oo.oo", ".oo........ooooo", "..o........ogkgk", "..oo.oooooooowwn", "...ooosoosooowww", "...oosoosoooo...", "...oooooooooo...", "...oo.oo.oo.oo..", "...ww.ww.ww.ww.."]
KATERF = {"o": (255, 140, 40), "s": (196, 84, 20), "g": (190, 255, 150), "k": DUNKEL, "w": (255, 246, 230), "n": (255, 90, 130), "z": (150, 70, 30)}


def baer(b, x, y, f, blick=1, augen="auf", backen=False, lacht=False, geht=False, hoch=False, tief=False):
    """Bär, 11 breit und 11 hoch; augen: auf, zu, froh, weit; backen = er hält die Luft an, hoch = beide Arme in der Luft, tief = er lässt den Kopf hängen."""
    z = list(TRAURIG if tief else BAER)
    if not tief:
        if blick < 0:
            z[3] = ".bkwbbbkwb."
        if augen == "zu" or augen == "auf" and zu(f, 50, 24) or augen == "froh" and (f // 9) % 2:
            z[3] = ".bddbbbddb."
        elif augen == "weit":
            z[2] = ".bwwbbbwwb."
        if backen:
            z[5], z[6] = ".ccppkppcc.", ".ccbpppbcc."
        if lacht:
            z[6] = "..bbmmmbb.."
    if geht and (f // 3) % 2:
        z[-1] = "..bbb.bbb.."
    if hoch:
        z[8], z[-1] = ".bbbpppbbb.", "bbb.....bbb"
    x, y = round(x), round(y)
    mal(b, x + 0.5, y, z, BAERF)
    if hoch:                                             # die Arme wachsen aus den Schultern
        for s in (-1, 1):
            b.rechteck(x + s * 5, y - 4, 1, 2, BAERF["b"])
            b.rechteck(x + s * 6, y - 6, 1, 3, BAERF["b"])
            b.rechteck(x + s * 6, y - 7, 1, 1, BAERF["p"])


def kater(b, x, y, f, links=False, geht=False, augen="auf", tief=0, schnell=False, steil=False):
    """Kater von der Seite, 16 breit und 10 hoch, schaut nach rechts; augen: auf, zu, weit; tief = so weit senkt er den Kopf, steil = der Schwanz ragt senkrecht auf, dann ist er nur 13 breit."""
    z = list(KATER)
    if steil:
        z[:5] = ["....o......" + z[0][11:]] + ["....o......" + q[11:] for q in z[1:3]] + ["....oo....." + z[3][11:], "....oooooooo"[:11] + z[4][11:]]
    if geht and (f // (3 if schnell else 4)) % 2:
        z[8], z[9] = "....ooo...ooo...", "....w.ww..w.ww.."
    if augen == "zu" or augen == "auf" and zu(f, 50, 12):
        z[3] = z[3][:11] + "ozzoz"
    elif augen == "weit":                                # große runde Augen
        z[2], z[3] = z[2][:11] + "owowo", z[3][:11] + "okoko"
    x0 = round(x) - 8
    b.figur(x0, round(y) - 9, [q[:11] + "....." if r < 6 else q for r, q in enumerate(z)], KATERF, spiegeln=links)
    b.figur(x0 + (0 if links else 11), round(y) - 9 + tief, [q[11:] for q in z[:6]], KATERF, spiegeln=links)
