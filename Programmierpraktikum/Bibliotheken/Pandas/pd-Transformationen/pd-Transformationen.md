### *F1: Können Sie `max()` auf eine Spalte mittels `apply()` anwenden, um das Maximum der Spalte zu bestimmen? Begründen Sie.*

Nein. `apply()` wendet eine Funktion auf jeden einzelnen Eintrag einer Series an. Die Funktion `max()` benötigt jedoch die gesamte Spalte, um das größte Element zu bestimmen.

`apply(max)` würde daher nicht das Maximum der gesamten Spalte berechnen, sondern die Funktion auf die einzelnen Werte anwenden.

---

### *F2: Wenden Sie `max()` mittels `apply()` auf das ganze `erststimmen_df` an. Was passiert, wenn Sie `apply()` auf ein DataFrame statt auf eine Series anwenden? Beschreiben Sie die Rückgabe.*

Wird `apply()` auf ein DataFrame angewendet, arbeitet die Funktion standardmäßig auf den einzelnen Spalten des DataFrames.

Bei `apply(max)` wird für jede Spalte das jeweilige Maximum bestimmt. Die Rückgabe ist eine Series, deren Index die Spaltennamen enthält und deren Werte die jeweiligen Maximalwerte der Spalten sind.

---

### *F3: Was berechnet `max()` im folgenden Beispiel? Wie ist `x` in dem Fall aufgebaut?*

```python
max_series = erststimmen_df[["SPD","CDU","AfD"]].apply(lambda x: max(x), axis=1)
```

Durch `axis=1` wird die Funktion auf jede Zeile angewendet. Dabei ist `x` jeweils eine Series, die die Werte der Spalten `"SPD"`, `"CDU"` und `"AfD"` einer einzelnen Zeile enthält.

`max(x)` berechnet den größten dieser drei Werte. Die Rückgabe ist eine Series, die für jede Zeile die höchste Stimmenzahl von SPD, CDU oder AfD enthält.

---

### *F4: Erklären Sie den Unterschied zwischen `map()` und `apply()` in Bezug auf ihre typische Verwendung. Wann ist `map()` ausreichend, wann braucht man `apply()`?*

`map()` wird typischerweise für einfache Zuordnungen verwendet, beispielsweise wenn Werte mithilfe eines Dictionarys oder einer einfachen Funktion ersetzt werden sollen. Dabei wird jeder Wert einer Series unabhängig von den anderen Werten verarbeitet.

`apply()` ist allgemeiner und flexibler. Es kann beliebige Funktionen auf die Elemente einer Series oder auf ganze Zeilen bzw. Spalten eines DataFrames anwenden. Dadurch eignet es sich auch für komplexere Berechnungen und Verarbeitungen.

`map()` ist ausreichend, wenn einzelne Werte lediglich umgewandelt oder ersetzt werden sollen. `apply()` wird benötigt, wenn die Verarbeitung komplexer ist oder auf ganze Zeilen bzw. Spalten angewendet werden soll.

