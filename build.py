"""Baut index.html für GitHub Pages aus der App-Datei.

Die App-Datei (tut100-weg.html) ist dieselbe, die auch als Claude-Artifact läuft.
Dieses Skript legt nur den Rahmen für die Web-App drumherum: Vollbild auf dem
Home-Bildschirm, Icon, Manifest, kein Suchmaschinen-Eintrag.

Aufruf:  python3 build.py
"""
import pathlib

HERE = pathlib.Path(__file__).parent
SRC = pathlib.Path.home() / "Desktop/Ruecken/TUT100-Programm/tut100-weg.html"

HEAD = """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex, nofollow">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="TUT100">
<meta name="theme-color" content="#eceee9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0e0f0e" media="(prefers-color-scheme: dark)">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" href="icons/icon-192.png">
<style>html,body{margin:0}body{font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>
</head>
<body>
"""
TAIL = "\n</body>\n</html>\n"


def main():
    app = SRC.read_text(encoding="utf-8")
    (HERE / "index.html").write_text(HEAD + app + TAIL, encoding="utf-8")
    print("index.html gebaut aus", SRC)


def from_repo():
    """Holt Änderungen, die in der App selbst gemacht wurden, zurück in die App-Datei.

    Vor jeder Arbeit am Mac ausführen:  python3 build.py --from-repo
    """
    import subprocess
    subprocess.run(["git", "-C", str(HERE), "pull", "-q"], check=True)
    html = (HERE / "index.html").read_text(encoding="utf-8")
    start = html.index("<body>\n") + len("<body>\n")
    end = html.rindex(TAIL)
    SRC.write_text(html[start:end], encoding="utf-8")
    print("App-Datei aktualisiert aus index.html:", SRC)


if __name__ == "__main__":
    import sys
    from_repo() if "--from-repo" in sys.argv else main()
