# Cloud-Auftrag: Motive für die nächste Saison bauen

Dieser Auftrag steuert die geplante Cloud-Aufgabe. Sie baut offene Motive aus `ideen/IDEEN.md` für die
**nächste** Saison und legt sie auf GitHub ab. Auf die Matrix kommt davon nichts: einspielen ist hier verboten.

## Was ein Lauf tut

1. `pip install pillow` (sonst nichts nachinstallieren).
2. In `ideen/IDEEN.md` die Zeilen suchen, die auf `| Opus 5.5 | offen |` enden. Gibt es keine mehr:
   nichts bauen, keine neue Welle anlegen, in den Verlauf unten „fertig, nichts mehr offen“ schreiben, committen, Ende.
3. Höchstens **sechs** dieser Motive nehmen (von oben nach unten) und je ein Modul `animationen/NAME.py` schreiben.
4. Bauen, messen, ansehen, nachbessern (siehe unten). Was nach zwei Nachbesserungen nicht gut aussieht: Modul,
   GIF und Vorschau löschen und die IDEEN-Zeile auf `| Opus 5.5 | verworfen |` setzen.
5. Die guten mit `python3 werkzeug/naechste_saison.py TEXTE.json` ablegen (setzt den Stand, ergänzt beide READMEs,
   prüft auf private Daten, committet und pusht nach `main`).
6. Unten im Verlauf eine Zeile anhängen: Datum, Uhrzeit, abgelegte und verworfene Namen. Committen und pushen.

## Harte Regeln

- **Nie einspielen**, nie den Pi ansprechen, nichts in `pi/` ändern, nichts unter `lokal/` anlegen oder lesen.
- Keine neuen Wellen und keine neuen Ideen anlegen. Neue Wellen beschließt nur der Besitzer des Repos.
- Keine Namen echter Personen, keine Orte außer den schon in IDEEN.md stehenden, keine Adressen, keine Pfade.
- Nur eigene Dateien committen: die neuen Module, ihre GIFs und Vorschauen, IDEEN.md, die READMEs, dieser Verlauf
  und neue Hilfsmodule `animationen/_*.py`. Fremde Änderungen nicht anfassen.
- Commits enden mit `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Pro Lauf höchstens sechs Motive. Lieber ein Motiv verwerfen als ein schwaches ablegen.

## So entsteht ein Motiv

- Farb- und Speicherregeln der Matrix stehen in `ideen/AUFTRAG.md` (gilt auch hier, außer: Länge wie die Vorbilder,
  kein `--bogen`, Prüfbogen mit `werkzeug/sichtbogen.py`).
- Vorbild sind die zuletzt gebauten Module (z. B. `animationen/thermoskanne.py`, `ast_balance.py`, `waldchor.py`).
- Kopf: deutscher Docstring aus zwei Sätzen, dann `NAME`, `TITEL`, `MODELL = "Opus 5.5"`.
- Baukasten `animationen/szene.py`: `szene(hintergrund, figuren, effekte, ende=, hinten=, extra=)`,
  `fig(name, P(t, x, y=, haltung=, bewegung=, bogen=, **R oder **L), …)`, `eff(art, t, dauer, x, y)`.
  Effekte: ausruf, frage, funken, herz, konfetti, licht, note, rauch, stern, wurf. Bewegungen: huepfen, schweben, wackeln.
  Figuren und ihre Haltungen: `szene.bk.FIGUREN`. Füße meist auf Zeile 13.
- Hilfen: `_winterbild.winterhimmel(b, nacht=, boden=)`, `_pfad.pfad(f, [(t, x, y), …])`,
  `_baum_klein.baum/kugeln`, `szene.ball` (Schneeball), `szene.flamme`, `szene.sternchen`.
- Hintergrund `kammer` ist schlicht und hält die Datei klein. Länge meist `ende=240`.

## Bauen und prüfen

```bash
python3 animationen/erzeugen.py NAME            # baut gifs/THEMA/NAME_64x16.gif und die Vorschau
python3 animationen/groesse.py NAME [NAME …]    # „ok“ nötig (höchstens 76000 Bytes)
python3 werkzeug/sichtbogen.py /tmp/a.png NAME NAME NAME   # Prüfbogen, mit dem Read-Tool ansehen
python3 werkzeug/groesse_ohne.py NAME FIGUR     # was kostet eine Figur? („eff“ = alle Effekte)
```

Zu groß: Hintergrund `kammer`, eine Figur weniger, kein Konfetti, kürzeres `ende`.
Beim Ansehen streng sein: Figuren nicht abgeschnitten, nichts überlappt unschön, die Geschichte ist ohne Text
verständlich, nichts sieht nach etwas anderem aus (Waffen, Unanständiges).

`TEXTE.json` für das Ablegen: `{"name": ["Inhalt deutsch, ein Satzteil", "content in English"], …}`.

## Verlauf

- 13.12.2026: Auftrag aus der lokalen Sitzung übernommen. Zwölfte Welle: 18 von 30 abgelegt, 12 offen.
