# Grundlagen JSON-Objekt

## JSON Syntax

Betrachtetes Objekt

```json
{
  "name": "John",
  "age": 30,
  "city": "New York",
  "isStudent": false,
  "hobbies": ["reading", "running", "cooking"]
}
```

---

### *F1: Wie werden Schlüssel-Wert-Paare in JSON dargestellt?*

Schlüssel-Wert-Paare werden in JSON in der Form `"schlüssel": wert` notiert. Der Schlüssel steht dabei immer in doppelten Anführungszeichen. Schlüssel und Wert werden durch einen Doppelpunkt getrennt, mehrere Paare durch Kommas.

---

### *F2: Welche Datentypen werden im JSON-Objekt verwendet?*

JSON unterstützt verschiedene Datentypen, darunter Strings, Zahlen, Objekte, Arrays, boolesche Werte und `null`.

Im gegebenen Beispiel kommen die Datentypen String (`"John"`, `"New York"`), Number (`30`), Boolean (`false`) und Array (`["reading", "running", "cooking"]`) vor.

---

### *F3: Wie werden Zeichenketten in JSON notiert?*

Zeichenketten werden in JSON immer in doppelten Anführungszeichen dargestellt. Einfache Anführungszeichen sind nicht zulässig. Sonderzeichen können mit einem Backslash maskiert werden, beispielsweise `\"` oder `\n`.

---

### *F4: Wie werden Zahlen in JSON dargestellt?*

Zahlen werden ohne Anführungszeichen angegeben. Sie können als Ganzzahlen oder Gleitkommazahlen dargestellt werden und optional ein Vorzeichen oder einen Exponenten enthalten. Das Dezimaltrennzeichen ist der Punkt. Führende Nullen sowie die Werte `NaN` und `Infinity` sind nicht erlaubt.

---

### *F5: Wie werden boolesche Werte in JSON ausgedrückt?*

Boolesche Werte werden als `true` oder `false` geschrieben. Beide Werte werden kleingeschrieben und nicht in Anführungszeichen gesetzt.

---

### *F6: Wie werden Arrays in JSON notiert?*

Arrays werden in eckigen Klammern notiert. Die einzelnen Elemente werden durch Kommas getrennt. Ein Array stellt eine geordnete Liste von Werten dar und kann unterschiedliche Datentypen enthalten.

---

### *F7: Welche Regeln gelten für das Formatieren von JSON?*

Ein JSON-Objekt wird von geschweiften Klammern umgeben. Die einzelnen Schlüssel-Wert-Paare werden durch Kommas getrennt, während Schlüssel und Wert durch einen Doppelpunkt verbunden werden. Schlüssel und Zeichenketten müssen in doppelten Anführungszeichen stehen. Nach dem letzten Element darf kein Komma folgen. Leerzeichen, Einrückungen und Zeilenumbrüche dienen lediglich der besseren Lesbarkeit. Standardmäßig wird UTF-8 als Zeichenkodierung verwendet.

---

### *F8: Warum wird JSON als „leichtgewichtig“ bezeichnet?*

JSON gilt als leichtgewichtig, weil die Syntax einfach und kompakt ist. Im Vergleich zu Formaten wie XML wird weniger zusätzlicher Text benötigt. Dadurch sind JSON-Dateien übersichtlich, gut lesbar und können effizient verarbeitet werden.

---

### *F9: Was sind die wichtigsten Stärken und Schwächen im Vergleich von JSON, YAML und XML?*

| Format | Stärken | Schwächen |
|---------|---------|---------|
| **JSON** | Einfach aufgebaut, kompakt und von nahezu allen Programmiersprachen unterstützt. Besonders gut für APIs und Datenaustausch geeignet. | Unterstützt keine Kommentare, besitzt keine eingebaute Schemavalidierung und keinen eigenen Datumstyp. |
| **YAML** | Sehr gut lesbar, unterstützt Kommentare und eignet sich besonders für Konfigurationsdateien. | Reagiert empfindlich auf fehlerhafte Einrückungen und besitzt eine komplexere Spezifikation. |
| **XML** | Unterstützt Validierung, Schemas, Namespaces und weitere erweiterte Funktionen. | Durch die vielen Tags deutlich umfangreicher und schwerer lesbar als JSON oder YAML. |

---

### *F10: Wie kann man bei JSON Kommentare einbinden?*

Der JSON-Standard unterstützt keine Kommentare. Häufig werden stattdessen eigene Felder wie `"_comment": "..."` verwendet. Alternativ können Erweiterungen wie JSONC oder JSON5 genutzt werden, die Kommentare erlauben.