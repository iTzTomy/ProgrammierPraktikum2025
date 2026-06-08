### *F1: Eine andere Schreibweise für `dataframe["spaltenname"]` ist der Syntax `dataframe.spaltenname`. Dieser Syntax wird jedoch beim sauberen Programmieren vermieden. Überlegen Sie, welche Probleme es mit diesem Syntax geben könnte.*

Der Syntax `dataframe.spaltenname` ist unflexibler und kann zu Problemen führen.

- Spaltennamen mit Leerzeichen können nicht verwendet werden, z.B. `dataframe.Gültige Stimmen`.
- Mehrere Spalten können nicht gleichzeitig ausgewählt werden.
- Falls eine Spalte den gleichen Namen wie ein Attribut oder eine Methode des DataFrame hat (z.B. `columns`), kann es zu Verwechslungen kommen.

Deshalb wird in der Regel die Schreibweise `dataframe["spaltenname"]` verwendet.

---

### *F2: Enthält `0:n`, auf ein DataFrame angewendet, das Element mit dem Index `n` oder geht es nur bis `n-1`? Sie können dazu das Ergebnis der vorherigen Aufgabe betrachten.*

Das Element mit dem Index `n` ist nicht enthalten. Der Bereich geht nur bis `n-1`.

Bei `erststimmen_df[0:10]` werden also die Zeilen mit den Indizes `0` bis `9` ausgewählt.

---

### *F3: Was passiert, wenn sie versuchen, statt der Zeilenindizes Slicing auf den Spaltenindizes zu betreiben?*

Das funktioniert nicht. Mit dem Syntax `dataframe[start:end]` werden immer Zeilen ausgewählt und nicht Spalten.

Versucht man beispielsweise Spaltennamen für das Slicing zu verwenden, erhält man eine Fehlermeldung, da Pandas diesen Syntax nicht für den Zugriff auf Spalten verwendet.

Für Spalten verwendet man stattdessen:

```python
dataframe["spaltenname"]
```

oder

```python
dataframe[["spaltenname1", "spaltenname2"]]
```

---

### *F4: In pd-Datenstrukturen haben Sie hierzu bereits die Schreibweise `dataframe[spaltenindex][zeilenindex]` kennengelernt. Wieso funktioniert das nicht genauso für eine Liste an Spaltenindizes, zum Beispiel: `erststimmen_df[["Wahlbezirk", "Gültige Stimmen"]][5]`?*

`erststimmen_df["Wahlbezirk"]` gibt eine Series zurück. Auf einer Series kann man anschließend mit einem Zeilenindex zugreifen.

`erststimmen_df[["Wahlbezirk", "Gültige Stimmen"]]` gibt dagegen ein DataFrame zurück, da mehrere Spalten ausgewählt wurden. Bei einem DataFrame spricht `[]` jedoch wieder die Spalten an und nicht die Zeilen.

Deshalb sucht `erststimmen_df[["Wahlbezirk", "Gültige Stimmen"]][5]` nach einer Spalte mit dem Namen `5`, anstatt die Zeile mit Index `5` auszuwählen.

---

### *F5: Welchen Bereich gibt `erststimmen_df.loc[0:3]` zurück?*

`erststimmen_df.loc[0:3]` gibt die Zeilen mit den Indizes `0`, `1`, `2` und `3` zurück.

Im Gegensatz zum normalen Python-Slicing ist bei `loc` der Endwert im Bereich enthalten.

---

### *F6: Welchen Bereich gibt `erststimmen_df.loc[:3, "Erststimmen"]` zurück?*

`erststimmen_df.loc[:3, "Erststimmen"]` gibt die Werte der Spalte `Erststimmen` für die Zeilen mit den Indizes `0`, `1`, `2` und `3` zurück.

Dabei werden alle Zeilen bis einschließlich Index `3` ausgewählt und nur die Spalte `Erststimmen` ausgegeben.

---

### *F7: Welchen Bereich gibt `erststimmen_df.loc[:]` zurück?*

`erststimmen_df.loc[:]` gibt das gesamte DataFrame zurück.

Es werden alle Zeilen und alle Spalten ausgewählt.

---

### *F8: Wie bereits erwähnt lassen sich per Slicing auch Schrittgrößen angeben. Was tut der folgende Ausdruck: `erststimmen_df.loc[0:49:10]`?*

Der Ausdruck wählt die Zeilen mit den Indizes `0`, `10`, `20`, `30` und `40` aus.

Es werden also die Zeilen von Index `0` bis `49` betrachtet und dabei jeweils jede zehnte Zeile ausgewählt.

---

### *F9: Was bedeutet `erststimmen_df.loc[::10, "Adresse":"Bezirksnummer"]`?*

Der Ausdruck wählt jede zehnte Zeile des DataFrames aus und gibt dabei nur die Spalten von `Adresse` bis `Bezirksnummer` zurück.

Es werden also die Zeilen mit den Indizes `0`, `10`, `20`, `30`, ... ausgewählt und für diese Zeilen nur die angegebenen Spalten angezeigt.

---
