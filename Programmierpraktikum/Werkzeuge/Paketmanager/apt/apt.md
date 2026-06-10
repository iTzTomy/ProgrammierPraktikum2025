### *F1: Erklären Sie den Unterschied zwischen `apt remove` und `apt purge`.*

`apt remove` deinstalliert ein Paket, lässt aber die zugehörigen Konfigurationsdateien auf dem System. Dadurch können diese Einstellungen bei einer späteren Neuinstallation wiederverwendet werden.

`apt purge` deinstalliert ein Paket ebenfalls, entfernt zusätzlich aber auch die systemweiten Konfigurationsdateien. Dadurch wird das Paket vollständiger vom System entfernt.

---

### *F2: In welcher Situation ist `apt remove` sinnvoller?*

`apt remove` ist sinnvoller, wenn man ein Paket vielleicht später wieder installieren möchte. Da die Konfigurationsdateien erhalten bleiben, müssen die Einstellungen nach einer Neuinstallation nicht erneut eingerichtet werden.