# Rezeptesammlung

Rezepte-App für den Browser und den Home-Bildschirm. Kein Server, kein Konto, keine Cloud. Alle Rezepte bleiben auf dem eigenen Gerät und sind nach dem ersten Laden offline nutzbar.

**Zur App:** https://lepettre.github.io/Rezeptesammlung/

## Funktionen

- **Hinzufügen** aus Foto, Screenshot oder eingefügtem Text, **Importieren** aus einer Datei (HTML, JSON). Fotos werden lokal per Texterkennung gelesen, Titel, Zutaten, Zubereitung, Notizen und Fließtext lassen sich dafür auf dem Foto markieren. Das Originalbild bleibt als Vorlage erhalten.
- **Zutaten- und Schrittparser** für Brüche, Spannen, „ca.“-Angaben, ausgeschriebene Zahlen, Zwischenüberschriften und Rezepte ohne Zutatenliste.
- **Portionen umrechnen**, auch Mengen im Text der Schritte. Einheiten wahlweise Original, Metrisch oder US, einzeln per Antippen umschaltbar.
- **Ordnen und finden:** feste Kategorien, Schlagwörter, Favoriten, Filter nach Zeit und Person, Suche tolerant gegenüber Umlauten und Tippfehlern.
- **Teilen und exportieren:** einzelne oder ausgewählte Rezepte teilen, mit „Alles exportieren“ die komplette Rezeptesammlung mit Inhaltsverzeichnis als eigenständige HTML-Datei speichern. Die Dateien lassen sich in jeder Rezeptesammlung wieder importieren.
- **Drucken** in Hoch- oder Querformat, auf dem iPhone als PDF.
- **Darstellung:** 13 Farbwelten, fünf Schriften, zwei Symbolarten, hell oder dunkel. Standard ist Orange · Creme mit Nunito.

## Datenschutz

Rezepte liegen in der IndexedDB des Geräts, Einstellungen im localStorage. Es gibt keine Analyse, und Rezepte werden nicht übertragen. Nur die Fotosuche braucht einen fremden Dienst: Der Suchbegriff geht an Unsplash, und von dort gewählte Fotos werden von Unsplash geladen. Die Texterkennung läuft vollständig im Browser und wird beim ersten Fotoimport nach Rückfrage geladen (ca. 45 MB, danach offline).

## Installation

- **iPhone, iPad:** Adresse in Safari öffnen, Teilen, „Zum Home-Bildschirm“.
- **Android:** Adresse in Chrome öffnen, Menü, „App installieren“.

Als installierte App bleiben die Daten dauerhaft erhalten. Die komplette Rezeptesammlung speichert „Alles exportieren“ in den Einstellungen.

## Selbst hosten

Die App braucht nur eine HTTPS-Adresse, etwa GitHub Pages: Repository anlegen, Inhalt hochladen, unter Settings › Pages den Branch `main` und den Ordner `/ (root)` wählen. Die Rezepte liegen nicht im Repository.

## Aufbau

| Pfad | Inhalt |
| --- | --- |
| `index.html` | die gesamte App: CSS, Parser, Logik (Vanilla JS, kein Build-Schritt) |
| `sw.js` | Service Worker für den Offline-Betrieb; bei jeder Änderung `VERSION` hochzählen |
| `manifest.webmanifest`, `icons/` | Installation als App |
| `fonts/` | elf WOFF2-Schriftdateien |
| `ocr/` | ONNX Runtime Web, PaddleOCR-Modelle, Wörterbuch; große Dateien in Teilen unter 8,4 MB |
| `pdf/` | jsPDF und Schrift für den PDF-Druck |
| `lizenzen/` | Lizenzen der Fremdbestandteile |

## Lizenz

Der eigene Code steht unter MIT-0 ([LICENSE](LICENSE)), also frei nutzbar ohne Namensnennung und ohne Gewähr. Fremdbestandteile behalten ihre Lizenzen, die Wortliste `ocr/woerter.txt` steht unter CC BY-SA 4.0. Alle Lizenztexte und Nennungen: [lizenzen/HINWEISE.md](lizenzen/HINWEISE.md).

## Weiteres

- [Dateiformat](FORMAT.md): Aufbau der Exportdateien, auch für andere Programme
- [Versionsverlauf](VERSIONEN.md)
- [Fremdbestandteile und Lizenzen](lizenzen/HINWEISE.md)
