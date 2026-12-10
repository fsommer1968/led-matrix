# Animation auf Anruf

Wer auf den Anrufbeantworter „Matrix“ der FRITZ!Box spricht, wünscht sich eine Animation.

```
Anruf → Anrufbeantworter → matrix_wunsch.py (alle 15 s) → Whisper → KI → wunsch.json → Matrix-Wächter
```

- Die Animation läuft 15 Minuten oder bis zum nächsten Wunsch, danach gilt wieder der Wechselplan.
- Wünsche gelten immer, wenn die Matrix nach Zeitplan an ist. Ist sie aus, bleibt sie aus und der Wunsch verfällt.
- Phasenbeginne des Plans (Neujahrsgruß) gehen vor: ab 2 min davor bis 15 min danach gilt der Plan.
- Nach `MATRIX_ENDE` ist die Matrix aus, also gibt es auch keine Wünsche mehr.
- Wird kein Wunsch erkannt, laufen eine Minute lang Fragezeichen, danach geht es nach Plan weiter.
- Alle Rufnummern dürfen wünschen (`WUNSCH_NUR_TELEFONBUCH=1`: nur das Telefonbuch der FRITZ!Box).
- Ist auf einer Aufnahme nichts zu hören, passiert nichts (keine Fragezeichen, ein laufender Wunsch läuft
  weiter). Mit `WUNSCH_STILLE_LOESCHEN=1` wird sie von der FRITZ!Box gelöscht, sonst wird nichts gelöscht.
- Abgefragt wird nur der Anrufbeantworter mit dem Namen `WUNSCH_AB`. Bearbeitete Nachrichten werden als
  gelesen markiert.

## Schutz vor Missbrauch

- Die KI hat keine Werkzeuge und soll nur Animationen heraussuchen; Anrufertext geht als Daten an sie.
- Von ihrer Antwort gilt nur genau `{"animation": Name}` mit einem Namen aus dem Katalog (beschrieben in
  `gifs/README.md` und als GIF vorhanden). Alles andere zählt als nicht erkannt.
- Der Wächter nimmt nur einfache Namen vorhandener GIFs an, keine Pfade.
- Der Dienst selbst darf nichts starten und nur in `/var/lib/matrix-waechter` schreiben (systemd).

## Einrichten

1. FRITZ!Box: eigenen Anrufbeantworter „Matrix“ anlegen, nur für eine eigene Rufnummer.
2. FRITZ!Box: Benutzer nur mit dem Recht „Sprachnachrichten, Faxnachrichten, FRITZ!App Fon und Anrufliste“.
3. `lokal/wunsch.env` anlegen (Vorlage `pi/matrix-wunsch.env.beispiel`, ohne Passwörter).
4. `werkzeug/wunsch_einspielen.sh zugang`, dann `werkzeug/wunsch_einspielen.sh`.

Mitlesen: `journalctl -u matrix-wunsch -f`. Alles zurück: `werkzeug/wunsch_einspielen.sh zurueck`.
Tests: `python3 -m unittest pi/test_wunsch.py`.
