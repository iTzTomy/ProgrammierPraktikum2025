### *F1: Was passiert, wenn die Funktion nil als Parameter bekommt?*

Wir bekommen folgenden Error: "panic: runtime error: invalid memory address or nil pointer dereference".
Nil kann nicht benutzt werden.

---

### *F2: Beschreiben Sie mit eigenen Worten, warum a im folgenden Beispiel nicht verändert wird, b aber sehr wohl.*

Da a in der Funktion change nur lokal geändert wird, aber b in der Funktion changePointer die globale Variable and der Speicheradresse ändert.

---

### *F3: Was wird im folgenden Beispiel auf die Kommandozeile ausgegeben? Warum?*

p = nil also wird nur lokal geändert, somit wird die Speicheradresse von p ausgegeben. 


