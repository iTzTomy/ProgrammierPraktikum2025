### *F1: Vergleichen Sie: Was wird angezeigt? Was passiert beim falschen Property?*

Die Eigenschaft `value` wird verwendet, um den Inhalt von Eingabefeldern wie `<input>` auszulesen. 

`textContent` dient zum Lesen oder Ändern von reinem Text innerhalb von HTML-Elementen. 

Mit `innerHTML` kann dagegen HTML-Code eingefügt oder ausgelesen werden.

Bei `textContent` werden HTML-Tags als normaler Text angezeigt. Beispielsweise wird

```javascript
element.textContent = "<strong>Fehler:</strong> Bitte Name eingeben";
```

als

```text
<strong>Fehler:</strong> Bitte Name eingeben
```

angezeigt.

Bei `innerHTML` wird derselbe Text als HTML interpretiert. Dadurch erscheint:

**Fehler:** Bitte Name eingeben

Verwendet man das falsche Property, erhält man unerwartete Ergebnisse. Liest man beispielsweise den Inhalt eines Eingabefeldes mit `textContent` statt mit `value` aus, erhält man einen leeren String, weil ein `<input>` keinen Textinhalt besitzt. Verwendet man umgekehrt `innerHTML`, obwohl nur Text ausgegeben werden soll, werden HTML-Tags interpretiert und möglicherweise unerwünscht ausgeführt.

---

### *F2: Erklären Sie den Unterschied: Wann verwendet man click, input oder change als Eventtyp? Was passiert jeweils und worin unterscheiden sie sich in der Praxis?*

Die drei Eventtypen reagieren auf unterschiedliche Benutzeraktionen.

**click** wird verwendet, wenn auf ein Element geklickt wird, beispielsweise auf einen Button. Das Event wird genau beim Klick ausgelöst und eignet sich für Aktionen wie Absenden, Löschen oder Starten einer Funktion.

Beispiel:

```javascript
button.addEventListener("click", funktion);
```

**input** wird bei jeder Änderung eines Eingabefeldes ausgelöst. Während der Benutzer tippt, löscht oder Zeichen einfügt, wird das Event sofort ausgeführt. Es eignet sich daher für Live-Anzeigen oder Echtzeit-Prüfungen von Eingaben.

Beispiel:

```javascript
input.addEventListener("input", funktion);
```

**change** wird erst ausgelöst, wenn eine Eingabe abgeschlossen wurde. Bei Textfeldern geschieht das meist erst, wenn das Feld verlassen wird. Bei Auswahlfeldern oder Checkboxen wird das Event ausgelöst, sobald eine neue Auswahl bestätigt wurde.

Beispiel:

```javascript
input.addEventListener("change", funktion);
```

In der Praxis gilt:

- `click`: Reaktion auf einen Klick, z. B. auf einen Button.
- `input`: Reaktion auf jede einzelne Änderung während der Eingabe.
- `change`: Reaktion erst nach Abschluss einer Änderung.

