#!/bin/zsh
# Ansage am Anrufbeantworter (pi/matrix_ansage.py) auf den Raspberry Pi bringen.
#
#   werkzeug/ansage_einspielen.sh zugang    eigenen FRITZ!Box-Zugang für die Ansage verdeckt abfragen → /etc/matrix-ansage.env
#                                           (nur nötig, wenn der Benutzer des Wunsch-Dienstes das Recht nicht hat)
#   werkzeug/ansage_einspielen.sh           Programm kopieren, Zugang prüfen, Dienst (neu) starten
#   werkzeug/ansage_einspielen.sh zurueck   Dienst aus (die zuletzt hochgeladene Ansage bleibt auf der Box)
#
# Braucht lokal/matrix.env (PI=ssh-Ziel) und den Wunsch-Dienst (werkzeug/wunsch_einspielen.sh, pi/WUNSCH.md).
# Der Benutzer braucht das Recht „FRITZ!Box Einstellungen“ (pi/ANSAGE.md). Ohne eigenen Zugang nimmt der Dienst den
# Benutzer des Wunsch-Dienstes (/etc/matrix-wunsch.env). Das Passwort steht in keiner Datei
# auf dem Mac und erscheint nicht auf dem Bildschirm.
set -euo pipefail
cd "$(dirname "$0")/.."
PI=$(grep '^PI=' lokal/matrix.env | cut -d= -f2-)
AUFRUF="systemd-run --quiet --pipe --wait --collect -p EnvironmentFile=-/etc/default/matrix-waechter -p EnvironmentFile=/etc/matrix-wunsch.env -p EnvironmentFile=-/etc/matrix-ansage.env -p WorkingDirectory=/opt/matrix /usr/bin/python3 matrix_ansage.py"
ssh -o ConnectTimeout=5 $PI true || { echo "Pi $PI nicht erreichbar (nur im Heimnetz)"; exit 1; }

case "${1:-}" in
zugang)
    read -r "ANSAGE_BENUTZER?FRITZ!Box-Benutzer für die Ansage (mit Recht „FRITZ!Box Einstellungen“): "
    read -rs "ANSAGE_PASSWORT?Passwort (wird nicht angezeigt): "; echo
    export ANSAGE_BENUTZER ANSAGE_PASSWORT
    # nie als Argument (Prozessliste), immer über die Umgebung und stdin
    python3 - <<'PY' | ssh $PI 'umask 077; cat > /etc/matrix-ansage.env.neu && mv /etc/matrix-ansage.env.neu /etc/matrix-ansage.env'
import os, re
for k in ("ANSAGE_BENUTZER", "ANSAGE_PASSWORT"):
    print(f'{k}="' + re.sub(r'([\\"`$])', r"\\\1", os.environ[k]) + '"')
PY
    echo "Zugang liegt auf dem Pi in /etc/matrix-ansage.env (nur root lesbar)."
    ;;
zurueck)
    ssh $PI 'systemctl disable --now matrix-ansage 2>/dev/null; true'
    echo "Ansage-Dienst aus. Die letzte Ansage bleibt auf der FRITZ!Box, bis sie dort geändert wird."
    ;;
"")
    ssh $PI 'test -f /etc/matrix-wunsch.env' || { echo "Erst: werkzeug/wunsch_einspielen.sh zugang"; exit 1; }
    scp -q pi/matrix_ansage.py pi/matrix_wunsch.py pi/matrix_waechter.py $PI:/opt/matrix/
    scp -q gifs/README.md $PI:/opt/matrix/gifs/
    scp -q pi/matrix-ansage.service $PI:/etc/systemd/system/
    ssh $PI "systemctl daemon-reload && $AUFRUF pruefen && systemctl enable matrix-ansage && systemctl restart matrix-ansage && sleep 2 && systemctl --no-pager -n 5 status matrix-ansage"
    ;;
*) sed -n '2,10p' "$0"; exit 2;;
esac
