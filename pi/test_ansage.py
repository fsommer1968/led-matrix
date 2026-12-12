"""Tests für die Ansage am Anrufbeantworter, ohne Netz: FRITZ!Box und Sprachausgabe sind nachgebaut.
Aufruf: python3 -m unittest pi/test_ansage.py"""
import datetime as dt
import http.server
import io
import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.parse
import wave
from unittest import mock

sys.path.insert(0, os.path.dirname(__file__))
import matrix_ansage as a  # noqa: E402
import matrix_zeitplan as zp  # noqa: E402

Z = zp.ZONE
ABENDS = dt.datetime(2026, 12, 10, 19, 0, tzinfo=Z)
NACHTS = dt.datetime(2026, 12, 10, 23, 0, tzinfo=Z)
MITTAGS = dt.datetime(2026, 12, 10, 12, 0, tzinfo=Z)
BESCHR = {"eichhoernchen": "Ein Eichhörnchen sucht Nüsse.", "feuerwerk": "Raketen über der Stadt."}
ADMIN = "<Rights><Name>Dial</Name><Access>2</Access><Name>BoxAdmin</Name><Access>2</Access></Rights>"
NUR_TELEFON = "<Rights><Name>Phone</Name><Access>2</Access></Rights>"


def wav(sekunden, rate=24000):
    aus = io.BytesIO()
    with wave.open(aus, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(b"\1\0" * int(rate * sekunden))
    return aus.getvalue()


class Nachbau(http.server.BaseHTTPRequestHandler):
    def log_message(self, *x):
        pass

    def antwort(self, inhalt, status=200, art="text/xml"):
        inhalt = inhalt if isinstance(inhalt, bytes) else inhalt.encode()
        self.send_response(status)
        self.send_header("Content-Type", art)
        self.send_header("Content-Length", str(len(inhalt)))
        self.end_headers()
        self.wfile.write(inhalt)

    def do_GET(self):
        if self.path.startswith("/login_sid.lua"):
            return self.antwort("<SessionInfo><SID>0000000000000000</SID><Challenge>2$10000$5A1711$2000$5A1722"
                                "</Challenge><Rights/></SessionInfo>")
        self.antwort("", 404)

    def do_POST(self):
        z = self.server.zustand
        daten = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path.startswith("/login_sid.lua"):
            f = urllib.parse.parse_qs(daten.decode())
            if "logout" in f:
                z["abgemeldet"] += 1
                return self.antwort("<SessionInfo><SID>0000000000000000</SID></SessionInfo>")
            # Antwort aus der AVM-Beschreibung für das Kennwort „1example!“
            richtig = f.get("response") == ["5A1722$1798a1672bca7c6463d6b245f82b53703b0f50813401b03e4045a5861e689adb"]
            sid = "1234567890abcdef" if richtig and f.get("username") == ["ansage"] else "0000000000000000"
            return self.antwort(f"<SessionInfo><SID>{sid}</SID><Challenge>x</Challenge>{z['rechte']}</SessionInfo>")
        if self.path == "/upnp/control/x_tam":
            if "Authorization" not in self.headers:
                self.send_response(401)
                self.send_header("WWW-Authenticate", 'Digest realm="F!Box SOAP-Auth", nonce="1", algorithm=MD5, qop="auth"')
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            liste = ("<List><Item><Index>0</Index><Name>Anrufbeantworter</Name><Enable>1</Enable></Item>"
                     "<Item><Index>1</Index><Name>Matrix</Name><Enable>1</Enable></Item></List>")
            from xml.sax.saxutils import escape
            return self.antwort(f'<s:Envelope xmlns:s="x"><s:Body><GetListResponse><NewTAMList>{escape(liste)}'
                                f'</NewTAMList></GetListResponse></s:Body></s:Envelope>')
        if self.path == "/cgi-bin/firmwarecfg":
            if self.headers.get("AUTHORIZATION") != "AVM-SID 1234567890abcdef" or "BoxAdmin" not in z["rechte"]:
                return self.antwort(b"", 200, "text/plain")          # so verhält sich die Box ohne Recht
            z["uploads"].append(daten)
            return self.antwort(json.dumps({"reboot": 0, "errors": []}), 200, "application/json")
        if self.path == "/v1/audio/speech":
            z["gesprochen"].append(json.loads(daten))
            return self.antwort(wav(1.0), 200, "audio/wav")
        self.antwort("", 404)


class MitServer(unittest.TestCase):
    def setUp(self):
        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Nachbau)
        self.server.zustand = {"rechte": ADMIN, "uploads": [], "gesprochen": [], "abgemeldet": 0}
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.basis = f"http://127.0.0.1:{self.server.server_address[1]}"
        self.tmp = tempfile.mkdtemp()
        patches = [mock.patch.object(a, "TTS_URL", self.basis + "/v1"),
                   mock.patch.object(a, "LAEUFT", os.path.join(self.tmp, "laeuft")),
                   mock.patch.object(a, "GEMERKT", os.path.join(self.tmp, "ansage.json")),
                   mock.patch.object(a, "beschreibungen", lambda pfad=None: BESCHR)]
        for p in patches:
            p.start()
            self.addCleanup(p.stop)
        self.box = a.Box(basis=self.basis, benutzer="ansage", passwort="1example!", ab_name="Matrix", tr064=self.basis)

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def laeuft(self, name):
        with open(a.LAEUFT, "w") as f:
            f.write(name + "\n")


class Ablauf(MitServer):
    def test_neue_animation_wird_angesagt(self):
        self.laeuft("eichhoernchen")
        d = a.Dienst(self.box)
        self.assertTrue(d.runde(ABENDS))
        z = self.server.zustand
        self.assertEqual([g["input"] for g in z["gesprochen"]],
                         [a.EINLEITUNG, BESCHR["eichhoernchen"], "Formulier deinen Wunsch an eine Animation,",
                          "wie „Adventskranz“ oder „spielende Kinder im Schnee“."])
        self.assertEqual({g["speed"] for g in z["gesprochen"]}, {a.TEMPO})
        self.assertEqual(len(z["uploads"]), 1)
        self.assertIn(b'name="TAMIndex"\r\n\r\n1\r\n', z["uploads"][0])
        self.assertIn(b'name="TAMAnnounceType"\r\n\r\n0\r\n', z["uploads"][0])
        self.assertIn(b'name="TAMAnnounceFile"; filename="ansage.wav"', z["uploads"][0])
        self.assertEqual(z["abgemeldet"], 1)
        # dieselbe Animation: nichts Neues, auch nicht nach einem Neustart des Dienstes
        self.assertFalse(d.runde(ABENDS))
        self.assertFalse(a.Dienst(self.box).runde(ABENDS))
        self.assertEqual(len(z["uploads"]), 1)

    def test_pausen_zwischen_den_teilen(self):
        self.laeuft("eichhoernchen")
        a.Dienst(self.box).runde(ABENDS)
        hochgeladen = self.server.zustand["uploads"][0]
        wav_teil = hochgeladen[hochgeladen.index(b"RIFF"):hochgeladen.rindex(b"\r\n--")]
        self.assertAlmostEqual(a.wav_sekunden(wav_teil), 4 + a.PAUSE_EINLEITUNG + a.PAUSE + a.PAUSE_KOMMA, places=2)

    def test_rufnummer_und_fragezeichen_aendern_nichts(self):
        self.laeuft("eichhoernchen")
        d = a.Dienst(self.box)
        d.runde(ABENDS)
        for name in ("wunschnummer", "fragezeichen"):
            self.laeuft(name)
            d.letzter = 0
            self.assertFalse(d.runde(ABENDS))
        self.assertEqual(len(self.server.zustand["uploads"]), 1)
        # direkt nach dem Start ist noch nichts bekannt: dann auch nichts ansagen
        self.assertFalse(a.Dienst(self.box).runde(ABENDS))

    def test_nicht_zu_oft(self):
        d = a.Dienst(self.box)
        self.laeuft("eichhoernchen")
        d.runde(ABENDS)
        self.laeuft("feuerwerk")
        self.assertFalse(d.runde(ABENDS))       # weniger als ABSTAND s später
        d.letzter -= a.ABSTAND
        self.assertTrue(d.runde(ABENDS))

    def test_ohne_recht_kein_upload_und_klare_meldung(self):
        self.server.zustand["rechte"] = NUR_TELEFON
        self.laeuft("eichhoernchen")
        with self.assertRaisesRegex(a.ZugangFehler, "FRITZ!Box Einstellungen"):
            a.Dienst(self.box).runde(ABENDS)
        self.assertEqual(self.server.zustand["uploads"], [])
        self.assertEqual(self.server.zustand["abgemeldet"], 1)
        self.assertIsNone(a.gemerkt_lesen())

    def test_falsches_passwort(self):
        box = a.Box(basis=self.basis, benutzer="ansage", passwort="falsch", ab_name="Matrix")
        box.index = 1
        with self.assertRaisesRegex(a.ZugangFehler, "lehnt"):
            box.hochladen(wav(1))

    def test_lauf_wartet_nach_abgelehnter_anmeldung_lange(self):
        class Schluss(Exception):
            pass
        d = a.Dienst(self.box)
        with mock.patch.object(d, "runde", side_effect=a.ZugangFehler("abgelehnt")), \
                mock.patch.object(a.time, "sleep", side_effect=Schluss) as schlaf:
            with self.assertRaises(Schluss):
                d.lauf()
        schlaf.assert_called_once_with(a.PAUSE_ZUGANG)


class Reines(unittest.TestCase):
    def test_ohne_eigenen_zugang_der_benutzer_des_wunsch_dienstes(self):
        with mock.patch.dict(os.environ, {"FRITZ_BENUTZER": "matrix", "FRITZ_PASSWORT": "w"}, clear=False):
            os.environ.pop("ANSAGE_BENUTZER", None)
            self.assertEqual((a.Box().benutzer, a.Box().passwort), ("matrix", "w"))
            with mock.patch.dict(os.environ, {"ANSAGE_BENUTZER": "ansage", "ANSAGE_PASSWORT": "x"}):
                self.assertEqual((a.Box().benutzer, a.Box().passwort), ("ansage", "x"))

    def test_login_wie_in_der_avm_beschreibung(self):
        self.assertEqual(a.login_antwort("2$10000$5A1711$2000$5A1722", "1example!"),
                         "5A1722$1798a1672bca7c6463d6b245f82b53703b0f50813401b03e4045a5861e689adb")
        with self.assertRaises(a.ZugangFehler):
            a.login_antwort("1234abcd", "x")    # alte MD5-Anmeldung

    def test_upload_ergebnis(self):
        self.assertIsNone(a.upload_ergebnis(200, b'{"reboot":0,"errors":[]}'))
        self.assertIn("Recht", a.upload_ergebnis(200, b""))
        self.assertIn("20038", a.upload_ergebnis(400, b'{"errors":[{"code":20038,"message":"failure-tamconvert"}]}'))
        self.assertIn("kein JSON", a.upload_ergebnis(500, b"<html>"))

    def test_texte_wenn_die_matrix_laeuft(self):
        self.assertEqual(a.texte("feuerwerk", BESCHR, ABENDS, an=True),
                         ["Die Anzeige zeigt jetzt:", "Raketen über der Stadt.", a.SCHLUSS])
        self.assertIn("Adventskranz", a.SCHLUSS)
        self.assertIn("spielende Kinder im Schnee", a.SCHLUSS)

    def test_texte_wenn_die_matrix_aus_ist(self):
        t = a.texte("feuerwerk", BESCHR, MITTAGS, an=False)
        self.assertEqual(t[0], "Die Anzeige ist gerade aus.")
        self.assertRegex(t[1], r"^Sie geht heute um 16 Uhr \d+ wieder an\.$")
        self.assertEqual(a.texte("feuerwerk", BESCHR, NACHTS, an=False)[1], "Sie geht morgen um 6 Uhr 30 wieder an.")

    def test_texte_nach_dem_saisonende(self):
        with mock.patch.object(zp, "ENDE", "2026-12-10 22:00"):
            self.assertIn("Saison", a.texte("feuerwerk", BESCHR, NACHTS, an=False)[0])

    def test_unbekannte_animation(self):
        t = a.texte("gibtsnicht", BESCHR, ABENDS, an=True)
        self.assertEqual(t, ["Die Anzeige zeigt jetzt eine Animation.", a.SCHLUSS])

    def test_uhrzeit_sprechen(self):
        self.assertEqual(a.uhrzeit_sprechen(dt.time(6, 30)), "6 Uhr 30")
        self.assertEqual(a.uhrzeit_sprechen(dt.time(16, 4)), "16 Uhr 4")
        self.assertEqual(a.uhrzeit_sprechen(dt.time(7, 0)), "7 Uhr")

    def test_stuecke(self):
        self.assertEqual(a.stuecke(["Die Anzeige zeigt jetzt:", "Erst Mütze, dann Schal. Er winkt – fertig!", "Ende"]),
                         [("Die Anzeige zeigt jetzt:", a.PAUSE_EINLEITUNG), ("Erst Mütze,", a.PAUSE_KOMMA),
                          ("dann Schal.", a.PAUSE_SATZ), ("Er winkt", a.PAUSE_KOMMA), ("fertig!", a.PAUSE),
                          ("Ende", a.PAUSE)])
        self.assertEqual(a.stuecke(["1.000 Lichter, 3,5 Meter"]), [("1.000 Lichter,", a.PAUSE_KOMMA),
                                                                   ("3,5 Meter", a.PAUSE_EINLEITUNG)])
        self.assertEqual(a.PAUSE_EINLEITUNG, 0.4)

    def test_wav_zusammen(self):
        w = a.wav_zusammen([wav(1), wav(2)], pause=0.5)
        self.assertAlmostEqual(a.wav_sekunden(w), 3.5, places=3)
        w = a.wav_zusammen([wav(1), wav(1), wav(1)], pause=[0.2, 0.4])
        self.assertAlmostEqual(a.wav_sekunden(w), 3.6, places=3)
        with self.assertRaises(a.AnsageFehler):
            a.wav_zusammen([wav(1), wav(1, rate=16000)])

    def test_zu_lang_wird_schneller(self):
        tempi = []

        def sprecher(text, tempo):
            tempi.append(tempo)
            return wav(30 / tempo)
        w = a.ansage_wav(["eins", "zwei"], sprecher)
        self.assertLessEqual(a.wav_sekunden(w), a.LAENGE_MAX)
        self.assertGreater(tempi[-1], 1)

    def test_beschreibungen_aus_dem_repo(self):
        b = a.beschreibungen(os.path.join(os.path.dirname(__file__), "..", "gifs", "README.md"))
        self.assertGreater(len(b), 300)
        self.assertTrue(b["advent1"].startswith("Ein Adventskranz"))
        self.assertFalse(any(t.startswith("*") for t in b.values()))   # nie die englische Zeile


class Waechter(unittest.TestCase):
    def test_laeuft_schreiben(self):
        import matrix_waechter as mw
        ziel = os.path.join(tempfile.mkdtemp(), "laeuft")
        mw.laeuft_schreiben("/opt/matrix/gifs/eichhoernchen_64x16.gif", ziel)
        with open(ziel) as f:
            self.assertEqual(f.read(), "eichhoernchen\n")
        mw.laeuft_schreiben("/opt/matrix/gifs/wunschnummer_64x16.gif", ziel)
        with open(ziel) as f:
            self.assertEqual(f.read(), "wunschnummer\n")


if __name__ == "__main__":
    unittest.main()
