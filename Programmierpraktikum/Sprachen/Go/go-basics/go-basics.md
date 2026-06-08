### *F1: Wo kann eine Variable mit `:=` initialisiert werden?*

Die Kurzzuweisung `:=` kann nur innerhalb einer Funktion verwendet werden. Sie dient dazu, eine Variable zu deklarieren und gleichzeitig zu initialisieren, ohne den Typ explizit anzugeben.

Außerhalb von Funktionen ist diese Schreibweise nicht erlaubt. Dort müssen Deklarationen mit Schlüsselwörtern wie `var`, `const` oder `func` erfolgen.

---

### *F2: Mit diesem Hintergrundwissen: Was ist der Fehler im folgenden Codeabschnitt?*

Der Code enthält zwei Probleme. Zum einen wird die Kurzzuweisung `:=` außerhalb einer Funktion verwendet, was in Go nicht zulässig ist. Zum anderen stimmen die Datentypen nicht überein, da zwischen `int` und `int32` unterschieden wird. Diese Typen sind nicht automatisch kompatibel und müssen gegebenenfalls explizit konvertiert werden.