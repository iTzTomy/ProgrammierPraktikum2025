### *F1: Betrachten Sie das Ergebnis. Obwohl jedes Element jetzt ein Drittel der Seite Platz hat, sind nur zwei Artikel je Zeile sichtbar. Erklären Sie, warum das so ist.*

Das liegt am klassischen Boxmodell. Die Angabe `width: 33%` beschreibt nur die Breite des Inhaltsbereichs eines Artikels.

Zusätzlich kommen aber noch `padding`, `border` und `margin` dazu. Dadurch ist jeder Artikel insgesamt breiter als 33% der Seite. Drei Artikel passen deshalb zusammen nicht mehr in eine Zeile, obwohl jeder Artikel scheinbar nur ein Drittel breit ist.

Deshalb werden nur zwei Artikel nebeneinander angezeigt und der nächste Artikel rutscht in die nächste Zeile.


