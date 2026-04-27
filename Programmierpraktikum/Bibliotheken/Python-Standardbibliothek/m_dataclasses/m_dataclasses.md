### *F1: Welche Methoden werden automatisch erzeugt, wenn eine Klasse mit @dataclass(order=True) dekoriert wird?*

Wenn order=True gesetzt ist, erzeugt @dataclass automatisch die Vergleichsmethoden (__lt__, __le__, __gt__, __ge__), die die Objekte wie Tupel ihrer Felder der Reihe nach vergleichen. Dabei müssen beide Instanzen vom exakt gleichen Typ sein. Ist order=True und gleichzeitig eq=False, entsteht ein Fehler (ValueError), ebenso wenn eine dieser Methoden bereits manuell definiert wurde (TypeError).

### *F2:  Beschreiben Sie einen konkreten Zweck und Fall, für den Sie künftig dataclass anstatt dict einsetzen werden und warum.*

Ich würde eine dataclass für Messwerte aus Sensoren (z. B. Temperatur oder Luftfeuchtigkeit) verwenden, die sich über die Zeit ändern und nach Zeitstempel sortiert werden sollen. So bleibt jeder Messpunkt klar strukturiert und kann leicht chronologisch sortiert und ausgewertet werden.