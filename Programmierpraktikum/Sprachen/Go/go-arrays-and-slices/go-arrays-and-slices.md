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

---

### *F9: Ändern Sie die Zeile 14 im A-Tour-Of-Go-Beispiel zu `s = s[:14]`. Führen Sie das Programm aus. Was ist passiert? Warum? Worauf muss man bei einer solchen Größenänderung achten?*

`panic: runtime error: slice bounds out of range [:14] with capacity 6`

Man kann einen Slice nicht größer als seine Kapazität machen. In diesem Fall hat der Slice eine Kapazität von 6, aber mit `s = s[:14]` versucht man ihn auf Länge 14 zu erweitern. Man kann einen Slice nur bis maximal zu seiner Kapazität vergrößern.

---

### *F10: Was ist die Kapazität des Slice s?*

```
arr := [5]int{7, 8, 9, 13, 14}
s := arr[2:]
```

Die Kapazität von s beträgt 3. Sie entspricht der Anzahl der Elemente vom Startindex des Slices bis zum Ende des zugrunde liegenden Arrays.

---

### *F11: Was ist die Kapazität des Slice s? Was ist seine Länge?* 

```
arr := [10]int{0, 4, 5, 3, 2, 7, 8, 9, 13, 14}
s := arr[2:6]
```

Kapazität beträgt 8 und die Länge 4.

--- 

### *F12: Was ist die Kapazität des Slice s2? Was ist seine Länge?*

```
arr := [10]int{0, 4, 5, 3, 2, 7, 8, 9, 13, 14}
s := arr[2:6]
s2 := s[:0]
```

Die Kapazität bleibt 8 und die Länge ist nun 0. 

---

### *F13: Was geben die zwei fmt.Println()-Anweisungen jeweils aus?*
```
arr := [5]int{7, 9, 11, 13, 14}
sl := arr[0:2:2]
sl[0] = 42
sl = append(sl, 8)
fmt.Println(sl)
fmt.Println(arr)
```

Ergebnis:

```
fmt.Println(sl) 	=> [42 9 8]
fmt.Println(arr) 	=> [42 9 11 13 14]
```

8 wird in diesem Fall nicht überschrieben, da `max` auf 2 gesetzt wurde. 

---

### *F14: Was befindet sich am Ende in Variablen arr, sl1 und sl2? Was ist das zugrundeliegende Array von sl1 und sl2?*

```
arr := [6]int{10, 20, 30, 40, 50, 60}
sl1 := arr[1:4]
sl2 := sl1[:cap(sl1)]
sl2[3] = 99
```

arr = [10 20 30 40 99 60]
sl1	= [20 30 40]
sl2	= [20 30 40 99 60]

Zugrundeliegendes Array von `sl1` und `sl2` ist `arr`.

---







