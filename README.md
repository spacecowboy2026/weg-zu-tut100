# Weg zu TUT100

Persönliche Trainings-App für den Weg zum TUT100-Programm, als Web-App für den iPhone-Home-Bildschirm.

- **Daten:** liegen nur auf dem Gerät (Browser-Speicher). Sichern und umziehen über *Wissen → Deine Daten sichern*.
- **KI-Coach:** Claude Sonnet 5.5 über einen eigenen Anthropic-API-Schlüssel, der nur auf dem Gerät gespeichert wird (*Wissen → KI-Coach einrichten*).
- **Persönliches:** Diagnose und Profil stehen nicht im Code, sondern in den Daten auf dem Gerät (*Wissen → Über dich*).

## Ändern

Die App-Datei liegt in `~/Desktop/Ruecken/TUT100-Programm/tut100-weg.html` (dieselbe Datei läuft auch als Claude-Artifact).

```
python3 build.py
git add -A && git commit -m "Update" && git push
```

GitHub Pages ist nach ein bis zwei Minuten aktuell.
