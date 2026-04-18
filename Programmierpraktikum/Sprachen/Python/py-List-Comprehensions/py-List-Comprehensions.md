### *F1:  Welche for-Schleifen kann man nicht durch eine gleichwertige List-Comprehension ersetzen? Warum?*

Nicht ersetzbar sind for-Schleifen mit Seiteneffekten, break/continue oder mehrzeiliger komplexer Logik, da List-Comprehensions nur einen einzelnen Ausdruck zur Erzeugung einer Liste erlauben und keinen erweiterten Kontrollfluss unterstützen.

### *F2: Welche for-Schleifen könnte man zwar, aber sollte man nicht durch eine gleichwertige List-Comprehension ersetzen? Warum?*

1. List-Comprehensions sollten vermieden werden, wenn sie unnötig Speicher verbrauchen, da oft ein Generator effizienter ist.
2. Sie sind ungeeignet, wenn sie nur für Seiteneffekte wie print() missbraucht werden und keine Liste erzeugt werden soll.
3. Bei komplexen Aufgaben wie dem Flattening von verschachtelten Strukturen sollte man sie vermeiden, da die Lesbarkeit des Codes darunter leidet.

### *F3: Im Artikel wurden "Zen of Python"-Prinzipien erwähnt, anders bekannt auch als "PEP 20". Beschreiben Sie für jedes der folgenden Prinzipien einen Fall, in dem der Einsatz von List-Comprehensions das jeweilige Prinzip verletzt:*

1. “Flat is better than nested.”
   Dieses Prinzip wird verletzt, wenn List-Comprehensions stark verschachtelt werden (z. B. mehrere for-Schleifen oder Bedingungen in einer Zeile), weil dadurch die Struktur unnötig komplex und schwer nachvollziehbar wird.

2. "Readability counts."
   Es wird verletzt, wenn eine List-Comprehension zu lang oder kompliziert wird, sodass sie schlechter verständlich ist als eine einfache for-Schleife, die klarer zeigt, was Schritt für Schritt passiert.