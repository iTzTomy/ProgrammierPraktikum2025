### *F1: Schauen Sie sich die Dokumentation von Pandas zu Series an. Welche von den Parametern aus der Dokumentation haben wir bei der Erstellung der Series übergeben? Was für einen Effekt hatten die übergebenen Parameter?*

Bei der Erstellung der Series wurde der Parameter `data` übergeben:

```python
buecher_namen_series = pd.Series(buecher_namen_array)
```
---

### *F2: Welchen Vorteil kann der benutzerdefinierte Index bei der Erstellung eines DataFrame bieten?*

Ein benutzerdefinierter Index ermöglicht es, zusammengehörige Daten eindeutig über einen sinnvollen Schlüssel zu verknüpfen. In diesem Beispiel wird die ISBN als Index verwendet, sodass Name, Preis und Bewertung eines Buches einfach über die ISBN gefunden werden können.

Dadurch sind die Daten übersichtlicher und können leichter abgefragt werden als mit einem automatisch erzeugten Index (`0`, `1`, `2`, ...).

---

### *F3: Wenn `dataframe[spalten_index_wert]` eine Series ist und `series[zeilen_index_wert]` ein Element einer Series zurückgibt: Wie können Sie dann mithilfe des `spalten_index_wert` und `zeilen_index_wert` ein einzelnes Element aus einem DataFrame zurückgeben? Erstellen Sie keine Hilfsvariablen.*

Man kann zuerst die gewünschte Spalte auswählen und anschließend über den Zeilenindex auf das Element zugreifen:

```python
dataframe[spalten_index_wert][zeilen_index_wert]
```
