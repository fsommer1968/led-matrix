"""Figuren und Kniffe der dreiundsiebzigsten Welle in hellen Farben: dicker Bär, dessen Augen nie an den Nachthimmel stoßen, Mauskopf von der Seite für kleine Fenster, Maus von vorn mit zartem Mund, Denkblase, runde Christbaumkugel und kleine Rakete."""
from _form import mal, oval
from _gestalten import MAUS, MF
from _schublade import DICK, DICKF, DUNKEL, WEISS
from _stell import zu


def sitzbaer(b, x, y, f, blick=0, augen="auf", mund="zu", backen=False, farben=None):
    """Bär von vorn, 10 breit und 11 hoch, wie _schublade.dickbaer, aber die Augen sitzen eine Zeile tiefer, mitten im Fell; blick -1 bis 1; augen: auf, zu, froh, weit; mund: zu, froh, o, pustet; backen = dicke rote Backen."""
    z = list(DICK)
    if mund in ("froh", "pustet"):
        z[5] = ".bbbrrbbb."
    elif mund == "o":
        z[5], z[6] = ".bbbrrbbb.", "bbbbrrbbbb"
    mal(b, x, y, z, {**DICKF, **(farben or {})})
    x0, ay = round(x - 5), round(y) - 7
    zu_ = augen == "zu" or augen == "froh" and (f // 9) % 2 or augen != "weit" and zu(f, 50, 16)
    for k in (2, 7):
        if zu_:
            b.rechteck(x0 + k - (k == 7), ay, 2, 1, (96, 50, 24))
            continue
        if augen == "weit":
            b.rechteck(x0 + k - (k == 7), ay - 1, 2, 2, WEISS)
        b.rechteck(x0 + k + blick, ay - 1, 1, 2, DUNKEL)
    if backen:
        for k in (1, 7):
            b.rechteck(x0 + k, ay + 1, 2, 2, (255, 140, 116))


def mauskopf(b, x, y, f, schal, links=False, zu_=False):
    """Kopf der winzigen Maus von der Seite, 6 breit und 4 hoch, zum Herausschauen aus kleinen Fenstern."""
    z = MAUS[:3] + [".sssb."]
    if zu_ or zu(f, 44, 8):
        z[2] = z[2].replace("k", "b")
    mal(b, x, y, z, {**MF, "s": schal}, links)


def denkblase(b, x, y, punkte, farbe=(246, 249, 255)):
    """Weiße Denkblase, 13 breit und 7 hoch, um (x, y); punkte = zwei Orte der kleinen Bläschen."""
    oval(b, x, y, 6, 2.9, farbe)
    for px, py in punkte:
        b.setze(px, py, farbe)


def rundkugel(b, x, y, farbe=(255, 50, 70)):
    """Runde Christbaumkugel, 4 breit und 4 hoch, linke obere Ecke (x, y), mit Glanzpunkt."""
    x, y = round(x), round(y)
    b.rechteck(x + 1, y, 2, 4, farbe)
    b.rechteck(x, y + 1, 4, 2, farbe)
    b.setze(x + 1, y + 1, (255, 200, 200))


def mausvorne(b, x, y, f, froh=False, staunt=False, zu_=False):
    """Größere Maus von vorn, 9 breit und 8 hoch, mit zartem rosa Mund statt eines roten."""
    from _rappelkiste import rosamaus
    rosamaus(b, x, y, f, zu_=zu_)
    x, y = round(x), round(y)
    if staunt:
        b.rechteck(x, y - 1, 1, 1, (120, 60, 110))
    elif froh:
        b.rechteck(x - 1, y - 1, 3, 1, (226, 110, 150))
        b.setze(x - 2, y - 2, (226, 110, 150))
        b.setze(x + 2, y - 2, (226, 110, 150))


def standrakete(b, x, y, farbe, feuer=0):
    """Kleine Rakete mit heller Spitze, 3 breit und 5 hoch, unterste Zeile y; feuer = 1 oder 2: so lang ist der Schweif."""
    x, y = round(x), round(y)
    b.setze(x, y - 4, (255, 255, 255))
    b.rechteck(x - 1, y - 3, 3, 3, farbe)
    b.rechteck(x, y - 3, 1, 3, tuple(min(255, v + 70) for v in farbe))
    b.setze(x - 1, y, farbe)
    b.setze(x + 1, y, farbe)
    if feuer:
        b.rechteck(x, y + 1, 1, feuer + 1, (255, 190, 70))
        b.setze(x + (feuer % 2 * 2 - 1), y + 1, (255, 130, 40))
