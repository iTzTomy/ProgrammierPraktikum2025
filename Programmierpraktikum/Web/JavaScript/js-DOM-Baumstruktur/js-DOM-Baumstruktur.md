### *F1: Welche Informationen liefert childNodes, die children nicht liefert? Beschreiben Sie den Unterschied.*

`childNodes` liefert alle Kindknoten eines Elements. Dazu gehören HTML-Elemente, Textknoten (einschließlich Leerzeichen und Zeilenumbrüche) sowie Kommentare.

`children` liefert dagegen nur die untergeordneten HTML-Elemente.

Bei folgendem Beispiel:

```html
<p>Ein <strong>wichtiger</strong> Text.</p>
```

enthält `childNodes` die Textknoten `"Ein "` und `" Text."` sowie das `<strong>`-Element. `children` enthält dagegen nur das `<strong>`-Element.

`childNodes` ist nützlich, wenn man den vollständigen DOM-Baum einschließlich Text und Kommentaren untersuchen möchte. `children` eignet sich besser, wenn man nur mit HTML-Elementen arbeiten möchte.

---

### *F2: In welchen Fällen braucht man eine Schleife über mehrere Elemente, wann reicht ein einzelner Zugriff wie document.getElementById(...)?*

Ein einzelner Zugriff mit `document.getElementById(...)` reicht aus, wenn nur ein bestimmtes Element bearbeitet werden soll. Beispielsweise kann damit ein einzelner Absatz geändert oder ein bestimmter Button angesprochen werden.

Eine Schleife über mehrere Elemente benötigt man, wenn viele Elemente gleichzeitig bearbeitet werden sollen. Das ist zum Beispiel der Fall, wenn alle Listeneinträge markiert, eingefärbt oder mit einem Symbol versehen werden sollen. Dann wählt man die Elemente mit Methoden wie `querySelectorAll(...)` aus und verarbeitet sie nacheinander in einer Schleife.

Kurz gesagt: Für ein einzelnes bekanntes Element genügt `getElementById(...)`, für mehrere Elemente desselben Typs ist eine Schleife sinnvoll.
