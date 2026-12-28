"""Das Schwein suhlt sich glücklich in seiner braunen Schlammpfütze, da fängt es an zu schneien, und der ganze Schlamm verschwindet unter dem Schnee. Erst schaut es traurig, dann wirft es sich einfach in den Schnee und suhlt sich darin genauso, bis es weiß ist wie ein Schaf, und ein echtes Schaf verliebt sich sofort."""
from szene import szene
from _brotdose import lamm
from _form import mal, oval, zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import SCHATTEN, TAG, WEISS, fleck, schneewurf, zuschneien
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu

NAME = "schwein_schnee"
TITEL = "Schlamm aus Schnee"
MODELL = "Opus 5.6"

SCHWEIN = ["..........p..p...", "..........pp.pp..", "..c.....pppppppp.", ".c.pppppppppkppn.", "..cpppppppppppnnn", "..ppppppppppppnnn", "..ppppppppppppp..", "..pppppppppppp...", "..ppp.....ppp....", "..pp.......pp....", "..dd.......dd...."]
ROLLT_ = ["....dd.dd..dd.dd....", "....pp.pp..pp.pp....", "....pp.pp..pp.pp....", "...pphhhhhhhpp.p..p.", "..pphhhhhhhhpppp.pp.", ".cpphhhhhhhpppppppp.", "c.pppppppppppddpppnn", ".cppppppppppppppppnn", "...ppppppppp.ppppp.."]
ROLLT2 = ["...dd..dd..dd..dd...", "...pp..pp..pp..pp...", "....pp.pp..pp.pp....", *ROLLT_[3:]]
SF = {"p": (255, 150, 184), "h": (255, 190, 206), "c": (240, 96, 140), "n": (240, 96, 140), "k": (24, 14, 36), "d": (190, 70, 116)}
WF = {"p": (250, 252, 255), "h": (238, 242, 255), "c": (214, 224, 252), "n": (255, 150, 184), "k": (24, 14, 36), "d": (190, 70, 116)}
SCHLAMM, SCHLAMM_D, WIESE, WIESE_D = (176, 112, 66), (136, 82, 56), (120, 176, 80), (90, 140, 66)
SCHNEIT, WEISS_, SCHNUPPERT, SPRINGT, ROLLT, STEHT, SCHAF, NAH, ENDE = 46, 88, 92, 110, 116, 170, 178, 206, 236
PX = 24


def flecken(b, muster, x0, y0, farben, teil, f_an, grund):
    """Muster zeichnen, wobei ein wachsender Teil der Punkte schon die andere Farbe hat."""
    for r, zeile in enumerate(muster):
        for q, c in enumerate(zeile):
            if c != ".":
                an = c not in "kdn" and fleck(q, r, teil)
                b.setze(x0 + q, y0 + r, f_an[c] if an else grund[c])


def extra(bild, f, leer):
    weiss = min(1, max(0, (f - SCHNEIT - 6) / (WEISS_ - SCHNEIT - 6)))
    for e, w in ((bild, weiss), (leer, 0 if f < SCHNEIT else 1)):
        e.rechteck(0, 0, 64, 13, TAG)
        e.rechteck(0, 13, 64, 2, WIESE)
        e.rechteck(0, 15, 64, 1, WIESE_D)
        oval(e, PX, 14, 17, 1.6, SCHLAMM)
        e.rechteck(PX - 13, 15, 27, 1, SCHLAMM_D)
        zuschneien(e, 13, 2, w)
        zuschneien(e, 15, 1, w, SCHATTEN)
    matsch = {k: (SCHLAMM if k in "ph" else v) for k, v in SF.items()}
    if f < 16:                                          # da steht es und freut sich auf seine Pfütze
        flecken(bild, SCHWEIN, PX - 8, 3 - huepft(f, 1, 5), SF, 0.15, matsch, SF)
    elif f < SCHNEIT + 8:                               # und suhlt sich im Schlamm
        flecken(bild, ROLLT_ if (f // 5) % 2 else ROLLT2, PX - 9 + (0, 1, 2, 1, 0, -1, -2, -1)[(f // 3) % 8], 5, SF, 0.4, matsch, SF)
        for k in range(2):
            schneewurf(bild, (f + 9 * k) % 20, PX, 13, 15, 5, 5, farbe=SCHLAMM, seite=-1 if k else 1)
        if (f // 8) % 4 != 3:
            herzchen(bild, 45, 1 + (f // 8) % 2)
    elif f < SPRINGT:
        z = list(SCHWEIN)
        if zu(f, 50, 20):
            z[3] = z[3].replace("k", "d")
        tief = 1 if SCHNUPPERT <= f < SPRINGT - 4 and (f // 4) % 2 else 0
        flecken(bild, z, PX - 8, 3 + tief, SF, 0.25 * (1 - weiss), matsch, SF)
        zeichen(bild, f, "frage", SCHNEIT + 14, 30, 41, 1, (255, 60, 90))
        zeichen(bild, f, "ausruf", SPRINGT - 10, 12, 42, 1, (255, 60, 90))
    elif f < ROLLT:
        flecken(bild, SCHWEIN, PX - 8, 1, SF, 0, SF, SF)
    elif f < STEHT:                                     # und jetzt genauso im Schnee
        u = f - ROLLT
        flecken(bild, ROLLT_ if (f // 5) % 2 else ROLLT2, PX - 9 + (0, 1, 2, 1, 0, -1, -2, -1)[(f // 3) % 8], 5, SF, min(1, u / 40), WF, SF)
        for k in range(3):
            schneewurf(bild, (u + 7 * k) % 20, PX, 13, 14 + 3 * k, 6, 6, seite=-1 if k % 2 else 1)
        if (u // 8) % 4 != 3:
            herzchen(bild, 45, 1 + (u // 8) % 2)
    else:                                               # weiß und lockig wie ein Schaf
        z = list(SCHWEIN)
        if zu(f, 50, 20) or f >= NAH and (f // 9) % 2:
            z[3] = z[3].replace("k", "d")
        flecken(bild, z, PX - 8, 3 - (huepft(f, 1, 8) if f >= NAH else 0), SF, 1, WF, SF)
        for q in (17, 20, 23, 26, 29):                  # Löckchen auf dem Rücken
            bild.setze(q, 5 if q < 24 else 4, WEISS)
    # ein echtes Schaf kommt dazu
    if f >= SCHAF:
        x = wegpunkt(f, ((SCHAF, 70), (NAH, 46)))
        mal(bild, x, 13 - (huepft(f, 1, 8) if f >= NAH else 0), ["...www.www..", "kk.wwwwwwww.", "kkwwwwwwwwww", "kwkwwwwwwwww", "kkkwwwwwwwww", ".k.wwwwwwww.", "...kk...kk..", "...kk...kk.."] if f < NAH or (f // 9) % 2 == 0 else
            ["...www.www..", "kk.wwwwwwww.", "kkwwwwwwwwww", "kkkwwwwwwwww", "kkkwwwwwwwww", ".k.wwwwwwww.", "...kk...kk..", "...kk...kk.."], {"w": WEISS, "k": (110, 90, 150)})
        if f >= NAH:
            herzchen(bild, 40, 0 + (f // 10) % 2)
    # Schneefall
    if f >= SCHNEIT:
        for k in range(14):
            weg = (f - SCHNEIT) * 0.5 - (k * 5.7) % 17
            y = weg % 16
            if weg > 0 and y < 13 and (f < STEHT - 20 or y < 3 and not 36 < k * 9 % 64 < 46):
                x = (k * 9 + 3) % 64
                if f < SPRINGT + 6 and not (PX - 8 < x < PX + 10 and y > 2) or f >= SPRINGT + 6 and (x > 50 or x < 6):
                    bild.setze(x, round(y), WEISS)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 200)
