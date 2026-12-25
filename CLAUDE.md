# Rezeptesammlung – Projektkontext für Claude Code

Rezepte-Web-App (PWA) ohne Server, Konto oder Cloud. Gehostet über GitHub Pages: https://lepettre.github.io/Rezeptesammlung/
Aktuelle Version: 5.0 (technisch `sw.js` VERSION v123). Anzeige in der App: `APP_VERSION`, `HISTORY`, `LEGAL` in `renderInfo`. Verlauf in `VERSIONEN.md`.

## Arbeitsregeln
- Sprache: Deutsch. Antworten sachlich und knapp. Nie Ausrufezeichen, weder in Antworten noch in der App.
- Kurz fassen, viel kürzer als bisher, immer und überall: wenige Sätze, keine Tabellen und keine langen Aufzählungen, außer der Autor verlangt sie.
- Änderungen erst vorschlagen bzw. zeigen, dann nach ausdrücklicher Freigabe umsetzen. Fragen wie „wie lässt sich das verbessern?“ nur mit Vorschlägen beantworten.
- Fragen und Korrekturen nur mit Text beantworten. Neue Bilder, Entwürfe oder Code erst, wenn der Autor es ausdrücklich verlangt.
- Token sparsam: Aufgaben sortieren, keine unnötigen Läufe.
- Nichts erfinden: Mengen, Fakten, Rezeptangaben nur übernehmen, wenn sie vorliegen. Unklares als offene Frage markieren.
- Referenzgerät: iPhone 17 (Breite 402 px). Layouts dort prüfen, auch Umbrüche über mehrere Zeilen.
- Schreibweisen in Rezepten: „Sauce“ statt „Soße“, „Grad“ statt „°C“, Spannen mit Gedankenstrich (1–2), Brüche als ½ ¼ ¾, „ca.“ mit Punkt, EL/TL/g/l.

## Aufbau
- `index.html` – die gesamte App in einer Datei: CSS, Parser und App-Logik (Vanilla JS, keine Build-Schritte). Einzige Quelle; es gibt keine getrennten Quelldateien.
- `sw.js` – Service Worker. Bei jeder Änderung an der App `VERSION` hochzählen (z. B. v48 → v49), sonst bekommen Geräte kein Update. Seite zuerst aus dem Cache, im Hintergrund still erneuert (kein Hinweis im Interface); `ocr/` und `pdf/` cache-first; Unsplash-Bilder (`rk-img-v1`, höchstens 300) zur Nutzung ohne Netz.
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
- Code: Datenmodell und schema.org-Ausgabe (`recipeLD`, `ldScript`) vor `onDataChanged`, Oberfläche (`renderColls`, `renderColl`, `renderCollEdit`) vor „Liste“. Oberfläche sichtbar; `LAB` ist standardmäßig an und lässt sich mit `?sammlung=aus` abschalten. Die Sammlungsseite hat drei Ansichten (`pref.collView`: Kennungen raster, strecke, inhalt, sichtbar als Karten, Groß, Liste; `collItems`, `renderColl`, CSS `.mg`, `.d1`–`.d3`) mit festem Raster (4, 8, 12 Spalten), Farben, Schriften, Ecken und Formen kommen aus den Einstellungen (Zahlenmarke in der Akzentfarbe des Stils, Formen über `glyph` nur in Filtern, Rezeptansicht und Platzhaltern, nicht neben Titeln in Listen und Sammlungen).
- Reihenfolge: `collRecipes(id,mode)` sortiert je Kapitel nach Gang (`courseRank`, Reihenfolge von `COURSES`), dann nach `no`; Sammlungsfeld `sort` `kat` (Standard) oder `manuell`. Im Bearbeiten der Sammlung Abschnitt „Reihenfolge“ (`ordHTML`) mit Verschieben am Griff, speichert `no` je Rezept. Nummern folgen der Anzeige.
- Startseite (`renderList`, `renderHome`): Reihenfolge Sammlungen (`renderCollBand`, seitlich scrollbar), Jahreszeit, Kategorien. Sammlungen sind Karten mit großem Foto, Titel darauf und kleinen runden Fotos (`collCardHTML`, `.ccard`, `.cstk`; vom Autor so gewollt, nicht ändern), Kategorien und Favoriten sind kompakte Zeilen mit kleinem Symbol ohne Farbfläche (`renderGaenge`, `.gang`, `.ggrid`: am Handy zwei, ab 700 px vier Spalten); keine großen Farbkarten. „Rezepte“ im Kopf führt immer zur Startseite (`start`), auf Unterseiten mit Pfeil und ohne eigenen Zurück-Knopf; darunter Seitentitel und Anzahl in einer Zeile (`.lhead`). Jahreszeit (`renderSeason`: nur Winter, Frühling, Sommer, Herbst über Schlagwort; ab drei Rezepten, täglich andere, höchstens zehn Rezeptkacheln, ohne Kasten, Reihe wie bei den Sammlungen bis zum Bildrand, ab 900 px sechs Kacheln in voller Breite, schlankes Zeichen `MOTIF` neben dem Namen; Tippen öffnet „Alle Rezepte“ mit dem Schlagwort als Filter, `tagsearch`, keine eigene Seite), „Alle … Rezepte“ in der Überschrift (`renderGaenge`). Ergebnisliste bei `route.all` oder Suche. Kategorie und Favoriten sind eigene Seiten (`route.s`: `g:Kategorie`, `f`; `inScope`), keine abwählbaren Filter; Suche, Schlagwörter und Anzahl gelten dort nur für die Seite. Suche und Filter gehören zum Eintrag im Verlauf (`filtMem`). Suchtreffer: Titel vor Schlagwort und Gang vor Zutaten, ähnliche Schreibweisen nur ohne genauen Treffer. Einführung `collIntro` erst, wenn es Sammlungen gibt.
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
- Je Seite ein Farbpaar für alle Kacheln und Karten (`pagePair`, `CUR_PAIR`): das Paar der Farbwelt; nur in „Mehrfarbig“ hat jede Kategorie eigene Farbe für Kachel und Zeichen (`CUR_SYM`), auf der Seite einer Kategorie gilt deren Paar.
- Farben: Hintergrund immer neutral, hell oder dunkel (Weiß, Grau, Schwarz; vom Autor so entschieden). Farbe der Farbwelt nur in Kacheln, Akzenten, Symbolen, Knöpfen und Kochansicht; diese nie ohne Freigabe entfernen oder ersetzen. Jahreszeit im Farbpaar der gewählten Farbwelt.
- Eine linke Kante für alle Inhalte der Startseite. Symbole der Kategorien sitzen mit der sichtbaren Form auf der linken Kante (`edgeGlyph`, `GX`, `GXI`).
- Vor dem Zeigen jedes Entwurfs Raster und Abstände im Browser nachmessen.
- In der Oberfläche immer „Kategorien“, nie „Gänge“.
- Zahlen nie ohne Bezugsgröße: „23 Rezepte“, „20 von 23 Rezepten“, „Alle 6 Sammlungen“.
- Feste Maße in CSS-Variablen: Seitenrand `--m`, Spaltenabstand `--gg`, Abschnitte `--s1` bis `--s3`, Schrift nur 12, 14, 16, 20, 24, 32, 44, 64 px (`--t-card` bis `--t-xl`). Kein `clamp()` für Schrift oder Abstände. Keine gesperrten Versalien. Ausgenommen ist nur der Baustein mit dem StandBy-Dashboard.
- Icons (`glyph`) stehen für Kategorien, Fotos nur für Rezepte. Sammlungskarten zeigen Fotos ihrer Rezepte (`collCardHTML`). Keine großen, gesättigten Farbflächen auf der Startseite.
- Texte in der Oberfläche: keine Erklärungen, keine Beispiel-Platzhalter („z. B. …“), kein „Noch keine“ in Formularen, keine Punkte am Ende. Begriff ist „Schlagwörter“. Zurück-Knöpfe nennen das Ziel (`backLabel`).
- Filter in genau zwei Zeilen (`renderFilters`): oben (nur in der Ergebnisliste) Sortierung (ganz links, `sortSheet`: `filt.gang` nach Gängen in der Reihenfolge von `COURSES`, kombinierbar mit `filt.sort` Hinzugefügt am, Alphabetisch, Zubereitungsdauer; optional `filt.gap` Lücke zwischen den Gängen, Gruppen als `.grp`), Favoriten und Zeit (Knöpfe mit Auswahlfenster `timeSheet`/`sortSheet`), unten Schlagwörter und Personen.
- Erster Start: `tour` mit vier Tafeln (Begrüßung, Farbe und Schrift, Startseite, App auf dem Gerät ablegen und Rezepte von anderen importieren; in der abgelegten App nur der Import, `isInstalled`), einmal je Gerät (`pref.tour`, `TOUR_V`, nur wenn `seedIfNew` Beispielrezepte anlegt), überspringbar, kein Import aus der Begrüßung. Alle Erklärungen lassen sich in der Hilfe erneut öffnen (`HELP_INTRO`, `introAgain`); „App mit Erklärungen neu starten“ ganz unten in den Einstellungen lässt alle wieder von selbst erscheinen (`introReset`, Daten bleiben). Einmalige Erklärungen beim ersten Mal (`introOnce`, `INTRO_V`): Hinzufügen (`addIntro`), Rahmen beim ersten Foto (`frameIntro`), Rezeptdatei (`fileIntro`). Dort sind konkrete Erklärungen vom Autor gewollt. Neue Geräte bekommen nur `SEEDS`.
- Farbwelt und Schrift stehen einzeln in den Einstellungen oben rechts, ohne Untermenü und alles auf einem Bildschirm; nichts davon auf der Startseite. Die Darstellung (`LIST_VIEWS`, `pref.view`: Kacheln, Karten, Liste; Karten sind dieselben wie in den Sammlungen, `collItems`, hier alle gleich groß; die Liste bleibt in jeder Breite eine Liste) steht nicht in den Einstellungen, sondern in jeder Rezeptliste direkt über den Rezepten, mit demselben Umschalter wie in den Sammlungen (`viewSwitch`, `.vsw`).
- Einstellungen (`lookSheet`, ein Knopf oben rechts, kein weiterer Knopf in der Kopfzeile) enthalten „Alles exportieren“, Importieren, Name, (keine Sammlungen) Modus, Ecken, „Fotos“ (`pref.photos` on oder off, `phOn(r)`, Klasse `nophotos` am body; Fotos bleiben gespeichert, im Rezeptformular sichtbar) und „Foto im Kochmodus“ (`pref.kmPhoto`, Standard aus). Darstellung (`applyLook`): getrennt wählbar Modus (`pref.mode`: light, dark, auto), Farbwelt (`pref.pal`, `FARBEN`), Schrift (`pref.font`, `SCHRIFTEN`: Geist, Archivo Black, Fraunces, Nunito, Space Mono, Namen = echte Schriftnamen; frühere Kennungen redaktion, zeitung, raster wandelt `FONT_ALT` um), Ecken (`pref.corner`, `ECKEN`) und Symbole (`pref.symbols`). Kein Nachtmodus. Farbwelten: zwölf Paletten passend zu den Home-Assistant-Themes des Autors (Werte hell und dunkel in `FARBEN[].ha`), davon „Silber · Schwarz“ nur in Grautönen ohne reines Schwarz und Weiß und mit eigenem Grund (`mono`, `n2`; ersetzt auch „Schwarz · Weiß“), dazu „Mehrfarbig“ (Kennung atelier) mit den mehrfarbigen StandBy-Rezeptfarben; Kachelpaare je Kategorie (`CUR_PAIRS`, `buntPair`). Fotokacheln wie im StandBy-Dashboard (Bild, dunkler Verlauf, weiße Schrift). Alte `pref.style` werden in `migrateLook` übernommen. Wörter in Kacheln nie trennen (Titel wird kleiner). Kochansicht übernimmt das Farbpaar der Kategorie. Kacheln: hochkant gleich breit und unterschiedlich hoch, quer gleich hoch und unterschiedlich breit (`data-sz` nach Titellänge; ab 700 px Raster mit 8, ab 1100 px mit 12 Spalten, `tileRows` wählt je Reihe Breiten aus 2, 3 und 4 Spalten, damit keine Fuge unter einer der Reihe darüber liegt). Keine Portionen oder Mengen auf Kacheln. „Fertig“ in Fenstern immer als Hauptknopf (`btn primary fin`). Titel mit Zeilenhöhe mindestens 1,1 (Unterlängen). Keine fast leeren letzten Zeilen: Überschriften `text-wrap:balance`, Fließtext und Kochmodus `text-wrap:pretty`, Zahl und Einheit mit geschütztem Leerzeichen (`nbq`). Knopf „Hinzufügen“ bleibt schwebend unten mittig, nicht in die Kopfzeile versetzen.
- Unsplash: Suche für Rezeptfotos wie im StandBy-Dashboard, erreichbar im Rezeptformular (oben, auch beim Anlegen) und in der Rezeptansicht, nicht im Kochmodus (`photoDrawerHTML`, `unSearch`, `unPick`, `UN_KEY` = öffentlicher Access Key, kein Geheimnis). Die Suche beginnt immer mit dem Rezepttitel. Bilder per Hotlink, Fotograf und Unsplash nennen (`photoCredit`), Download melden. Bei Änderungen am Ablauf StandBy und Rezeptesammlung gleich halten.
- Kein Server und kein Worker; Links (z. B. Instagram) werden nicht abgerufen, nur als Quelle gespeichert.
- Navigation höchstens drei bis vier Zeilen; gleichartige Elemente (z. B. Filter-Chips) nie auf mehrere Zeilen verteilen, lieber eine seitlich scrollbare Zeile.

## Texte in der App (vom Autor festgelegt)
- Kurze, vollständige deutsche Sätze: Subjekt, Prädikat, Objekt. Sachlich, freundlich, kein Werbe- oder KI-Ton.
- Duzen ist erlaubt, aber sparsam. Zwei Sätze trennt ein Punkt, am Ende steht keiner. Keine Ausrufezeichen, kein „z. B.“.
- Nur erklären, was sich nicht selbst erklärt. Jede Aussage muss auf jedem Gerät und in jeder Jahreszeit stimmen, vorher am Code prüfen.
- Glossar: Hinzufügen = neues Rezept aus Foto oder Text oder selbst geschrieben. Teilen = einzelne oder ausgewählte Rezepte weitergeben. Alles exportieren = komplette Rezeptesammlung als Datei speichern. Importieren = geteilte Rezepte oder eine komplette Rezeptesammlung übernehmen. Markieren = Teile eines Rezepts auf dem Foto farbig umranden. Sammlung = Rezepte aus einem Buch oder zu einem Thema. Kategorie = Art des Gerichts. Schlagwort = freies Merkmal. Favorit = Rezept mit Stern. Zubereitungsschritte = Überschrift und Anzahl der Schritte (nicht „Zubereitung“; nur beim Auswählen auf dem Foto heißt die Art „Zubereitung“). Coverfoto = Foto des Rezepts. Screenshot.
- Nicht verwenden: Backup, Sicherung, „Teilen & sichern“, Gang, Rahmen, Bildschirmfoto.

## Wichtige Stellen in index.html
- Anzeige von Schritten: `displaySteps` (teilt lange Schritte per `splitStep` an Satzenden, erkennt Hinweisschritte per `STEP_HINT`); nur Rezeptansicht und Kochmodus, Druck und Export lesen weiter `parseStepsText`.
- Parser: `parseIng`, `renderIng`, `preClean` (Vorreinigung für Chat-Nachrichten und Captions), `parseRecipeText`, `parseStepsText`, `proseIngredients` (Fließtext), `decap` (Versalien), `NOISE`, `CHAT_RE`.
- Import: Beim Aktualisieren vorhandener Rezepte bleiben Foto und Vorlagenfotos erhalten, wenn die Datei keine enthält. Gleiche `id` mit anderem Titel und anderer Quelle ist ein eigenes Rezept und bekommt eine feste neue Kennung. `ldRecipeFromText` (schema.org-Rezept aus JSON-LD, Seitenquelltext oder Kurzbefehl, Anleitung `KURZBEFEHL.md`; nur vorhandene Angaben), `handleFiles` (Bilder → OCR, .html/.json → Import), `runOCR`, `pickRegions` (Rahmenarten: Auto, Titel, Zutaten, Zubereitung, Notizen, Fließtext), `orderJobs` (mehrere Bilder), `layoutText`, `fixLine`/`fixWord` (Korrektur). Das Wörterbuch ist deutsch: Bei englischen Rezepten (`isEn`, je Zeile bei zweisprachigen Seiten) bleibt es aus, `fixChars` (O,5 → 0,5, 135 mI → 135 ml) gilt für beide Sprachen und auch beim Einfügen. Bruchzeichen liest `fracLine` gesondert (`findFracs`), weil das Modell ⅓ ⅔ ⅛ nicht kennt. Englische Zeiten, Portionen und Überschriften: `metaLines`, `META_EN`, `SERV_EN`, `ING_HEAD_EN`, Fließtext `proseIngredientsEn`.
- Anzeige: `renderList`, `renderDetail`, `renderEditor`, `renderHelp`, `scaleStepText`, Kacheln `tileHTML`/`tileFit`.
- Baustein „Kacheln und Kochmodus“ (`kmOpen`, `kmPaint`, `kmFit`, CSS `.rtile`, `.km-*`) zwischen den Markierungen „BAUSTEIN … Ende BAUSTEIN“: gemeinsam mit dem StandBy-Dashboard, Änderungen in beiden Projekten gleich halten.
- Teilen/Druck: `exportHTML`, `exportLibraryHTML`, `printLayouts` (Hoch-/Querformat), `buildPDF`.
- Darstellung: `FARBEN`, `SCHRIFTEN`, `applyLook` (Standard: Orange · Creme, Nunito, Rund, Hell, Kacheln; ältere Geräte mit dem alten Standard werden einmalig umgestellt, eigene Wahlen bleiben).

## Standards (vereinbart, gelten für alle Änderungen; Kopie projektübergreifend in `STANDARDS.md`)
Herkunft: externe Empfehlungen (Every Layout, Utopia, Chrome for Developers, Material, WCAG, NN/g, Willison, Osmani, Fowler/Feathers, Anthropic), mit dem Autor abgeglichen. Vorrang haben immer die Regeln und Ziele des Autors.
1. Raster und Skala: Abstände in Vielfachen von 4 px; Schrift in festen Stufen mit ganzen Pixeln (keine stufenlose Skala); festes Raster 4/8/12 Spalten mit Umbruchpunkten 700/900/1100 px, nach Breite, nicht nach Gerät.
2. Innerhalb der Spalten passen sich Komponenten ihrem Platz an (`minmax()`, `clamp()`, Container Queries), kaum weitere Breiten-Media-Queries.
3. Gleiche Angaben haben eine Darstellung: Vorschau eines Rezepts (Liste, Startseite, Sammlung, Auswahl) künftig in drei Formen (Kachel, Karte, Zeile) mit Stern, Zeit und Kategorie überall an derselben Stelle. Alle Seiten und Ansichten (Raster, Strecke, Inhalt) bleiben. Umsetzung erst nach Entwurf und Freigabe.
4. Tippflächen mindestens 44 px, Abstand mindestens 8 px. Filter und Auswahlleiste zuerst nur messen und zeigen, nichts ändern.
5. Bedienbares zeigt sich in der Gestaltung. Auswählen durch langes Drücken bleibt ohne Knopf; beim Drücken verkleinert sich das Rezept leicht und ein Haken erscheint. Kein dauerhaftes Zusatzelement.
6. Layoutfehler an der Ursache im CSS beheben. `fitWords` (Titel verkleinern, Wörter nie trennen) bleibt, bis ein sicherer CSS-Weg das Gleiche leistet.
7. Erst das heutige Verhalten testen, dann in kleinen, umkehrbaren, erklärbaren Schritten ändern. Nur committen, was Zeile für Zeile erklärbar ist.
8. Erst erkunden und planen, dann bauen; jede Prüfung belegen (Test, Screenshot), begrenzt auf die betroffenen Seiten.
Der Wortlaut des Einführungsfensters (`collIntro`) stammt vom Autor und bleibt.
Ablauf: Schritt für Schritt, jeder Schritt mit Freigabe. Entwürfe als vollständige, gescrollte Seiten in Hoch- und Querformat und in mehreren Kombinationen aus Farbwelt, Schrift, Ecken und Ansicht, Stand von `main`, Änderungen getrennt gekennzeichnet. `main` bleibt unverändert, bis der Autor es ausdrücklich sagt.

## Zweite Version (Entwurf)
Auf `main` liegt unter `entwurf/` eine zweite Version zum Vergleich (https://lepettre.github.io/Rezeptesammlung/entwurf/), erzeugt aus `index.html` und `sw.js` mit `python3 werkzeug/entwurf.py ZIELORDNER`. Eigener Speicher (`rezeptkasten-entwurf`, localStorage mit `entwurf:`); beim ersten Start werden Rezepte und Einstellungen der jetzigen App einmal kopiert, deren Daten nur gelesen. Der Service Worker der jetzigen App fängt die Adresse beim ersten Aufruf ab, `heilen` in `entwurf/sw.js` legt deren Seite zurück.

## Veröffentlichen
Änderungen committen und auf `main` pushen; GitHub Pages veröffentlicht automatisch. Danach `VERSIONEN.md` um das Update ergänzen (Zwischen-Update z. B. 3.4, neue Hauptversion nur bei grundlegendem Wechsel).

## Offen (Pause seit 02.11.2026, nur nach Freigabe angehen)
- Korrigierte Rezeptdatei vom 11.10. einspielen? Entscheidung des Autors.
- Große Favoriten-Kachel ja/nein. Entscheidung des Autors.
- Portionsangaben für 9 Rezepte (Dinkelbrötchen, Sumach-Aubergine, Gurken-Feigen-Salat, Bärlauch-Maultaschen, drei Kimchis, Rösti, Lemon Cake Balls): nur Werte des Autors, nicht schätzen.
- Mengen im Kochmodus: hier nur Mengen aus dem Schritttext; das StandBy-Dashboard nennt zusätzlich Mengen aus der Zutatenliste. Für den gemeinsamen Baustein eine Regel festlegen.
- Vorschlag „Rezepte prüfen“ für bestehende Rezepte (auffällige Stellen mit Vorschlag, einzeln bestätigen) – erst Entwurf zeigen. Beim Import gibt es seit 3.7 eine Hinweisliste.
- Synchronisation mit dem Dashboard oder zwischen Geräten: zurückgestellt; Austausch nur per Export-Datei.
- Besserer Import (Kurzbefehl, Teilen aus anderen Apps, Zwischenablage, weitere Erkennung): vom Autor verworfen, nicht weiterverfolgen. Bereits vorhanden bleibt das Erkennen von schema.org-Rezeptdaten beim Einfügen (`ldRecipeFromText`) und `KURZBEFEHL.md`.
