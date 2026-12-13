#!/usr/bin/env python3
"""Tagesregie: Die KI stellt jeden Morgen das Programm der Matrix zusammen, passend zu Wetter und Tag.

  Wetterbericht + freie Plätze des Wechselplans + Animationen → KI → regie.json → Matrix-Wächter

Die KI wählt nur Namen vorhandener Animationen aus, die der Wechselplan in dieser Zeit ohnehin zeigen darf
(Weihnachtsgrüße also erst an Weihnachten). Feste Plätze – Adventskranz, Adventskalender, Nikolaus – bleiben,
Heiligabend und Silvester bleiben ganz beim Plan. Was in den letzten Tagen lief, kommt nicht gleich wieder.
Stehen in szene.json Animationen für heute ({"tag": "2026-12-24", "szenen": {Kurzname: Titel}}), bekommen sie
feste Plätze (SZENE_UM). Antwortet die KI nicht, gilt der Wechselplan.

Aufruf:  matrix_regie.py            Programm für heute (Dienst matrix-regie, morgens)
         matrix_regie.py probe      zusammenstellen und zeigen, nichts ändern
         matrix_regie.py zeigen     das geltende Programm zeigen
         matrix_regie.py vorbei     Programm löschen, ab sofort gilt wieder der Wechselplan
"""
import datetime
import json
import logging
import os
import random
import re
import sys
import time

import matrix_ki
import matrix_waechter as mw
import matrix_wunsch
import matrix_zeitplan as zp

FEST = re.compile(r"advent[1-4]|adventskalender|nikolaus|bescherung|countdown|neujahr_\d+")
OHNE_REGIE = {(12, 24), (12, 31), (1, 1)}       # (Monat, Tag): da gilt nur der Plan
PAUSE_TAGE = 3                                  # so lange kommt dieselbe Animation nicht wieder
AUSWAHL = 2                                     # so viele Animationen je Platz stehen der KI zur Wahl
SZENE = os.environ.get("MATRIX_SZENE", "/var/lib/matrix-waechter/szene.json")
SZENE_UM = ("07:15", "17:45", "19:15", "20:45")
VERSUCHE, WARTEN = 3, 120                       # s zwischen zwei Versuchen, wenn die KI nicht antwortet
WETTER_URL = "https://api.open-meteo.com/v1/forecast"
TAGE = ("Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag")

log = logging.getLogger("matrix-regie")


# ── Plätze und Vorrat ──────────────────────────────────────────────
def kurzname(pfad):
    return re.sub(r"(_64x16)?\.gif$", "", os.path.basename(pfad))


def plaetze(tag, wechsel=None, phasen=None):
    """[(“HH:MM”, Name im Wechselplan)] aller Plätze des Tages, in denen die Matrix an ist."""
    zeiten = sorted(wechsel or mw.GIF_WECHSEL)
    aus = []
    for uhr, danach in zip(zeiten, zeiten[1:] + ["24:00"]):
        ab = datetime.datetime.combine(tag, datetime.time(*map(int, uhr.split(":"))), zp.ZONE)
        minuten = int(danach[:2]) * 60 + int(danach[3:]) - ab.hour * 60 - ab.minute
        if any(zp.soll_an(ab + datetime.timedelta(minutes=m)) for m in range(minuten)):
            aus.append((uhr, kurzname(mw.gif_jetzt(ab, wechsel=zeiten, phasen=phasen))))
    return aus


def vorrat(tag, phasen=None):
    """Namen, die der Wechselplan in dieser Zeit zeigt (im Advent: alles aus der Vorweihnachtszeit)."""
    phasen = [(a, liste) for a, liste in (phasen or mw.PHASEN) if liste]
    mittag = datetime.datetime.combine(tag, datetime.time(12), zp.ZONE)
    _ab, jetzt = mw.phase_jetzt(mittag, phasen)
    advent = [liste for _a, liste in phasen if any(re.fullmatch(r"advent[1-4]", n) for n in liste)]
    namen = [n for liste in (phasen[0][1], *advent) for n in liste] if jetzt in advent else jetzt
    return [n for n in dict.fromkeys(kurzname(x) for x in namen) if not FEST.fullmatch(n)]


def zuletzt(tag, verlauf):
    """Was an den letzten PAUSE_TAGE Tagen lief; wo die Regie fehlt, zählt der Wechselplan."""
    namen = set()
    for k in range(1, PAUSE_TAGE + 1):
        d = tag - datetime.timedelta(days=k)
        namen |= set(verlauf.get(d.isoformat()) or [n for _u, n in plaetze(d)])
    return namen


# ── Wetter ─────────────────────────────────────────────────────────
def wetter_text(stunden):
    """Stundenwerte von Open-Meteo → ein Satz für morgens und abends."""
    teile = []
    for wann, von, bis in (("morgens", 6, 9), ("abends", 16, 22)):
        h = [i for i, t in enumerate(stunden["time"]) if von <= int(t[11:13]) < bis]
        wert = lambda k: [stunden[k][i] or 0 for i in h]  # noqa: B023,E731
        if not h:
            continue
        s, r, w, b = sum(wert("snowfall")), sum(wert("rain")), max(wert("wind_speed_10m")), sum(wert("cloud_cover")) / len(h)
        himmel = (f"Schneefall ({s:.0f} cm)" if s >= 0.5 else f"Regen ({r:.0f} mm)" if r >= 0.5
                  else "sternenklar" if b < 30 else "teils bewölkt" if b < 70 else "bedeckt, trocken")
        teile.append(f"{wann} {sum(wert('temperature_2m')) / len(h):.0f} °C, {himmel}" + (", stürmisch" if w >= 45 else ""))
    tief = max((x or 0 for x in stunden.get("snow_depth", [])), default=0) * 100
    teile.append(f"Schnee liegt: {tief:.0f} cm" if tief >= 1 else "kein Schnee am Boden")
    return "; ".join(teile)


def wetter(tag):
    """Wetter des Tages als Satz oder None. Der Ort geht nur auf 0,1 Grad gerundet hinaus."""
    url = (f"{WETTER_URL}?latitude={zp.BREITE:.1f}&longitude={zp.LAENGE:.1f}&start_date={tag}&end_date={tag}"
           "&hourly=temperature_2m,rain,snowfall,snow_depth,cloud_cover,wind_speed_10m&timezone=Europe%2FBerlin")
    try:
        status, _k, inhalt = matrix_wunsch.abrufen(url, zeit=20, hoechstens=200_000)
        if status != 200:
            raise ValueError(f"HTTP {status}")
        return wetter_text(json.loads(inhalt)["hourly"])
    except (OSError, ValueError, KeyError, TypeError, IndexError) as e:
        log.warning("Wetter nicht verfügbar: %s", e)
        return None


# ── KI ─────────────────────────────────────────────────────────────
def takt(wechsel=None):
    """Minuten zwischen zwei Wechseln des Plans (Standard 15, wenn die Zeiten ungleichmäßig sind)."""
    return mw.takt_minuten(wechsel or mw.GIF_WECHSEL) or 15


def takt_wort(minuten):
    return {15: "jede Viertelstunde", 30: "jede halbe Stunde", 60: "jede Stunde"}.get(minuten, f"alle {minuten} Minuten")


def je_welt(minuten):
    """Höchstzahl je Welt im Programm: 4 bei einem Wechsel je Viertelstunde, mit der Zahl der Plätze wachsend."""
    return max(2, round(4 * 15 / minuten))


def zahl(n):
    """Zahl als Wort wie im bisherigen Wortlaut (die Antworten der KI hängen daran)."""
    return dict(enumerate("null eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn".split())).get(n, str(n))


def auftrag(tag, lage, kandidaten, morgens, abends, minuten=None):
    liste = "\n".join(f"{n}: {t}" for n, t in kandidaten.items())
    minuten = minuten or takt()
    return [
        {"role": "system", "content":
            "Du bist Regisseur einer kleinen LED-Anzeige im Garten, an der Spaziergänger und Kinder vorbeikommen. Sie "
            f"zeigt {takt_wort(minuten)} eine andere Animation. Stelle das Programm für heute zusammen.\n\n"
            "- Abwechslung ist das Wichtigste. Teile die Animationen in Welten ein: Tiere; Weihnachtsmann, Rentiere und "
            "Wichtel; Kinder und Wintersport im Schnee; Markt und Essen; Backen; Stube und Familie; Schwarzwald; Nordpol "
            f"und Eis; Himmel, Krippe und Engel; Lustiges. Aus keiner Welt mehr als {zahl(je_welt(minuten))} im ganzen Programm, und "
            "mindestens sieben Welten kommen vor.\n"
            "- Wetter und Tag sollen spürbar sein: etwa ein Viertel passt direkt dazu (Schneefall → Schneepflug, Rodeln; "
            "Regen oder Tauwetter → Stube, Kamin; sternenklar → Sternschnuppen, Polarlicht; Sonntag → Familie). Schnee "
            "und Eis dürfen auch ohne Schnee vorkommen, es ist Winter.\n"
            "- Nichts, was dem Wetter widerspricht: keine Schneeschmelze bei Frost.\n"
            "- Zwei oder drei Animationen hintereinander dürfen eine kleine Geschichte ergeben (erst backen, dann naschen; erst "
            "Baum kaufen, dann schmücken), dann wechselt die Welt.\n"
            "- Die besten zwischen 17 und 20 Uhr, dann sind die meisten Leute unterwegs. Gegen Ende ruhiger.\n"
            "- Jeden Namen höchstens einmal, nur Namen aus der Liste.\n\n"
            "Animationen (Name: Inhalt):\n" + liste},
        {"role": "user", "content":
            f"Heute ist {TAGE[tag.weekday()]}, der {tag:%d.%m.%Y}. Wetter: {lage or 'unbekannt'}.\n"
            f"Gebraucht werden {morgens} Animationen für morgens (06:30–08:30) und {abends} für abends (ab der "
            "Dämmerung bis 21:30), jeweils in der Reihenfolge, in der sie laufen sollen.\n\n"
            'Antworte nur mit JSON: {"motto": "das Programm in höchstens acht Wörtern", "grund": "ein Satz, warum es '
            'heute passt", "morgens": ["Name", …], "abends": ["Name", …]}'}]


def auswahl(antwort, frei, kandidaten):
    """KI-Antwort → {“HH:MM”: Name} für die freien Plätze oder None, wenn zu wenig davon brauchbar ist.
    frei: [(Uhrzeit, Name im Plan)]. Unbekanntes und Doppeltes fällt weg; Lücken füllt der Vorrat."""
    d = matrix_ki.json_lesen(antwort)
    if not d:
        return None
    frueh = [p for p in frei if p[0] < "12:00"]
    plan, benutzt = {}, set()
    for feld, orte in (("morgens", frueh), ("abends", [p for p in frei if p not in frueh])):
        namen = d.get(feld) if isinstance(d.get(feld), list) else []
        gut = [n for n in dict.fromkeys(x for x in namen if isinstance(x, str)) if n in kandidaten and n not in benutzt]
        for (uhr, _n), name in zip(orte, gut):
            plan[uhr] = name
            benutzt.add(name)
    if len(plan) * 2 < len(frei):
        return None
    rest = [n for n in kandidaten if n not in benutzt]
    for uhr, name in frei:
        if uhr not in plan:
            if name in benutzt and rest:
                name = rest[0]
            rest = [n for n in rest if n != name]
            benutzt.add(name)
            plan[uhr] = name
    return dict(sorted(plan.items()))


def szenen_heute(tag, pfad=None):
    """{Kurzname: Titel} der Animationen, die für `tag` einen festen Platz haben; leer, wenn es keine gibt."""
    try:
        with open(pfad or SZENE, encoding="utf-8") as f:
            s = json.load(f)
        if s["tag"] != tag.isoformat():
            return {}
        return {n: str(titel) for n, titel in s["szenen"].items()
                if re.fullmatch(r"[a-z0-9_]+", n) and os.path.exists(mw.gif_pfad(n))}
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return {}


def szenen_einsetzen(plan, namen, uhren=SZENE_UM):
    """Die Animationen aus szene.json auf ihre Plätze setzen (je Uhrzeit der nächste freie Platz danach,
    im selben Tagesteil): die erste morgens und zu Beginn des Abends, dann die anderen."""
    for ziel, n in zip(uhren, (0, 0, 1, 2)) if namen else ():
        uhr = next((u for u in sorted(plan) if u >= ziel and (u < "12:00") == (ziel < "12:00")
                    and plan[u] not in namen), None)
        if uhr:
            plan[uhr] = namen[n % len(namen)]
    return plan


def ueberarbeitet(nachrichten, antwort, minuten=None):
    """Die KI prüft ihr eigenes Programm auf Abwechslung und tauscht aus; klappt das nicht: None."""
    try:
        return matrix_ki.fragen(nachrichten + [{"role": "assistant", "content": antwort}, {"role": "user", "content":
            "Prüfe dein Programm: Ordne zuerst jede Animation ihrer Welt zu (Markt und Essen und Backen zählen hier "
            f"zusammen als eine) und zähle. Kommt eine Welt öfter als {zahl(je_welt(minuten or takt()) + 1)}mal vor, ersetze die überzähligen durch "
            "Animationen aus Welten, die fehlen oder selten sind. Sieh auch nach, ob jeder Name in der Liste steht und "
            "keiner doppelt ist.\nSchreibe die Zählung in Stichworten und danach das ganze verbesserte Programm als "
            "```json-Block."}], 4000)
    except matrix_ki.KiFehler as e:
        log.warning("Überarbeitung: %s", e)
        return None


def programm(tag, verlauf):
    """Das Programm für `tag`: {"tag", "motto", "grund", "wetter", "plan"}; wirft KiFehler."""
    frei = [(u, n) for u, n in plaetze(tag) if not FEST.fullmatch(n)]
    kat = matrix_wunsch.katalog(laenge=130)
    alle = [n for n in vorrat(tag) if n in kat]
    alt = zuletzt(tag, verlauf)
    frisch = [n for n in alle if n not in alt]
    if len(frisch) < 1.5 * len(frei):           # kleiner Vorrat (Weihnachten, Silvester): Wiederholung in Ordnung
        frisch = alle
    # nur eine Auswahl vorlegen: sonst nimmt die KI an einem Regentag alles, was mit Backen zu tun hat
    gelost = set(random.Random(tag.isoformat()).sample(frisch, min(len(frisch), round(AUSWAHL * len(frei)))))
    kandidaten = {n: kat[n] for n in frisch if n in gelost}
    if not frei or len(kandidaten) < len(frei) / 2:
        raise matrix_ki.KiFehler("zu wenige freie Plätze oder Animationen")
    lage = wetter(tag)
    frueh = sum(u < "12:00" for u, _n in frei)
    nachrichten = auftrag(tag, lage, kandidaten, frueh, len(frei) - frueh)
    antwort = matrix_ki.fragen(nachrichten, 2500)
    plan = auswahl(antwort, frei, kandidaten)
    besser = ueberarbeitet(nachrichten, antwort)
    neuer_plan = besser and auswahl(besser, frei, kandidaten)
    if neuer_plan:
        antwort, plan = besser, neuer_plan
    if plan is None:
        raise matrix_ki.KiFehler("Programm der KI nicht brauchbar")
    d = matrix_ki.json_lesen(antwort)
    szenen = szenen_heute(tag)
    return {"tag": tag.isoformat(), "motto": matrix_wunsch.saeubern(str(d.get("motto") or ""), 80),
            "grund": matrix_wunsch.saeubern(str(d.get("grund") or ""), 250), "wetter": lage, "szenen": szenen,
            "plan": szenen_einsetzen(plan, list(szenen))}


# ── Aufruf ─────────────────────────────────────────────────────────
def lesen():
    try:
        with open(mw.REGIE, encoding="utf-8") as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def zeigen(p):
    print(f"Programm für {p.get('tag')}: {p.get('motto')}\n{p.get('grund')}\nWetter: {p.get('wetter')}")
    for uhr, name in p.get("plan", {}).items():
        print(f"  {uhr}  {name}" + (f" („{p['szenen'][name]}“)" if name in p.get("szenen", {}) else ""))


def main(a):
    zp.log_einrichten()
    jetzt = datetime.datetime.now(zp.ZONE)
    tag, alt = jetzt.date(), lesen()
    verlauf = {k: v for k, v in alt.get("verlauf", {}).items() if k >= (tag - datetime.timedelta(days=PAUSE_TAGE)).isoformat()}
    if a == ["zeigen"]:
        return zeigen(alt)
    if a == ["vorbei"]:
        if os.path.exists(mw.REGIE):
            os.remove(mw.REGIE)
        return None
    if a not in ([], ["probe"]):
        print(__doc__)
        return 2
    if zp.ende_erreicht(jetzt) or (tag.month, tag.day) in OHNE_REGIE:
        log.info("Heute keine Regie, es gilt der Wechselplan")
        return 0
    for nr in range(1, VERSUCHE + 1):
        try:
            p = programm(tag, verlauf)
            break
        except matrix_ki.KiFehler as e:
            log.warning("Kein Programm (Versuch %d von %d): %s", nr, VERSUCHE, e)
            if a or nr == VERSUCHE:
                log.info("Heute gilt der Wechselplan")
                return 0
            time.sleep(WARTEN)
    if a:
        return zeigen(p)
    verlauf[p["tag"]] = [n for n in p["plan"].values() if n not in p["szenen"]]
    matrix_wunsch._schreiben(mw.REGIE, {**p, "verlauf": verlauf})
    log.info("Programm für heute: „%s“ – %s (Wetter: %s)", p["motto"], p["grund"], p["wetter"])
    log.info("Ablauf: %s", ", ".join(f"{u} {n}" for u, n in p["plan"].items()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
