# Midjourney als Ideenquelle, Fable zum Bauen

Midjourney liefert **nur die Idee**: Stimmung, Farben, Aufteilung des Bildes, vielleicht einen Ablauf.
Die Animation selbst schreibt ein Sprachmodell (Fable, Aufwand xhigh) als Python-Modul, Pixel für
Pixel, nach `ideen/AUFTRAG.md`. Kein Midjourney-Bild kommt auf die Matrix oder in dieses Repository.

```
Midjourney-Bild  ──►  Motiv in Worten (Zeile in IDEEN.md)  ──►  Fable baut NAME.py  ──►  prüfen, eintragen, einspielen
 (nur lokal/)           Farben, Aufteilung, Ablauf               nach AUFTRAG.md          wie in UEBERGABE.md
```

## 1. Vorbild in Midjourney erzeugen

Die Matrix ist 64×16 Pixel groß, also Seitenverhältnis **4:1**. Je näher das Vorbild schon an einem
groben LED-Bild ist, desto mehr lässt sich übernehmen.

**Bausteine für den Prompt:**

| Ziel | Prompt-Teil |
|---|---|
| Format der Matrix | `--ar 4:1` |
| Wenige, flache Farben | `16-bit pixel art, limited palette, flat colors` |
| Leuchtet gut auf LEDs | `black background, glowing, high contrast, saturated` |
| Große, klare Formen | `simple silhouettes, minimal detail, side view` |
| Ohne Schrift und Verläufe | `--no text, letters, gradient, photo` |
| Weniger Midjourney-Eigenstil | `--style raw` |

**Vorlage:**

```
<Motiv in einem Satz>, 16-bit pixel art, limited palette of 6 colors, flat colors,
black night background, glowing, simple silhouettes, side view, wide panorama
--ar 4:1 --style raw --no text, letters, gradient, photo
```

**Beispiel:**

```
Black Forest farmhouse in deep snow at night, warm yellow windows, smoke from the chimney,
fir trees, 16-bit pixel art, limited palette of 6 colors, flat colors, black night background,
glowing, simple silhouettes, side view, wide panorama --ar 4:1 --style raw --no text, letters, gradient, photo
```

**Tipps:**
- Vier Varianten erzeugen und die wählen, die **verkleinert** noch lesbar ist (siehe Schritt 2), nicht
  die schönste in groß.
- Für eine Bewegungsidee kann man das Bild in Midjourney animieren lassen. Der kurze Film zeigt nur,
  *was* sich bewegen könnte. Den Ablauf schreibt man trotzdem selbst in Worten auf.
- Bewährte Motive: eine Hauptfigur, ein Hintergrund, eine klare Handlung. Viele kleine Figuren oder
  dichter Schneefall gehen auf 64×16 unter und sprengen die 76000 Bytes.
- Für **Text** taugt Midjourney nicht. Die Matrix hat eine eigene Pixelschrift in `animationen/basis.py`.

## 2. Vorbild lokal ablegen und verkleinert ansehen

Vorbilder nach `lokal/vorbilder/NAME.png`. `lokal/` ist nicht versioniert, die Bilder bleiben privat.
Dieses Repository enthält nur selbst gezeichneten Code (Regel in `ideen/UEBERGABE.md`).

Der wichtigste Test: Wie sieht das Bild in 64×16 aus?

```bash
.venv/bin/python -c "import sys; from PIL import Image; i=Image.open(sys.argv[1]).convert('RGB'); i.resize((64,16),Image.LANCZOS).resize((640,160),Image.NEAREST).save(sys.argv[1].rsplit('.',1)[0]+'_64x16.png')" lokal/vorbilder/NAME.png
```

Das erzeugt `lokal/vorbilder/NAME_64x16.png` (zehnfach vergrößert, damit man die Pixel sieht).
Erkennt man darin das Motiv nicht, ist es für die Matrix zu fein. Dann vereinfachen, anderes Vorbild
wählen oder das Motiv näher heranholen (nur Haus statt Dorf, nur Kopf statt ganze Figur).

**Farben gegenprüfen** (gemessen an der Matrix, Einzelheiten in `ideen/AUFTRAG.md`):
- Braun und Hautfarbe leuchten **orange**. Holz und Fell im Vorbild als sehr dunkles Braun denken.
- Ganz dunkle Töne (Helligkeitsstufe 1–2 von 31) sind **schwarz**. Dunkelblaue Nachthimmel also
  kräftiger oder gleich schwarz.
- Feine Verläufe sind unsichtbar. Lieber drei deutliche Stufen.

## 3. Motiv in Worten in `ideen/IDEEN.md` eintragen

Fable bekommt die Idee **als Text**, nicht als Bild zum Abzeichnen. Eine neue Zeile mit Stand „offen“:

| Nr | Name | Liste | Motiv | Stand |
|---|---|---|---|---|
| 165 | schwarzwaldhaus_nacht | HEIMAT | Schwarzwaldhaus links im tiefen Schnee, gelbe Fenster, Rauch aus dem Kamin, rechts zwei Tannen; Fenster gehen nacheinander an, eine Sternschnuppe zieht über den Himmel, zum Schluss geht ein Fenster wieder aus | offen |

**Was in die Motiv-Spalte gehört:**
- **Aufteilung:** was links, in der Mitte, rechts steht (64 Pixel Breite sind wenig).
- **Farben** mit Namen, gern aus dem Vorbild abgeschaut (z. B. „Fenster warmgelb, Dach dunkelrot“).
- **Ablauf** in drei bis fünf Schritten. 255 Bilder ergeben eine Runde, die nahtlos neu beginnt. Der
  letzte Schritt muss also zum ersten zurückführen.
- **Liste** nach Zeitraum: WINTER_NEU, FEST_NEU, WEIHNACHT_NEU (nur 25./26.12.), SILVESTER_NEU (ab 27.12.),
  HEIMAT. Siehe Kopf von `ideen/IDEEN.md`.

## 4. Fable baut die Animation

In Claude Code eine Sitzung im Ordner dieses Repositorys starten, Modell **Fable**, Aufwand **xhigh**.
Die Sitzung bekommt diesen Auftrag (NAME und Nr anpassen):

```
Bau die Animation Nr 165 (schwarzwaldhaus_nacht) aus ideen/IDEEN.md nach den Vorgaben in
ideen/AUFTRAG.md. MODELL = "Fable xhigh".
Als Stimmungsvorbild darfst du lokal/vorbilder/schwarzwaldhaus_nacht.png und
lokal/vorbilder/schwarzwaldhaus_nacht_64x16.png ansehen: nur für Farben und Aufteilung,
nicht abzeichnen, die Zeichnung ist dein eigener Code.
Danach die Schritte aus ideen/UEBERGABE.md „Je fertiger Animation“ 1 bis 4, aber nicht committen.
```

- **Mehrere auf einmal:** höchstens vier Fable-Helfer gleichzeitig, je einer pro Animation.
- **Budget:** Fable ist teuer. Wird das Budget knapp, nimmt man für einfache Motive Opus 5.5 hoch und
  markiert sie mit `MODELL = "Opus 5.5 hoch"`.
- **Opus-Animationen mit Fable verbessern:** `grep -l 'MODELL = "Opus 5.5 hoch"' animationen/*.py`
  listet sie. Fable bekommt dann „Bau NAME neu“ mit demselben Motiv aus `IDEEN.md`. Vorher die alte
  Vorschau `vorschau/NAME_64x16_vorschau.gif` beiseitelegen, um alt und neu zu vergleichen. Die bessere
  bleibt.

## 5. Prüfen, eintragen, einspielen

Wie in `ideen/UEBERGABE.md`:
1. `animationen/groesse.py NAME` meldet „ok“ (≤ 76000 Bytes, 255 Bilder).
2. Prüfbogen ansehen und mit `lokal/vorbilder/NAME_64x16.png` vergleichen: Ist die Stimmung getroffen?
   Taugt die Animation nichts, löschen.
3. `werkzeug/eintragen.py NAME`, READMEs und `gifs/README.md` ergänzen, committen.
4. Im Netz des Pi: `werkzeug/einspielen.sh NAME`.

Vor dem Commit nachsehen, dass nichts aus `lokal/` und keine privaten Daten mitkommen.
