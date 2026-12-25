"""Eine kleine Schneewolke hat die Maus so gern, dass sie ihr überallhin nachläuft, und immer schneit es nur auf sie. Auf der grünen Wiese sitzt der Bär traurig neben seinem Schlitten, denn dort liegt kein Schnee. Da kommt die Maus mit ihrer Wolke, alles wird weiß, und er zieht sie auf dem Schlitten davon."""
from szene import szene
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import rodel, seil
from _sammelsurium import baerchen
from _schublade import woelkchen
from _setzkasten import herzchen
from _zettelkasten import tropfen_rollt

NAME = "wolke_nur_fuer_die_maus"
TITEL = "Die Wolke läuft mit"
MODELL = "Opus 5.6"

HIMMEL, GRUEN, GRUEN_D, WEISS, SCHATTEN = (96, 176, 250), (70, 190, 84), (40, 140, 70), (246, 249, 255), (170, 192, 240)
BLUMEN = ((5, (255, 220, 70)), (33, (255, 130, 170)), (42, (255, 255, 255)), (61, (255, 220, 70)))
BX, SX, HALT = 54, 43, 24                               # Bär, Schlitten und wo die Maus stehen bleibt
DA, SIEHT, KOMMT, SCHNEIT, WEISS_AB, AUF, LOS, ENDE = 78, 92, 104, 122, 172, 190, 218, 282


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, GRUEN)
        b.rechteck(0, 15, 64, 1, GRUEN_D)
        for x, c in BLUMEN:
            b.setze(x, 13, GRUEN)
            b.setze(x, 12, c)
    zieht = f >= LOS
    weg = max(0, f - LOS) * 0.72
    mx = wegpunkt(f, ((4, -8), (DA, HALT), (KOMMT, HALT), (SCHNEIT, 33)))
    wx = wegpunkt(f, ((10, -9), (DA + 8, HALT), (KOMMT + 6, HALT), (SCHNEIT + 12, 43), (WEISS_AB + 2, 43), (AUF + 4, 25))) + weg * 0.95
    # unter der Wolke wird es weiß: erst nur eine Spur, dann die ganze Wiese
    rechts = wegpunkt(f, ((10, -4), (DA + 8, HALT + 5), (KOMMT + 6, HALT + 5), (SCHNEIT + 12, 50), (WEISS_AB, 64)))
    for x in range(max(0, min(64, round(rechts)))):
        bild.setze(x, 14, WEISS)
        bild.setze(x, 15, SCHATTEN)
        if bild.hole(x, 12) != HIMMEL:                  # die Blumen deckt der Schnee zu
            bild.setze(x, 12, HIMMEL)
            bild.setze(x, 13, HIMMEL)
    # Schneeflocken fallen nur aus ihr
    breit = 5 if f < SCHNEIT else 7
    for k in range(6 if f < SCHNEIT else 8):
        u = (f + 7 * k) % 28
        if u < 24:
            bild.setze(round(wx) - breit + (k * 5) % (2 * breit + 1), 7 + u // 3, WEISS)
    # der Schlitten und der Bär
    froh = f >= WEISS_AB
    bx = BX + weg
    sx = SX + weg
    baer_y = 13 - (huepft(f, 2, 9) if froh and not zieht else 0)
    if zieht or f >= AUF + 10:
        seil(bild, sx + 5, 11, bx - 3, 11, 0.2, (130, 76, 56))
    rodel(bild, sx, 13, 9)
    baerchen(bild, bx, baer_y, f, zu_=f < DA, froh=froh and not zieht, geht=zieht, staunt=SCHNEIT + 6 <= f < SCHNEIT + 30)
    if 16 <= f < DA + 14:
        tropfen_rollt(bild, BX - 2, 11, f, (30, 90, 230))
    # die Maus
    if f < AUF:
        geht = f < DA or KOMMT <= f < SCHNEIT
        maus(bild, mx, 13 - ((f // 4) % 2 if geht else huepft(f + 4, 2, 9) if froh else 0), f, schal=(255, 90, 120))
    elif f < AUF + 12:                                  # sie hüpft auf den Schlitten
        p = (f - AUF) / 12
        maus(bild, 33 + (SX - 33) * p, round(13 - 3 * p - 8 * p * (1 - p)), f, schal=(255, 90, 120))
    else:
        maus(bild, sx, 10 - (huepft(f, 1, 8) if zieht else 0), f, schal=(255, 90, 120))
    woelkchen(bild, wx, 6, f, blick=1 if f < WEISS_AB else 0)
    if SIEHT <= f < KOMMT:                              # ihr fällt etwas ein
        for y, h in ((3, 3), (7, 1)):
            bild.rechteck(33, y, 1, h, (255, 230, 60))
    if AUF + 10 <= f < LOS:
        herzchen(bild, BX, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
