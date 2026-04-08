### *F1: Suchen Sie mittels Regex nach dem Wort "Hallo" im Text. Wie viele Treffer finden Sie?*
6 Treffer für "Hallo" im "case sensitive mode"

### *F2: Suchen Sie nun nach un.. Wie viele Treffer ergibt dies?*
Es gibt 6 Treffer.

### *F3: Suchen Sie nun nach ht.. Inwiefern weicht das Ergebnis von Ihrer intuitiven Erwartung darüber ab, wie die Treffer aussehen?*
Wieder 6 Treffer, intuitive hätte ich die Wörter mit Leerzeichen am Ende nicht mitgezählt.

### *F4: Formulieren Sie einen Regex der sowohl "Test" als auch "Text" trifft. Geben Sie reguläre Ausdrücke immer in Backticks (`) an.*

`Te.t`

### *F5: Was beschreibt folgender Regex: `e...m`*
Ein Ausdruck welches mit e beginnt, mit m aufhört und Charakter-Länge 5 hat.

### *F6: Neben dem Zeilenwechsel `\n` gibt es weitere Steuerzeichen (nicht druckbare Zeichen). Nennen Sie sechs weitere Steuerzeichen, die in regulären Ausdrücken mit einem Backslash `\` gefolgt von einem Buchstaben dargestellt werden können.*

`\t` für tab Charakter 
`\r` bewegt den Cursor an den Anfang der Zeile, ohne zur nächsten Zeile zu gehen
`\a` Signalton
`\e` escape Zeichen
`\f` Springt zur nächsten Seite
`\v` vertikaler Tab

### *F7: Matchen (bzw. treffen) Sie Zeichenketten, an denen ein Punkt direkt von einem Zeilenumbruch gefolgt wird. Geben Sie dafür einen Regex ab. Gebene Sie reguläre Ausdrücke immer in ` umschlossen ab.*

`\.\n`

### *F8: `\` ist also auch ein Metazeichen, welches seine gewöhnliche Bedeutung verliert. Wie lautet der Regex, um trotzdem nach genau einem \ suchen?*

`\\`

### *F9: Matchen Sie Zeichenketten, die zwei Ziffern nebeneinander haben.*

`\d\d`

### *F10: Matchen Sie Zeichenketten, die 2 alphanumerische Zeichen enthalten, gefolgt von einem Leerraum.*

`\w\w\s`

### *F11: Matchen Sie zwei Ziffern gefolgt von einem Zeichen das keine Ziffer ist.*

`\d\d\D`

### *F12: Matchen Sie alle Uhrzeiten ("01:23", "17:49"). Ungültige Uhrzeiten wie "25:69" dürfen Sie dabei mit erwischen. Wie man das vermeidet, lernen wir später noch.*

`\d\d:\d\d`

### *F13: Der Text enthält zwei Telefonnummern. Überlegen Sie sich wie Sie beide Telefonnummern mit einem Regulären Ausdruck vollständig matchen können, ohne andere Textteile zu matchen. (Ihr Ausdruck kann aber nicht beliebige Telefonnummern finden. Auch dies lernen wir später.)*

`\d\d\d.\d\d\d\d\d\d\d`

### *F14: Matchen Sie jedes "A", das am Zeilenanfang steht.*

`^A`

### *F15: Matchen Sie jedes "!", das am Zeilenende steht.*

`!$`