### *F1: Beschreiben Sie, was die Methoden `head(n)` und `tail(n)` machen.*

`head(n)` gibt die ersten `n` Zeilen eines DataFrame zurück.

`tail(n)` gibt die letzten `n` Zeilen eines DataFrame zurück.

Beide Methoden dienen dazu, sich schnell einen Überblick über die Daten zu verschaffen, ohne das gesamte DataFrame auszugeben.

---

### *F2: Was würde `example_df.tail(-3)` zurückgeben?*

`tail(-3)` gibt alle Zeilen außer den ersten drei zurück.

---

### *F3: Was passiert bei `example_df.head(n)`, wenn `n` größer ist als die Anzahl an Zeilen in `example_df`?*

In diesem Fall werden einfach alle Zeilen des DataFrame zurückgegeben.

Es tritt kein Fehler auf.

---

### *F4: Beschäftigen Sie sich mit dem Parameter `random_state` von `sample()`. Welcher Wahlbezirk kommt hinaus, wenn Sie den `random_state=42` und `n=1` verwenden? Nennen Sie die Adresse.*


```python
print(erststimmen_df.sample(n=1, random_state=42))
```

### *F4: Beschäftigen Sie sich mit dem Parameter `random_state` von `sample()`. Welcher Wahlbezirk kommt hinaus, wenn Sie den `random_state=42` und `n=1` verwenden? Nennen Sie die Adresse.*

Bei `random_state=42` und `n=1` wird der Wahlbezirk mit der Adresse `03W823` ausgewählt.

`random_state` legt den Startwert des Zufallszahlengenerators fest. Dadurch liefert `sample()` bei jedem Programmlauf dieselbe zufällige Auswahl und die Ergebnisse sind reproduzierbar.

---

### *F5: Wieso kann man mit `sample()` eventuell informativere Einblicke in die Datensätze kriegen als mit `head()` und `tail()`?*

`sample()` wählt zufällige Einträge aus dem Datensatz aus. Dadurch erhält man oft einen besseren Überblick über die verschiedenen Datenwerte und Besonderheiten im Datensatz.

`head()` und `tail()` zeigen dagegen nur die ersten bzw. letzten Zeilen an. Diese sind möglicherweise nicht repräsentativ für den gesamten Datensatz.

---

### *F6: Wie viele Spalten hat `erststimmen_df`?*

`erststimmen_df` hat **41 Spalten**.

Dies kann man mit folgendem Befehl überprüfen:

```python
print(erststimmen_df.info())
```

---

### *F7: Wie viele Spalten speichern Integer-Daten?*

`erststimmen_df` besitzt **33 Spalten** mit dem Datentyp `int64` und speichert dort Integer-Daten.

Dies kann man in der Ausgabe von `erststimmen_df.info()` unter `dtypes` erkennen.

---

### *F8: Was ist der Rückgabewert von `info()`?*

Der Rückgabewert von `info()` ist `None`.

Die Methode gibt die Informationen direkt auf der Konsole aus und liefert keinen eigentlichen Wert zurück.

---

### *F9: Welche Spalte hat die wenigsten Einträge?*

Die Spalte `aufn` hat die wenigsten Einträge.

Sie besitzt `0 non-null` Einträge, während alle anderen Spalten `3598 non-null` Einträge enthalten.

---

### *F10: Schauen Sie in die Dokumentation zu DataFrame-Attributen und finden Sie heraus, in welchem Attribut die Zeileneinträge gespeichert werden.*

Die Zeileneinträge eines DataFrame werden im Attribut `index` gespeichert.

Mit `dataframe.index` kann man auf die Zeilenindizes des DataFrame zugreifen.

Beispiel:

```python
print(erststimmen_df.index)
```

---

### *F11: Schauen Sie sich die Dokumentation zu `describe()` an und benutzen Sie `describe()` auf dem `erststimmen_df`. Zu welcher Art von Spalten werden hier Daten aufgeführt? Und wieso nicht zu den anderen Spalten?*

`describe()` gibt standardmäßig statistische Informationen zu numerischen Spalten aus, also beispielsweise zu Spalten mit dem Datentyp `int64` oder `float64`.

Für diese Spalten können Kennzahlen wie Mittelwert, Standardabweichung, Minimum, Maximum und Quartile berechnet werden.

Die anderen Spalten werden nicht angezeigt, weil sie Zeichenketten (`str`) enthalten. Für solche Daten sind statistische Kennzahlen wie Mittelwert oder Standardabweichung nicht sinnvoll.

---

### *F12: Was ist die maximale Anzahl an Stimmen, die die SPD in einem Wahlbezirk bekommen hat?*

Die maximale Anzahl an Stimmen, die die SPD in einem Wahlbezirk erhalten hat, beträgt **318**.

Dies lässt sich mit folgendem Befehl überprüfen:

```python
print(erststimmen_df.describe()["SPD"]["max"])
```

---

### *F13: Was ist die minimale Anzahl an Stimmen, die die CDU in einem Wahlbezirk bekommen hat?*

Die minimale Anzahl an Stimmen, die die CDU in einem Wahlbezirk erhalten hat, beträgt **8**.

Dies lässt sich mit folgendem Befehl überprüfen:

```python
print(erststimmen_df.describe()["CDU"]["min"])
```

---

### *F14: Wie viele Stimmen hat die FDP im Durchschnitt bekommen?*

Die FDP hat im Durchschnitt **14,61 Stimmen** pro Wahlbezirk erhalten.

Dies lässt sich mit folgendem Befehl überprüfen:

```python
print(erststimmen_df.describe()["FDP"]["mean"])
```

---
