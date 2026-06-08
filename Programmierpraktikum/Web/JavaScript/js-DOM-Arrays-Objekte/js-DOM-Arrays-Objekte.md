### *F1: Warum ist es sinnvoll, zuerst die Daten im Array zu ändern und nicht direkt das DOM zu manipulieren?*

Es ist sinnvoll, zuerst die Daten im Array zu ändern, weil das Array die eigentliche Datenquelle darstellt. Die HTML-Darstellung wird anschließend aus diesen Daten erzeugt. Dadurch bleiben Daten und Anzeige stets synchron.

Würde man nur das DOM verändern, ohne das Array anzupassen, wären die Änderungen nur sichtbar, aber nicht in den eigentlichen Daten gespeichert. Beim nächsten Neuzeichnen der Liste würden diese Änderungen verloren gehen.

Außerdem wird der Code übersichtlicher und leichter wartbar, da alle Informationen zentral im Array gespeichert sind und die Darstellung jederzeit durch einen erneuten Aufruf von `renderListe()` aktualisiert werden kann.

---

### *F2: Angenommen, Sie möchten statt einer Produktliste eine Liste von Blogbeiträgen anzeigen (z. B. mit titel und autor). Welche Teile Ihres Programms müssten angepasst werden und welche könnten unverändert bleiben?*

Angepasst werden müsste vor allem das Datenarray. Statt Produkten mit `name` und `preis` hätte man Blogbeiträge mit Eigenschaften wie `titel` und `autor`. Auch die Ausgabe in der Render-Funktion müsste angepasst werden, damit nicht Preisangaben, sondern Titel und Autor angezeigt werden.

Unverändert bleiben könnte die Grundidee des Programms: Die Daten stehen in einem Array, die Liste wird mit einer Funktion neu gerendert und die DOM-Elemente werden mit `createElement()` und `appendChild()` erzeugt. Auch die Trennung zwischen Daten und Darstellung bleibt gleich.
