# Weg zu TUT100

Persönliche Trainings-App für den Weg zum TUT100-Programm, als Web-App für den iPhone-Home-Bildschirm.

- **Daten:** liegen nur auf dem Gerät (Browser-Speicher). Sichern und umziehen über *Wissen → Deine Daten sichern*.
- **KI-Coach:** Claude Sonnet 5.5 über einen eigenen Anthropic-API-Schlüssel, der nur auf dem Gerät gespeichert wird (*Wissen → KI-Coach einrichten*).
- **Persönliches:** Diagnose und Profil stehen nicht im Code, sondern in den Daten auf dem Gerät (*Wissen → Über dich*).

## Ändern

**In der App:** *Wissen → App anpassen*. Claude Sonnet schlägt die Änderung vor, die App prüft den Code, zeigt eine Vorschau und schreibt `index.html` direkt ins Repo (eigener GitHub-Schlüssel mit „Contents: Read and write“ nur für dieses Repo). Die letzte Änderung lässt sich dort rückgängig machen.

**Am Mac:** `index.html` im Repo ist die Hauptdatei, weil die App sich selbst ändern kann. Deshalb immer zuerst die Änderungen aus der App holen:

```
python3 build.py --from-repo
```

Das aktualisiert `~/Desktop/Ruecken/TUT100-Programm/tut100-weg.html` (dieselbe Datei läuft als Claude-Artifact). Dann dort ändern und:

```
python3 build.py
git add -A && git commit -m "Update" && git push
```

GitHub Pages ist nach ein bis zwei Minuten aktuell.
