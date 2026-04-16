### *F1: Das Befüllen der Tabelle (0, 1, 2-mit-2A, 3, 4)*

Zeit: 0.49 Sekunden

### *F2: Die Abfrage ohne Index (1, 2-mit-2B, 3, 4)*

Zeit: 0.047 Sekunden 

### *F3:  Das Anlegen des Index (1, 2-mit-2C, 3, 4)*

Zeit: 0.72 Sekunden 

### *F4: Die Abfrage mit Index (1, 2-mit-2D, 3, 4)*

Zeit: 0.02 Sekunden 

### *F5: Eine Abfrage, die die Anzahl der Datensätze mit random_number zwischen 500000 und 600000 zählt.*

Zeit: 0.004 Sekunden

### *F6: Messen Sie die Ausführungszeit mit mehrspaltigem Index.*

Zeit: 0.008 Sekunden

### *F7: Messen Sie die Ausführungszeit ohne den mehrspaltigen Index.*

Zeit: 0.061 Sekunden

### *F8: Diskutieren Sie Ihre Messergebnisse: Wie groß war der Unterschied zwischen den Abfragezeiten mit und ohne Index? Welche Faktoren könnten die Performance-Unterschiede beeinflussen? Wie viele Anfragen müssen Sie machen, um das Anlegen des Index zu amortisieren?* 

Der einspaltige Index beschleunigt die Abfrage um etwa das (0.047 / 0.02) = 2,35-fache, während der mehrspaltige Index sogar eine Verbesserung um rund (0.061 / 0.008) = 7,6-fache Geschwindigkeit bringt. Insgesamt zeigen die Messungen deutlich, dass Indizes besonders bei großen Datenmengen die Performance erheblich steigern. Der Index amortisiert sich dabei nach etwa (0.72 / (0.047 − 0.020)) = 27 Abfragen, da die Zeitersparnis pro Abfrage (0.047 − 0.020 = 0.027) die einmaligen Erstellungskosten des Index ausgleicht.