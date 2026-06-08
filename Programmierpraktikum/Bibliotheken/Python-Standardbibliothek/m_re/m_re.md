### *F1: Was ist der wichtigste Unterschied zwischen `match()`, `fullmatch()` und `search()`?*

Die drei Funktionen unterscheiden sich darin, an welcher Stelle eines Strings nach einem Treffer gesucht wird.

| Funktion | Beschreibung |
|-----------|-----------|
| `match()` | Prüft, ob das Muster am Anfang des Strings vorkommt. |
| `fullmatch()` | Prüft, ob der gesamte String dem Muster entspricht. |
| `search()` | Sucht nach dem ersten Vorkommen des Musters an beliebiger Stelle im String. |

---

### *F2: Welche Funktion passt zu welchem Szenario?*

Je nach Anwendungsfall eignet sich eine andere Funktion.

| Szenario | Funktion | Begründung |
|-----------|-----------|-----------|
| Gültige E-Mail-Adresse prüfen | `fullmatch()` | Die gesamte Eingabe muss dem erwarteten Muster entsprechen. |
| Text enthält ein Wort mit Umlaut | `search()` | Es genügt, wenn das Muster irgendwo im Text gefunden wird. |
| Artikelcode beginnt mit vier Ziffern | `match()` | Relevant ist nur der Anfang des Strings. |

---

### *F3: Wann ist `finditer()` besser als `findall()`?*

`finditer()` bietet Vorteile, wenn sehr viele Treffer erwartet werden. Während `findall()` alle Ergebnisse sofort in einer Liste speichert, liefert `finditer()` die Treffer nacheinander über einen Iterator. Dadurch wird weniger Speicher benötigt und große Datenmengen können effizienter verarbeitet werden.

---

### *F4: Nennen Sie drei häufig verwendete Flags und geben Sie jeweils ein Beispiel an.*

Reguläre Ausdrücke können durch Flags erweitert werden, um das Suchverhalten anzupassen.

| Flag | Beispiel | Wirkung |
|--------|--------|--------|
| `re.IGNORECASE` | `re.search(r"error", text, re.IGNORECASE)` | Groß- und Kleinschreibung wird ignoriert. |
| `re.MULTILINE` | `re.findall(r"^\w+", text, re.MULTILINE)` | `^` und `$` beziehen sich auf jede Zeile. |
| `re.DOTALL` | `re.search(r"start.*end", text, re.DOTALL)` | Der Punkt `.` erfasst auch Zeilenumbrüche. |

---

### *F5: Wäre `re.compile()` in dieser Aufgabe sinnvoll?*

In dieser Aufgabe bringt `re.compile()` kaum Vorteile, da die regulären Ausdrücke nur wenige Male auf einen kleinen Text angewendet werden. Besonders sinnvoll ist die Vor-Kompilierung eines Musters erst dann, wenn derselbe Ausdruck häufig auf viele verschiedene Eingaben angewendet werden soll.