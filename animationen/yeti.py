"""Der Yeti stapft durch den Schnee. Als ein Kind kommt, versteckt er sich scheu hinter einer viel zu kleinen Tanne – und winkt dann doch."""
import baukasten as bk
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "yeti"
TITEL = "Der schüchterne Yeti"
MODELL = "Opus 5.5"

KOPF = ["....wwww.....", "...wwwwww....", "..wwbbbbww...", "..wbkbbkbw...", "..wbbbbbbw...", "..wwbrrbww..."]
LEIB = [".wwwwwwwwww..", "wwwwwwwwwwww.", "wwSwwwwwwSww.", "wwSwwwwwwSww.", "bb.wwwwww.bb.", "...wwwwww....", "...www.www...", "..bbb..bbb..."]
WINK = ["wwwwwwwwwwwb.", "wwwwwwwwwwwb.", "wwSwwwwww....", "wwSwwwwww....", "bb.wwwwww....", "...wwwwww....", "...www.www...", "..bbb..bbb..."]
FARBEN = {"w": (220, 230, 250), "S": (130, 150, 205), "b": (60, 120, 220), "k": (0, 0, 0), "r": (255, 80, 110)}


def hinten(bild, f, leer):
    for k in range(5):                          # Riesenspuren
        if f >= 10 + 13 * k:
            for b in (bild,):
                b.rechteck(-2 + k * 8, 13, 4, 2, (45, 58, 115))
    if f < 78:
        x, y = zwischen(f, 4, 76, -10, 25), -(f // 6 % 2)
    else:
        x, y = zwischen(f, 88, 102, 25, 31), 0
    zitter = f // 2 % 2 if 100 <= f < 150 else 0
    form = KOPF + (WINK if f >= 168 and f // 6 % 2 else LEIB)
    bild.figur(round(x) - 6 + zitter, round(y), form, FARBEN)
    for b in (bild, leer):
        bk._tanne(b, 31, 9)


bilder = szene("schneefeld", [
    fig("kind_gelb", P(72, 72, **L), P(128, 48, **L), P(150, 48, **R), P(162, 48, **L), P(188, 48, haltung="winkt", bewegung="huepfen", **L), P(248, 48))],
    [eff("ausruf", 80, 18, 36, 0), eff("frage", 132, 26, 52, 2), eff("ausruf", 172, 14, 52, 1), eff("herz", 196, 28, 42, 4), eff("herz", 226, 28, 42, 4)],
    wetter="schnee", ende=248, hinten=hinten)
