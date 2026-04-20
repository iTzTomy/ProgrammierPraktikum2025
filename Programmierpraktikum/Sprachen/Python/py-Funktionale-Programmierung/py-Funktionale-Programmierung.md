### *F1: Lesen Sie die Einleitung von diesem Artikel über funktionale Programmierung in Python. Nennen und beschreiben Sie kurz die zwei aus Ihrer Sicht wichtigsten Vorteile von funktionaler Programmierung, die im Artikel genannt werden.*

1. Modularität
Funktionale Programmierung zwingt dazu, Probleme in viele kleine, klar abgegrenzte Funktionen zu zerlegen. Jede Funktion erfüllt genau eine Aufgabe. Das macht Programme übersichtlicher, leichter verständlich und einfacher zu warten oder zu erweitern.

2. Einfacheres Debugging und Testen
Da Funktionen keine oder nur wenige Seiteneffekte haben und ihr Ergebnis nur von den Eingaben abhängt, lassen sie sich isoliert testen. Fehler können leichter gefunden werden, weil man die Ein- und Ausgaben einzelner Funktionen gezielt überprüfen kann.

### *F2: Vergleichen Sie die beiden Lösungen. Welche Variante empfinden Sie als besser lesbar? Stellen Sie sich vor (oder probieren Sie es aus), sie übergeben an die beiden Funktion mehrere Millionen Produkte. Denken Sie, dass die Funktionen sich unterschiedlich verhalten und wenn ja, inwiefern? Wie schätzen Sie die beiden Funktionen hinsichtlich ihrer Laufzeit und Speichernutzung ein und wie lässt sich ggf. dadurch der Unterschied erklären?*

Die imperative Version ist meist besser lesbar, da sie den Ablauf Schritt für Schritt beschreibt und leichter zu verstehen ist. Die funktionale Version ist kompakter, aber durch Konstrukte wie List Comprehension, Generatoren und next() abstrakter. Bei großen Datenmengen verhalten sich beide ähnlich effizient, da sie früh abbrechen können. Die funktionale Lösung ist jedoch speichereffizienter, da sie durch Lazy Evaluation nicht zwingend alle Elemente gleichzeitig im Speicher hält.