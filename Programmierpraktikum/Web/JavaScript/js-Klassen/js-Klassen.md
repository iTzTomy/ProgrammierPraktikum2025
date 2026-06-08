### *F1: Erklären Sie anhand Ihrer Ausgabe, wie JavaScript bei einem Methodenaufruf (z. B. hund.sprechen()) durch diese Kette wandert, bis es die passende Methode findet: Welche Attribute von welchen Objekten werden der Reihe nach benutzt? Welcher Wert kommt dabei jeweils heraus?*

Bei einem Aufruf wie `hund.sprechen()` sucht JavaScript zunächst nach der Methode `sprechen` im Objekt `hund`. Da sie dort nicht vorhanden ist, wird im Prototyp `Hund.prototype` weitergesucht. Dort wird die Methode ebenfalls nicht gefunden, deshalb folgt JavaScript der Prototyp-Kette zu `Tier.prototype`.

In `Tier.prototype` existiert die Methode `sprechen`, sodass sie ausgeführt wird. Die Suche endet an dieser Stelle und die weiteren Prototypen werden nicht mehr durchsucht. Wäre die Methode dort nicht vorhanden, würde JavaScript weiter zu `Object.prototype` und schließlich zu `null` suchen.
