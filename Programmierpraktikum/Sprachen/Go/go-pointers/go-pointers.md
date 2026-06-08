### *F1: Was passiert, wenn die Funktion `nil` als Parameter bekommt?*

Wird der Funktion `inc` ein `nil`-Zeiger übergeben, kommt es zu einem Panic. Der Grund dafür ist, dass über den Zeiger auf einen Wert zugegriffen werden soll, obwohl dieser auf kein gültiges Objekt zeigt. Eine solche Dereferenzierung eines `nil`-Zeigers ist in Go nicht erlaubt.

---

### *F2: Beschreiben Sie mit eigenen Worten, warum `a` im folgenden Beispiel nicht verändert wird, `b` aber sehr wohl.*

Die Variable `a` bleibt unverändert, weil die Funktion lediglich eine Kopie ihres Wertes erhält. Änderungen innerhalb der Funktion betreffen daher nur diese Kopie und nicht die ursprüngliche Variable.

Bei `b` wird dagegen ein Zeiger übergeben. Die Funktion erhält somit die Speicheradresse der Variablen und kann den Wert direkt an dieser Stelle verändern. Deshalb wird `b` tatsächlich auf den neuen Wert gesetzt.

---

### *F3: Was wird im folgenden Beispiel auf die Kommandozeile ausgegeben? Warum?*

Auf der Kommandozeile wird weiterhin die Adresse ausgegeben, auf die `xptr` zeigt. Der Wert ist also nicht `nil`.

Der Grund dafür ist, dass `setToNil` nur eine Kopie des Zeigers erhält. Die Zuweisung `p = nil` verändert deshalb lediglich diese lokale Kopie innerhalb der Funktion. Der ursprüngliche Zeiger `xptr` in `main` bleibt unverändert und zeigt weiterhin auf die Variable `x`.