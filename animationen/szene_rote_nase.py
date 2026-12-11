"""Der Weihnachtsmann hat sich im Schneesturm verlaufen. Ein Rentier mit leuchtender Nase zeigt ihm den Weg."""
from basis import ROT, mischen
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "szene_rote_nase"
TITEL = "Die rote Nase leuchtet heim"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    if f < 92:
        return
    if f < 168:
        rx, ri = zwischen(f, 92, 135, 76, 42), -1
    else:
        rx, ri = zwischen(f, 168, 250, 42, 92), 1
    nx = round(rx + ri * 6)
    for k in range(2, 17):
        for dy in range(-(k // 3), k // 3 + 1):
            xx, yy = nx + ri * k, 7 + dy + k // 5
            if 0 <= xx < 64 and 0 <= yy < 13 and bild.px[yy][xx] == leer.px[yy][xx]:
                bild.px[yy][xx] = mischen(bild.px[yy][xx], (150, 70, 20), 0.55 * (1 - k / 18))
    bild.rechteck(nx - (ri < 0), 6, 2, 2, ROT if (f // 5) % 3 else (255, 90, 60))

bilder = szene("schneefeld", [
    fig("weihnachtsmann", P(0, -8), P(45, 18, **R), P(62, 18, **L), P(78, 18, **R), P(172, 18), P(254, 70)),
    fig("rentier", P(92, 76, **L), P(135, 42, **L), P(168, 42, **R), P(250, 92))],
    [eff("frage", 55, 34, 26, 1), eff("herz", 140, 26, 30, 3)], wetter="schneesturm", extra=extra)
