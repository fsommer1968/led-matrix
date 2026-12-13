#!/usr/bin/env python3
"""Wie groß wird eine Szene ohne bestimmte Figuren oder ohne Effekte? Hilft, wenn groesse.py „ZU GROSS“ meldet.

  python3 werkzeug/groesse_ohne.py NAME FIGUR [FIGUR …]     (Figur „eff“ = alle Effekte weglassen)

Gibt die Bytes nach der Matrix-Kompression aus (Grenze siehe animationen/groesse.py).
"""
import importlib
import os
import sys
import tempfile

LED = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(LED, "animationen"))
sys.path.insert(0, os.path.join(LED, "pi"))
import a2pl  # noqa: E402
import basis  # noqa: E402
import szene as sz  # noqa: E402
from matrix_upload import gif_bilder  # noqa: E402

orig = sz.szene
name, weg = sys.argv[1], sys.argv[2:]


def ohne(h, figs, eff=(), **k):
    figs = [f for f in figs if f["figur"] not in weg]
    return orig(h, figs, () if "eff" in weg else eff, **k)


sz.szene = ohne
bilder = importlib.import_module(name).bilder()
with tempfile.TemporaryDirectory() as d:
    t = os.path.join(d, "t.gif")
    basis.speichern([x.image() for x in bilder], t)
    bb, _ = gif_bilder(t)
print(weg, sum(len(a2pl.compress(x)) for x in bb))
