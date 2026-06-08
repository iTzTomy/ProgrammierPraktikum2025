### *F1: Wann ist es sinnvoller, Pydantic zu verwenden als `dataclasses.dataclass` aus der Python-Standardbibliothek?*

Pydantic eignet sich besonders dann, wenn Daten von externen Quellen stammen und automatisch geprüft, validiert und in die passenden Datentypen umgewandelt werden sollen. Zusätzlich bietet Pydantic komfortable Möglichkeiten zur Serialisierung und Verarbeitung von JSON-Daten.

`dataclasses.dataclass` ist dagegen ausreichend, wenn lediglich einfache Datenstrukturen benötigt werden. Für reine Datencontainer ohne Validierung, automatische Typumwandlung oder zusätzliche Abhängigkeiten ist die Standardbibliothek meist die einfachere Lösung.
