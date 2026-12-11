#!/usr/bin/env python3
"""Blindtest: Erkennt jemand, der den Titel nicht kennt, was eine Animation zeigt?

1. Die KI bekommt nur zwölf Bilder der Animation und beschreibt, was sie sieht.
2. In einer zweiten Frage (ohne Bilder) wird diese Beschreibung mit dem gemeinten Motiv verglichen:
   3 = Motiv und Handlung erkannt, 2 = Motiv erkannt, 1 = nur teilweise, 0 = nicht erkannt.

Das gemeinte Motiv kennt die erste Frage nicht – auch keinen Dateinamen. Benutzt von werkzeug/blindtest.py
(neue Animationen vor dem Eintragen) und matrix_szene.py (Szenen aus dem Baukasten).
"""
import io

import matrix_ki

NOTEN = {3: "Motiv und Handlung erkannt", 2: "Motiv erkannt", 1: "nur teilweise erkannt", 0: "nicht erkannt"}
BESTANDEN = 2


def bogen(gif, anzahl=12, faktor=8):
    """PNG mit `anzahl` gleichmäßig verteilten Bildern der Animation, zwei Spalten."""
    from PIL import Image, ImageSequence
    with Image.open(gif) as im:
        bilder = [f.convert("RGB") for f in ImageSequence.Iterator(im)]
    b, h = bilder[0].width * faktor, bilder[0].height * faktor
    seite = Image.new("RGB", (2 * b + 8, (anzahl // 2) * (h + 6)), (70, 70, 70))
    for i in range(anzahl):
        klein = bilder[i * len(bilder) // anzahl].resize((b, h), Image.NEAREST)
        seite.paste(klein, ((i % 2) * (b + 8), (i // 2) * (h + 6)))
    puffer = io.BytesIO()
    seite.save(puffer, "PNG")
    return puffer.getvalue()


def beschreiben(gif):
    """Was die KI ohne Vorwissen sieht: {"motiv", "ablauf", "unklar"}."""
    antwort = matrix_ki.fragen([{"role": "user", "content": [
        {"type": "text", "text":
            "Du siehst zwölf Standbilder einer Animation von einer kleinen LED-Anzeige (64×16 Pixel), der Reihe nach "
            "zeilenweise: links oben das erste, rechts daneben das zweite. Die Anzeige läuft im Winter und rund um "
            "Weihnachten und Silvester in einem Garten. Beschreibe ehrlich, was ein Spaziergänger erkennt. Rate nicht, "
            "was gemeint sein könnte; wo du etwas nicht erkennst, sag es.\n\n"
            'Antworte nur mit JSON: {"motiv": "wer oder was ist zu sehen (ein Satz)", "ablauf": "was passiert '
            'nacheinander (ein bis zwei Sätze)", "unklar": "was nicht zu erkennen ist, sonst leer"}'},
        matrix_ki.bild(bogen(gif))]}], 700)
    d = matrix_ki.json_lesen(antwort)
    if not d or not isinstance(d.get("motiv"), str):
        raise matrix_ki.KiFehler("Blindtest: Beschreibung nicht lesbar")
    return {k: str(d.get(k) or "").strip()[:500] for k in ("motiv", "ablauf", "unklar")}


def note(figur, handlung):
    """Aus zwei Teilurteilen (je 0 = nein, 1 = teilweise, 2 = ja) die Note 0–3."""
    return {0: 0, 1: 1}.get(figur, 3 if handlung == 2 else 2)


def vergleichen(soll, gesehen):
    """Note 0–3 und was gefehlt hat: {"note", "fehlt"}."""
    antwort = matrix_ki.fragen([{"role": "user", "content":
        "Eine Pixel-Animation soll ein bestimmtes Motiv zeigen. Jemand, der das Motiv nicht kannte, hat sie "
        "beschrieben. Was hat er erkannt?\n\n"
        f"GEMEINT: {soll}\n\n"
        f"GESEHEN: {gesehen['motiv']} {gesehen['ablauf']}\n\n"
        "figur: Hat er die Hauptfigur oder den Hauptgegenstand erkannt? 2 = ja, auch bei Verwandtem oder mit "
        "„vermutlich“ (Hund statt Husky, Vogel statt Rotkehlchen, Mann mit roter Mütze statt Weihnachtsmann). "
        "1 = nur, dass da jemand oder etwas ist, oder nur Nebenfiguren. 0 = er hat etwas anderes gesehen.\n"
        "handlung: Hat er den Kern der Handlung erkannt, also worum es geht? Einzelheiten dürfen fehlen. 2 = ja, "
        "1 = teilweise, 0 = nein.\n\n"
        'Antworte nur mit JSON: {"figur": 0 bis 2, "handlung": 0 bis 2, "fehlt": "was Wichtiges nicht erkannt wurde, '
        'ein kurzer Satz, sonst leer"}'}], 300)
    d = matrix_ki.json_lesen(antwort)
    if not d or any(type(d.get(k)) is not int or not 0 <= d[k] <= 2 for k in ("figur", "handlung")):
        raise matrix_ki.KiFehler("Blindtest: Urteil nicht lesbar")
    return {"note": note(d["figur"], d["handlung"]), "fehlt": str(d.get("fehlt") or "").strip()[:300]}


def blindtest(gif, soll):
    """{"note", "fehlt", "motiv", "ablauf", "unklar"}; wirft KiFehler."""
    gesehen = beschreiben(gif)
    return {**vergleichen(soll, gesehen), **gesehen}
