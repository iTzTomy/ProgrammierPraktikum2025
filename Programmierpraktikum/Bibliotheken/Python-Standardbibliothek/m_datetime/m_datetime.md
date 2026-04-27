### *F1: Lesen Sie in der Dokumentation die Konzepte für Zeitzonen "naive" (naiv) und "aware" (gewahr) nach. Ist Ihr letztes erzeugtes datetime-Objekt naiv oder gewahr? Woran können Sie das erkennen?*

Das erzeugte datetime-Objekt ist naiv, weil es keine Zeitzonen-Information (tzinfo) enthält. Das erkennt man daran, dass tzinfo den Wert None hat.
Aware würde Zeitzonen-Informationen enthalten.