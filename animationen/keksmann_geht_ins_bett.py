"""Auf dem Backblech liegt ein großer heller Teig, darin ist ein Keksmann ausgestochen. Er macht die Augen auf, steigt heraus und tanzt mit der Maus, und im Teig bleibt ein Loch, das genauso aussieht wie er. Dann muss er gähnen und legt sich wieder in sein Loch, denn es ist sein Bett, und die Maus deckt ihn mit einer Serviette zu."""
from szene import szene
from _form import mal
from _gestalten import huepft, maus, wurf
from _krimskrams import wegpunkt
from _manege import note
from _raffen import gerafft
from _rappelkiste import stube
from _stell import zu
from _zettelkasten import schlafz

NAME = "keksmann_geht_ins_bett"
TITEL = "Der Keksmann geht ins Bett"
MODELL = "Opus 5.6"

WAND, BLECH, TEIG, TEIG_D, LOCH = (40, 96, 130), (150, 160, 190), (255, 230, 176), (226, 184, 120), (116, 126, 164)
#        Keksmann, 9 breit und 11 hoch
MANN = ["...ccc...", "..ccccc..", "..ckckc..", "..ccccc..", "..ccccc..", "ccccrcccc", "wcccccccw", "...crc...", "..ccccc..", ".ccc.ccc.", ".ww...ww."]
MF = {"c": (206, 112, 44), "w": (255, 255, 255), "r": (240, 50, 70), "k": (70, 20, 40)}
STERN, HERZ = ["..l..", "lllll", ".lll.", ".l.l."], [".l.l.", "lllll", ".lll.", "..l.."]
LX = 43
WACH, RAUS, UNTEN, TANZT, MUEDE, HEIM, LIEGT, DECKT, ZU, ENDE = 30, 48, 66, 72, 142, 164, 184, 194, 210, 292


def mann(b, x, y, f, augen="auf", mund="froh", arme=0, loch=False):
    z = list(MANN)
    if arme % 2:                                        # Arme hoch
        z[4], z[5], z[6] = "w.ccccc.w", "ccccrcccc", "..ccccc.."
    if loch:
        mal(b, x + 0.5, y, MANN, {k: LOCH for k in MF})
        return
    if augen == "zu" or zu(f, 54, 20):
        z[2] = "..ccccc.."
    mal(b, x + 0.5, y, z, MF)
    x, y = round(x), round(y)
    if augen == "zu":
        for s in (-1, 1):
            b.rechteck(x + s - (s < 0), y - 7, 2, 1, (146, 70, 26))
    if mund == "gaehnt":
        b.rechteck(x - 1, y - 7, 3, 2, (110, 24, 40))
    elif mund == "froh":
        b.rechteck(x - 1, y - 6, 3, 1, (255, 255, 255))


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    bild.rechteck(24, 0, 39, 14, BLECH)
    bild.rechteck(26, 1, 35, 12, TEIG)
    bild.rechteck(26, 12, 35, 1, TEIG_D)
    for x, y in ((31, 5), (57, 6)):                     # hier sind schon ein Stern und ein Herz ausgestochen
        mal(bild, x + 0.5, y + 2, STERN if x < 40 else HERZ, {"l": LOCH})
    mann(bild, LX, 12, f, loch=True)
    drin = f < RAUS or f >= LIEGT
    # die Maus
    if f < DECKT:
        mx, hop = 5, 0
        if TANZT <= f < MUEDE:
            hop = huepft(f, 3, 12)
    else:
        mx, hop = wegpunkt(f, ((DECKT, 5), (ZU, 17))), huepft(f - DECKT, 2, 8) if f < ZU else 0
    # der Keksmann
    if drin:
        wach = WACH <= f < RAUS
        zuckt = (f // 3) % 2 if RAUS - 8 <= f < RAUS else 0
        mann(bild, LX - zuckt, 12, f, augen="auf" if wach else "zu", mund="froh" if wach else "")
    elif f < UNTEN:
        x, y = wurf((f - RAUS) / (UNTEN - RAUS), LX, 12, 18, 13, 1)
        mann(bild, x, max(10, y), f, arme=1)
    elif f < HEIM:
        tanzt = TANZT <= f < MUEDE
        x = 18 + (1 if tanzt and (f // 12) % 2 else 0)
        gaehnt = MUEDE + 4 <= f < HEIM - 4
        mann(bild, x, 13 - (huepft(f + 6, 2, 12) if tanzt else 0), f, arme=(f // 12) % 2 if tanzt else 0,
             augen="zu" if gaehnt else "auf", mund="gaehnt" if gaehnt else "froh")
        if tanzt:
            note(bild, 10, 3 + (f // 12) % 2, (255, 226, 90))
    else:
        x, y = wurf((f - HEIM) / (LIEGT - HEIM), 18, 13, LX, 12, 1)
        mann(bild, x, max(10, y), f, augen="zu", mund="")
    # die Maus trägt die Serviette herbei und breitet sie als Decke aus
    if f >= DECKT - 14:
        p = wegpunkt(f, ((ZU - 2, 0), (ZU + 14, 1)))
        w, h = round(4 + 9 * p), round(3 + 3 * p)
        dx = round(mx + 4 + (LX - 6 - mx - 4) * p)
        dy = round(12 - hop - h + 1 + p * 0 - 3 * p * (1 - p))
        bild.rechteck(dx, dy, w, h, (232, 54, 80))
        bild.rechteck(dx, dy, w, 1, (255, 255, 255))
        if p >= 1:
            for x, y in ((-4, 9), (0, 9), (4, 9), (-2, 11), (2, 11)):
                bild.setze(LX + x, y, (255, 190, 200))
    maus(bild, mx, 13 - hop, f, schal=(255, 214, 60), zu_=f >= ZU + 26)
    bild.rechteck(round(mx) - 3, 7 - hop, 4, 2, (255, 255, 255))      # ihre Bäckermütze
    bild.rechteck(round(mx) - 4, 6 - hop, 6, 1, (255, 255, 255))
    if f >= ZU + 16:
        schlafz(bild, f, LX + 6, 3, (90, 96, 190))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 214)
