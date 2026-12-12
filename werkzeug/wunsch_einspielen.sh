#!/bin/zsh
# Animation auf Anruf (pi/matrix_wunsch.py) auf den Raspberry Pi bringen.
#
#   werkzeug/wunsch_einspielen.sh zugang    Zugänge verdeckt abfragen → /etc/matrix-wunsch.env auf dem Pi
#   werkzeug/wunsch_einspielen.sh           Programme kopieren, Zugänge prüfen, Dienste (neu) starten
#   werkzeug/wunsch_einspielen.sh zurueck   Dienst aus, vorherige Programme wieder einspielen
#
# Braucht lokal/matrix.env (PI=ssh-Ziel) und lokal/wunsch.env (Adressen; Vorlage pi/matrix-wunsch.env.beispiel).
# Passwörter und Schlüssel stehen in keiner Datei auf dem Mac und erscheinen nicht auf dem Bildschirm.
set -euo pipefail
cd "$(dirname "$0")/.."
PI=$(grep '^PI=' lokal/matrix.env | cut -d= -f2-)
PROGRAMME=(matrix_waechter.py matrix_zeitplan.py matrix_wunsch.py)
AUFRUF="systemd-run --quiet --pipe --wait --collect -p EnvironmentFile=-/etc/default/matrix-waechter -p EnvironmentFile=/etc/matrix-wunsch.env -p WorkingDirectory=/opt/matrix /usr/bin/python3 matrix_wunsch.py"
ssh -o ConnectTimeout=5 $PI true || { echo "Pi $PI nicht erreichbar (nur im Heimnetz)"; exit 1; }

case "${1:-}" in
zugang)
    frage() { local v; read -rs "v?$1 (wird nicht angezeigt): "; echo >&2; print -rn -- "$v"; }
    read -r "FRITZ_BENUTZER?FRITZ!Box-Benutzer: "
    FRITZ_PASSWORT=$(frage "FRITZ!Box-Passwort")
    # Schlüssel der Spracherkennung selbst holen (Docker-Rechner aus WHISPER_URL, Container speaches), sonst fragen
    rechner=$(sed -nE 's|^WHISPER_URL=https?://([^:/]+).*|\1|p' lokal/wunsch.env)
    WHISPER_SCHLUESSEL=$(ssh -n -o ConnectTimeout=5 root@$rechner 'sed -n "s/^API_KEY=//p" /root/speaches/speaches.env' 2>/dev/null) || WHISPER_SCHLUESSEL=""
    [ -n "$WHISPER_SCHLUESSEL" ] && echo "Whisper-Schlüssel geholt." || WHISPER_SCHLUESSEL=$(frage "Whisper-Schlüssel")
    WUNSCH_KI_SCHLUESSEL=$(frage "Bob- bzw. KI-Schlüssel")
    export FRITZ_BENUTZER FRITZ_PASSWORT WHISPER_SCHLUESSEL WUNSCH_KI_SCHLUESSEL
    # nie als Argument (Prozessliste), immer über die Umgebung und stdin
    python3 - <<'PY' | ssh $PI 'umask 077; cat > /etc/matrix-wunsch.env.neu && mv /etc/matrix-wunsch.env.neu /etc/matrix-wunsch.env'
import os, re
print(open("lokal/wunsch.env", encoding="utf-8").read().rstrip())
for k in ("FRITZ_BENUTZER", "FRITZ_PASSWORT", "WHISPER_SCHLUESSEL", "WUNSCH_KI_SCHLUESSEL"):
    print(f'{k}="' + re.sub(r'([\\"`$])', r"\\\1", os.environ[k]) + '"')
PY
    echo "Zugänge liegen auf dem Pi in /etc/matrix-wunsch.env (nur root lesbar)."
    ;;
zurueck)
    ssh $PI 'systemctl disable --now matrix-wunsch 2>/dev/null; rm -f /var/lib/matrix-waechter/wunsch.json
        cd /opt/matrix && for p in matrix_waechter.py matrix_zeitplan.py; do [ -f vor_wunsch/$p ] && cp -p vor_wunsch/$p $p; done
        systemctl restart matrix-waechter'
    echo "Wunsch-Dienst aus, vorheriger Wächter läuft wieder."
    ;;
"")
    ssh $PI 'test -f /etc/matrix-wunsch.env' || { echo "Erst: werkzeug/wunsch_einspielen.sh zugang"; exit 1; }
    ssh $PI 'mkdir -p /opt/matrix/vor_wunsch; cd /opt/matrix; for p in matrix_waechter.py matrix_zeitplan.py; do [ -f vor_wunsch/$p ] || cp -p $p vor_wunsch/; done'
    for p in $PROGRAMME; do scp -q pi/$p $PI:/opt/matrix/; done
    scp -q gifs/README.md gifs/sonstiges/fragezeichen_64x16.gif $PI:/opt/matrix/gifs/
    scp -q pi/matrix-wunsch.service $PI:/etc/systemd/system/
    ssh $PI "systemctl daemon-reload && systemctl restart matrix-waechter && $AUFRUF pruefen && systemctl enable matrix-wunsch && systemctl restart matrix-wunsch && systemctl --no-pager -n 5 status matrix-wunsch"
    ;;
*) sed -n '2,10p' "$0"; exit 2;;
esac
