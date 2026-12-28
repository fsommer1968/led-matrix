"""Das große Pferd trabt durch den frischen Schnee, legt sich hinein und wälzt sich vergnügt auf dem Rücken, dass die Hufe in der Luft strampeln. Als es wieder aufsteht, ist es schneeweiß, und die Maus staunt über den fremden Schimmel, bis er sich schüttelt und der ganze Schnee auf ihr landet."""
from szene import szene
from _form import mal, zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import PFERD, PFERDF, SCHNEE, WEISS, fleck, maus, pferd, schneewurf, tag
from _setzkasten import herzchen
from _stell import zu

NAME = "pferd_waelzt"
TITEL = "Schneebad"
MODELL = "Opus 5.6"

RUECKEN = ["...hh..hh....hh..hh.....", "...bb..bb....bb..bb.....", "...db..bb....db..bb.....", "....bb.bb....bb.bb......", "..bbbbbnnnnnnbbbbb......", ".bbbbbbnnnnnnbbbbbb.....", "mbbbbbbbbbbbbbbbbbmbbbb.", "mmbbbbbbbbbbbbbbbmmbddbb", ".mbbbbbbbbbbbbbbbmmbbbnn", "...bbbbbbbbbbbbb..bbbnnn"]
RUECKEN2 = ["..hh..hh......hh..hh....", "..bb..bb......bb..bb....", "..db...bb....db...bb....", "...bb.bb.....bb..bb.....", *RUECKEN[4:]]
WEISSF = {"b": (250, 252, 255), "m": (206, 218, 250), "n": (255, 214, 214), "k": (24, 14, 36), "d": (206, 218, 250), "h": (120, 110, 160)}
DA, SINKT, ROLLT, HOCH, STEHT, STAUNT, SCHUETTELT, FERTIG, FREI, ENDE = 34, 46, 56, 116, 126, 130, 154, 172, 182, 210
PX = 24


def extra(bild, f, leer):
    tag(bild, leer)
    for e in (bild, leer):                              # Koppelzaun in der Ferne
        e.rechteck(0, 9, 64, 1, (140, 196, 250))
        for x in range(4, 64, 14):
            e.rechteck(x, 7, 2, 7, (140, 196, 250))
    if f < SINKT:
        x = wegpunkt(f, ((4, -14), (DA, PX)))
        pferd(bild, x, 13, f, geht=f < DA)
    elif f < ROLLT:                                     # es legt sich in den tiefen Schnee
        pferd(bild, PX, 13 + round(5 * (f - SINKT) / (ROLLT - SINKT)), f, zu_=True)
        schneewurf(bild, f - ROLLT + 6, PX, 13, 16, 5, 8)
    elif f < HOCH:
        u = f - ROLLT
        z = list(RUECKEN if (f // 5) % 2 else RUECKEN2)
        dx = (0, 1, 2, 1, 0, -1, -2, -1)[(u // 3) % 8]
        weiss = min(1, u / 44)
        x0 = PX - 12 + dx
        for r, zeile in enumerate(z):                   # der Schnee bleibt nach und nach hängen
            for q, c in enumerate(zeile):
                if c != ".":
                    voll = c not in "kh" and fleck(q, r, weiss)
                    bild.setze(x0 + q, 4 + r, WEISSF[c] if voll else PFERDF[c])
        for k in range(3):
            schneewurf(bild, (u + 7 * k) % 20, PX + dx, 13, 13 + 3 * k, 6, 6, seite=-1 if k % 2 else 1)
        if (u // 8) % 4 != 3:
            herzchen(bild, 47, 1 + (u // 8) % 2)
    elif f < STEHT:
        pferd(bild, PX, 18 - round(5 * (f - HOCH) / (STEHT - HOCH)), f, farben=WEISSF)
    else:
        schuettelt = SCHUETTELT <= f < FERTIG
        dx = (0, 1, 0, -1)[(f // 2) % 4] if schuettelt else 0
        p = min(1, max(0, (f - SCHUETTELT) / (FERTIG - SCHUETTELT)))
        z = list(PFERD)
        if zu(f, 52, 20) or schuettelt or f >= FREI and (f // 9) % 2:
            z[2] = z[2].replace("k", "d")
        for r, zeile in enumerate(z):
            for q, c in enumerate(zeile):
                if c != ".":
                    weiss = not fleck(q, r, p)
                    bild.setze(PX - 11 + q + dx, r, WEISSF[c] if weiss else PFERDF[c])
        if schuettelt:
            for k in range(3):
                schneewurf(bild, (f - SCHUETTELT + 5 * k) % 16, PX + 8, 6 + k, 22, 3, 7, dauer=16, seite=1)
                schneewurf(bild, (f - SCHUETTELT + 5 * k + 3) % 16, PX - 8, 6 + k, 14, 3, 5, dauer=16, seite=-1)
    # die Maus schaut zu und staunt
    if f < FERTIG - 6:
        maus(bild, 56, 13 - (1 if STAUNT <= f < STAUNT + 6 else 0), f, links=True, schal=(240, 60, 90))
        zeichen(bild, f, "frage", STAUNT, SCHUETTELT - STAUNT, 46, 1, (255, 236, 90))
    elif f < FREI:                                      # nur ein Schneehaufen mit Augen und Ohren
        mal(bild, 56.5, 13, ["...aa......", "..wwwww....", ".wkwwwww...", "awwwwwwww..", ".wwwwwwwww.", "wwwwwwwwwww"], {"w": WEISS, "a": (255, 130, 170), "k": (24, 14, 36)})
    else:
        maus(bild, 56, 13 - huepft(f, 2, 8), f, links=True, schal=(240, 60, 90), froh=True)
        schneewurf(bild, f - FREI, 56, 12, 6, 5, 8)
        bild.rechteck(50, 13, 13, 1, SCHNEE)
        herzchen(bild, 45, 0)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
