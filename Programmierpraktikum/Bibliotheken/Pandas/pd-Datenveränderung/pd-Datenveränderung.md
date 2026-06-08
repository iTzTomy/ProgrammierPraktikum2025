### *F1: Lesen Sie die Abschnitte "Returning a view versus a copy" und "Why does assignment fail when using chained indexing?" und zitieren Sie die Textstelle, in der darüber gesprochen wird, ob View oder Copy zurückgegeben werden.*

Der in der Aufgabe angegebene Link verweist aktuell auf die allgemeine Pandas-Seite zum Thema *Indexing and selecting data*. Einen Abschnitt mit der Überschrift **"Returning a view versus a copy"** konnte ich dort nicht finden.

Im Abschnitt **"Why does assignment fail when using chained indexing?"** habe ich jedoch folgende Aussage gefunden:

"Copy-on-Write is the new default with pandas 3.0. This means that chained indexing will never work."

Daraus lässt sich schließen, dass verkettete Indexierung (*chained indexing*) in aktuellen Pandas-Versionen nicht funktioniert und deshalb vermieden werden sollte. Stattdessen sollten Daten direkt mit `loc[]`, `iloc[]`, `at[]` oder `iat[]` verändert werden.

---

### *F2: Erklären Sie, was "Chained Indexing" ist.*

Chained Indexing bedeutet, dass mehrere Indexierungen direkt hintereinander ausgeführt werden.

Dabei wird zuerst ein Teil des DataFrame ausgewählt und anschließend auf diesem Zwischenergebnis nochmal eine Auswahl oder Zuweisung durchgeführt.

Beispiel:

```python
erststimmen_df[erststimmen_df["Bezirksname"] == "Mitte"]["Bezirksnummer"] = -1
```

Hier wird zuerst nach allen Zeilen mit dem Bezirksnamen `"Mitte"` gefiltert und danach die Spalte `"Bezirksnummer"` ausgewählt.

---

### *F3: Wahrscheinlich hat nur eins oder gar keins der beiden Beispiele das `erststimmen_df` verändert. Erklären Sie anhand des ersten Ausdrucks das Problem von "Chained Indexing".*

Beim ersten Ausdruck

```python
erststimmen_df[erststimmen_df["Bezirksname"] == "Mitte"]["Bezirksnummer"] = -1
```

wird zuerst ein Teil des DataFrame ausgewählt. Danach wird auf diesem Zwischenergebnis die Spalte `"Bezirksnummer"` ausgewählt und verändert.

Das Problem ist, dass Pandas bei der ersten Auswahl eventuell nur eine Kopie erzeugt. Dann wird nicht das ursprüngliche `erststimmen_df` verändert, sondern nur diese temporäre Kopie.

---

### *F4: Lesen Sie die Dokumentation. Wie sollte man Fälle von "Chained Indexing" sauber umformulieren?*

Fälle von Chained Indexing sollten vermieden werden. Statt mehrere Indexierungen hintereinander auszuführen, sollte die Auswahl und Änderung direkt in einem einzigen Zugriff mit `loc[]` oder `iloc[]` erfolgen.

Dadurch wird eindeutig auf dem ursprünglichen DataFrame gearbeitet und es entstehen keine `SettingWithCopyWarning`-Warnungen.

---

### *F5: Erklären Sie, inwiefern dieses Beispiel eigentlich ein Exemplar des "Chained Assignment"-Problems ist.*

Auch dieses Beispiel verwendet Chained Assignment, da zuerst eine Auswahl getroffen wird

```python
subset = df["a"]
```

und anschließend auf diesem Zwischenergebnis eine Zuweisung erfolgt:

```python
subset[0] = 999
```

Die Änderung wird also nicht direkt auf `df` durchgeführt, sondern auf dem zuvor selektierten Objekt `subset`. Dadurch hängt das Ergebnis davon ab, ob `subset` eine View oder eine Copy der ursprünglichen Daten ist. Genau diese Unsicherheit ist das zentrale Problem von Chained Assignment.

---

### *F6: Ändert sich damit was an den genannten Best Practices? Begründen Sie.*

Nein, die Best Practices ändern sich grundsätzlich nicht. Auch mit aktiviertem Copy-on-Write sollte man `loc[]`, `iloc[]`, `at[]` oder `iat[]` für Änderungen verwenden und Chained Indexing vermeiden.

Copy-on-Write sorgt zwar dafür, dass Selektionen sich wie Kopien verhalten und dadurch keine unbeabsichtigten Änderungen am ursprünglichen DataFrame entstehen. Dennoch bleibt Code mit direkter Indexierung über `loc[]` oder `iloc[]` übersichtlicher, eindeutiger und besser lesbar.

---

### *F7: Testen Sie beide Beispiele aus dem "Chained Indexing"-Abschnitt mit aktiviertem "Copy On Write". Beschreiben Sie, ob und wie sich das Verhalten ändert.*

Mit aktiviertem Copy-on-Write verändern beide Beispiele das ursprüngliche `erststimmen_df` nicht mehr. Die ausgewählten Teilbereiche verhalten sich wie unabhängige Kopien, sodass Änderungen an ihnen nicht auf den ursprünglichen DataFrame durchschlagen.

Dadurch wird das Verhalten vorhersehbarer: Bei Chained Indexing kann man nicht mehr versehentlich Daten im Original-DataFrame verändern. Stattdessen müssen Änderungen explizit über `loc[]`, `iloc[]`, `at[]` oder `iat[]` auf dem ursprünglichen DataFrame durchgeführt werden.





