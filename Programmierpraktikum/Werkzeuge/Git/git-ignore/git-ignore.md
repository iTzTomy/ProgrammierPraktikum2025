### *F1: Welche Bedeutung haben die Einträge `__pycache__/` und `*.py[cod]` in einer `.gitignore`-Datei?*

`__pycache__/` ignoriert die von Python automatisch erzeugten Verzeichnisse, in denen kompilierte Bytecode-Dateien gespeichert werden. Diese Dateien dienen der Beschleunigung des Programmstarts und müssen normalerweise nicht versioniert werden.

`*.py[cod]` ignoriert die Dateitypen `*.pyc`, `*.pyo` und `*.pyd`. Dabei enthalten `*.pyc` kompilierte Python-Bytecodes, `*.pyo` optimierte Bytecodes und `*.pyd` Python-Erweiterungsmodule für Windows.