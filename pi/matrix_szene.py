#!/usr/bin/env python3
"""Szenen des Tages: Die KI schreibt Drehbücher, der Baukasten zeichnet sie, Blindtest und Kritik sieben aus.

  KI → Drehbücher (JSON) → animationen/baukasten.py prüft und zeichnet → Blindtest → Kritik → gifs/ki_szene…_64x16.gif

Ein Drehbuch mit Fehlern geht mit der Fehlerliste zurück an die KI. Eine Szene, deren Motiv im Blindtest nicht
zweimal erkannt wird (Note unter 2), wird nicht gezeigt. Den Rest bewertet die KI dreimal streng (MINDESTENS);
auf die Matrix kommt nur, was das besteht, höchstens SZENEN – lieber gar keine als eine mittelmäßige. Gezeigt werden sie nur an dem Tag, für den sie entstanden sind (SZENE, Feld "tag"), von
matrix_regie.py; besteht keine, bleibt es bei den fertigen Animationen.

Aufruf:  matrix_szene.py                       Szene für heute (Dienst matrix-szene, nachts)
         matrix_szene.py probe ORDNER [N]      aus N Drehbüchern die besten in ORDNER, ändert sonst nichts

Einstellungen der KI wie bei matrix_wunsch.py (/etc/matrix-wunsch.env).
"""
import datetime
import glob
import json
import logging
import os
import random
import shutil
import statistics
import sys
import tempfile
import time

HIER = os.path.dirname(os.path.abspath(__file__))
for _ordner in (os.path.join(HIER, "animationen"), os.path.join(HIER, "..", "animationen")):
    if os.path.isdir(_ordner):
        sys.path.append(_ordner)
        break
import matrix_blindtest  # noqa: E402
import matrix_ki  # noqa: E402
import matrix_wunsch  # noqa: E402
import matrix_zeitplan  # noqa: E402

NAME = "ki_szene"
GIF_ORDNER = os.environ.get("MATRIX_GIF_ORDNER", "/opt/matrix/gifs")
SZENE = os.environ.get("MATRIX_SZENE", "/var/lib/matrix-waechter/szene.json")
ARCHIV = os.environ.get("MATRIX_SZENEN", "/var/lib/matrix-waechter/szenen")
SZENEN = 3              # höchstens so viele Szenen je Nacht, die beste zuerst
DREHBUECHER = 20        # so viele Geschichten schreibt die KI dafür
UEBERARBEITEN = 2       # so oft darf die KI ein Drehbuch verbessern, nachdem sie das Ergebnis gesehen hat
KORREKTUREN = 4         # so oft geht ein Drehbuch mit Fehlern zurück
ZEIT = 75 * 60          # s, danach kein neues Drehbuch mehr (um 05:20 braucht die Tagesregie das Ergebnis)
KRITIKEN = 3            # so oft wird eine Szene bewertet, es zählt je Punktzahl die mittlere
# Punkte (0–10), die eine Szene braucht. Geeicht am 11.12.2026: gute handgebaute Animationen bekommen etwa 6/7/5,
# von acht KI-Szenen bestand eine.
MINDESTENS = {"verstaendlich": 6, "sauber": 7, "reizvoll": 6}
ARCHIV_TAGE = 60

log = logging.getLogger("matrix-szene")

BEISPIEL = {
    "titel": "Das verlorene Päckchen",
    "inhalt": "Ein Wichtel zieht ein Päckchen durch den Wald und merkt nicht, dass es liegen bleibt. Ein Hase findet "
              "es, wundert sich und schiebt es ihm hinterher.",
    "hintergrund": "wald", "wetter": "schnee",
    "figuren": [
        {"figur": "paket", "bahn": [{"t": 0, "x": -16}, {"t": 60, "x": 16}, {"t": 150, "x": 16}, {"t": 245, "x": 84}]},
        {"figur": "wichtel", "bahn": [{"t": 0, "x": -8}, {"t": 60, "x": 24}, {"t": 115, "x": 74}]},
        {"figur": "hase", "bahn": [{"t": 90, "x": -12}, {"t": 125, "x": 7, "haltung": "maennchen"}, {"t": 150, "x": 7},
                                   {"t": 245, "x": 75}]}],
    "effekte": [{"art": "frage", "t": 128, "dauer": 20, "x": 17, "y": 1}]}


def anlass(tag):
    """Was an dem Tag passt, als Satz für die KI."""
    m, t = tag.month, tag.day
    if (m, t) >= (12, 27) or (m, t) <= (1, 6):
        return ("Zwischen den Jahren und Silvester: Feuerwerk, Glücksbringer (Schwein, Kleeblatt), Winterspaß, Tiere. "
                "Kein Weihnachtsmann und kein Nikolaus mehr.")
    if m == 12 and t in (24, 25, 26):
        return "Weihnachten: Krippe, Engel, Christbaum, Geschenke, Familie."
    if m == 12 and t in (5, 6):
        return "Nikolaustag: Nikolaus, Stiefel, Kinder."
    if m == 12:
        return ("Advent: Vorfreude auf Weihnachten, Wichtel, Weihnachtsmann, Tiere im Winter, Winterspaß. Kein "
                "Feuerwerk (erst Silvester) und kein Nikolaus.")
    return "Winter: Tiere, Schnee, Winterspaß. Kein Feuerwerk, kein Nikolaus."


def auftrag(tag, bisher=(), zufall=None):
    """Die Nachrichten für ein neues Drehbuch."""
    import baukasten
    from figuren import FIGUREN
    zufall = zufall or random.Random()
    verboten = {"nikolaus", "stiefel"} if (tag.month, tag.day) not in ((12, 5), (12, 6)) else set()
    if (tag.month, tag.day) >= (12, 27) or tag.month == 1:
        verboten |= {"weihnachtsmann", "weihnachtsschlitten"}
    helden = sorted(set(FIGUREN) - baukasten.DINGE - verboten)
    vorschlag = zufall.sample(helden, 3)
    orte = zufall.sample(sorted(baukasten.HINTERGRUENDE), 3)    # sonst spielt alles im Schneefeld
    regeln = f"""Du schreibst Drehbücher für kleine Bildergeschichten auf einer LED-Anzeige mit 64×16 Pixeln, die abends im \
Garten leuchtet. Spaziergänger sehen sie im Vorbeigehen: Eine Geschichte muss ohne Ton und Text sofort verständlich sein.

So funktioniert es: Ein Programm zeichnet, du wählst nur aus der Liste unten. Die Runde hat 255 Bilder (t = 0 bis 254, \
etwa 25 Sekunden) und beginnt dann ohne Pause von vorn. x ist die Mitte einer Figur (0 = linker Rand, 63 = rechter Rand), \
y die Zeile ihrer Füße (0 = oben; weglassen = sie steht auf dem Boden).

BAHN: Jede Figur hat Punkte mit t und x. Dazwischen läuft sie gleichmäßig. Zwei Punkte mit gleichem x = sie steht. \
"haltung", "bewegung", "bogen" (Sprunghöhe 0–8) und "blick" ("links"/"rechts") stehen am Punkt und gelten bis zum nächsten. \
Ohne "haltung" läuft die Figur beim Gehen und steht sonst; der Blick folgt der Bewegung. Vor dem ersten und nach dem \
letzten Punkt ist die Figur nicht da.

GUTE GESCHICHTEN
- Eine einzige klare Idee mit kleiner Überraschung: Jemand will etwas, etwas kommt dazwischen, am Ende löst es sich auf. \
Lustig oder rührend, freundlich, für Kinder geeignet.
- 2 bis 4 Figuren. Wenig gleichzeitig, eins nach dem anderen. Auf jede Handlung folgt eine sichtbare Reaktion (jubeln, \
hüpfen, Herz, Ausrufezeichen, weglaufen).
- Zeige nur, was die Figuren wirklich können (Haltungen in der Liste). Was man nicht sehen kann, gehört nicht in \
"inhalt": keine Gedanken, keine Gefühle, keine Geräusche.
- Wichtige Momente 25 bis 40 Bilder stehen lassen. Gehen: etwa 0,5 bis 1 Pixel je Bild, rennen bis 2.
- Das Wichtige passiert zwischen x 14 und x 50, nicht vor unruhigem Hintergrund.

FESTE REGELN
- Zwischen t=254 und t=0 blendet das Bild kurz ab. Wer bei t=0 schon da ist, darf überall stehen, ebenso wer bis \
t=254 bleibt: Beginne mitten in der Szene und ende mit einem fröhlichen Schlussbild.
- Wer später kommt oder früher geht, kommt von außen und geht hinaus (x unter -10 oder über 74). Lebewesen und \
Fahrzeuge tauchen nie mitten im Bild auf oder verschwinden dort. Gegenstände dürfen das.
- Figuren überdecken sich nicht, auch nicht beim Fliegen oder Sitzen: Abstand der x-Werte mindestens die halbe Summe \
ihrer Breiten. Niemand setzt sich auf jemand anderen.
- Zeichen (herz, note, ausruf, frage) liegen über dem Kopf oder neben der Figur, nie auf ihr.
- Wird etwas getragen, gezogen oder geschoben, bekommt es dieselben Zeiten und denselben Weg wie die Figur, um den \
Abstand versetzt, und verlässt mit ihr das Bild.
- Höchstens 7 Figuren und 10 Effekte, keine 45 Bilder Stillstand.

{baukasten.katalog()}

BEISPIEL (nur für die Form, nicht nacherzählen)
{json.dumps(BEISPIEL, ensure_ascii=False)}

SO GEHST DU VOR
1. Drei Ideen, je ein Satz. Nimm die, die ein Kind in fünf Sekunden ohne Worte versteht und über die es lacht.
2. Zeitplan in Stichworten: wer ist wann bei welchem x, mit Breite der Figur und Abstand zu den anderen. Die Bühne \
ist nie leer.
3. Das Drehbuch als ```json-Block: titel (höchstens 60 Zeichen), inhalt (ein bis zwei Sätze: was man sieht), \
hintergrund, wetter, figuren, effekte."""
    wunsch = f"Schreibe eine neue Geschichte für den {tag:%d.%m.}. {anlass(tag)}\nHauptfigur soll eine von diesen sein: " \
             f"{', '.join(vorschlag)}. Hintergrund soll einer von diesen sein: {', '.join(orte)}."
    if verboten:
        wunsch += f"\nNicht verwenden: {', '.join(sorted(verboten))}."
    if bisher:
        wunsch += "\nSchon gezeigt, also etwas deutlich anderes: " + "; ".join(bisher) + "."
    return [{"role": "system", "content": regeln}, {"role": "user", "content": wunsch}]


def fehler_finden(buch):
    """(Fehlerliste, gezeichnete Bilder oder None). Zu groß: erst ohne Wetter versuchen."""
    import baukasten
    fehler = baukasten.pruefen(buch)
    if fehler:
        return fehler, None
    bilder = baukasten.bilder(buch)
    if baukasten.groesse(bilder) > baukasten.ZIEL_BYTES and buch.get("wetter", "klar") != "klar":
        buch["wetter"] = "klar"
        bilder = baukasten.bilder(buch)
    if baukasten.groesse(bilder) > baukasten.ZIEL_BYTES:
        return ["Die Szene braucht zu viel Speicher: weniger Figuren gleichzeitig oder ein ruhigerer Hintergrund."], None
    return [], bilder


def drehbuch(nachrichten):
    """Ein gültiges Drehbuch samt Bildern: (buch, bilder, Gesprächsverlauf) oder (None, letzte Fehler, Verlauf)."""
    verlauf, fehler = list(nachrichten), ["keine Antwort"]
    for _ in range(KORREKTUREN + 1):
        antwort = matrix_ki.fragen(verlauf, 6000)
        buch = matrix_ki.json_lesen(antwort)
        fehler, bilder = fehler_finden(buch) if buch else (["Die Antwort ist kein JSON-Objekt."], None)
        if not fehler:
            return buch, bilder, verlauf + [{"role": "assistant", "content": antwort}]
        verlauf += [{"role": "assistant", "content": antwort},
                    {"role": "user", "content": "Das Drehbuch hat noch Fehler:\n- " + "\n- ".join(fehler[:8])
                     + "\nBehebe sie und antworte nur mit dem vollständigen ```json-Block."}]
    return None, fehler, verlauf


def ueberarbeiten(verlauf, entwurf, urteil, mangel=""):
    """Verlauf für die nächste Fassung: die KI sieht, wie ihr Drehbuch aussieht und was jemand Fremdes erkannt hat."""
    return verlauf + [{"role": "user", "content": [
        {"type": "text", "text":
            "So sieht dein Drehbuch auf der Anzeige aus (zwölf Bilder der Reihe nach, zeilenweise). Jemand, der die "
            f"Geschichte nicht kennt, hat gesehen: „{urteil['motiv']} {urteil['ablauf']}“ Nicht erkannt: "
            f"„{urteil['fehlt'] or 'die Handlung'}“" + (f" Ein strenger Juror bemängelt: „{mangel}“" if mangel else "")
            + "\n\n"
            "Überarbeite es, damit man die Geschichte auf Anhieb versteht: lieber einfacher, mit deutlicheren "
            "Figuren, größerem Abstand zwischen ihnen und einer sichtbaren Wirkung. Passe auch \"inhalt\" an das an, "
            "was man wirklich sieht. Antworte mit dem vollständigen Drehbuch als ```json-Block."},
        matrix_ki.bild(matrix_blindtest.bogen(entwurf))]}]


def beurteilen(entwurf, buch):
    """Blindtest; was besteht, muss ein zweites Mal bestehen. Das schlechtere Urteil zählt."""
    soll = f"{buch['titel']}. {buch['inhalt']}"
    urteil = matrix_blindtest.blindtest(entwurf, soll)
    if urteil["note"] >= matrix_blindtest.BESTANDEN:
        urteil = min(urteil, matrix_blindtest.blindtest(entwurf, soll), key=lambda u: u["note"])
    return urteil


def kritik(entwurf, buch):
    """Strenges Urteil: {"punkte": {"verstaendlich": 0–10, "sauber": …, "reizvoll": …}, "mangel"}; wirft KiFehler."""
    frage = [{"role": "user", "content": [
        {"type": "text", "text":
            "Du bist ein strenger Juror für kleine Animationen auf einer LED-Anzeige (64×16 Pixel, grobe Pixelkunst) "
            "im Garten. Du siehst 24 Bilder der Reihe nach, zeilenweise. Gezeigt wird nur, was wirklich gut ist – die "
            f"meisten Entwürfe fallen durch.\n\nGemeint ist: {buch['titel']}. {buch['inhalt']}\n\n"
            "Vergib je 0 bis 10 Punkte, 5 ist Mittelmaß, 8 ist wirklich gut:\n"
            "- verstaendlich: Sieht man die gemeinte Geschichte in den Bildern, ohne Erklärung? Was nur im Text steht, "
            "zählt nicht.\n"
            "- sauber: Figuren frei und vollständig zu sehen, nichts überdeckt sich, schwebt oder klebt sinnlos, "
            "nichts springt.\n"
            "- reizvoll: Passiert etwas Lustiges, Rührendes oder Schönes, das einen Spaziergänger lächeln lässt? Ist das "
            "Bild abwechslungsreich?\n"
            'Nenne erst den größten Mangel. Antworte nur mit JSON: {"mangel": "ein Satz", "verstaendlich": 0, "sauber": '
            '0, "reizvoll": 0}'},
        matrix_ki.bild(matrix_blindtest.bogen(entwurf, 24, 6))]}]
    urteile = []
    for _ in range(KRITIKEN):
        d = matrix_ki.json_lesen(matrix_ki.fragen(frage, 500)) or {}
        if any(isinstance(d.get(n), bool) or not isinstance(d.get(n), (int, float)) or not 0 <= d[n] <= 10
               for n in MINDESTENS):
            raise matrix_ki.KiFehler("Kritik nicht lesbar")
        urteile.append(d)
    strengstes = min(urteile, key=lambda d: sum(d[n] for n in MINDESTENS))
    return {"punkte": {n: statistics.median(d[n] for d in urteile) for n in MINDESTENS},
            "mangel": str(strengstes.get("mangel") or "").strip()[:300]}


def ausarbeiten(nr, nachrichten, ordner, tag):
    """Die erste Fassung des Drehbuchs `nr`, die Blindtest und Kritik besteht: (Szene oder None, Titel oder None)."""
    from basis import speichern
    verlauf, titel = nachrichten, None
    for fassung in range(1, UEBERARBEITEN + 2):
        wer, gif = f"Drehbuch {nr}, Fassung {fassung}", os.path.join(ordner, f"{nr}_{fassung}.gif")
        buch, bilder, verlauf = drehbuch(verlauf)
        if buch is None:
            log.info("%s verworfen: %s", wer, "; ".join(bilder)[:300])
            break
        titel = titel or buch["titel"]
        speichern([b.image() for b in bilder], gif)
        urteil = beurteilen(gif, buch)
        log.info("%s „%s“: %s (Note %d)%s", wer, buch["titel"], matrix_blindtest.NOTEN[urteil["note"]], urteil["note"],
                 f" – {urteil['fehlt']}" if urteil["fehlt"] else "")
        mangel = ""
        if urteil["note"] >= matrix_blindtest.BESTANDEN:
            k = kritik(gif, buch)
            punkte, mangel = k["punkte"], k["mangel"]
            log.info("%s „%s“: %s – %s", wer, buch["titel"], ", ".join(f"{n} {p:g}" for n, p in punkte.items()), mangel)
            if all(punkte[n] >= p for n, p in MINDESTENS.items()):
                return {"tag": tag.isoformat(), "titel": buch["titel"], "inhalt": buch["inhalt"], **urteil,
                        "kritik": k, "drehbuch": buch, "gif": gif}, titel
        if fassung <= UEBERARBEITEN:
            verlauf = ueberarbeiten(verlauf, gif, urteil, mangel)
    return None, titel


def szenen(tag, ordner, bisher=(), zufall=None, anzahl=None):
    """Die besten Szenen für `tag` (GIFs in `ordner`): [{"titel", "inhalt", "note", …, "drehbuch", "gif"}]."""
    bisher, gut, ausfaelle, start = list(bisher), [], 0, time.monotonic()
    for nr in range(1, (anzahl or DREHBUECHER) + 1):
        if ausfaelle >= 3 or time.monotonic() - start > ZEIT:
            log.info("Schluss nach %d Drehbüchern", nr - 1)
            break
        try:
            neu, titel = ausarbeiten(nr, auftrag(tag, bisher, zufall), ordner, tag)
        except matrix_ki.KiFehler as e:
            log.warning("Drehbuch %d: %s", nr, e)
            ausfaelle += 1
            continue
        ausfaelle = 0
        gut += [neu] if neu else []
        if titel:
            bisher.insert(0, titel)
    return sorted(gut, key=lambda s: -sum(s["kritik"]["punkte"].values()))[:SZENEN]


def bisherige(hoechstens=40):
    """Titel der letzten Szenen, die neueste zuerst."""
    titel = []
    for p in sorted(glob.glob(os.path.join(ARCHIV, "*.json")), reverse=True)[:hoechstens]:
        try:
            with open(p, encoding="utf-8") as f:
                titel.append(str(json.load(f)["titel"])[:60])
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return titel


def name(nr):
    """Name der nr-ten Szene des Tages (ab 0): ki_szene, ki_szene_2, …"""
    return NAME if nr == 0 else f"{NAME}_{nr + 1}"


def heute_gueltige(tag, pfad=None):
    """{Name: Titel} der Szenen für `tag`, die beste zuerst; leer, wenn es keine gibt."""
    try:
        with open(pfad or SZENE, encoding="utf-8") as f:
            s = json.load(f)
        if s["tag"] != tag.isoformat():
            return {}
        return {name(n): str(x["titel"]) for n, x in enumerate(s["szenen"])
                if os.path.exists(os.path.join(GIF_ORDNER, f"{name(n)}_64x16.gif"))}
    except (OSError, ValueError, KeyError, TypeError):
        return {}


def in_den_vorrat(pfad):
    """Gleich komprimieren, damit der Upload später schnell geht."""
    import a2pl
    from matrix_upload import gif_bilder, vorrat_schreiben
    with open(pfad, "rb") as f:
        inhalt = f.read()
    vorrat_schreiben(inhalt, [a2pl.compress(b) for b in gif_bilder(pfad)[0]])


def main(a):
    matrix_zeitplan.log_einrichten()
    jetzt = datetime.datetime.now(matrix_zeitplan.ZONE)
    if a[:1] == ["probe"] and len(a) >= 2:
        os.makedirs(a[1], exist_ok=True)
        with tempfile.TemporaryDirectory() as ordner:
            for n, s in enumerate(szenen(jetzt.date(), ordner, anzahl=int(a[2]) if len(a) > 2 else 3), 1):
                shutil.copyfile(s.pop("gif"), os.path.join(a[1], f"szene{n}.gif"))
                matrix_wunsch._schreiben(os.path.join(a[1], f"szene{n}.json"), s)
                print(n, json.dumps({k: v for k, v in s.items() if k != "drehbuch"}, ensure_ascii=False), flush=True)
        return 0
    if a:
        print(__doc__)
        return 2
    if matrix_zeitplan.ende_erreicht(jetzt):
        log.info("Saison vorbei, keine Szene")
        return 0
    os.makedirs(ARCHIV, exist_ok=True)
    with tempfile.TemporaryDirectory() as ordner:
        gut = szenen(jetzt.date(), ordner, bisherige())
        for n, s in enumerate(gut):
            fertig = os.path.join(ARCHIV, f"{jetzt:%Y-%m-%d}_{n + 1}")
            gif = s.pop("gif")
            shutil.copyfile(gif, fertig + ".gif")
            matrix_wunsch._schreiben(fertig + ".json", s)
            ziel = os.path.join(GIF_ORDNER, f"{name(n)}_64x16.gif")
            shutil.copyfile(gif, ziel + ".neu")
            os.replace(ziel + ".neu", ziel)
            in_den_vorrat(ziel)
            log.info("Szene %d: „%s“ – %s", n + 1, s["titel"], s["inhalt"])
    if not gut:
        log.warning("Heute keine Szene: kein Drehbuch hat bestanden")
        if os.path.exists(SZENE):               # auch keine von einem früheren Lauf
            os.remove(SZENE)
        return 0
    matrix_wunsch._schreiben(SZENE, {"tag": jetzt.date().isoformat(),
                                     "szenen": [{k: s[k] for k in ("titel", "inhalt", "note")} for s in gut]})
    grenze = (jetzt.date() - datetime.timedelta(days=ARCHIV_TAGE)).isoformat()
    for p in glob.glob(os.path.join(ARCHIV, "*.*")):
        if os.path.basename(p)[:10] < grenze:
            os.remove(p)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
