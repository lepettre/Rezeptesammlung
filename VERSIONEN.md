# Rezeptesammlung – Versionsverlauf

Rückblickend zusammengestellt. Die Versionsnummer ist die des Service Workers (`sw.js`). Für v1–v17 liegen keine Einzelzuordnungen vor, sie sind als Generation zusammengefasst.

## Generation 1 – Grundgerüst (v1–v17, 3.–4. Oktober 2026)
- Web-App als eine Datei, offline nutzbar, Rezepte in der Datenbank des Browsers, kein Konto
- Zutaten-Erkennung: Brüche, Spannen, ca.-Angaben, Einheiten, Zwischenüberschriften
- Portionen umrechnen, Einheiten Original / Metrisch / US, Einheit per Antippen wechseln
- Editor mit Zeiten, Kategorien, Schlagwörtern, Quelle, Foto
- Import aus eingefügtem Text, erste Fotoerkennung (Tesseract)
- Teilen & sichern als HTML-Datei mit eingebetteten Schriften, Import mit Duplikat-Abfrage, „Das bin ich“
- Filter nach Kategorie, Schlagwort, Person, Zeit, Favoriten; „Bildschirm an“
- Erstes Design: Bauhaus

## Generation 2 – Design und neue Texterkennung (v20–v24)
- v20: sechs Stile wählbar, Kategoriesymbole als Formen oder Zeichnungen; Fotoerkennung auf PaddleOCR umgestellt, Wörterbuch-Korrektur, Ladehinweis vor dem ersten Download
- v21: Kategorie „Desserts & Süßes“
- v22: „Hinzufügen“ ohne Überschrift, „Datei importieren“, kontrastreiche Symbole, jede Kategorie mit eigener Form
- v23: Beispieltexte in den Eckdaten-Feldern
- v24: nur noch feste Kategorien, eigene werden zu Schlagwörtern

## Generation 3 – Bessere Erkennung (v25–v29)
- v25: stärkeres Modell (PP-OCRv6), Spalten über Textflüsse, Schräglage-Ausgleich, Rahmen mit Etikett außerhalb, Randschnipsel ignorieren
- v26: große Dateien für GitHub in Teile gesplittet
- v27: Rahmen ohne Nummern, Vorlage nach dem Import zoombar, „Portionen“ statt „Personen“, kompakter Rezeptkopf, mehrteilige Rezepte, Druck ohne Nebeneinander
- v28: jeder Satz ein Schritt, Zutatenlisten und Schrittfolgen getrennt erweiterbar, „Für den Teig:“ wird eigene Liste, Hinweis zur Fotoqualität
- v29: Ladebalken mit Phasen, Hinweis zur Dauer, Feldkorrekturen

## Generation 4 – Gestalt (v30–v32)
- v30–v31: neues App-Icon, zuletzt das Spiegelei
- v32: Stile heißen Signal, Kohle, Moos, Rosé, Kontrast, Bauhaus

## Generation 5 – Mehrere Bilder und Korrektur (v33–v37)
- v33: Reihenfolge mehrerer Bilder aus doppeltem Text, Dubletten entfernt, Zutaten vor Schritten, Titel nach Schriftgröße, überlappende und mehrfache Rahmen
- v34: Restzeit entfernt; Korrektur verbessert (Wortzerlegung, Zeichenpaare, Küchenwörter, unsichere Mengen rot, Lernen aus Korrekturen)
- v35: Sätze werden nicht mehr zerrissen, Nummern markieren Schritte, Wortschatz aus eigenen Rezepten
- v36: Übung mit 12 Fotos: Überschriften wie „Ihr braucht“, Störtext aus Screenshots, volle Auflösung beim Lesen
- v37: zwei Beispielrezepte für neue Nutzer

## Generation 6 – Bedienung und Druck (v38–v44)
- v38: Quelle mit zwei Feldern (Quelle, Autor:in), „Geteilt von“ optional
- v39: Drucklayouts für Hoch- und Querformat, Moos als Standard, Ziehen und Ablegen
- v40: Ablagefeld „hierher ziehen oder tippen“
- v41: Sichern-Dialog am Computer
- v42: ausgeschriebene Zahlen, „Saft einer Zitrone“ umrechenbar, Mengen in Schritten skaliert, plausible Zahlen (11/4, 21 Brühe), Schlagwort-Vorschläge, Titel im Rahmen, Druck aus der Seite
- v43: Schriften mit allen europäischen Buchstaben, keine zusätzliche TXT-Datei, Abgleich mit geprüften Rezepten
- v44: Rahmen „Notizen“, Versalien normalisiert, „Zutaten für Glasur“ als eigene Liste, PDF-Druck auf dem iPhone

## Generation 7 – Fließtext und Feinschliff (v45–v48, 18.–19. Oktober 2026)
- v45: Rezepte ohne Zutatenliste (etwa aus Nachrichten) werden erkannt, Rahmen „Fließtext“, neue Rahmenauswahl, keine Ausrufezeichen
- v46: Hilfeseite „So funktioniert die App“
- v47: Eier und US-Mengen sinnvoll gerundet, Suche tolerant gegenüber Umlauten und Tippfehlern, Begrüßungen werden ignoriert
- v48: ein Importweg für Foto, Screenshot, Datei und Text direkt im neuen Rezept, Auswahlmenü entfällt; Hinweise und Beschriftungen gekürzt, Hilfeseite gestrafft
- v49: Import von Sicherungen wieder unter „Teilen & sichern“ erreichbar, auch bei leerer Sammlung
- v50 (3.3): Hilfe überarbeitet (Sichern und Wiederherstellen zusammengefasst, Installation unter Android), „Das bin ich“ ersetzt durch „Als meine eigenen Rezepte übernehmen“, neue Seite „Version und Rechtliches“ mit Kurzverlauf in 0.5-Schritten, Kontakt, Datenschutz und Lizenzen
- v51: Kontaktangaben ergänzt
- v52: Knopf „Als eigenes Rezept übernehmen“
- v53: Lizenz MIT-0 und fehlende Lizenztexte der Fremdbestandteile ergänzt, Lizenzabschnitt in der App, Knopf „Importieren“ in der Liste
- v54 (3.4): Ansicht „Kacheln“ (Schalter Liste/Kacheln, Standard bleibt die Liste; Kachelfarbe aus der Kategorie im gewählten Stil, Titel ohne Silbentrennung, fehlende Angaben entfallen). Kochmodus über „Kochen“ in der Rezeptansicht: ein Schritt pro Bildschirm, Wischen oder Pfeile, Fortschrittsleiste, Bildschirm bleibt an, Nachtmodus rot auf Schwarz, Zutatenliste mit Abhaken. Mengen nur umgerechnet, wo sie im Schritt selbst stehen. Baustein gemeinsam mit dem StandBy-Dashboard.
- v55 (3.5): Navigation auf drei Zeilen: Kopfzeile mit Symbolknöpfen (Teilen, sichern und importieren · Darstellung · Name), Suche, eine seitlich scrollbare Filterzeile (Favoriten, Kategorien, Zeit, Schlagwörter, Personen). Ansicht Liste/Kacheln, Sortierung und Bezug des Zeitfilters jetzt unter Darstellung. Kacheln in Spalten unterschiedlicher Höhe nach Textlänge, auf breiten Bildschirmen mehr Spalten.
- v56 (3.6): Kacheln einheitlich quadratisch (wie im StandBy-Dashboard), Eckenradius passend zum Stil wie bei den Knöpfen; Rezepte mit Foto zeigen das Bild in der ganzen Kachel, Text auf einem Unschärfe-Feld; Titel passen sich nach dem Laden der Schrift an und werden nicht mehr abgeschnitten. Darstellung kompakter: Stile als Farbfelder, Ansicht, Sortierung und Zeitfilter je eine Zeile, Symbolart nur in der Listenansicht. Vorgabe für den Zeitfilter wirkt wieder. Einblendfenster mit gleichem Radius an allen Ecken.
- v57: Stil-Kreise unter Darstellung nicht mehr angeschnitten; Knopf „Hinzufügen“ mit Rand in Papierfarbe, damit er sich von gleichfarbigen Kacheln abhebt.
- v58: Knopf „Hinzufügen“ ohne Rand, stattdessen mit Schatten abgehoben und leicht nach rechts versetzt (nicht mehr bündig mit den Kacheln); auf großen Bildschirmen am Inhalt statt in der Bildschirmecke.
- v59: Knopf „Hinzufügen“ mittig unten, unabhängig von Kachel- und Bildschirmkanten.
- v60 (3.7): Filter in zwei seitlich scrollbaren Zeilen (oben Favoriten und Kategorien, unten Zeit, die häufigsten Schlagwörter mit „Alle“, Personen), Trefferzahl mit „Filter löschen“, Scrollposition bleibt beim Antippen. Import aus Text: WhatsApp-Zeitstempel und Namen, Emojis, Hashtags, Links und Aufrufe („Folgt mir“, „Link in Bio“, „save for later“) werden vor dem Erkennen entfernt; Links werden als Quelle eingetragen; Zutatenlisten im Satz („Zutaten: a, b, c. Dann …“, „Du brauchst …“) werden getrennt; Titel aus „Name: …“ oder „für den …“; mehr Mengenwörter (Kilo, Würfel, Schuss, „ne Tasse“, „halber Liter“, „bisschen“), auch klein getippte Nachrichten; Portionen aus „Zutaten (2 Portionen)“. Nach dem Erkennen nennt eine Liste die unsicheren Stellen. Rezeptansicht: Zeile mit Einheiten und „Kochen“ nicht mehr abgeschnitten, „Grad“ statt „°C“ in der Anzeige, Zwischenüberschrift ohne Kennzeichen wird erkannt. Kacheln: Titel in festen Größenstufen, Kategorie einzeilig. Gespeicherte Texte bleiben unverändert.
- v61 (3.8): Sortierung und Zeitfilter aus „Darstellung“ in die obere Filterzeile verlegt, je ein Knopf mit Auswahlfenster (Zeit mit Bezug Zubereitung/Gesamt). Zweite Zeile nur noch Schlagwörter und Personen. Nachtmodus (Rot auf Schwarz) als Modus über jedem Stil unter „Darstellung“, gilt für die ganze App samt Kochansicht; der eigene Knopf in der Kochansicht entfällt. Kochansicht in den Farbkombinationen des StandBy-Dashboards (je Rezept fest), blättern auch mit der Maus (ziehen, Klick in linke oder rechte Hälfte, Scrollrad) und der Tastatur (Pfeile, Leertaste, Esc). Rezepte mit mehreren Zutatenlisten zeigen diese nebeneinander, wenn der Platz reicht. Neues Symbol (zwei Pfeile) für „Teilen, sichern und importieren“.
- v62 (3.9): Nachtmodus-Feinschliff und erster Versuch mit zwölf einfarbigen Stilen (in v63 ersetzt).
- v63 (3.10): Vier bunte Stile (Pop, Sorbet, Neon, Marine) in eigener Reihe unter Darstellung, jeder mit eigener Schrift, Form und Kachelfarben nach Kategorie (Pop folgt den Rezeptfarben des StandBy-Dashboards, Kategorie legt das Farbpaar fest). Kochansicht übernimmt die Farbe der Kategorie. Kacheln wieder unterschiedlich groß: hochkant gleich breit und unterschiedlich hoch, quer gleich hoch und unterschiedlich breit, nach Länge des Titels. Die zwölf einfarbigen Stile aus 3.9 entfallen. Nachtmodus gilt weiter über jedem Stil.
- v64 (3.11): Die vier bunten Stile Pop, Sorbet, Neon und Marine ersetzt durch Zitrone, Bonbon, Wald und Meer. Grundlage sind die dreifarbigen Kombinationen des StandBy-Dashboards (Gelb · Schwarz, Rosa · Blau, Limette · Tanne, Mint · Marine). Aus den drei Farben entstehen drei Kachelpaare, die Kategorie legt das Paar fest, jede Kategorie behält ihr Paar. Eigene Schrift und Form je Stil. Wörter in Kacheln werden nie getrennt, der Titel wird stattdessen kleiner. Die sechs älteren Stile bleiben unverändert.
- v65 (4.0): Darstellung neu aufgebaut. Statt zehn fester Stile wählbar: Modus (Hell, Dunkel, Automatisch, folgt dem Gerät), Farbwelt (Atelier, Zitrone, Orchidee, Tannengrün, Lagune, Moos, Karmin; nach den Kombinationen des StandBy-Dashboards, Atelier mit den mehrfarbigen Rezeptfarben je Kategorie), Schrift (Klar, Plakat, Redaktion, Manuskript, Raster), Ecken (Eckig, Weich, Rund) und Symbole. Frühere Stile werden beim Start in diese Auswahl übernommen. Der Nachtmodus entfällt. Kochansicht und Kacheln folgen Farbwelt und Modus. Kopf der Rezeptansicht: kein leeres Symbolfeld ohne Foto, eine Kennzeile (Kategorie, Gesamtzeit, Portionen, Schwierigkeit), Einzelzeiten klein darunter, Schlagwörter und Herkunft in einer grauen Zeile, Portionen und Kochen in einer Reihe, Einheiten und Bildschirm an darunter.
- v66 (4.1): Knopf „Kochmodus“ statt „Kochen“. Im Kochmodus heißt der Knopf bei geöffneter Zutatenliste „Liste schließen“ und ist in Kontrastfarbe gefüllt, „Fertig“ mit kräftigem Rand. „Fertig“ in den Fenstern als gefüllter Hauptknopf. Schlagwörter: „Alle 30 Schlagwörter“ statt „Alle 30“. Zeilenhöhe von Titeln erhöht, damit p, g und andere Unterlängen in Kopfzeile, Rezeptnamen und Kacheln nicht abgeschnitten werden. Portionen und Mengenangaben nicht mehr auf den Kacheln. Auswahlring der Farbwelten in Schriftfarbe.
- v67 (4.2): Farbwelten neu: zwölf Paletten, abgestimmt auf die Home-Assistant-Themes des Autors (Gelb · Silber, Rosa · Blau, Limette · Tanne, Orange · Creme, Mint · Marine, Rot · Rosé, Lila · Gelb, Pfirsich · Bordeaux, Blau · Eis, Grün · Pink, Silber · Schwarz, Marine · Creme), jeweils mit den Werten für hell und dunkel; dazu Atelier. Kacheln immer kräftig in den Farben der dunklen Fassung, Seite und Bedienelemente in den Werten des gewählten Modus. Fotokacheln wie im StandBy-Dashboard: Bild füllt die Kachel, dunkler Verlauf von unten, weiße Schrift, kein Unschärfe-Kasten. Unsplash-Suche für Rezeptfotos wie im StandBy-Dashboard (Kochmodus: Kamera-Knopf; Rezeptansicht: Knopf „Foto“): Foto wählen, aus der Zwischenablage, Bildadresse, Suche mit Ergebnisraster. Unsplash-Bilder werden direkt von Unsplash geladen, Fotograf und Unsplash stehen in der Rezeptansicht und im Kochmodus, der Download wird gemeldet. Kochmodus zeigt das Foto als Hintergrund. Frühere Farbwelten werden auf die neuen abgebildet.
- v68 (4.3): Foto-Auswahl (Foto wählen, Zwischenablage, Bildadresse, Unsplash) aus dem Kochmodus entfernt und oben im Rezeptformular angeboten, beim Bearbeiten und beim Anlegen neuer Rezepte; der Nachweis bleibt im Kochmodus sichtbar, wenn ein Unsplash-Foto gesetzt ist. Drei Schriften aus dem StandBy-Dashboard ergänzt: Gerundet (Systemschrift, nur auf Apple-Geräten rund), Zeitung (Systemserife), Maschine (Space Mono). Scrollbalken in Fenstern schmal und mit Abstand zu den runden Ecken.
- v69 (4.4): Schrift „Gerundet“ jetzt Nunito (eingebettet, Latin und Latin Extended, 700 und 800) statt Systemschrift, damit sie auf allen Geräten gleich aussieht und zur Kartensammlung passt. Kachelfarben der Farbwelten nach den Paletten der Kartensammlung: Akzent mit Schrift darauf, umgekehrt, und Zweitfarbe. Lizenztext in lizenzen/nunito-OFL.txt.
- v70 (4.5): Schriften heißen wie sie wirklich heißen (Geist, Archivo Black, DM Serif Display, Fraunces, Nunito, Serif (System), Space Mono, Space Grotesk), die Farbwelt mit den mehrfarbigen Rezeptfarben heißt „Mehrfarbig“. Foto-Knopf in der Rezeptansicht oben neben dem Stift. Die Unsplash-Suche beginnt immer mit dem Titel des Rezepts, nicht mit dem letzten Suchbegriff.
- v71: Datenmodell für Sammlungen (Kapitel, Vortext, optionales Buch, Zugehörigkeit je Rezept) in Export, Import und Sicherung, schema.org-Daten in jeder Exportdatei, `FORMAT.md`; Oberfläche vorbereitet, noch nicht sichtbar. Name und Anschrift aus „Version und Rechtliches“ entfernt.
- v72: Neue Standards Orange · Creme, Nunito, Rund und Kacheln (einmalige Umstellung nur für Geräte mit dem alten Standard, eigene Wahlen bleiben). Ein Knopf „Einstellungen“ oben rechts mit Name und Darstellung. Foto-Hintergrund im Kochmodus nur noch auf Wunsch (Einstellung „Foto im Kochmodus“).
- v73: Sammlungsseite im Magazinstil mit drei Ansichten (Raster, Strecke, Inhalt), festes Raster, Farben, Schriften, Ecken und Formen aus den Einstellungen; weiter nur mit `?sammlung=1`.
- v74 (4.6): Sammlungen sichtbar für alle (Ordner-Knopf oben rechts), Hilfeabschnitt „Sammlungen“, Versionsverlauf ergänzt.
- v75 (4.7): Fehler behoben (Ordner-Knopf öffnete nichts, Sammlungsübersicht fehlte). Sammlungen auf der Startseite (Hinweis, breite Karte bei einer Sammlung, Kartenreihe bei mehreren), Einführung beim ersten Aufruf, Sammlungsübersicht mit Karten, Drucken mit Titelseite und Inhalt und je Rezept eine neue Seite (Browser, Exportdatei, PDF für das iPhone), Importdialog nennt enthaltene Sammlungen.
- v76: Texte überarbeitet: Rechtschreibung, keine Wortdoppelungen, „Mit Sammlungen teilen“ statt „mitgeben“, Importdialog spricht von Rezepten statt Sammlung.
- v77 (4.8): Auswahlmodus in der Rezeptliste (mehrere Rezepte gesammelt einer Sammlung zuordnen, auch neue Sammlung), im Rezeptformular „Neue Sammlung“, Ordner-Knopf entfernt, Teilen & sichern und Importieren oben in den Einstellungen, Zurück-Knopf der Sammlungsübersicht heißt „Start“.
- v78: Fehler behoben: Seite „Version und Rechtliches“ öffnete nicht (Komma im Versionsverlauf fehlte, seit 4.6). Zahlenmarken in Sammlungen bleiben in jedem Look sichtbar (bei zu geringem Abstand zum Hintergrund neutrale Farbe).
- v79 (4.9): Zurück führt genau an die vorige Stelle (Browserverlauf mit Scrollposition), Suche und Filter haften beim Scrollen, kleine Vorschaubilder für Liste, Kacheln und Raster (längste Seite 720 px, nur lokal), Auswahl durch langes Drücken mit Löschen statt Knopf, größere Tippflächen, Erste Karte der Sammlungsreihe nicht mehr am Rand angeschnitten, gemeinsame Containerbreite, drei Umbruchpunkte, ganze Schriftgrößen, tote Funktionen und ungenutzte Stile entfernt.
- v80: Korrekturen nach Test auf dem iPhone: Titel in Sammlungskarten und im Raster werden nie angeschnitten oder überlappen (Schrift passt sich an), Knopf „Neue Sammlung“ bricht nicht mehr um, Auswahlleiste passt auf schmale Bildschirme (Zähler als Kreis), keine automatische Silbentrennung in Rezeptzeilen.
- v81: „Neue Sammlung“ steht nur noch am Ende der Sammlungsübersicht, nicht mehr schwebend.
- v82: Querformat am Handy nutzbar (Kopfzeile und Sammlungstitel passen sich der Höhe an, Suche und Filter haften bei niedriger Höhe nicht), Wörter in Sammlungskarten werden nie mitten im Wort umgebrochen.
- v83: Fehler aus v82 behoben: Suchsymbol saß im Querformat am Handy links oben statt im Suchfeld.
- v84 (4.9): Abstände auf ein 4-Pixel-Raster, Schriftgrößen in ganzen Pixeln. Vorschau einheitlicher: Favorit als Stern auf dem Bild, Zeit auch in der Inhaltsansicht, Auswahlliste mit Vorschaubild. Kategorie-Zeichen in Listen und Sammlungen entfernt (doppelten sich mit dem Platzhalter), Zahlenmarken in Sammlungen einheitlich in der Akzentfarbe des Stils. Kennzeile der Sammlungskarten steht fest oben, unabhängig von der Titellänge. Portionen und Kochmodus immer in einer Zeile, lange Einheiten laufen durch, Einheit höchstens 16 Zeichen. Langes Drücken in der Liste gibt Rückmeldung (Rezept verkleinert sich, Haken).
- v85 (4.9): Ansichten der Sammlung heißen Karten, Groß und Liste (statt Raster, Strecke, Inhalt). Suchfeld mit kleinem x zum Löschen am rechten Rand.
- v86 (4.9): Rezepte in Sammlungen stehen je Kapitel nach Gängen (Vorspeisen, Salate, Suppen, Hauptgerichte, Beilagen, Backen, Desserts, Getränke, dann Pickles und Grundrezepte, ohne Kategorie zuletzt), innerhalb eines Gangs in Importreihenfolge. Beim Bearbeiten der Sammlung lässt sich die Reihenfolge per Ziehen ändern oder auf „Nach Gängen“ zurücksetzen; Nummern folgen der Anzeige.
- v87 (4.9): Import erkennt schema.org-Rezeptdaten (JSON-LD, Seitenquelltext, Kurzbefehl „Rezept kopieren“, Anleitung in KURZBEFEHL.md). Fehler behoben: Kartenreihe schien neben der haftenden Suchleiste durch, Kochmodus passte sich beim Drehen des Geräts nicht an, Zahl und Einheit („1 l“) werden nicht mehr getrennt.
- v88 (4.9): Schriften auf fünf reduziert (Geist, Archivo Black, Fraunces, Nunito, Space Mono); DM Serif Display, Serif (System) und Space Grotesk entfallen, gewählte Schriften wechseln auf Fraunces bzw. Geist. Keine fast leeren letzten Zeilen mehr (Überschriften ausgeglichen, Fließtext und Kochmodus ohne Restwörter), Rezepttitel werden nicht mehr automatisch getrennt, lange Titel in Sammlungskopf und Rezeptansicht passen sich der Breite an.
- v89 (4.9): Startseite: Knopf „Sortierung“ steht ganz links vor Favoriten (vorher „Neueste“ oder „Schnellste“). Im Fenster lässt sich „Nach Gängen“ (Reihenfolge der Kategorien wie in Sammlungen) einschalten und mit „Hinzugefügt am“, „Alphabetisch“ oder „Zubereitungsdauer“ kombinieren; die Einstellung bleibt gespeichert.
- v90 (4.9): Fotos lassen sich in den Einstellungen ausblenden (Listen, Kacheln, Sammlungen, Rezeptansicht; Fotos bleiben gespeichert, im Rezeptformular weiter sichtbar). In der Sortierung nach Gängen optional eine Lücke zwischen den Gängen („Lücke zwischen Gängen“, Standard aus).
- v91 (4.9): Sammlung: vor den Ansichten steht „Darstellung:“; ohne Vortext ist die Lücke zwischen Ansichten und Trennlinie in der Kartenansicht kleiner.
- v92 (4.9): Offline: Die App startet sofort aus dem Speicher, auch im Flugmodus oder bei schlechtem Netz, und erneuert sich bei vorhandener Verbindung still im Hintergrund (neue Version beim nächsten Öffnen, ohne Hinweis). Installation umgeht den Browser-Zwischenspeicher, damit keine veraltete Kopie bleibt. Unsplash-Fotos werden nach dem ersten Anzeigen für die Nutzung ohne Netz gemerkt (höchstens 300).
- v93 (4.9): Fehler behoben: Mit „Lücke zwischen Gängen“ standen die Gänge auf breiten Bildschirmen als schmale Spalten nebeneinander, mit leeren Spalten dazwischen. Jetzt stehen sie untereinander in voller Breite.
- v94 (4.9): Startseite als Übersicht: Suche, Sammlungen, „Jetzt: Jahreszeit“ (Rezepte mit dem passenden Schlagwort Winter, Frühling, Sommer oder Herbst, täglich wechselnde Auswahl, nur ab drei Rezepten) und Gänge als Karten. Die Liste mit allen Rezepten steht hinter „Alle Rezepte“, einem Gang oder der Jahreszeit und erscheint sofort beim Suchen; „Start“ führt zurück. Die Gang-Chips in der Filterzeile entfallen, ein gewählter Gang steht dort als Chip mit ✕.
- v95 (4.9, Entwurf): Lange Schritte (über 420 Zeichen oder mindestens 5 Sätze) werden in Rezeptansicht und Kochmodus beim Anzeigen an Satzenden in gleichmäßige Teile geteilt; reine Hinweise („Alternativ kann man …“, „Wer es schärfer mag, kann …“) erscheinen als ungezählter Hinweis zwischen den Schritten, im Kochmodus klein unter dem Schritt. Gespeicherte Texte, Druck, PDF und Export bleiben unverändert.
- v96 (5.0): Gang, Jahreszeit und Favoriten sind eigene Seiten statt abwählbarer Filter, Titel, Anzahl und Suche passen immer zur Liste. Startseite ruhiger: Sammlungen zeigen Rezept-Vorschauen, Gänge haben Icons statt Fotos, Jahreszeit mit gezeichnetem Motiv (bis 26. Dezember Weihnachten). Suche zeigt Titeltreffer zuerst. Suche und Filter bleiben beim Zurückgehen bei ihrer Seite. Zurück-Knopf nennt das Ziel. Fehler behoben: Rezepte mit gleicher Kennung aus verschiedenen Büchern gingen beim Import verloren, leere Startseite ohne Rezepte, „geteilt“ bei eigenen Rezepten, falsche Größenangabe beim Teilen, Unterlängen im Sammlungstitel. Sammlungen nicht mehr in den Einstellungen, Erklärtexte und Beispiel-Platzhalter entfernt.
- v97 (5.0): Jahreszeitenkarte heißt nach den vier Jahreszeiten, mit eigenen Farben und Zeichnungen. Kategorien kompakt in Zeilen. Zahlen immer mit Bezugsgröße. Ein Seitenrand, ein Spaltenabstand und acht feste Schriftgrößen statt stufenloser Werte. Kacheltitel in festen Größen.
- v98 (5.0): Jahreszeiten-Zeichnungen aus denselben Grundformen wie die Kategorien-Symbole. Die Karte öffnet die Suche mit dem Schlagwort statt einer eigenen Seite.
- v99 (5.0): Neutrale, kühle Flächen in allen Farbwelten statt Pastell, Akzentfarbe nur noch für Bedienbares, Symbole in Schriftfarbe. Jahreszeiten dunkel und wenig gesättigt mit feinen Linienzeichnungen.
- v100 (5.0): Jahreszeiten mit eigenen Zeichen als volle Flächen und kräftigen Farbpaaren aus den Farbwelten, gleicher Innenabstand auf allen Seiten, aufeinander abgestimmte Radien, Symbole der Kategorien bündig an der linken Kante.
- v101 (5.0): Jahreszeit im Farbpaar der gewählten Farbwelt, Fläche über die ganze Breite, eine gemeinsame linke Kante.
- v102 (5.0): Hintergründe und Symbolfarben der Farbwelten wieder da, Einstellungen auf einem Bildschirm, beim ersten Start drei Tafeln (Stil, Startseite, Importieren).
- v103 (5.0): Farbwelt, Schrift und Ansicht direkt auf der Startseite, Stil-Tafel mit echten Rezeptkacheln, zweite Version unter `entwurf/`.
- v104 (5.0): Startseite in einem Raster, Kopf in der Farbe der Farbwelt, ruhigere Hintergründe, Rezepte der Jahreszeit als Kacheln.
- v105 (5.0): Startseite wieder im bisherigen Aufbau, Sammlungen und Kategorien mit Zeichen statt Fotos, je Seite ein Farbpaar, schlankere Kopfzeile auf Kategorieseiten, „Rezepte“ führt zur Startseite.
- v106 (5.0): Sammlungen wieder mit Foto-Vorschau, Kategorien wieder als kompakte Zeilen.
- v107 (5.0): Sammlungskarten wieder wie bis v95 mit großem Foto.
- v108 (5.0): Hintergründe neutral hell oder dunkel, Farbe nur in Kacheln, Akzenten, Knöpfen und Kochansicht.
- v109 (5.0): Begrüßung mit vier Tafeln, Erklärungen beim ersten Hinzufügen, ersten Foto und ersten Dateiimport, Fenster heben sich stärker ab, Jahreszeit ohne Kasten, „Mehrfarbig“ wieder bunt, neue Farbwelt „Schwarz · Weiß“.
- v110 (5.0): Farbwelt, Schrift und Ansicht wieder in den Einstellungen, ohne Untermenü.
- v111 (5.0): Texte der Begrüßung und Erklärungen neu, einheitliche Begriffe (Teilen, Importieren, Alles exportieren, Markieren), Begrüßung in der Hilfe erneut aufrufbar.
- v112 (5.0): Überschriften und Texte der Erklärfenster überarbeitet.
- v113 (5.0): Erklärungen zum Auswählen von Text und zum Nachtragen ergänzt, „Zubereitungsschritte“ und „Coverfoto“ als Begriffe, Begrüßung mit drei Tafeln.
- v114 (5.0): Begrüßung erklärt, wie die App auf dem Gerät abgelegt wird und wie Rezepte und Sammlungen von anderen importiert werden.
- v115 (5.0): Alle Erklärungen lassen sich unter „So funktioniert die App“ erneut öffnen.
- v116 (5.0): „App mit Erklärungen neu starten“ in den Einstellungen.
- v117 (5.0): „Silber · Schwarz“ und „Schwarz · Weiß“ zu einer ruhigen Farbwelt in Grautönen vereint, Vorschau und Hinweis in der Begrüßung, Texte angepasst.
- v118 (5.0): Umschalter für Kacheln und Liste direkt über den Rezepten, gleich platziert wie in den Sammlungen, nicht mehr in den Einstellungen.
- v119 (5.0): Karten auch in den Rezeptlisten, Liste auch quer und am Computer als Zeilen, Kategorie in der Sammlungsliste nur noch einmal.
- v120 (5.0): Kacheln quer mit versetzten Fugen, Importieren nur noch einmal in den Einstellungen, die dabei offen bleiben, Hinweis zu Links in der Erklärung zum Importieren.
- v121 (5.0): Kacheln quer 40 px höher, Hinweis zu Links umformuliert.
- v122 (5.0): Beim Importieren behalten vorhandene Rezepte ihre Fotos, wenn die Datei keine enthält.
- v123 (5.0): Englische Rezepte werden nicht mehr mit dem deutschen Wörterbuch korrigiert, Zeiten, Portionen und Überschriften auf Englisch erkannt; Bruchzeichen (⅓ ⅔ ¼ ¾ ⅛) auf Fotos sicherer gelesen; O,5 und 135 mI berichtigt.
- v124 (5.0): Beim Scrollen scheint auf dem iPhone kein Inhalt mehr hinter der Uhr durch.
- v125 (5.0): Der Kochmodus teilt lange Schritte an Satzenden in kürzere, der gespeicherte Text bleibt unverändert.
- v126 (5.0): Rezepte lassen sich als verschlüsseltes Paket mit Passwort weitergeben.
