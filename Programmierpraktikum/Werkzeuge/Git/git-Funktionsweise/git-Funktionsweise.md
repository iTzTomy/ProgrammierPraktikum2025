### *F1: Fassen Sie die fünf Hauptpunkte in eigenen Worten in je einem Satz zusammen.*

1. Git speichert die Entwicklung eines Projekts als Folge von Snapshots und nicht als Liste einzelner Änderungen an Dateien.
2. Die meisten Git-Befehle arbeiten ausschließlich mit lokalen Daten und benötigen keine Verbindung zu einem Server.
3. Git verwendet Prüfsummen (Hashes), um Änderungen und Beschädigungen von Daten zuverlässig erkennen zu können.
4. Git fügt normalerweise nur neue Daten hinzu, wodurch bereits gespeicherte Informationen nur schwer verloren gehen.
5. Dateien durchlaufen in Git die Zustände modified, staged und committed, bevor ihre Änderungen dauerhaft gespeichert werden.

---

### *F2: Wenn man eine Datei so ändert, dass ihre Größe und ihr Zeitstempel gleich bleiben, woran kann git trotzdem feststellen, dass sie geändert wurde?*

Git erkennt Änderungen nicht nur anhand von Dateigröße oder Zeitstempel. Stattdessen berechnet Git für den Dateiinhalt einen Hashwert. Ändert sich der Inhalt der Datei, entsteht ein anderer Hash und Git erkennt die Änderung.

---

### *F3: Warum kann man git auch unterwegs oder ohne Internet gut benutzen?*

Git speichert die komplette Projektgeschichte lokal auf dem eigenen Rechner. Deshalb können Commits, Vergleiche, Branches und viele andere Befehle auch ohne Internetverbindung ausgeführt werden.

---

### *F4: Warum gehen viele Operationen in git so schnell?*

Die meisten Operationen greifen nur auf die lokale Git-Datenbank zu und müssen keine Daten von einem entfernten Server abrufen. Dadurch können viele Befehle nahezu ohne Verzögerung ausgeführt werden.

---

### *F5: In welchen drei Punkten lässt sich der Git-Workflow einfach zusammenfassen?*

1. Dateien im Working Tree bearbeiten.
2. Die gewünschten Änderungen mit `git add` in die Staging Area übernehmen.
3. Die vorgemerkten Änderungen mit `git commit` dauerhaft in der Git-Datenbank speichern.