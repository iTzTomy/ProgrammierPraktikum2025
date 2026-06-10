### *F1: Wird hier wirklich ein bestehender Commit modifiziert? Wenn nein, was passiert stattdessen?*

Nein, der bestehende Commit wird nicht direkt verändert. Stattdessen erzeugt Git einen neuen Commit, der die alten Inhalte und die zusätzlich vorgenommenen Änderungen enthält. Dieser neue Commit ersetzt den vorherigen Commit in der Historie, sodass es so aussieht, als hätte der ursprüngliche Commit von Anfang an die ergänzten Änderungen enthalten.

### *F2: Wir setzen mit unseren Befehlen die Datei im Arbeitsverzeichnis auf einen vorherigen Zustand zurück. Was passiert dabei mit dem zweiten Commit?*

Der zweite Commit bleibt unverändert in der Git-Historie bestehen. Mit `git restore --source=HEAD~1 restore.md` wird nur die Datei im Arbeitsverzeichnis auf den Zustand aus dem vorherigen Commit zurückgesetzt.

Der falsche zweite Commit wird dadurch nicht gelöscht und auch nicht rückgängig gemacht. Git holt lediglich den alten Dateiinhalt wieder in den Working Tree. Wenn dieser wiederhergestellte Zustand dauerhaft gespeichert werden soll, muss danach ein neuer Commit erstellt werden.