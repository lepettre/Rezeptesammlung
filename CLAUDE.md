# Rezeptesammlung – Projektkontext für Claude Code

Rezepte-Web-App (PWA) ohne Server, Konto oder Cloud. Gehostet über GitHub Pages: https://lepettre.github.io/Rezeptesammlung/
Aktuelle Version: 4.9 (technisch `sw.js` VERSION v82). Anzeige in der App: `APP_VERSION`, `HISTORY`, `LEGAL` in `renderInfo`. Verlauf in `VERSIONEN.md`.

## Arbeitsregeln
- Sprache: Deutsch. Antworten sachlich und knapp. Nie Ausrufezeichen, weder in Antworten noch in der App.
- Änderungen erst vorschlagen bzw. zeigen, dann nach ausdrücklicher Freigabe umsetzen. Fragen wie „wie lässt sich das verbessern?“ nur mit Vorschlägen beantworten.
- Token sparsam: Aufgaben sortieren, keine unnötigen Läufe.
- Nichts erfinden: Mengen, Fakten, Rezeptangaben nur übernehmen, wenn sie vorliegen. Unklares als offene Frage markieren.
- Referenzgerät: iPhone 17 (Breite 402 px). Layouts dort prüfen, auch Umbrüche über mehrere Zeilen.
- Schreibweisen in Rezepten: „Sauce“ statt „Soße“, „Grad“ statt „°C“, Spannen mit Gedankenstrich (1–2), Brüche als ½ ¼ ¾, „ca.“ mit Punkt, EL/TL/g/l.

## Aufbau
- `index.html` – die gesamte App in einer Datei: CSS, Parser und App-Logik (Vanilla JS, keine Build-Schritte). Einzige Quelle; es gibt keine getrennten Quelldateien.
- `sw.js` – Service Worker. Bei jeder Änderung an der App `VERSION` hochzählen (z. B. v48 → v49), sonst bekommen Geräte kein Update. Cache-first für `ocr/` und `pdf/`.
- `manifest.webmanifest`, `icons/` – App-Icon (Spiegelei auf Schwarz).
- `fonts/` – WOFF2-Schriften (unter anderem Nunito in Latin und Latin Extended), zugeschnitten auf Latin inkl. Latin Extended.
- `ocr/` – Texterkennung offline: ONNX Runtime Web (`ort.wasm.min.js`, `.mjs`, `.wasm.1/.2`), PaddleOCR PP-OCRv6 small (`det.onnx.1/.2`, `rec.onnx.1–3`, `rec_dict.txt`), Wörterbuch `woerter.txt`. Große Dateien liegen in Teilen (< 8,4 MB) und werden in `fetchParts()` zusammengesetzt. Lädt erst beim ersten Fotoimport nach Rückfrage.
- `pdf/` – jsPDF und Schrift für den PDF-Druck auf dem iPhone (Home-Bildschirm-App kann nicht direkt drucken).
- `lizenzen/` – Lizenzen der Fremdbestandteile, Übersicht in `HINWEISE.md`.

## Daten
- IndexedDB `rezeptkasten`, Store `recipes`. Einstellungen in localStorage (`pref`: Name, Stil, Symbolart; `ocrReady`; `rkFix` gelernte Korrekturen; `rkSeeded`).
- Rezeptfelder u. a.: `title`, `ingGroups[{t,text}]`, `stepGroups[{t,text}]` (dazu flach `ingredientsText`, `stepsText`), `servings`, `servingsUnit`, `prep`, `cook`, `rest`, `difficulty`, `shelfLife`, `courses`, `tags`, `notes`, `intro`, `source{name,author,url}`, `by`, `via`, `photo`, `scans`, `fav`, `createdAt`, `updatedAt`.
- Gespeicherte Texte nie still umschreiben. Verbesserungen wirken beim Anzeigen (Parser), Originale bleiben erhalten. Migrationen in `migrateRecipe()`.

## Sammlungen
- Format und Regeln: `FORMAT.md`. Sammlungen liegen im localStorage unter `rkCollections` (`colls`), Zugehörigkeit je Rezept in `memberships[{c,ch,no}]`. Bewusst nicht in der IndexedDB (kein Versionssprung, der bei offenen Fenstern hängen kann).
- Code: Datenmodell und schema.org-Ausgabe (`recipeLD`, `ldScript`) vor `onDataChanged`, Oberfläche (`renderColls`, `renderColl`, `renderCollEdit`) vor „Liste“. Oberfläche sichtbar; `LAB` ist standardmäßig an und lässt sich mit `?sammlung=aus` abschalten. Die Sammlungsseite hat drei Ansichten (`pref.collView`: Raster, Strecke, Inhalt; `collItems`, `renderColl`, CSS `.mg`, `.d1`–`.d3`) mit festem Raster (4, 8, 12 Spalten), Farben, Schriften, Ecken und Formen kommen aus den Einstellungen (Zahlenmarke je Kategorie über `buntPair`, Formen über `glyph`).
- Startseite: Band `renderCollBand` über den Filtern (keine Sammlung: Hinweis, eine: breite Karte `.ccard.hero`, mehrere: Kartenreihe `.crow`); einmalige Einführung `collIntro` (`pref.collIntro`). Übersicht `renderColls`, Karten `collCardHTML`.
- Drucken: `collPrintRoot` (Browser), `buildCollPDF` (iPhone-PDF), `collCoverHTML` (Titelseite und Inhalt, auch in der Exportdatei); jedes Rezept beginnt auf einer neuen Seite.
- Zuordnen: Auswahlmodus in der Rezeptliste (`sel`, `selSheet`, `selGo`, `seldel`), aktiviert durch langes Drücken (Rechtsklick am Computer), kein sichtbarer Knopf, im Rezeptformular Abschnitt „Sammlungen“ mit „Neue Sammlung“ (`ednewcoll`), in der Sammlung „Rezepte hinzufügen“.
- Export und Import sind additiv: unbekannte Felder bleiben erhalten, ältere App-Versionen ignorieren `collections`.

## Navigation, Fotos, Raster
- Verlauf: `go(route,{replace})`, `goBack`, `leaveTo`, `popstate`; jede Ansicht ist ein Eintrag im Browserverlauf, Scrollposition je Eintrag in `scrollMem`. Zurück-Knöpfe rufen `goBack` auf, nie `go` auf die Liste.
- Startseite: Suche (`.search`) und Filter (`.filters`) haften (`position:sticky`, Höhe über `--sh`), alles in einem `.wrap`.
- Fotos: `thumb` (längste Seite 720 px, JPEG .82) und `thumbKey` nur lokal, nie im Export oder in der Sicherung (`ensureThumb`, `backfillThumbs`). Listen, Kacheln, Raster und Inhaltsansicht nutzen `thumbOf`/`cover(r)`, Rezeptansicht, Strecke und große Karten das Original.
- Titel in Karten: nie angeschnitten, `fitWords` verkleinert die Schrift bis das längste Wort passt (`.ccard .ct`, `.mg .ti`); in Zeilen keine automatische Silbentrennung (`hyphens:manual`). Schwebende Knöpfe (`.fab`, `.selbar`) haben `width:max-content`, damit nichts umbricht oder aus dem Bild läuft.
- Raster: Container 1120 px mit 18 px Rand (`.wrap` und `.mg`), Umbruchpunkte nur 700, 900 und 1100 px, Schriftgrößen in ganzen Pixeln.

## Gestaltungsregeln
- Filter in genau zwei Zeilen (`renderFilters`): oben Favoriten, Zeit und Sortierung (Knöpfe mit Auswahlfenster `timeSheet`/`sortSheet`) und Kategorien, unten Schlagwörter und Personen.
- Einstellungen (`lookSheet`, ein Knopf oben rechts, kein weiterer Knopf in der Kopfzeile) enthalten Teilen & sichern, Importieren, Sammlungen, Name, Modus, Farbwelt, Schrift, Ecken, Ansicht und „Foto im Kochmodus“ (`pref.kmPhoto`, Standard aus). Darstellung (`applyLook`): getrennt wählbar Modus (`pref.mode`: light, dark, auto), Farbwelt (`pref.pal`, `FARBEN`), Schrift (`pref.font`, `SCHRIFTEN`, Namen = echte Schriftnamen), Ecken (`pref.corner`, `ECKEN`) und Symbole (`pref.symbols`). Kein Nachtmodus. Farbwelten: zwölf Paletten passend zu den Home-Assistant-Themes des Autors (Werte hell und dunkel in `FARBEN[].ha`), dazu „Mehrfarbig“ (Kennung atelier) mit den mehrfarbigen StandBy-Rezeptfarben; Kachelpaare je Kategorie (`CUR_PAIRS`, `buntPair`). Fotokacheln wie im StandBy-Dashboard (Bild, dunkler Verlauf, weiße Schrift). Alte `pref.style` werden in `migrateLook` übernommen. Wörter in Kacheln nie trennen (Titel wird kleiner). Kochansicht übernimmt das Farbpaar der Kategorie. Kacheln: hochkant gleich breit und unterschiedlich hoch, quer gleich hoch und unterschiedlich breit (`data-sz` nach Titellänge). Keine Portionen oder Mengen auf Kacheln. „Fertig“ in Fenstern immer als Hauptknopf (`btn primary fin`). Titel mit Zeilenhöhe mindestens 1,1 (Unterlängen). Knopf „Hinzufügen“ bleibt schwebend unten mittig, nicht in die Kopfzeile versetzen.
- Unsplash: Suche für Rezeptfotos wie im StandBy-Dashboard, erreichbar im Rezeptformular (oben, auch beim Anlegen) und in der Rezeptansicht, nicht im Kochmodus (`photoDrawerHTML`, `unSearch`, `unPick`, `UN_KEY` = öffentlicher Access Key, kein Geheimnis). Die Suche beginnt immer mit dem Rezepttitel. Bilder per Hotlink, Fotograf und Unsplash nennen (`photoCredit`), Download melden. Bei Änderungen am Ablauf StandBy und Rezeptesammlung gleich halten.
- Kein Server und kein Worker; Links (z. B. Instagram) werden nicht abgerufen, nur als Quelle gespeichert.
- Navigation höchstens drei bis vier Zeilen; gleichartige Elemente (z. B. Filter-Chips) nie auf mehrere Zeilen verteilen, lieber eine seitlich scrollbare Zeile.

## Wichtige Stellen in index.html
- Parser: `parseIng`, `renderIng`, `preClean` (Vorreinigung für Chat-Nachrichten und Captions), `parseRecipeText`, `parseStepsText`, `proseIngredients` (Fließtext), `decap` (Versalien), `NOISE`, `CHAT_RE`.
- Import: `handleFiles` (Bilder → OCR, .html/.json → Import), `runOCR`, `pickRegions` (Rahmenarten: Auto, Titel, Zutaten, Zubereitung, Notizen, Fließtext), `orderJobs` (mehrere Bilder), `layoutText`, `fixLine`/`fixWord` (Korrektur).
- Anzeige: `renderList`, `renderDetail`, `renderEditor`, `renderHelp`, `scaleStepText`, Kacheln `tileHTML`/`tileFit`.
- Baustein „Kacheln und Kochmodus“ (`kmOpen`, `kmPaint`, `kmFit`, CSS `.rtile`, `.km-*`) zwischen den Markierungen „BAUSTEIN … Ende BAUSTEIN“: gemeinsam mit dem StandBy-Dashboard, Änderungen in beiden Projekten gleich halten.
- Teilen/Druck: `exportHTML`, `exportLibraryHTML`, `printLayouts` (Hoch-/Querformat), `buildPDF`.
- Darstellung: `FARBEN`, `SCHRIFTEN`, `applyLook` (Standard: Orange · Creme, Nunito, Rund, Hell, Kacheln; ältere Geräte mit dem alten Standard werden einmalig umgestellt, eigene Wahlen bleiben).

## Veröffentlichen
Änderungen committen und auf `main` pushen; GitHub Pages veröffentlicht automatisch. Danach `VERSIONEN.md` um das Update ergänzen (Zwischen-Update z. B. 3.4, neue Hauptversion nur bei grundlegendem Wechsel).

## Offen (Pause seit 02.11.2026, nur nach Freigabe angehen)
- Korrigierte Rezeptdatei vom 11.10. einspielen? Entscheidung des Autors.
- Große Favoriten-Kachel ja/nein. Entscheidung des Autors.
- Portionsangaben für 9 Rezepte (Dinkelbrötchen, Sumach-Aubergine, Gurken-Feigen-Salat, Bärlauch-Maultaschen, drei Kimchis, Rösti, Lemon Cake Balls): nur Werte des Autors, nicht schätzen.
- Mengen im Kochmodus: hier nur Mengen aus dem Schritttext; das StandBy-Dashboard nennt zusätzlich Mengen aus der Zutatenliste. Für den gemeinsamen Baustein eine Regel festlegen.
- Vorschlag „Rezepte prüfen“ für bestehende Rezepte (auffällige Stellen mit Vorschlag, einzeln bestätigen) – erst Entwurf zeigen. Beim Import gibt es seit 3.7 eine Hinweisliste.
- Synchronisation mit dem Dashboard oder zwischen Geräten: zurückgestellt; Austausch nur per Export-Datei.

