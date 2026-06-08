### *F1: Obwohl eine Series mehrere Elemente enthält, kann man auch genau so logische Ausdrücke auf eine Series anwenden (`series < value`). Tun Sie dies für die Spalte "Die Linke" im `erststimmen_df` und beschreiben Sie, was zurückgegeben wird.*

Der Ausdruck

```python
erststimmen_df["Die Linke"] < 10
```

liefert eine Series mit booleschen Werten (`True` und `False`) zurück.

Für jede Zeile wird überprüft, ob der Wert in der Spalte `Die Linke` kleiner als `10` ist. Ist die Bedingung erfüllt, wird `True` zurückgegeben, andernfalls `False`.

---

### *F2: Wie Sie merken, ist es eher eine Stilfrage, ob man `query()` verwendet oder beim herkömmlichen Boolean-Indexing bleibt. Lesen Sie diesen Blog-Artikel zu den Vor- und Nachteilen von `query()`. Zu welcher Variante neigen Sie und warum? Begründen Sie.*

Ich würde eher zu `query()` neigen, da die Bedingungen oft übersichtlicher und leichter lesbar sind. Besonders bei mehreren Bedingungen erinnert die Syntax an SQL und wirkt kompakter als Boolean-Indexing.

Für einfache oder kurze Filter ist der Unterschied gering. Bei komplexeren Ausdrücken finde ich `query()` jedoch verständlicher. Ein Nachteil ist, dass die Bedingungen als Zeichenkette geschrieben werden und Fehler dadurch manchmal schwerer zu erkennen sind. Außerdem funktioniert `query()` nicht mit allen Datentypen gleich gut.

---


