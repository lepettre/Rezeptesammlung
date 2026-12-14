# Rezept von einer Webseite übernehmen

Der Kurzbefehl liest die Rezeptdaten der geöffneten Seite im Safari und legt sie in die Zwischenablage. Die App erkennt sie beim Einfügen. Der Kurzbefehl ruft keine Adresse selbst ab, die Seite ist bereits in Safari geladen, auch hinter Anmeldung oder Cookie-Abfrage.

## Kurzbefehl einrichten (einmalig, iPhone)
1. Kurzbefehle öffnen, oben rechts + antippen, Name „Rezept kopieren“.
2. Unten auf das Info-Symbol (i), „Im Share Sheet anzeigen“ einschalten, als akzeptierten Typ nur „Safari-Webseiten“ wählen.
3. Aktion „JavaScript auf Webseite ausführen“ hinzufügen. Eingabe: „Kurzbefehl-Eingabe“. Den Text im Feld ersetzen durch:

```js
const L=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.textContent.trim()).filter(t=>/Recipe/.test(t));
const q='<!--quelle:'+location.href+'-->';
completion((L.length?L.map(t=>'<!--ld-->'+t).join(''):document.body.innerText.slice(0,30000))+q);
```

4. Aktion „In Zwischenablage kopieren“ hinzufügen (Eingabe: Ergebnis des JavaScripts).
5. Optional „Mitteilung anzeigen“ mit dem Text „Rezept kopiert“.

Die Bezeichnungen der Aktionen können je nach iOS-Version leicht abweichen. Eine fertige Datei lässt sich hier nicht anbieten: Kurzbefehl-Dateien müssen von Apple-Geräten signiert werden, unsignierte importiert das iPhone nicht.

## Grenze unter iOS
Ein Kurzbefehl kann eine als Home-Bildschirm-App installierte Webseite nicht öffnen oder ihr Daten übergeben: Links öffnen immer Safari, und Safari hat einen eigenen, getrennten Speicher. Deshalb endet der Weg bewusst in der Zwischenablage. Die App selbst öffnet man wie sonst über das Symbol.

## Benutzen
1. Rezeptseite in Safari öffnen, Teilen, „Rezept kopieren“.
2. In der App „Hinzufügen“, in das Textfeld einfügen, „Übernehmen“. Titel, Zutaten, Schritte, Portionen, Zeiten, Schlagwörter und Quelle werden übernommen, soweit die Seite sie liefert. Nichts wird ergänzt. Bitte vor dem Speichern prüfen.
3. Enthält die Seite keine Rezeptdaten, kommt der sichtbare Seitentext in die Zwischenablage, den der normale Textimport verarbeitet. Fotos werden nicht übernommen.

## Ohne iPhone
Dasselbe Skript funktioniert als Lesezeichen am Computer oder in Android-Browsern, wenn die letzte Zeile ersetzt wird durch `navigator.clipboard.writeText((L.length?L.map(t=>'<!--ld-->'+t).join(''):document.body.innerText.slice(0,30000))+q)`, vorangestellt `javascript:(()=>{` und angehängt `})()`.
