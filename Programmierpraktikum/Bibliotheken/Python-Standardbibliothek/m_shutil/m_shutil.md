### *F1: Welche Funktionen stellt `shutil` zum Kopieren bereit und worin unterscheiden sie sich?*

Das Modul `shutil` stellt verschiedene Funktionen zum Kopieren von Dateien und Verzeichnissen bereit. Sie unterscheiden sich vor allem darin, welche Informationen übernommen werden.

| Funktion | Beschreibung |
|-----------|-----------|
| `shutil.copyfile(src, dst, *, follow_symlinks=True)` | Kopiert ausschließlich den Inhalt einer Datei. Berechtigungen und andere Metadaten werden nicht übernommen. Das Ziel muss ein Dateiname sein. |
| `shutil.copy(src, dst, *, follow_symlinks=True)` | Kopiert den Dateiinhalt sowie die Dateiberechtigungen. Weitere Metadaten wie Zeitstempel werden nicht übertragen. |
| `shutil.copy2(src, dst, *, follow_symlinks=True)` | Kopiert den Inhalt, die Berechtigungen und zusätzlich vorhandene Metadaten wie Zeitstempel. |
| `shutil.copymode(src, dst, *, follow_symlinks=True)` | Überträgt lediglich die Dateiberechtigungen von einer Datei auf eine andere. Der eigentliche Inhalt bleibt unverändert. |
| `shutil.copytree(src, dst, symlinks=False, ignore=None, copy_function=copy2, ignore_dangling_symlinks=False, dirs_exist_ok=False)` | Kopiert ein komplettes Verzeichnis einschließlich aller enthaltenen Dateien und Unterverzeichnisse. |