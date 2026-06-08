### *F1: Welches Pattern kann mit `glob` nicht dargestellt werden?*

Mit `glob` lassen sich keine Bedingungen formulieren, die eine bestimmte Zeichenkette an beliebiger Stelle im Dateinamen ausschließen. Beispielsweise kann nicht direkt nach allen Dateien gesucht werden, deren Name nirgendwo die Zeichenfolge `tmp` enthält.

Die Zeichenklasse `[!...]` kann nur einzelne Zeichen an einer bestimmten Position ausschließen. Für komplexere Bedingungen dieser Art werden reguläre Ausdrücke benötigt, beispielsweise mit einem negativen Lookahead.