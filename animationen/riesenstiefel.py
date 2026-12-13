"""Ein Kind schiebt einen riesigen Stiefel vor die Haustür, damit der Nikolaus viel hineinlegen kann. Der Nikolaus staunt, klettert kurzerhand selbst hinein und schaut nur noch mit der Mütze heraus, als das Kind wiederkommt."""
from szene import P, R, L, eff, fig, szene
from basis import ROT, WEISS
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "riesenstiefel"
TITEL = "Der Riesenstiefel"
MODELL = "Opus 5.5"

WAND, TUER, LICHT = (40, 22, 30), (70, 26, 0), (200, 150, 0)
STEHT, NIKO, HINEIN, KIND = 50, 96, 140, 180
SCHIEB = [(10, 6, 0), (STEHT, 20, 0)]                 # Stiefel: x der linken Kante


def stiefel(bild, x):
    bild.rechteck(x, 4, 7, 2, WEISS)                    # Pelzrand
    bild.rechteck(x, 6, 7, 8, ROT)                      # Schaft
    bild.rechteck(x + 7, 9, 5, 5, ROT)                  # Fuß


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(0, 2, 12, 11, WAND)                  # Hauswand mit Tür
        b.rechteck(3, 5, 6, 8, TUER)
        b.setze(7, 9, LICHT)


def extra(bild, f, leer):
    x = round(pfad(f, SCHIEB)[0])
    stiefel(bild, x)


bilder = szene("kammer", [
    fig("kind_rot", P(10, 2, **R), P(STEHT, 16, **R), P(STEHT + 10, 16, haltung="winkt", **R), P(STEHT + 22, 16, **L),
        P(STEHT + 36, 4, **L), P(STEHT + 38, 4, **L)),
    fig("nikolaus", P(NIKO, 72, **L), P(NIKO + 24, 44, **L), P(HINEIN, 40, **L), P(HINEIN + 12, 25, y=13, bogen=8, **L),
        P(HINEIN + 13, 24, y=14, **L), P(KIND + 20, 24, y=14, **L), P(KIND + 21, 24, y=13, bewegung="wackeln", **L),
        P(240, 24, y=13, bewegung="wackeln", **L)),
    fig("kind_rot", P(KIND, 4, **R), P(KIND + 12, 10, **R), P(KIND + 14, 10, haltung="jubelt", **R), P(240, 10, haltung="jubelt", **R))],
    [eff("frage", NIKO + 30, 20, 46, 0), eff("ausruf", HINEIN + 4, 14, 40, 0), eff("ausruf", KIND + 12, 14, 10, 0),
     eff("herz", KIND + 26, 34, 30, 0)],
    ende=240, hinten=hinten, extra=extra)
