### *F1: Was ist die Beziehung zwischen Objekten und Werten von "Variablen"?*

Variablen speichern in Python keine Werte direkt, sondern Referenzen auf Objekte. Der „Wert“ einer Variablen ist also das Objekt, auf das sie zeigt.

### *F2: Was ist der Unterschied zwischen folgenden beiden Zuweisungsvarianten?*

a) x = 5
b) x = int(5)

Es gibt keinen Unterschied im Ergebnis: In beiden Fällen wird die Variable x auf das Integer-Objekt 5 gesetzt.
Der Unterschied liegt nur darin, dass int(5) explizit den Konstruktor aufruft, während 5 direkt als Literal verwendet wird.

### *F3: Betrachten Sie wieder die Variante b) aus der vorherigen Frage. Normalerweise nutzen wir die Funktion int(), wenn wir den Datentyp eines Wertes umwandeln möchten. Gilt somit int() als Konstruktor der Klasse int oder einfach als eine eingebaute Funktion zur Typumwandlung?*

int() ist der Konstruktor der Klasse int, da beim Aufruf ein Integer-Objekt erzeugt wird. Gleichzeitig wird es als eingebaute Funktion zur Typumwandlung verwendet.

### *F4: Was ist im Video damit gemeint, dass Speicher in Python "dynamisch" verwaltet wird?*

Der Speicher wird dynamisch verwaltet, das bedeutet, dass Werte so lange existieren, wie noch Referenzen auf sie vorhanden sind.

### *F5: Welcher Name zeigt auf den Wert 5, nachdem wir diesen Code ausführen?*

```Python
x = 5
y = 3
x += y
```

Kein Name zeigt auf 5, da x nach der Ausführung auf 8 zeigt, wegen dynamischer Speicher wird 5 entfernt.

### *F6: Was ist mit "mutable aliasing" gemeint?*

"Mutable aliasing" bedeutet, dass mehrere Variablen auf dasselbe veränderbare Objekt zeigen. Wird das Objekt über einen Namen verändert, sieht man die Änderung auch über die anderen Namen, da es sich um dasselbe Objekt im Speicher handelt.

### *F7: Betrachten Sie folgenden Code:*

```Python
mylist = [5, 12]
mylist2 = mylist
mylist[0] = 1
```

*a) Worauf zeigt der Name mylist2, nachdem wir den Code laufen lassen? Warum?*

mylist2 zeigt weiterhin auf dieselbe Liste wie mylist, also auf die veränderte Liste [1, 12], weil beide Namen nach der Zuweisung mylist2 = mylist auf dasselbe mutable Objekt verweisen (Aliasing).

*b) Welcher Name zeigt auf das int-Objekt mit dem Wert 5, nachdem wir den Code laufen lassen? Warum?*

Kein Name zeigt mehr auf das int-Objekt 5, da es in der Liste durch 1 ersetzt wurde und somit keine Referenz mehr darauf existiert.

### *F8: Was sind "immutable values" ganz genau und welche Datentypen sind in Python "immutable"?*

Immutable values sind Werte, deren Zustand nach ihrer Erstellung nicht mehr verändert werden kann. Jede Änderung erzeugt stattdessen ein neues Objekt im Speicher.

Immutable Datentypen in Python sind:

- int
- float
- string
- tuple

### *F9: Was machen wir eigentlich, wenn wir den Wert einer Variable ändern? Und was passiert mit dem ursprünglichen Wert dieser Variable nach der Änderung?*

Wenn eine Variable geändert wird, wird in Wirklichkeit die Referenz der Variable auf ein neues Objekt im Speicher umgebunden. Der ursprüngliche Wert bleibt zunächst bestehen, wird aber gelöscht, sobald keine Referenzen mehr darauf zeigen.

### *F10: Wird die Definition von "Ändern" beeinflusst, wenn wir mit "mutable" Datentypen arbeiten? Wenn ja, wie genau?*

Ja. Bei mutable Datentypen bedeutet "Ändern" oft eine Veränderung des bestehenden Objekts im Speicher, nicht das Ersetzen durch ein neues Objekt. Dadurch bleibt die Referenz gleich, aber der Inhalt des Objekts kann sich ändern.

### *F11:  Wir haben gelernt, dass das "Ändern" eines "unveränderlichen" Datentyps einfach eine neue Zuweisung bedeutet und dass dieses "Ändern" bei "veränderlichen" Datentypen wirklich den Wert "in-place" ändert. Geben Sie ein kleines Python-Beispiel für eine "Änderung" eines "veränderlichen" Datentyps, wo dabei ein neues Objekt erstellt wird.*

```Python
mutable = [1, 2, 3]
mutable = mutable + [4]
```

### *F12: Im Video wurde die Bedeutung von "Dynamic Typing" in Python erläutert. Beschreiben Sie in eigenen Worten, was diese Eigenschaft bedeutet.*

Dynamische Typisierung bedeutet: Jeder Name kann jederzeit auf einen beliebigen Wert verweisen, sodass die Variable x z. B. eine Zahl oder einen String sein kann.

### *F13: Betrachten Sie den folgenden Code:*

```Python
mylist = [0, 3, 7]
x = mylist[2]
y = x
```

*a) Worauf zeigt hier der Name y?*

Der Name y zeigt auf dasselbe Objekt wie x, also auf den Integer-Wert 7.

*b) Welche Namen zeigen auf das Element 7 in der Liste mylist?*

Die Namen x und y zeigen direkt auf dasselbe Integer-Objekt 7.

### *F14: Zeigen x und y im Folgenden Code auf dasselbe Objekt mit dem Wert 10? Wieso?*

```Python
    x = 10
    y = x
    y = 10
```

Ja, am Ende zeigen x und y auf dasselbe Objekt 10, da int immutable ist und Python kleine Integer-Objekte wie 10 wiederverwendet. Durch die Zuweisungen werden nur Referenzen gesetzt, nicht der Wert verändert.

### *F15: Fassen Sie zusammen, was Sie gelernt haben, indem Sie in eigenen Worten erklären, was gemeint ist, wenn wir sagen, "Variablen sind einfach Namen, die auf Objekte verweisen".*

Wenn wir sagen, dass Variablen nur Namen sind, die auf Objekte verweisen, bedeutet das, dass eine Variable selbst keinen Wert enthält, sondern lediglich auf ein Objekt im Speicher zeigt. Mehrere Variablen können dabei auf dasselbe Objekt zeigen, und durch Zuweisungen wird nur diese Referenz geändert, nicht das Objekt selbst.