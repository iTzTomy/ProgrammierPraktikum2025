### F1: Was passiert, wenn die Funktion `nil` als Parameter bekommt?

Wenn man der Funktion `inc` den Wert `nil` gibt, **stürzt das Programm ab** (es gibt einen **Panic**), weil man versucht, etwas zu ändern, das gar nicht existiert (nil-Zeiger-Dereferenzierung)

---

### F2: Beschreiben Sie mit eigenen Worten, warum `a` im folgenden Beispiel nicht verändert wird, `b` aber sehr wohl.

- `a` bleibt unverändert, weil `change` nur eine **Kopie des Werts** bekommt und diese Kopie ändert.  
- `b` wird auf 42 geändert, weil `changePointer` die **Adresse von b** (`&b`) bekommt und direkt den Wert an dieser Speicherstelle überschreibt.

---

### F3: Was wird im folgenden Beispiel auf die Kommandozeile ausgegeben? Warum?

Die Funktion `setToNil` bekommt nur eine **Kopie vom Zeiger** (nicht den echten Zeiger selbst).  

Deshalb ändert `p = nil` nur diese Kopie innerhalb der Funktion.  
Der originale Zeiger `xptr` in `main` bleibt unverändert und zeigt weiterhin auf die Zahl `x`.

Darum sieht man beim `Println` immer noch die Adresse und nicht `nil`.