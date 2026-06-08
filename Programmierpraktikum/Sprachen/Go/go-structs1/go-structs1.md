### *F1: Stellen Sie sich vor, dass eine neue Methode Print auf Employee definiert wurde. Wie ändert sich die Ausgabe der Testfunktion?*

Wenn zusätzlich eine Methode `Print` auf `Employee` definiert wird, dann wird bei `e.Print()` diese neue Employee-Methode aufgerufen. Sie überdeckt die eingebettete Methode von `Person`.

Der Aufruf `e.Person.Print()` bleibt unverändert, weil hier ausdrücklich die eingebettete `Person` angesprochen wird. Deshalb wird dort weiterhin die `Print`-Methode von `Person` verwendet.