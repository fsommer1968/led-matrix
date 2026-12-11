"""Tests für Baukasten, Blindtest, Szene des Tages und Tagesregie – ohne KI, Netz und Matrix.
Aufruf: .venv/bin/python -m unittest pi/test_ki.py"""
import copy
import datetime as dt
import io
import json
import os
import random
import sys
import tempfile
import unittest
from unittest import mock

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HIER, os.path.join(HIER, "..", "animationen")]
import baukasten as bk  # noqa: E402
import matrix_blindtest as bt  # noqa: E402
import matrix_ki as ki  # noqa: E402
import matrix_regie as mr  # noqa: E402
import matrix_szene as ms  # noqa: E402
import matrix_waechter as mw  # noqa: E402
import matrix_wunsch as w  # noqa: E402
import matrix_zeitplan as zp  # noqa: E402
from figuren import FIGUREN  # noqa: E402

Z = zp.ZONE
TAG = dt.date(2026, 12, 11)


def buch(**kw):
    return {**copy.deepcopy(ms.BEISPIEL), **kw}


class Figuren(unittest.TestCase):
    def test_vollstaendig(self):
        for name, d in FIGUREN.items():
            with self.subTest(name):
                self.assertRegex(name, r"^[a-z_]+$")
                self.assertIn("steht", d["haltungen"])
                self.assertIn(d["blick"], "lr")
                for bilder in d["haltungen"].values():
                    for zeilen in bilder:
                        self.assertEqual(len({len(z) for z in zeilen}), 1)
                        self.assertLessEqual(len(zeilen), 14)
                        self.assertLessEqual(set("".join(zeilen)) - {"."}, set(d["farben"]))

    def test_jede_haltung_laesst_sich_zeichnen(self):
        for name, d in FIGUREN.items():
            for haltung in d["haltungen"]:
                b = buch(figuren=[{"figur": name, "bahn": [{"t": 0, "x": 32, "haltung": haltung},
                                                                     {"t": 254, "x": 32}]}], effekte=[])
                self.assertEqual(bk.form_pruefen(b), [], (name, haltung))
                bild = bk.Bild()
                bk.figur_zeichnen(bild, 10, b["figuren"][0], 13)
                self.assertTrue(any(p != (0, 0, 0) for z in bild.px for p in z), (name, haltung))

    def test_blickrichtung(self):
        fig = {"figur": "fuchs", "bahn": [{"t": 0, "x": -10}, {"t": 50, "x": 30}, {"t": 90, "x": 30}, {"t": 150, "x": -10}]}
        self.assertEqual([bk.zustand(fig, f, 13)[4] for f in (10, 60, 120)], [False, False, True])
        self.assertIsNone(bk.zustand(fig, 151, 13))


class Drehbuch(unittest.TestCase):
    def fehler(self, stueck, **kw):
        f = bk.pruefen(buch(**kw))
        self.assertTrue(any(stueck in x for x in f), (stueck, f))

    def test_beispiel_ist_gueltig_und_klein_genug(self):
        self.assertEqual(bk.pruefen(ms.BEISPIEL), [])
        bilder = bk.bilder(ms.BEISPIEL)
        self.assertEqual(len(bilder), 255)
        self.assertLessEqual(bk.groesse(bilder), bk.ZIEL_BYTES)

    def test_jeder_hintergrund_und_jedes_wetter(self):
        for h in bk.HINTERGRUENDE:
            for wetter in ("klar", "schnee"):
                with self.subTest(h, wetter=wetter):
                    b = buch(hintergrund=h, wetter=wetter)
                    self.assertEqual(bk.pruefen(b), [])
                    self.assertLessEqual(bk.groesse(bk.bilder(b)), bk.ZIEL_BYTES + 4000)
        for wetter in bk.WETTER:
            bk.bilder(buch(wetter=wetter))

    def test_jeder_effekt(self):
        for art in bk.EFFEKTE:
            e = {"art": art, "t": 10, "dauer": 40, "x": 30, "y": 5, "x2": 50, "y2": 8}
            b = buch(effekte=[e])
            self.assertEqual(bk.pruefen(b), [])
            bild = bk.Bild()
            for f in range(10, 50):
                bk.effekt_zeichnen(bild, f, e)
            self.assertTrue(any(p != (0, 0, 0) for z in bild.px for p in z), art)

    def test_unsinn_wird_abgelehnt_statt_abzustuerzen(self):
        for unsinn in (None, [], "x", {}, {"titel": 5}, buch(figuren="alle"), buch(figuren=[]), buch(figuren=[None]),
                       buch(figuren=[{"figur": ["fuchs"], "bahn": []}]), buch(hintergrund=["wald"]), buch(wetter={}),
                       buch(figuren=[{"figur": "__import__('os')", "bahn": [{"t": 0, "x": 0}, {"t": 9, "x": 0}]}]),
                       buch(figuren=[{"figur": "fuchs", "bahn": [{"t": True, "x": 0}, {"t": 9, "x": float("nan")}]}]),
                       buch(figuren=[{"figur": "fuchs", "bahn": [{"t": 0, "x": 1e300}, {"t": 9, "x": "3"}]}]),
                       buch(figuren=[{"figur": "fuchs", "bahn": [{"x": 1}, {"t": None, "x": 2}]}]),
                       buch(figuren=[{"figur": "fuchs", "bahn": [{"t": 0, "x": 1, "haltung": ["a"]}, {"t": 9, "x": 2}]}]),
                       buch(figuren=[{"figur": "fuchs", "bahn": [{"t": 0, "x": 1, "bewegung": {}}, {"t": 9, "x": 2}]}]),
                       buch(effekte=[{"art": "herz"}]), buch(effekte=[5]), buch(effekte="x"),
                       buch(effekte=[{"art": "wurf", "t": 0, "dauer": 5, "x": 1, "y": 1}]),
                       buch(inhalt="x" * 5000)):
            self.assertTrue(bk.pruefen(unsinn), unsinn)

    def test_naht_blendet(self):
        b = buch(figuren=[{"figur": "fuchs", "bahn": [{"t": 0, "x": 10}, {"t": 254, "x": 40}]}], effekte=[], wetter="klar")
        self.assertEqual(bk.pruefen(b), [])
        leer = bk.bilder(buch(figuren=[], effekte=[], hintergrund=b["hintergrund"], wetter="klar"))
        szene = bk.bilder(b)
        self.assertEqual([szene[f].px == leer[f].px for f in (0, 1, 100, 254)], [True, False, False, True])

    def test_auftauchen_und_verschwinden(self):
        self.fehler("taucht", figuren=[{"figur": "fuchs", "bahn": [{"t": 20, "x": 10}, {"t": 254, "x": 80}]}])
        self.fehler("verschwindet", figuren=[{"figur": "fuchs", "bahn": [{"t": 0, "x": -10}, {"t": 200, "x": 30}]}])
        # Gegenstände dürfen das
        b = buch()
        b["figuren"].append({"figur": "geschenk", "bahn": [{"t": 50, "x": 45}, {"t": 120, "x": 45}]})
        self.assertFalse([f for f in bk.pruefen(b) if "taucht" in f or "verschwindet" in f])

    def test_tempo_leere_und_stillstand(self):
        self.fehler("zu schnell", figuren=[{"figur": "fuchs", "bahn": [{"t": 0, "x": -10}, {"t": 10, "x": 80}]}])
        self.fehler("leer", figuren=[{"figur": "fuchs", "bahn": [{"t": 60, "x": -10}, {"t": 240, "x": 80}]}])
        self.fehler("bewegt sich nichts", figuren=[{"figur": "opa", "bahn": [{"t": 0, "x": 30}, {"t": 254, "x": 30}]}],
                    effekte=[])

    def test_ineinander(self):
        self.fehler("ineinander", figuren=[
            {"figur": "wichtel", "bahn": [{"t": 0, "x": 30, "bewegung": "huepfen"}, {"t": 254, "x": 30}]},
            {"figur": "kind_rot", "bahn": [{"t": 0, "x": 31}, {"t": 254, "x": 31}]}])

    def test_zeichen_nicht_auf_der_figur(self):
        self.fehler("verdeckt", figuren=[{"figur": "opa", "bahn": [{"t": 0, "x": 30}, {"t": 254, "x": 30}]}],
                    effekte=[{"art": "herz", "t": 10, "dauer": 30, "x": 30, "y": 7}])

    def test_katalog_nennt_alles(self):
        k = bk.katalog()
        for name in [*FIGUREN, *bk.HINTERGRUENDE, *bk.WETTER, *bk.EFFEKTE]:
            self.assertIn(f"- {name}:", k)


class Antworten(unittest.TestCase):
    def test_json_lesen(self):
        for t in ('{"a": 1}', '```json\n{"a": 1}\n```', 'Idee: {Fuchs}\nPlan …\n```json\n{"a": 1}\n```\nViel Spaß!',
                  'Hier: {"a": 1}', ' \n{"a": 1}\n'):
            self.assertEqual(ki.json_lesen(t), {"a": 1}, t)
        for t in ("", None, "nein", "[1]", "{kaputt"):
            self.assertIsNone(ki.json_lesen(t), t)

    def test_ohne_adresse_und_ohne_text(self):
        with mock.patch.dict(os.environ, {"MATRIX_KI_SSH": ""}), mock.patch.object(w, "KI_URL", ""):
            self.assertRaises(ki.KiFehler, ki.fragen, [])
        with mock.patch.dict(os.environ, {"MATRIX_KI_SSH": ""}), mock.patch.object(w, "KI_URL", "https://x"):
            for d in ({}, {"choices": []}, {"choices": [{"message": {"content": None}}]}, {"error": "x"}):
                with mock.patch.object(w, "_json_dienst", return_value=d):
                    self.assertRaises(ki.KiFehler, ki.fragen, [])


class Blindtest(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)
        self.gif = os.path.join(self.d.name, "eichhoernchen_64x16.gif")
        from PIL import Image
        bilder = [Image.new("RGB", (64, 16), (k * 9, 0, 0)) for k in range(24)]
        bilder[0].save(self.gif, save_all=True, append_images=bilder[1:])

    def test_note(self):
        self.assertEqual([bt.note(f, h) for f, h in ((0, 2), (1, 2), (2, 0), (2, 1), (2, 2))], [0, 1, 2, 2, 3])

    def test_erste_frage_verraet_nichts(self):
        fragen = []

        def antwort(nachrichten, _max):
            fragen.append(json.dumps(nachrichten))
            return ('{"motiv": "ein Tier", "ablauf": "es hüpft", "unklar": ""}' if len(fragen) == 1
                    else '{"figur": 2, "handlung": 1, "fehlt": "die Nuss"}')
        with mock.patch.object(ki, "fragen", antwort):
            e = bt.blindtest(self.gif, "Ein Eichhörnchen sucht Nüsse")
        self.assertEqual((e["note"], e["fehlt"], e["motiv"]), (2, "die Nuss", "ein Tier"))
        self.assertNotIn("rnchen", fragen[0])
        self.assertIn("data:image/png;base64,", fragen[0])
        self.assertIn("ein Tier", fragen[1])

    def test_unlesbar(self):
        for antworten in (["Ich sehe nichts."], ['{"motiv": "x"}', '{"figur": 7, "handlung": 1}'],
                          ['{"motiv": "x"}', '{"figur": true, "handlung": 1}'], ['{"motiv": "x"}', "gut"]):
            with mock.patch.object(ki, "fragen", side_effect=antworten):
                self.assertRaises(ki.KiFehler, bt.blindtest, self.gif, "x")


class Szene(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.d = d.name
        for ziel, name, wert in ((ms, "GIF_ORDNER", self.d), (ms, "SZENE", os.path.join(self.d, "szene.json")),
                                 (ms, "ARCHIV", os.path.join(self.d, "szenen")), (zp, "ENDE", ""),
                                 (zp, "log_einrichten", lambda: None), (ms, "in_den_vorrat", lambda p: None)):
            p = mock.patch.object(ziel, name, wert)
            p.start()
            self.addCleanup(p.stop)

    def ki(self, *antworten):
        return mock.patch.object(ki, "fragen", side_effect=[a if isinstance(a, (str, Exception)) else json.dumps(a)
                                                            for a in antworten])

    def urteile(self, *noten):
        return mock.patch.object(bt, "blindtest", side_effect=[
            {"note": n, "fehlt": "", "motiv": "", "ablauf": "", "unklar": ""} for n in noten])

    def kritiken(self, *punkte):
        """Je Aufruf der Kritik (verstaendlich, sauber, reizvoll)."""
        return mock.patch.object(ms, "kritik", side_effect=[
            {"punkte": dict(zip(("verstaendlich", "sauber", "reizvoll"), p)), "mangel": "zu dunkel"} for p in punkte])

    def lauf(self, buecher=1):
        with self.assertLogs("matrix-szene"), mock.patch.object(ms, "DREHBUECHER", buecher):
            return ms.main([])

    def heute(self):
        return ms.heute_gueltige(dt.datetime.now(Z).date())

    def test_gute_szene_wird_abgelegt(self):
        with self.ki(ms.BEISPIEL), self.urteile(2, 2), self.kritiken((6, 7, 6)):
            self.lauf()
        self.assertTrue(os.path.exists(os.path.join(self.d, "ki_szene_64x16.gif")))
        self.assertEqual(self.heute(), {"ki_szene": ms.BEISPIEL["titel"]})
        self.assertEqual(ms.heute_gueltige(dt.datetime.now(Z).date() + dt.timedelta(days=1)), {})   # nur an diesem Tag
        self.assertEqual(ms.bisherige(), [ms.BEISPIEL["titel"]])
        self.assertEqual(sorted(os.path.splitext(x)[1] for x in os.listdir(ms.ARCHIV)), [".gif", ".json"])

    def test_nicht_erkannt_wird_nicht_gezeigt(self):
        # 2 und dann 1: muss zweimal bestehen
        with self.ki(*[ms.BEISPIEL] * 3), self.urteile(1, 2, 1, 0):
            self.lauf()
        self.assertEqual(os.listdir(ms.ARCHIV), [])
        self.assertFalse(os.path.exists(ms.SZENE))

    def test_nur_wirklich_gute(self):
        for schwach in ((5, 9, 9), (9, 6, 9), (9, 9, 5)):
            with self.ki(*[ms.BEISPIEL] * 3), self.urteile(*[3] * 6), self.kritiken(*[schwach] * 3):
                self.lauf()
            self.assertEqual(self.heute(), {}, schwach)
            self.assertEqual(os.listdir(ms.ARCHIV), [])

    def test_hoechstens_drei_die_beste_zuerst(self):
        buecher = [buch(titel=f"Nr. {k}") for k in range(1, 6)]
        with self.ki(*buecher), self.urteile(*[2] * 10), \
                self.kritiken((6, 7, 7), (9, 9, 9), (6, 7, 6), (8, 8, 8), (7, 7, 7)):
            self.lauf(5)
        self.assertEqual(self.heute(), {"ki_szene": "Nr. 2", "ki_szene_2": "Nr. 4", "ki_szene_3": "Nr. 5"})

    def test_schlechter_zweiter_lauf_raeumt_auf(self):
        with self.ki(ms.BEISPIEL), self.urteile(2, 2), self.kritiken((9, 9, 9)):
            self.lauf()
        self.assertTrue(self.heute())
        with self.ki(*[ms.BEISPIEL] * 3), self.urteile(0, 0, 0):
            self.lauf()
        self.assertEqual(self.heute(), {})

    def test_kritik(self):
        antworten = [{"mangel": m, "verstaendlich": v, "sauber": s, "reizvoll": 5} for m, v, s in
                     (("a", 4, 7), ("b", 8, 8), ("c", 6, 9.5))]
        with tempfile.TemporaryDirectory() as d, mock.patch.object(bt, "bogen", return_value=b"png"), self.ki(*antworten):
            k = ms.kritik(os.path.join(d, "x.gif"), ms.BEISPIEL)
        self.assertEqual(k, {"punkte": {"verstaendlich": 6, "sauber": 8, "reizvoll": 5}, "mangel": "a"})
        for unsinn in ("gut!", {"verstaendlich": 8}, {"verstaendlich": 11, "sauber": 1, "reizvoll": 1},
                       {"verstaendlich": True, "sauber": 1, "reizvoll": 1}):
            with mock.patch.object(bt, "bogen", return_value=b"png"), self.ki(unsinn):
                self.assertRaises(ki.KiFehler, ms.kritik, "x.gif", ms.BEISPIEL)

    def test_altes_archiv_wird_geleert(self):
        os.makedirs(ms.ARCHIV)
        for n in ("2026-01-01.gif", "2026-01-01_2.json"):
            open(os.path.join(ms.ARCHIV, n), "w").close()
        with self.ki(ms.BEISPIEL), self.urteile(3, 3), self.kritiken((9, 9, 9)):
            self.lauf()
        self.assertFalse([x for x in os.listdir(ms.ARCHIV) if x.startswith("2026-01")])

    def test_nach_drei_ausfaellen_oder_zeit_um_ist_schluss(self):
        with self.ki(*[ki.KiFehler("weg")] * 10) as frage:
            self.assertEqual(self.lauf(10), 0)
        self.assertEqual(frage.call_count, 3)
        with self.ki() as frage, mock.patch.object(ms, "ZEIT", -1):
            self.lauf(10)
        self.assertEqual(frage.call_count, 0)

    def test_fehler_gehen_zurueck_an_die_ki(self):
        with self.ki("Moment …", buch(hintergrund="mars"), ms.BEISPIEL) as frage:
            b, bilder, _verlauf = ms.drehbuch(ms.auftrag(TAG))
        self.assertEqual((b["titel"], len(bilder)), (ms.BEISPIEL["titel"], 255))
        self.assertIn("Unbekannter Hintergrund", frage.call_args_list[2].args[0][-1]["content"])
        with self.ki(*["nein"] * 5):
            self.assertIsNone(ms.drehbuch(ms.auftrag(TAG))[0])

    def test_ueberarbeitung_sieht_ihr_eigenes_bild(self):
        with self.ki(ms.BEISPIEL, buch(titel="Besser")) as frage, self.urteile(2, 2, 3, 3), \
                self.kritiken((5, 5, 5), (8, 8, 8)):
            self.lauf()
        letzte = frage.call_args_list[1].args[0]
        self.assertEqual([m["role"] for m in letzte], ["system", "user", "assistant", "user"])
        self.assertIn("data:image/png;base64,", json.dumps(letzte[-1]))
        self.assertIn("zu dunkel", json.dumps(letzte[-1]))
        self.assertEqual(self.heute(), {"ki_szene": "Besser"})
        self.assertEqual(os.listdir(self.d).count("szene.json"), 1)
        self.assertFalse([x for x in os.listdir(ms.ARCHIV) if "entwurf" in x])

    def test_saison(self):
        texte = {t: ms.auftrag(t, (), random.Random(1))[1]["content"]
                 for t in (dt.date(2026, 12, 6), dt.date(2026, 12, 11), dt.date(2026, 12, 28))}
        self.assertNotIn("Nicht verwenden", texte[dt.date(2026, 12, 6)])
        self.assertIn("Nicht verwenden: nikolaus, stiefel", texte[dt.date(2026, 12, 11)])
        self.assertIn("weihnachtsmann", texte[dt.date(2026, 12, 28)].split("Nicht verwenden")[1])


class Regie(unittest.TestCase):
    ZEITEN = [f"{h:02d}:{m:02d}" for h in range(24) for m in (0, 15, 30, 45)]
    KAT = {n: "Inhalt" for n in "abcdefghijklmnopqrstuvwxyz"}

    def test_plaetze_nur_wenn_die_matrix_an_ist(self):
        with mock.patch.object(zp, "ENDE", ""), mock.patch.object(zp, "EXTRA", []):
            p = mr.plaetze(TAG, self.ZEITEN, [("2026-12-11 00:00", ["x", "y"])])
        uhren = [u for u, _n in p]
        self.assertEqual((uhren[0], uhren[7], uhren[-1]), ("06:30", "08:15", "21:15"))
        self.assertTrue("15:45" <= uhren[8] <= "16:15", uhren[8])
        self.assertEqual({n for _u, n in p}, {"x", "y"})

    def test_vorrat_im_advent_und_an_weihnachten(self):
        phasen = [("2026-11-22 05:30", ["a", "b"]), ("2026-11-29 05:30", ["advent1", "c", "adventskalender"]),
                  ("2026-12-06 05:30", ["advent2", "nikolaus", "d"]), ("2026-12-25 05:30", ["hohoho", "a"]),
                  ("2026-12-31 23:59:18", ["neujahr_2027"])]
        self.assertEqual(mr.vorrat(TAG, phasen), ["a", "b", "c", "d"])
        self.assertEqual(mr.vorrat(dt.date(2026, 12, 26), phasen), ["hohoho", "a"])

    def test_auswahl(self):
        frei = [("06:30", "a"), ("06:45", "b"), ("16:15", "c"), ("16:30", "d"), ("16:45", "e")]
        antwort = {"morgens": ["x", "../boese", "x", "y", "z"], "abends": ["y", "p", 5, "unbekannt", "q"]}
        plan = mr.auswahl(json.dumps(antwort), frei, self.KAT)
        self.assertEqual(plan, {"06:30": "x", "06:45": "y", "16:15": "p", "16:30": "q", "16:45": "e"})
        # was der Plan dort hätte, ist schon dran: etwas anderes aus dem Vorrat
        plan = mr.auswahl('{"morgens": ["e", "x"], "abends": ["p", "q"]}', frei, self.KAT)
        self.assertEqual(len(set(plan.values())), 5)
        for unbrauchbar in ("nein", "{}", '{"morgens": "alle", "abends": null}', '{"abends": ["p", "q"]}'):
            self.assertIsNone(mr.auswahl(unbrauchbar, frei, self.KAT), unbrauchbar)

    def test_szene_bekommt_ihre_plaetze(self):
        plan = {u: "a" for u in ("06:30", "07:15", "07:30", "17:15", "18:00", "19:15", "21:15")}
        uhren = ("07:15", "18:00", "19:15", "21:15")
        for namen, erwartet in ((["s"], "ssss"), (["s", "t"], "ssts"), (["s", "t", "v"], "sstv"), ([], "aaaa")):
            p = mr.szenen_einsetzen(dict(plan), namen)
            self.assertEqual("".join(p[u] for u in uhren), erwartet)
            self.assertEqual(sum(n == "a" for n in p.values()), 3 if namen else 7)

    def test_wetter(self):
        zeiten = [f"2026-12-11T{h:02d}:00" for h in range(24)]
        basis = {"time": zeiten, "temperature_2m": [-2] * 24, "rain": [0] * 24, "snowfall": [0] * 16 + [0.4] * 8,
                 "snow_depth": [0.05] * 24, "cloud_cover": [10] * 24, "wind_speed_10m": [5] * 24}
        self.assertEqual(mr.wetter_text(basis), "morgens -2 °C, sternenklar; abends -2 °C, Schneefall (2 cm); Schnee liegt: 5 cm")
        with mock.patch.object(w, "abrufen", side_effect=OSError("weg")), self.assertLogs("matrix-regie"):
            self.assertIsNone(mr.wetter(TAG))
        with mock.patch.object(w, "abrufen", return_value=(200, {}, b'{"hourly": {}}')), self.assertLogs("matrix-regie"):
            self.assertIsNone(mr.wetter(TAG))

    def test_wetter_verraet_den_ort_nur_ungefaehr(self):
        with mock.patch.object(w, "abrufen", side_effect=OSError("weg")) as a, self.assertLogs("matrix-regie"), \
                mock.patch.object(zp, "BREITE", 52.51627), mock.patch.object(zp, "LAENGE", 13.37770):
            mr.wetter(TAG)
        self.assertIn("latitude=52.5&longitude=13.4&", a.call_args.args[0])

    def programm(self, antwort, szene=None):
        plan = [("06:30", "advent2"), ("06:45", "b"), ("17:00", "adventskalender"), ("17:15", "c"), ("17:45", "d")]
        with mock.patch.object(mr, "plaetze", lambda t: plan), mock.patch.object(mr, "vorrat", lambda t: list(self.KAT)), \
                mock.patch.object(w, "katalog", lambda **k: self.KAT), mock.patch.object(mr, "wetter", lambda t: "kalt"), \
                mock.patch.object(ms, "heute_gueltige", lambda t: szene or {}), mock.patch.object(mr, "AUSWAHL", 99), \
                mock.patch.object(ki, "fragen", return_value=antwort) as frage:
            return mr.programm(TAG, {}), frage

    def test_feste_plaetze_bleiben_frei_und_nichts_wiederholt_sich(self):
        p, frage = self.programm('{"motto": "M", "grund": "G", "morgens": ["x"], "abends": ["y", "z"]}')
        self.assertEqual(p["plan"], {"06:45": "x", "17:15": "y", "17:45": "z"})
        system, frage = (m["content"] for m in frage.call_args_list[0].args[0])
        self.assertNotIn("\nb: ", system)                           # lief gestern schon
        self.assertIn("\nx: ", system)
        self.assertIn("1 Animationen für morgens", frage)
        p, _ = self.programm('{"morgens": ["x"], "abends": ["y", "z"]}', {"ki_szene": "T"})
        self.assertEqual(p["plan"]["17:45"], "ki_szene")

    def test_ueberarbeitetes_programm(self):
        frei, erste = [("06:45", "b"), ("17:15", "c")], '{"morgens": ["x"], "abends": ["y"]}'
        for zweite, erwartet in (('{"morgens": ["p"], "abends": ["q"]}', ["p", "q"]), ("Alles gut!", ["x", "y"]),
                                 (ki.KiFehler("weg"), ["x", "y"])):
            with mock.patch.object(mr, "plaetze", lambda t: frei), mock.patch.object(mr, "vorrat", lambda t: list(self.KAT)), \
                    mock.patch.object(w, "katalog", lambda **k: self.KAT), mock.patch.object(mr, "wetter", lambda t: "kalt"), \
                    mock.patch.object(ms, "heute_gueltige", lambda t: {}), mock.patch.object(mr, "AUSWAHL", 99), \
                    mock.patch.object(ki, "fragen", side_effect=[erste, zweite]):
                self.assertEqual(list(mr.programm(TAG, {})["plan"].values()), erwartet)

    def test_heiligabend_und_ki_ausfall(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(mw, "REGIE", os.path.join(d, "regie.json")), \
                mock.patch.object(zp, "ENDE", ""), mock.patch.object(zp, "log_einrichten", lambda: None), \
                mock.patch.object(mr.time, "sleep"), mock.patch.object(mr, "programm", side_effect=ki.KiFehler("weg")) as p:
            for tag, anfragen in ((dt.datetime(2026, 12, 24, 5, tzinfo=Z), 0), (dt.datetime(2026, 12, 11, 5, tzinfo=Z), 3)):
                with mock.patch.object(mr.datetime, "datetime", mock.Mock(now=lambda z, t=tag: t)), self.assertLogs("matrix-regie"):
                    self.assertEqual(mr.main([]), 0)
                self.assertEqual(p.call_count, anfragen)
            self.assertEqual(os.listdir(d), [])


class Waechter(unittest.TestCase):
    ZEITEN = ["06:30", "16:15", "16:30"]

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.d, self.pfad = d.name, os.path.join(d.name, "regie.json")
        open(os.path.join(self.d, "kamin_64x16.gif"), "w").close()
        for ziel, name, wert in ((mw, "GIF_ORDNER", self.d), (mw, "PHASEN", [("2026-11-22 05:30", ["plan"])])):
            p = mock.patch.object(ziel, name, wert)
            p.start()
            self.addCleanup(p.stop)

    def gif(self, uhr, programm, tag="2026-12-11"):
        with open(self.pfad, "w") as f:
            f.write(programm if isinstance(programm, str) else json.dumps(programm))
        g = mw.regie_gif(dt.datetime.fromisoformat(f"{tag}T{uhr}").replace(tzinfo=Z), self.ZEITEN, self.pfad)
        return g and os.path.basename(g)

    def test_platz_und_tag(self):
        p = {"tag": "2026-12-11", "plan": {"16:15": "kamin"}}
        self.assertEqual(self.gif("16:15", p), "kamin_64x16.gif")
        self.assertEqual(self.gif("16:29:59", p), "kamin_64x16.gif")
        for uhr in ("06:00", "06:30", "16:14", "16:30"):
            self.assertIsNone(self.gif(uhr, p), uhr)
        self.assertIsNone(self.gif("16:15", p, "2026-12-12"))          # gestriges Programm gilt nicht

    def test_unsinn(self):
        for p in ("", "[]", "{}", '{"tag": "2026-12-11"}', '{"tag": "2026-12-11", "plan": []}',
                  {"tag": "2026-12-11", "plan": {"16:15": "../kamin"}}, {"tag": "2026-12-11", "plan": {"16:15": 5}},
                  {"tag": "2026-12-11", "plan": {"16:15": "gibt_es_nicht"}}):
            self.assertIsNone(self.gif("16:15", p), p)

    def test_phasenbeginn_geht_vor(self):
        p = {"tag": "2026-12-11", "plan": {"16:15": "kamin"}}
        with mock.patch.object(mw, "PHASEN", [("2026-11-22 05:30", ["plan"]), ("2026-12-11 16:20", ["x"])]):
            self.assertIsNone(self.gif("16:21", p))


if __name__ == "__main__":
    unittest.main()
