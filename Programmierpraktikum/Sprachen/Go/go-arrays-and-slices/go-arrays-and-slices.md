### *F1: Benutzen Sie den Abschnitt "Two Categories of Go Types" im Artikel go101: Value Parts um die Frage zu beantworten, was Einblocktypen und Mehrblocktypen sind.*

**Einblocktypen** sind Go-Typen, deren Werte vollständig in einem einzigen zusammenhängenden Speicherblock liegen. Sie bestehen nur aus einem direkten Wertteil und enthalten keine indirekt referenzierten Speicherbereiche.

**Mehrblocktypen** sind Go-Typen, deren Werte sich über mehrere Speicherblöcke erstrecken können. Sie bestehen aus einem direkten Wertteil, der auf einen oder mehrere indirekte, zugrunde liegende Speicherbereiche verweist.

--- 

### *F2: Wie wird ein `int`-Array der Länge 5 deklariert?*

var a [5]int

---

### *F3: Wie wird ein `int`-Array der Länge 5 definiert (also mit Werten befüllt)?*

var a = [5]int{1, 2, 3, 4, 5}

---

### *F4: Wie greift man per Index auf ein bestimmtes Element eines Arrays zu?*

a[0] ist das erste Element.

---

### *F5: Kann man in einer Variable vom Typ `[5]int` ein Array wie `{7, 8, 9, 10}` speichern? Begründen Sie Ihre Antwort.*

Ja, der Array sehe dann so aus: [7 8 9 10 0] da der Array mit 0en initalisiert wird.

---

### *F6: Was ist der Nullwert eines Arrays?*

Der Nullwert eines Arrays ist der jeweilige Nullwert des der Elemente.

---

### *F7: Was passiert, wenn man ein bestehendes Array einer anderen Variable zuweist? Entstehen dadurch zwei eigenständige Arrays oder eine gemeinsame Referenz?*

```
a := [3]int{1, 2, 3}
	b := a          // Kopie wird angelegt 
	b[0] = 4
    fmt.Println(a)  // [1 2 3]
	fmt.Println(b)  // [0 2 3]
```

Arrays sind Einblocktypen, weil ihr gesamter Inhalt in einem einzigen zusammenhängenden Speicherblock liegt. Bei einer Zuweisung oder Funktionsübergabe wird daher der komplette Speicherblock kopiert, sodass Original und Kopie vollständig unabhängig voneinander sind.

---

### *F8: Was passiert mit dem Array `evenNumbers`, wenn Sie ein Element in `evenNumbersSlice` auf `42` setzen?*

Wenn man ein Element eines Slices ändert, wird auch das zugrunde liegende Array verändert, weil ein Slice nur einen Abschnitt des Arrays beschreibt. Andere Slices, die dasselbe Array nutzen, sehen diese Änderung ebenfalls.