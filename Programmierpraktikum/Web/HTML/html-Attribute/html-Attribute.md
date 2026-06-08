### *F1: In der Aufgabe zu Medien haben wir uns bereits verschiedene Elemente und ihre Attribute angesehen. Welches Attribut haben wir jeweils für die Elemente `<a>` und `<img>` verwendet? Wie modifizieren die Attribute das jeweilige HTML-Element?*

Beim `<a>`-Element wurde das Attribut `href` verwendet. Es legt fest, auf welche Seite oder Ressource der Link verweist. Ohne `href` wäre das Element kein funktionierender Hyperlink.

Beim `<img>`-Element wurden die Attribute `src` und `alt` verwendet. Das Attribut `src` gibt den Pfad oder die URL zum Bild an. Das Attribut `alt` enthält eine Alternativbeschreibung des Bildes, die angezeigt oder vorgelesen werden kann, wenn das Bild nicht geladen werden kann oder ein Screenreader verwendet wird.

---

### *F2: Schauen Sie sich die Dokumentation zum Bild- und Anker-Element auf MDN an. Welche Verwendung haben das target-Attribut und das alt-Attribut?*

Das `target`-Attribut wird beim `<a>`-Element verwendet. Es legt fest, in welchem Browserkontext ein Link geöffnet werden soll. Beispielsweise öffnet `target="_blank"` den Link in einem neuen Tab oder Fenster, während `_self` den Link im aktuellen Tab öffnet.

Das `alt`-Attribut wird beim `<img>`-Element verwendet. Es enthält einen Alternativtext für das Bild. Dieser Text wird angezeigt, wenn das Bild nicht geladen werden kann, und kann von Screenreadern vorgelesen werden. Dadurch verbessert das Attribut die Barrierefreiheit von Webseiten.

---

### *F3: Einige Attribute werden in mehreren Elementen verwendet, obwohl sie keine Universal-Attribute sind. Recherchieren Sie beispielsweise in der Attribut-Kategorie auf SelfHTML zu den Attributen href, name, colspan und src. In welchen Elementen können sie verwendet werden? Was ist ihr Zweck?*

#### `href`
Kann in den Elementen `a`, `area`, `base` und `link` verwendet werden. Das Attribut gibt das Verweisziel als URL an und bestimmt, auf welche Ressource oder Seite verwiesen wird.

#### `name`
Kann unter anderem in den Elementen `input`, `textarea`, `select`, `button`, `form`, `iframe` und `map` verwendet werden. Es dient dazu, einem Element einen Namen zuzuweisen, damit es beispielsweise beim Absenden eines Formulars eindeutig identifiziert werden kann.

#### `colspan`
Kann in den Elementen `td` und `th` verwendet werden. Es gibt an, über wie viele Spalten sich eine Tabellenzelle erstrecken soll.

#### `src`
Kann in den Elementen `audio`, `embed`, `iframe`, `img`, `input`, `script`, `source`, `track` und `video` verwendet werden. Das Attribut verweist auf die Quelle einer Datei, beispielsweise eines Bildes, Videos, Audios oder Skripts.
