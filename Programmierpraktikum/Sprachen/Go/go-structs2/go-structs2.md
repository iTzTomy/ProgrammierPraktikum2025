### *F1: Welche Anwendungen von anonymen Strukturen erwähnt der Autor?*

Der Autor sagt, man nutzt anonyme Strukturen, um z. B. einmalige JSON-Daten in HTTP-Handlern zu verarbeiten, Testdaten für Tests zu sammeln oder ein paar Variablen zusammenzufassen, ohne extra einen neuen Typ zu erstellen.

### *F2:  Wie würden Sie einen Slice mit drei anonymen Strukturen instanziieren, die nur die Felder price, language und author besitzen? Geben Sie den Codeabschnitt in Ihrer Markdown-Datei ab.*

```
var books = []struct {
    price    float64
    language string
    author   string
}{
    {price: 4.20, language: "English", author: "Max"},
    {price: 6.70, language: "German", author: "Maximilian"},
    {price: 9000, language: "French", author: "Claire"},
} 
```

### *F3: Was fällt Ihnen während der Ausführung auf?*

Die ausgegebenen Adressen können identisch sein, obwohl drei verschiedene Variablen erzeugt wurden. Der Grund ist, dass eine leere Struktur (`struct{}`) keine Felder besitzt und daher 0 Byte Speicher benötigt. Go darf deshalb mehreren leeren Strukturen dieselbe Adresse zuweisen.

### *F4: Was wäre Ihrer Meinung nach ein guter Grund, eine Struktur per Zeiger statt per Wert zu übergeben? Und was wäre ein weniger überzeugender Grund?*

Große Strukturen sollte man per Zeiger übergeben, um Speicher und Kopieraufwand zu sparen. Kleine Strukturen oder primitive Datentypen kann man direkt per Wert übergeben, da das Kopieren kaum Kosten verursacht.

### *F5: Wie würden Sie vorgehen, wenn die Struktur sehr groß ist, aber nicht verändert werden darf?*

Man übergibt die Struktur per Zeiger (um das Kopieren zu vermeiden), hält sich aber per Konvention daran, sie in der Funktion nicht zu verändern. In Go gibt es kein "const" für Structs, daher signalisiert man die Unveränderlichkeit durch Dokumentation.

### *F6: Laut den spezifizierten Alignments, welche dargestellten Speicherzellen dürfen einen bool-Wert adressieren? Welche einen int32-Wert?*

bool: Adressen 0 bis 15
int32: Adressen 0, 4, 8, 12

### *F7:*
```
type A struct {
    a bool
    b int32
    c bool
    d int32
}
```

```
a[0]b[4-7]c[8]d[12-15]
```

### *F8:*
```
type B struct {
    a bool
    b bool
    c int32
    d int32
}
```

```
a[0]b[1]c[4-7]d[8-11]
```

### *F9:*
```
type C struct {
    a bool
    b int32
    c int32
    d bool
}
```

```
a[0]b[4-7]c[8-11]d[12]
```

### *F10:*
```
type D struct {
    a int32
    b int32
    c bool
    d bool
}
```

```
a[0-3]b[4-7]c[8]d[9]
```

### *F11: Was ist die minimal erforderliche Größe, um zwei bool- und zwei int32-Felder speichern zu können?*

Minimaler Speicherplatz für die Felder selbst beträgt 10 Bytes, aber inklusive Padding, damit das Alignment von 4 erfüllt ist, belegt die Struktur insgesamt 12 Bytes, wenn die beiden int32-Felder auf 0-3 und 4-7 und die beiden bool-Felder auf 8 und 9 platziert werden. 




