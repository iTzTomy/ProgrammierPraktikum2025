### *F1: Mit welchen Werten werden benannte Rückgabewerte initialisiert?*

In Go werden benannte Rückgabewerte automatisch mit den Nullwerten des jeweiligen Typs initialisiert.

---

### *F2: Wann ist es Ihrer Meinung nach sinnvoll, benannte Rückgabewerte zu benutzen? (Dies ist keine technische Frage, sondern eine Stilfrage.)*

Stilistisch finde ich benannte Rückgabewerte vor allem in kurzen, übersichtlichen Funktionen sinnvoll, wenn die Namen die Bedeutung der Rückgabewerte klar machen.

--- 

### *F3: Was ist der Unterschied zwischen einer variadischen Funktion und einer Funktion, die einen Slice (Golang) von Parametern bekommt?*

Eine **variadische Funktion** kann eine beliebige Anzahl einzelner Werte direkt als Argumente bekommen, intern werden sie als Slice behandelt.

Eine **Funktion mit einem Slice-Parameter** erwartet dagegen immer ein Slice und kann nicht mehrere einzelne Werte direkt übergeben bekommen.

---

### *F4: Welche Vor- oder Nachteile einer Schreibweise gegenüber der anderen fallen Ihnen ein?*

**Variadische Funktionen** sind flexibel und erlauben einfache Aufrufe mit mehreren Einzelwerten, können aber bei vielen Werten oder großen Slices weniger effizient sein, weil das Slice intern erstellt wird.

**Funktionen mit Slice-Parametern** sind klar und effizient, wenn man sowieso schon ein Slice hat, bieten aber weniger Komfort, wenn man einzelne Werte direkt übergeben möchte.