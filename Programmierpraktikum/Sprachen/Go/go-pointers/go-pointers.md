### *F1: Was passiert, wenn die Funktion `nil` als Parameter bekommt?*

Wird der Funktion `inc` ein `nil`-Zeiger übergeben, kommt es zu einem Panic. Ein `nil`-Zeiger enthält keine gültige Speicheradresse. Beim Dereferenzieren des Zeigers versucht die Funktion auf einen Wert an einer nicht vorhandenen Speicherstelle zuzugreifen. Da dort kein gültiges Objekt existiert, bricht das Programm mit einer Fehlermeldung wegen einer `nil`-Zeiger-Dereferenzierung ab.

---

### *F2: Beschreiben Sie mit eigenen Worten, warum `a` im folgenden Beispiel nicht verändert wird, `b` aber sehr wohl.*

Die Variable `a` wird nicht verändert, weil Go Funktionsparameter grundsätzlich per Wert übergibt. Beim Funktionsaufruf wird daher eine Kopie des Wertes von `a` erzeugt. Änderungen innerhalb der Funktion betreffen nur diese Kopie, während der ursprüngliche Wert von `a` im Speicher unverändert bleibt.

Bei `b` wird dagegen ein Zeiger übergeben. Der Zeiger enthält die Speicheradresse von `b`. Die Funktion erhält zwar ebenfalls nur eine Kopie des Zeigers, diese Kopie verweist jedoch auf dieselbe Speicherstelle wie der ursprüngliche Zeiger. Wenn die Funktion über den Zeiger auf den Wert zugreift und ihn verändert, wird direkt der Inhalt dieser Speicherstelle geändert. Dadurch ändert sich auch der Wert von `b`.

---

### *F3: Was wird im folgenden Beispiel auf die Kommandozeile ausgegeben? Warum?*

Auf der Kommandozeile wird weiterhin die Adresse ausgegeben, auf die `xptr` zeigt. Der Wert ist also nicht `nil`.

Der Grund dafür ist, dass `setToNil` nur eine Kopie des Zeigers erhält. Die Zuweisung `p = nil` verändert deshalb lediglich diese lokale Kopie innerhalb der Funktion. Der ursprüngliche Zeiger `xptr` in `main` bleibt unverändert und zeigt weiterhin auf die Variable `x`.