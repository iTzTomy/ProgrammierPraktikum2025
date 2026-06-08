### *F1: Was für Informationen werden in der Spalte "SPD" gespeichert?*

In der Spalte `SPD` wird gespeichert, wie viele gültige Erststimmen die SPD in dem jeweiligen Wahlbezirk erhalten hat.

---

### *F2: Was ist die höchste Bezirksnummer, die ein Wahlbezirk hat?*

Die höchste Bezirksnummer ist 12.

---

### *F3: Wie viele Wahlberechtigte gab es für den Wahlbezirk mit der Adresse "01W100"?*

Für den Wahlbezirk `01W100` gab es 819 Wahlberechtigte.

---

### *F4: Nennen Sie alle verschiedenen Datenwerte, die in der Spalte "Stimmart" vorkommen.*

In der Spalte `Stimmart` kommt nur der Wert `Erststimme` vor.

---

### *F5: Welche Argumente müssen `read_csv()` übergeben werden? Nennen Sie keine optionalen Argumente.*

Es muss nur das Argument `filepath_or_buffer` übergeben werden. Dieses gibt den Pfad zur CSV-Datei oder eine Dateiquelle an, aus der die Daten eingelesen werden sollen.

Beispiel:

```python
erststimmen_datensatz = pd.read_csv("Berlin_BT25_W1.csv", sep=";")
```

---

### *F6: Lassen Sie sich die Variable erststimmen_datensatz ausgeben. Wie viele Zeilen und Spalten hat das Objekt?*

Das Objekt erststimmen_datensatz hat 3598 Zeilen und 41 Spalten.

---

### *F7: Ist `erststimmen_datensatz` ein DataFrame oder eine Series? Wieso?*

`erststimmen_datensatz` ist ein **DataFrame**.

Ein DataFrame ist eine zweidimensionale Datenstruktur mit Zeilen und Spalten. Da der eingelesene Datensatz aus **3598 Zeilen** und **41 Spalten** besteht, handelt es sich um ein DataFrame. Eine Series wäre dagegen nur eindimensional, also beispielsweise eine einzelne Spalte des Datensatzes.

---