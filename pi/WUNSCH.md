# Animation auf Anruf

Wer auf den Anrufbeantworter „Matrix“ der FRITZ!Box spricht, wünscht sich eine Animation.

```
Anruf → Anrufbeantworter → matrix_wunsch.py (alle 15 s, nur bei Matrix an) → Whisper → KI → wunsch.json → Matrix-Wächter
```

- Vorher sagt der Anrufbeantworter, was die Matrix gerade zeigt (`pi/ANSAGE.md`).
- Spracherkennung und Sprachausgabe: Container speaches (`WHISPER_MODELL` = voller Modellname).
- Die Animation läuft 15 Minuten oder bis zum nächsten Wunsch, danach gilt wieder der Wechselplan.
- Wünsche gelten immer, wenn die Matrix nach Zeitplan an ist. Ist sie aus, bleibt sie aus, und der Dienst fragt
  die FRITZ!Box gar nicht ab (sie bleibt für andere Abfragen im Haus frei). Ein Wunsch von höchstens
  `WUNSCH_ALTER_MAX` Minuten (15) vor dem Einschalten läuft beim Einschalten, ältere verfallen.
- `WUNSCH_TAKT` (Standard 15 s): so oft wird abgefragt, solange die Matrix an ist.
- Phasenbeginne des Plans (Neujahrsgruß) gehen vor: ab 2 min davor bis 15 min danach gilt der Plan.
- Nach `MATRIX_ENDE` ist die Matrix aus, also gibt es auch keine Wünsche mehr.
- Wird kein Wunsch erkannt, laufen eine Minute lang Fragezeichen, danach geht es nach Plan weiter.
- Die KI wählt in zwei Stufen: erst sucht sie in Paketen von 80 Animationen Kandidaten, dann nimmt sie den
  besten. Die Kandidaten stehen im Journal. Wünschbar ist nur, was in `gifs/README.md` auf dem Pi steht
  (`werkzeug/einspielen.sh` kopiert sie mit).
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

## Rufnummer anzeigen

Eine Seite mit der Rufnummer läuft alle 30 Minuten 2 Minuten lang (xx:28–xx:30 und xx:58–xx:00, dann wechselt
der Plan ohnehin). Ein laufender Wunsch geht vor. Die Nummer ist privat und bleibt in `lokal/`:

1. Text in `lokal/wunschnummer.txt`, dann `animationen/wunschnummer.py` aufrufen → `lokal/gifs/wunschnummer_64x16.gif`.
2. GIF nach `/opt/matrix/gifs/` kopieren und mit `matrix_upload.py --vorrat` vorbereiten.
3. `MATRIX_HINWEIS=wunschnummer` in `lokal/matrix.env` und `/etc/default/matrix-waechter`, Dienst neu starten.

Mitlesen: `journalctl -u matrix-wunsch -f`. Alles zurück: `werkzeug/wunsch_einspielen.sh zurueck`.
Tests: `python3 -m unittest pi/test_wunsch.py`.
