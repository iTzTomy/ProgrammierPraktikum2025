### *F1: Beim Namen sollte Ihnen ein deutlicher Unterschied gegenüber benannten Dateien auffallen. Erklären Sie kurz, was dieser Name darstellt.*

Im Gegensatz zu normalen Dateien wird hier kein Dateipfad ausgegeben, sondern lediglich eine Zahl, beispielsweise `3`. Dabei handelt es sich um den Filedeskriptor der Datei. Dieser wird vom Betriebssystem vergeben und dient dem Prozess als interne Referenz auf die geöffnete Datei. Da die temporäre Datei keinen Eintrag im Dateisystem besitzt, existiert auch kein normaler Dateiname oder Pfad.

---

### *F2: Wie erklären Sie sich den ausgegebenen Namen?*

Der ausgegebene Name ist zunächst `None`, da das Spooled Temp File kleine Datenmengen zunächst nur im Arbeitsspeicher speichert. Solange noch keine echte Datei auf der Festplatte angelegt wurde, existiert auch kein Dateiname.

Erst wenn die festgelegte Speichergrenze überschritten wird, werden die Daten in eine temporäre Datei auf der Festplatte geschrieben. Ab diesem Zeitpunkt wird ein Filedeskriptor angezeigt, über den die Datei angesprochen werden kann.