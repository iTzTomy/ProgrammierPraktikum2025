### *F1: Recherchieren Sie den Unterschied zwischen undefined und null in JavaScript. Warum sind beide notwendig?*

`undefined` bedeutet, dass einer Variablen noch kein Wert zugewiesen wurde oder ein Wert nicht existiert. `null` hingegen wird bewusst gesetzt und bedeutet, dass absichtlich kein Objekt oder Wert vorhanden ist.

Beide sind notwendig, weil sie unterschiedliche Situationen beschreiben. Mit `undefined` kann JavaScript erkennen, dass etwas noch nicht initialisiert wurde, während `null` ausdrückt, dass ein Wert absichtlich auf „nichts“ gesetzt wurde. Dadurch kann ein Programm zwischen einem fehlenden und einem bewusst leeren Wert unterscheiden.

---

### *F2: In welchen Fällen ist es sinnvoll, anonyme Funktionen statt klassischer Funktionen zu nutzen?*

Anonyme Funktionen sind sinnvoll, wenn eine Funktion nur einmal benötigt wird und keinen eigenen Namen braucht. Das ist häufig bei Ereignissen, Callbacks oder Funktionen wie `setTimeout()`, `map()` oder `filter()` der Fall. Dadurch wird der Code oft kürzer und übersichtlicher, da keine zusätzliche benannte Funktion definiert werden muss.

Klassische Funktionen eignen sich dagegen besser, wenn die Funktion mehrfach verwendet wird oder eine klar erkennbare Bezeichnung zur besseren Lesbarkeit des Programms haben soll.

---

### *F3: Erklären Sie in eigenen Worten, warum es in JavaScript sowohl == als auch === gibt. Geben Sie Beispiele, in denen der Unterschied relevant wird und entscheiden Sie: Sollte man == überhaupt noch verwenden?*

JavaScript besitzt sowohl `==` als auch `===`, weil `==` vor dem Vergleich automatisch Typumwandlungen durchführt, während `===` Wert und Datentyp direkt vergleicht. Dadurch kann `==` manchmal zu unerwarteten Ergebnissen führen.

Beispielsweise ergibt `'5' == 5` den Wert `true`, weil die Zeichenkette zuerst in eine Zahl umgewandelt wird. Dagegen ist `'5' === 5` `false`, weil die Datentypen unterschiedlich sind. Ein weiteres Beispiel ist `null == undefined`, das `true` ergibt, während `null === undefined` `false` ergibt.

Im Allgemeinen sollte man `===` bevorzugen, da der Vergleich eindeutiger ist und weniger überraschende Ergebnisse liefert. `==` wird heute nur noch in wenigen Spezialfällen verwendet, etwa wenn bewusst eine Typumwandlung gewünscht ist.

---

### *F4: Untersuchen Sie den Unterschied zwischen innerHTML und textContent in JavaScript. Erklären Sie, wofür man die beiden Eigenschaften verwendet, und wann welche besser geeignet ist. Geben Sie je ein Beispiel, in dem innerHTML sinnvoll ist, und eines, in dem textContent vorzuziehen ist. Erklären Sie allgemein, in welchen Fällen man innerHTML vermeiden sollte.*

`innerHTML` wird verwendet, um HTML-Code innerhalb eines Elements zu lesen oder zu verändern. Der Inhalt wird dabei als HTML interpretiert. 

`textContent` hingegen arbeitet nur mit reinem Text und behandelt HTML-Tags nicht als HTML, sondern als normalen Text.

`innerHTML` ist sinnvoll, wenn neue HTML-Elemente eingefügt werden sollen. Beispiel:

```javascript
document.getElementById("info").innerHTML =
    "<strong>Willkommen bei ProPy!</strong>";
```

Hier wird ein HTML-Tag eingefügt und fett dargestellt.

`textContent` ist vorzuziehen, wenn lediglich Text angezeigt werden soll. Beispiel:

```javascript
document.getElementById("info").textContent =
    "Willkommen bei ProPy!";
```

Der Text wird unverändert angezeigt und nicht als HTML interpretiert.

Im Allgemeinen sollte man `innerHTML` vermeiden, wenn Inhalte von Benutzern stammen oder nur Text ausgegeben werden soll. Da `innerHTML` HTML-Code interpretiert, kann dies Sicherheitsprobleme verursachen, wenn schädlicher Code eingefügt wird. Für normalen Text ist `textContent` daher meist sicherer und besser geeignet.
