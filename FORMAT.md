# Dateiformat der Rezeptesammlung

Dieses Dokument beschreibt, wie die App Rezepte und Sammlungen in Dateien ablegt. Ziel ist, dass die Daten auch ohne die App lesbar bleiben und andere Programme sie verwenden können. Das Format steht, wie der eigene Code, unter freier Nutzung (siehe `LICENSE`).

## Dateiarten

Alle Exporte sind HTML-Dateien, die sich in jedem Browser lesen und drucken lassen. Sie enthalten zwei maschinenlesbare Blöcke:

1. `<script type="application/json" id="rezeptkasten-data">` – das vollständige, verlustfreie Format dieser App.
2. `<script type="application/ld+json">` – dieselben Rezepte als [schema.org](https://schema.org/Recipe)-Daten für andere Programme. Verlustbehaftet: Zutatengruppen und Fotos fehlen, Kapitel einer Sammlung sind nicht enthalten.

Die Sicherung (`rezeptkasten-backup-*.json`) ist reines JSON mit demselben Inhalt wie Block 1.

## Block 1: `rezeptkasten-data`

```json
{
  "format": "rezeptkasten",
  "version": 2,
  "kind": "library",
  "from": "Name der absendenden Person",
  "exported": "2026-12-11T10:00:00.000Z",
  "recipes": [ { "id": "r…", "title": "…" } ],
  "collections": [ { "id": "c…", "title": "…" } ]
}
```

- `kind`: `recipe` (Feld `recipe`), `library` oder `backup` (Feld `recipes`).
- `version` bleibt 2. Neue Felder werden nur ergänzt. Wer das Format liest, muss unbekannte Felder ignorieren und beim Weiterschreiben erhalten.

### Rezept

Pflicht sind `id` (stabil, eindeutig) und `title`. Alle anderen Felder sind optional.

| Feld | Inhalt |
| --- | --- |
| `ingGroups`, `stepGroups` | Listen aus `{ "t": Überschrift, "text": Zeilen }`. Zutaten eine pro Zeile, Schritte durch Leerzeilen getrennt. |
| `ingredientsText`, `stepsText` | dieselben Inhalte flach, nur zur Abwärtskompatibilität |
| `servings`, `servingsUnit` | Menge und Einheit, z. B. 4 und „Portionen“ |
| `prep`, `cook`, `rest` | Minuten |
| `difficulty`, `shelfLife`, `intro`, `notes` | Text |
| `courses`, `tags` | Listen aus Text |
| `source` | `{ name, author, page, url }`, Herkunft des Rezepts |
| `by`, `via` | wer das Rezept besitzt, wer es geteilt hat |
| `photo` | Bild als Data-URL |
| `fav`, `createdAt`, `updatedAt` | Markierung, Zeitstempel in Millisekunden |
| `memberships` | Zugehörigkeit zu Sammlungen, siehe unten |

### Sammlung (`collections`)

Eine Sammlung gruppiert Rezepte unter einem Titel. Sie kann zu einem Buch gehören, muss es aber nicht.

| Feld | Inhalt |
| --- | --- |
| `id`, `title` | Pflicht. Die `id` bleibt beim Teilen erhalten, so lassen sich Sammlungen beim Import zusammenführen. |
| `author` | „Zusammengestellt von“ |
| `intro` | gemeinsamer Vortext |
| `book` | optional: `{ title, author }`, weitere Angaben wie `isbn` sind erlaubt und werden erhalten |
| `chapters` | optional: Liste aus `{ id, title, text }`, `text` ist die Erklärung zum Kapitel |
| `via`, `createdAt`, `updatedAt` | wie beim Rezept |

Ein Rezept verweist über `memberships` auf Sammlungen:

```json
"memberships": [ { "c": "<Sammlungs-id>", "ch": "<Kapitel-id oder leer>", "no": 1 } ]
```

Ein Rezept kann in mehreren Sammlungen stehen. `no` ist die Reihenfolge innerhalb der Sammlung. Das Rezept selbst bleibt unverändert, die Zugehörigkeit ist nur ein zusätzlicher Verweis. Beim Teilen lässt sich die Zugehörigkeit abwählen, dann enthalten Rezepte und Datei weder `memberships` noch `collections`.

## Block 2: schema.org

Jedes Rezept erscheint als `Recipe` mit `name`, `recipeIngredient`, `recipeInstructions` (`HowToStep`, bei Schrittgruppen `HowToSection`), `recipeYield`, `prepTime`/`cookTime`/`totalTime` (ISO 8601), `recipeCategory`, `keywords`, `author`, `isBasedOn` und `isPartOf`. Sammlungen erscheinen als `Book` (mit Buchtitel) oder `CreativeWork` mit `hasPart`.

## Regeln für Änderungen

1. Nur Felder hinzufügen, nie bestehende umdeuten oder entfernen.
2. Unbekannte Felder beim Import erhalten.
3. Gespeicherte Texte nie still umschreiben.
4. Ältere Programmversionen müssen neue Dateien öffnen können. Sie ignorieren dann, was sie nicht kennen.

## Nur lokal

`thumb` und `thumbKey` (kleines Vorschaubild) liegen nur in der IndexedDB der App und werden nie exportiert. Wer das Format liest, kann sie ignorieren und darf sie nicht schreiben.

## Speicherort in der App

Rezepte liegen in der IndexedDB `rezeptkasten`, Sammlungen im localStorage unter `rkCollections` (gleiche Felder wie oben).

## Reihenfolge in der Sammlung
Die Sammlung kann das Feld `sort` tragen. Ohne Angabe oder mit `kat` stehen die Rezepte je Kapitel nach Gängen (Frühstück, Vorspeisen & Snacks, Salate, Suppen & Eintöpfe, Hauptgerichte, Beilagen, Backen, Desserts & Süßes, Getränke, Pickles & Fermentiertes, Grundrezepte, ohne Kategorie zuletzt), innerhalb eines Gangs nach `no`. Mit `manuell` gilt allein `no`. Ältere App-Versionen ignorieren das Feld.
