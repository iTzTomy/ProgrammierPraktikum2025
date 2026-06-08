### *F1: Ist die Ausgabe von `print(data)` sinnvoll lesbar?*

Die Ausgabe von `print(data)` ist bei größeren und verschachtelten Datenstrukturen nur schwer lesbar. Alle Inhalte werden in einer einzigen Darstellung ausgegeben, wodurch Dictionaries und Listen schnell unübersichtlich werden. Besonders bei vielen Datensätzen oder mehreren Verschachtelungsebenen ist es schwierig, die Struktur der Daten zu erkennen.

---

### *F2: Wie könnte eine Funktion mit `print()` eine besser lesbare Ausgabe erzeugen? Welche Herausforderungen treten auf?*

Eine besser lesbare Ausgabe könnte erzeugt werden, indem die Datenstruktur schrittweise durchlaufen und jede Verschachtelungsebene eingerückt dargestellt wird. Schlüssel und Werte würden dabei in separaten Zeilen ausgegeben, während Listen und Dictionaries übersichtlich formatiert werden.

Dabei treten verschiedene Herausforderungen auf. Die aktuelle Verschachtelungstiefe muss berücksichtigt werden, um die richtige Einrückung zu erzeugen. Außerdem müssen unterschiedliche Datentypen wie Dictionaries, Listen, Zeichenketten oder Zahlen jeweils passend behandelt werden. Zusätzliche Sonderfälle wie leere Datenstrukturen, sehr lange Inhalte oder der Wert `None` müssen ebenfalls berücksichtigt werden.