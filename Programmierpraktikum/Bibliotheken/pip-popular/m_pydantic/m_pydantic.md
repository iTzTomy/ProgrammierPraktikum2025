### F1: Wann ist es sinnvoller, Pydantic zu benutzen, als `dataclasses.dataclass` aus der Python Standardbibliothek?

Pydantic lohnt sich, wenn man **Datenvalidierung, Typdurchsetzung und Serialisierung** braucht, also typischerweise wenn **Daten von außen kommen** und automatisch geprüft und in die richtigen Typen umgewandelt werden sollen.

`dataclasses` reicht, wenn man nur **einfache Datencontainer** braucht, ohne Validierung, ohne JSON-Umwandlung und **ohne externe Abhängigkeit**.