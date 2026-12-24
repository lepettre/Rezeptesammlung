# Standards für Web-Apps und Projekte des Autors (gelten für alle Änderungen, projektübergreifend)
Herkunft: externe Empfehlungen (Every Layout, Utopia, Chrome for Developers, Material, WCAG, NN/g, Willison, Osmani, Fowler/Feathers, Anthropic), mit dem Autor abgeglichen. Vorrang haben immer die Regeln und Ziele des Autors.
1. Raster und Skala: Abstände in Vielfachen von 4 px; Schrift in festen Stufen mit ganzen Pixeln, fließend nur zwischen Stufen (keine stufenlose Skala); festes Raster 4/8/12 Spalten mit Umbruchpunkten 700/900/1100 px, nach Breite, nicht nach Gerät.
2. Innerhalb der Spalten passen sich Komponenten ihrem Platz an (`minmax()`, `clamp()`, Container Queries), kaum weitere Breiten-Media-Queries.
3. Gleiche Angaben haben eine Darstellung: Vorschau eines Rezepts (Liste, Startseite, Sammlung, Auswahl) künftig in drei Formen (Kachel, Karte, Zeile) mit Stern, Zeit und Kategorie überall an derselben Stelle. Alle Seiten und Ansichten (Raster, Strecke, Inhalt) bleiben. Umsetzung erst nach Entwurf und Freigabe.
4. Tippflächen mindestens 44 px, Abstand mindestens 8 px. Filter und Auswahlleiste zuerst nur messen und zeigen, nichts ändern.
5. Bedienbares zeigt sich in der Gestaltung. Auswählen durch langes Drücken bleibt ohne Knopf; beim Drücken verkleinert sich das Rezept leicht und ein Haken erscheint. Kein dauerhaftes Zusatzelement.
6. Layoutfehler an der Ursache im CSS beheben. `fitWords` (Titel verkleinern, Wörter nie trennen) bleibt, bis ein sicherer CSS-Weg das Gleiche leistet.
7. Erst das heutige Verhalten testen, dann in kleinen, umkehrbaren, erklärbaren Schritten ändern. Nur committen, was Zeile für Zeile erklärbar ist.
8. Erst erkunden und planen, dann bauen; jede Prüfung belegen (Test, Screenshot), begrenzt auf die betroffenen Seiten.
Ablauf: Schritt für Schritt, jeder Schritt mit Freigabe. Entwürfe als vollständige, gescrollte Seiten in Hoch- und Querformat und in mehreren Kombinationen aus Farbwelt, Schrift, Ecken und Ansicht, Stand von `main`, Änderungen getrennt gekennzeichnet. `main` bleibt unverändert, bis der Autor es ausdrücklich sagt.
Allgemein: Nichts erfinden und nichts streichen; Vorhandenes nur verbessern, in enger Absprache. Sprache Deutsch, sachlich, knapp, keine Ausrufezeichen. Eine App muss ohne Fotos vollständig gut aussehen und funktionieren.
Antworten: viel kürzer, immer und überall. Wenige Sätze, keine Tabellen und keine langen Aufzählungen, außer der Autor verlangt sie.
